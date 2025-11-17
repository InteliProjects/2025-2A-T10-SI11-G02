# routers/batch_analysis.py
from fastapi import APIRouter, File, UploadFile, HTTPException
from services.rnn import DL_SINGLETON
from services.distance import DistanceModel
from services.conn import Conn
import pandas as pd
import io
from typing import List, Dict, Any
import json
from config import Config

router = APIRouter()

# Global variable to track batch processing status
batch_status = {
    "is_processing": False,
    "current_file": None,
    "progress": 0,
    "total_texts": 0,
    "processed_texts": 0,
    "stage": "idle"
}

@router.get("/batch/status")
async def get_batch_status():
    """Get current batch processing status"""
    return batch_status

@router.post("/batch/analyze")
async def analyze_batch_file(file: UploadFile = File(...)):
    """
    Analisa um arquivo tabular (CSV, Excel, Parquet) com ARTs e retorna predições para todas as linhas.
    
    O arquivo deve conter pelo menos as colunas:
    - NR_ART: número da ART
    - OBSERVACAO_ART ou TITULO_PRINCIPAL: texto para análise
    
    Colunas opcionais para predição de distância:
    - CEP_PROF, CEP_OBRA, CIDADE_PROF, CIDADE_OBRA, VL_PAGO, DT_REGISTRO_ART, UF_PROF, UF_OBRA
    """
    
    # Check if another batch is being processed
    if batch_status["is_processing"]:
        raise HTTPException(
            status_code=409, 
            detail=f"Outro arquivo está sendo processado: {batch_status['current_file']}. Aguarde a conclusão."
        )
    
    if not file.filename:
        raise HTTPException(status_code=400, detail="Nome do arquivo não fornecido")
    
    # Update status
    batch_status.update({
        "is_processing": True,
        "current_file": file.filename,
        "progress": 0,
        "total_texts": 0,
        "processed_texts": 0,
        "stage": "loading_file"
    })
    
    # Verificar extensão do arquivo
    allowed_extensions = ['.csv', '.xlsx', '.xls', '.parquet']
    file_extension = None
    for ext in allowed_extensions:
        if file.filename.lower().endswith(ext):
            file_extension = ext
            break
    
    if not file_extension:
        raise HTTPException(
            status_code=400, 
            detail=f"Formato de arquivo não suportado. Use: {', '.join(allowed_extensions)}"
        )
    
    try:
        # Ler o conteúdo do arquivo
        content = await file.read()
        
        # Carregar dados baseado na extensão
        if file_extension == '.csv':
            df = pd.read_csv(io.StringIO(content.decode('utf-8')))
        elif file_extension in ['.xlsx', '.xls']:
            df = pd.read_excel(io.BytesIO(content))
        elif file_extension == '.parquet':
            df = pd.read_parquet(io.BytesIO(content))
        
        # Verificar se o DataFrame não está vazio
        if df.empty:
            raise HTTPException(status_code=400, detail="O arquivo está vazio")
        
        # Check if dataset is too large and offer sampling
        if len(df) > 5000:  # Limite mais alto para síncrono, mas ainda razoável
            print(f"Dataset grande ({len(df):,} linhas). Para arquivos grandes, recomende usar processamento assíncrono.")
            if len(df) > 10000:  # Apenas corta se for muito muito grande no síncrono
                print(f"Limitando processamento síncrono a 10.000 linhas. Use processamento assíncrono para arquivos maiores.")
                df = df.head(10000)
            print(f"Processando {len(df):,} linhas do arquivo.")
        
        # Verificar colunas obrigatórias
        required_columns = ['NR_ART']
        text_columns = ['OBSERVACAO_ART', 'TITULO_PRINCIPAL']
        
        if not any(col in df.columns for col in required_columns):
            raise HTTPException(
                status_code=400, 
                detail=f"O arquivo deve conter pelo menos uma das colunas: {required_columns}"
            )
        
        if not any(col in df.columns for col in text_columns):
            raise HTTPException(
                status_code=400, 
                detail=f"O arquivo deve conter pelo menos uma das colunas: {text_columns}"
            )
        
        # Preparar lista de resultados
        results = []
        
        # Verificar se temos colunas para predição de distância
        distance_columns = ['CEP_PROF', 'CEP_OBRA', 'CIDADE_PROF', 'CIDADE_OBRA', 
                          'VL_PAGO', 'DT_REGISTRO_ART', 'UF_PROF', 'UF_OBRA']
        has_distance_data = any(col in df.columns for col in distance_columns)
        
        # Calcular predições de distância se os dados estiverem disponíveis
        distance_predictions = {}
        if has_distance_data:
            try:
                # Filtrar apenas as colunas que existem no DataFrame
                available_distance_cols = [col for col in distance_columns if col in df.columns]
                if 'NR_ART' not in available_distance_cols:
                    available_distance_cols.append('NR_ART')
                
                distance_df = df[available_distance_cols].copy()
                
                # Ensure string types to avoid categorical issues
                for col in ['CIDADE_PROF', 'CIDADE_OBRA', 'UF_PROF', 'UF_OBRA']:
                    if col in distance_df.columns:
                        distance_df[col] = distance_df[col].astype(str)
                
                distance_model = DistanceModel(distance_df)
                distance_preds = distance_model.predict()
                
                # Converter para dicionário para acesso rápido
                for pred in distance_preds:
                    distance_predictions[str(pred['NR_ART'])] = pred['prediction']
                print(f"Calculadas {len(distance_predictions)} predições de distância")
            except Exception as e:
                print(f"Erro ao calcular predições de distância: {e}")
                import traceback
                traceback.print_exc()
                # Continuar sem predições de distância
        
        # Coletar todos os textos para processamento em lote
        texts_for_prediction = []
        text_indices = []
        
        for index, row in df.iterrows():
            nr_art = str(row['NR_ART'])
            
            # Obter texto para análise (prioriza OBSERVACAO_ART)
            text = ""
            if 'OBSERVACAO_ART' in df.columns and pd.notna(row['OBSERVACAO_ART']):
                text = str(row['OBSERVACAO_ART'])
            elif 'TITULO_PRINCIPAL' in df.columns and pd.notna(row['TITULO_PRINCIPAL']):
                text = str(row['TITULO_PRINCIPAL'])
            
            if text.strip():
                texts_for_prediction.append(text)
                text_indices.append(index)
        
        # Processar predições de título em lote (muito mais eficiente)
        print(f"Processando {len(texts_for_prediction)} textos em lote...")
        if len(texts_for_prediction) > Config.BATCH_CHUNK_SIZE:
            print(f"Grande volume de dados detectado. Processamento será feito em chunks de {Config.BATCH_CHUNK_SIZE} para otimizar memória.")
        
        title_predictions_batch = DL_SINGLETON.predict_batch(texts_for_prediction)
        
        # Criar dicionário de predições por índice
        title_predictions_dict = {}
        for i, title_pred in enumerate(title_predictions_batch):
            text_indices_key = text_indices[i]
            title_predictions_dict[text_indices_key] = title_pred

        # Processar cada linha com as predições já calculadas
        for index, row in df.iterrows():
            try:
                nr_art = str(row['NR_ART'])
                
                # Obter texto para análise (prioriza OBSERVACAO_ART)
                text = ""
                if 'OBSERVACAO_ART' in df.columns and pd.notna(row['OBSERVACAO_ART']):
                    text = str(row['OBSERVACAO_ART'])
                elif 'TITULO_PRINCIPAL' in df.columns and pd.notna(row['TITULO_PRINCIPAL']):
                    text = str(row['TITULO_PRINCIPAL'])
                
                if not text.strip():
                    # Se não há texto, pular esta linha
                    continue
                
                # Usar predição já calculada
                title_prediction = title_predictions_dict.get(index, [])
                
                # Predição por distância (se disponível)
                distance_prediction = distance_predictions.get(nr_art, None)
                
                # Calcular resultado final usando a mesma lógica do frontend
                final_result = None
                if title_prediction and distance_prediction is not None:
                    # Simular a lógica do interpretResponse
                    # Usar a primeira predição como referência
                    if len(title_prediction) > 0:
                        top_prediction_score = title_prediction[0]['score'] * 100
                        # Assumir probabilidade de fraude como 100 - score da predição principal
                        title_fraud_prob = 100 - top_prediction_score
                        distance_fraud_prob = distance_prediction * 100
                        
                        # Peso: 60% título, 40% distância
                        final_result = (title_fraud_prob * 0.6) + (distance_fraud_prob * 0.4)
                
                result_item = {
                    "nr_art": nr_art,
                    "text_analyzed": text[:100] + "..." if len(text) > 100 else text,
                    "title_prediction": title_prediction,
                    "distance_prediction": distance_prediction,
                    "final_fraud_probability": final_result,
                    "risk_level": (
                        "Alto Risco" if final_result and final_result > 70 else
                        "Médio Risco" if final_result and final_result > 40 else
                        "Baixo Risco" if final_result is not None else
                        "Não calculado"
                    ) if final_result is not None else "Não calculado"
                }
                
                results.append(result_item)
                
            except Exception as e:
                print(f"Erro ao processar linha {index}: {e}")
                continue
        
        return {
            "filename": file.filename,
            "total_rows_processed": len(results),
            "total_rows_in_file": len(df),
            "has_distance_analysis": has_distance_data,
            "results": results
        }
        
    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="Arquivo vazio ou formato inválido")
    except pd.errors.ParserError:
        raise HTTPException(status_code=400, detail="Erro ao fazer parse do arquivo")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")
    finally:
        # Always reset status when done
        batch_status.update({
            "is_processing": False,
            "current_file": None,
            "progress": 0,
            "total_texts": 0,
            "processed_texts": 0,
            "stage": "idle"
        })