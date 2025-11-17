import threading
import pandas as pd
import time
import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, Any
import io
import traceback

from services.job_manager import JOB_MANAGER
from services.rnn import DL_SINGLETON
from services.distance import DistanceModel
from services.send_email import send_email
from config import Config

class BackgroundWorker:
    def __init__(self):
        self.is_running = False
        self.worker_thread = None
        self.current_job_id = None
    
    def start(self):
        """Inicia o worker em background"""
        if self.is_running:
            return
        
        self.is_running = True
        self.worker_thread = threading.Thread(target=self._worker_loop, daemon=True)
        self.worker_thread.start()
        print("Background worker started")
    
    def stop(self):
        """Para o worker"""
        self.is_running = False
        if self.worker_thread and self.worker_thread.is_alive():
            self.worker_thread.join(timeout=5)
        print("Background worker stopped")
    
    def _worker_loop(self):
        """Loop principal do worker"""
        while self.is_running:
            try:
                # Procura por jobs na fila
                jobs = JOB_MANAGER.list_jobs(status="queued")
                
                if jobs:
                    job = jobs[0]  # Pega o mais antigo
                    self.current_job_id = job["job_id"]
                    self._process_job(job)
                    self.current_job_id = None
                else:
                    # Não há jobs, espera um pouco
                    time.sleep(5)
                    
            except Exception as e:
                print(f"Worker error: {e}")
                traceback.print_exc()
                time.sleep(10)
    
    def _process_job(self, job: Dict[str, Any]):
        """Processa um job específico"""
        job_id = job["job_id"]
        
        try:
            print(f"Starting job {job_id}: {job['filename']}")
            
            # Marca como em processamento
            JOB_MANAGER.update_job(job_id, 
                status="processing",
                started_at=datetime.now().isoformat(),
                stages={"file_validation": {"status": "completed", "progress": 100}}
            )
            
            # Carrega o arquivo original (assumindo que foi salvo temporariamente)
            # Por enquanto, vou simular com dados
            df = self._load_job_data(job)
            
            if df is None:
                raise Exception("Não foi possível carregar os dados do arquivo")
            
            print(f"Processando arquivo completo com {len(df):,} linhas")
            
            # Etapa 1: Análise de distância
            distance_predictions = self._process_distance_analysis(job_id, df)
            
            # Etapa 2: Análise de texto
            title_predictions = self._process_text_analysis(job_id, df)
            
            # Etapa 3: Combina resultados e gera arquivo
            results_data = self._combine_and_generate_results(
                job_id, df, title_predictions, distance_predictions
            )
            
            # Etapa 4: Salva CSV
            csv_filename = self._save_results_csv(job_id, results_data)
            
            # Etapa 5: Calcula estatísticas
            summary = self._calculate_summary(results_data)
            
            # Marca como quase completo (sem marcar como completed ainda)
            JOB_MANAGER.update_job(job_id,
                result_file=csv_filename,
                result_summary=summary,
                progress=100,
                stages={
                    "file_validation": {"status": "completed", "progress": 100},
                    "distance_analysis": {"status": "completed", "progress": 100},
                    "text_analysis": {"status": "completed", "progress": 100},
                    "file_generation": {"status": "completed", "progress": 100},
                    "email_notification": {"status": "pending", "progress": 0}
                }
            )
            
            # Etapa 6: Envia email
            email_success = False
            try:
                email_success = self._send_completion_email(job)
                print(f"Email result for job {job_id}: {email_success}")
            except Exception as email_error:
                print(f"Email sending failed for job {job_id}: {email_error}")
                email_success = False
            
            # Marca como completed independente do status do email
            final_email_status = "completed" if email_success else "failed"
            JOB_MANAGER.update_job(job_id,
                status="completed",
                completed_at=datetime.now().isoformat(),
                stages={
                    "email_notification": {"status": final_email_status, "progress": 100 if email_success else 0}
                }
            )
            
            print(f"Job {job_id} completed successfully (email: {final_email_status})")
            
        except Exception as e:
            print(f"Job {job_id} failed: {e}")
            traceback.print_exc()
            
            JOB_MANAGER.update_job(job_id,
                status="failed",
                completed_at=datetime.now().isoformat(),
                error=str(e)
            )
    
    def _load_job_data(self, job: Dict[str, Any]) -> pd.DataFrame:
        """Carrega dados do job a partir do arquivo temporário"""
        temp_file_path = job.get('temp_file_path')
        
        if not temp_file_path:
            raise Exception("Caminho do arquivo temporário não encontrado")
        
        if not Path(temp_file_path).exists():
            raise Exception("Arquivo temporário não existe")
        
        try:
            # Carrega do parquet (mais eficiente)
            df = pd.read_parquet(temp_file_path)
            
            # Remove o arquivo temporário após carregar
            Path(temp_file_path).unlink()
            
            return df
            
        except Exception as e:
            # Tenta remover o arquivo mesmo com erro
            try:
                Path(temp_file_path).unlink()
            except:
                pass
            raise Exception(f"Erro ao carregar dados: {e}")
    
    def _process_distance_analysis(self, job_id: str, df: pd.DataFrame) -> Dict[str, float]:
        """Processa análise de distância"""
        print(f"Job {job_id}: Starting distance analysis...")
        
        JOB_MANAGER.update_job(job_id, stages={
            "distance_analysis": {"status": "processing", "progress": 0}
        })
        
        distance_predictions = {}
        
        # Verifica se há colunas necessárias para análise de distância
        distance_columns = ['CEP_PROF', 'CEP_OBRA', 'CIDADE_PROF', 'CIDADE_OBRA', 
                          'VL_PAGO', 'DT_REGISTRO_ART', 'UF_PROF', 'UF_OBRA']
        
        has_distance_data = any(col in df.columns for col in distance_columns)
        
        if has_distance_data:
            try:
                available_distance_cols = [col for col in distance_columns if col in df.columns]
                if 'NR_ART' not in available_distance_cols:
                    available_distance_cols.append('NR_ART')
                
                distance_df = df[available_distance_cols].copy()
                
                # Garante tipos string para evitar problemas categóricos
                for col in ['CIDADE_PROF', 'CIDADE_OBRA', 'UF_PROF', 'UF_OBRA']:
                    if col in distance_df.columns:
                        distance_df[col] = distance_df[col].astype(str)
                
                distance_model = DistanceModel(distance_df)
                distance_preds = distance_model.predict()
                
                for pred in distance_preds:
                    distance_predictions[str(pred['NR_ART'])] = pred['prediction']
                
                print(f"Job {job_id}: Distance analysis completed - {len(distance_predictions)} predictions")
                
            except Exception as e:
                print(f"Job {job_id}: Distance analysis failed: {e}")
        
        JOB_MANAGER.update_job(job_id, stages={
            "distance_analysis": {"status": "completed", "progress": 100}
        })
        
        return distance_predictions
    
    def _process_text_analysis(self, job_id: str, df: pd.DataFrame) -> Dict[int, list]:
        """Processa análise de texto"""
        print(f"Job {job_id}: Starting text analysis...")
        
        JOB_MANAGER.update_job(job_id, stages={
            "text_analysis": {"status": "processing", "progress": 0}
        })
        
        # Coleta textos para análise
        texts_for_prediction = []
        text_indices = []
        
        for index, row in df.iterrows():
            text = ""
            if 'OBSERVACAO_ART' in df.columns and pd.notna(row['OBSERVACAO_ART']):
                text = str(row['OBSERVACAO_ART'])
            elif 'TITULO_PRINCIPAL' in df.columns and pd.notna(row['TITULO_PRINCIPAL']):
                text = str(row['TITULO_PRINCIPAL'])
            
            if text.strip():
                texts_for_prediction.append(text)
                text_indices.append(index)
        
        print(f"Job {job_id}: Processing {len(texts_for_prediction)} texts...")
        
        # Processa em lote
        title_predictions_batch = DL_SINGLETON.predict_batch(texts_for_prediction)
        
        # Mapeia de volta aos índices
        title_predictions_dict = {}
        for i, title_pred in enumerate(title_predictions_batch):
            text_indices_key = text_indices[i]
            title_predictions_dict[text_indices_key] = title_pred
        
        JOB_MANAGER.update_job(job_id, stages={
            "text_analysis": {"status": "completed", "progress": 100}
        })
        
        print(f"Job {job_id}: Text analysis completed")
        return title_predictions_dict
    
    def _combine_and_generate_results(self, job_id: str, df: pd.DataFrame, 
                                    title_predictions: Dict, distance_predictions: Dict) -> list:
        """Combina resultados das análises"""
        print(f"Job {job_id}: Combining results...")
        
        JOB_MANAGER.update_job(job_id, stages={
            "file_generation": {"status": "processing", "progress": 0}
        })
        
        results = []
        
        for index, row in df.iterrows():
            try:
                nr_art = str(row['NR_ART'])
                
                # Texto analisado
                text = ""
                if 'OBSERVACAO_ART' in df.columns and pd.notna(row['OBSERVACAO_ART']):
                    text = str(row['OBSERVACAO_ART'])
                elif 'TITULO_PRINCIPAL' in df.columns and pd.notna(row['TITULO_PRINCIPAL']):
                    text = str(row['TITULO_PRINCIPAL'])
                
                if not text.strip():
                    continue
                
                # Predições
                title_prediction = title_predictions.get(index, [])
                distance_prediction = distance_predictions.get(nr_art, None)
                
                # Calcula resultado final
                final_result = None
                if title_prediction and distance_prediction is not None:
                    if len(title_prediction) > 0:
                        title_fraud_prob = (1 - title_prediction[0]['score']) * 100
                        distance_fraud_prob = distance_prediction * 100
                        final_result = (title_fraud_prob * 0.6) + (distance_fraud_prob * 0.4)
                elif title_prediction and len(title_prediction) > 0:
                    final_result = (1 - title_prediction[0]['score']) * 100
                
                # Determina nível de risco
                if final_result is not None:
                    if final_result > 70:
                        risk_level = "Alto Risco"
                    elif final_result > 40:
                        risk_level = "Médio Risco"
                    else:
                        risk_level = "Baixo Risco"
                else:
                    risk_level = "Não calculado"
                
                result_item = {
                    "NR_ART": nr_art,
                    "Probabilidade_Fraude": round(final_result, 2) if final_result is not None else None,
                    "Nivel_Risco": risk_level,
                    "Predicao_Titulo": title_prediction[0]['label'] if title_prediction else "N/A",
                    "Confianca_Titulo": round(title_prediction[0]['score'] * 100, 2) if title_prediction else None,
                    "Predicao_Distancia": round(distance_prediction * 100, 2) if distance_prediction is not None else None,
                    "Texto_Analisado": text[:200] + "..." if len(text) > 200 else text,
                    "CREASP": str(row['CREASP']) if 'CREASP' in df.columns and pd.notna(row['CREASP']) else None,
                    "ENDERECO_OBRA": str(row['ENDERECO_OBRA']) if 'ENDERECO_OBRA' in df.columns and pd.notna(row['ENDERECO_OBRA']) else None
                }
                
                results.append(result_item)
                
            except Exception as e:
                print(f"Error processing row {index}: {e}")
                continue
        
        JOB_MANAGER.update_job(job_id, stages={
            "file_generation": {"status": "completed", "progress": 100}
        })
        
        return results
    
    def _save_results_csv(self, job_id: str, results_data: list) -> str:
        """Salva resultados em CSV"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_filename = f"batch_results_{job_id[:8]}_{timestamp}.csv"
        csv_path = JOB_MANAGER.results_dir / csv_filename
        
        # Converte para DataFrame e salva
        df_results = pd.DataFrame(results_data)
        df_results.to_csv(csv_path, index=False, encoding='utf-8-sig')
        
        print(f"Results saved to: {csv_filename}")
        return csv_filename
    
    def _calculate_summary(self, results_data: list) -> Dict:
        """Calcula estatísticas resumidas"""
        if not results_data:
            return {
                "total_analyzed": 0,
                "high_risk": 0,
                "medium_risk": 0,
                "low_risk": 0,
                "has_distance_analysis": False
            }
        
        summary = {
            "total_analyzed": len(results_data),
            "high_risk": sum(1 for r in results_data if r["Nivel_Risco"] == "Alto Risco"),
            "medium_risk": sum(1 for r in results_data if r["Nivel_Risco"] == "Médio Risco"),
            "low_risk": sum(1 for r in results_data if r["Nivel_Risco"] == "Baixo Risco"),
            "has_distance_analysis": any(r["Predicao_Distancia"] is not None for r in results_data)
        }
        
        return summary
    
    def _send_completion_email(self, job: Dict[str, Any]):
        """Envia email de conclusão"""
        job_id = job["job_id"]
        
        if not job.get("email"):
            # Atualiza o status como falhou se não há email
            JOB_MANAGER.update_job(job_id,
                stages={
                    "email_notification": {"status": "failed", "progress": 0}
                }
            )
            return False
        
        try:
            job_data = JOB_MANAGER.get_job(job_id)
            
            if not job_data:
                # Atualiza o status como falhou se não encontrou o job
                JOB_MANAGER.update_job(job_id,
                    stages={
                        "email_notification": {"status": "failed", "progress": 0}
                    }
                )
                return False
            
            summary = job_data.get("result_summary", {})
            
            # URL da página de resultados
            base_url = "http://localhost:8080"  # Configurar conforme necessário
            results_url = f"{base_url}/results/{job_id}"
            
            # Monta o email
            subject = f"VIA - Análise Concluída: {job['filename']}"
            
            # Template HTML moderno para o email
            body = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análise Concluída - VIA</title>
</head>
<body style="margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f5f5f5;">
    <div style="max-width: 600px; margin: 0 auto; background-color: white; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
        
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px 20px; text-align: center;">
            <div style="background-color: rgba(255, 255, 255, 0.2); border-radius: 50%; width: 60px; height: 60px; margin: 0 auto 15px; display: flex; align-items: center; justify-content: center;">
                <span style="color: white; font-size: 24px; font-weight: bold;">✓</span>
            </div>
            <h1 style="color: white; margin: 0; font-size: 24px; font-weight: 600;">Análise Concluída!</h1>
            <p style="color: rgba(255, 255, 255, 0.9); margin: 8px 0 0 0; font-size: 16px;">Sua análise foi processada com sucesso</p>
        </div>
        
        <!-- Content -->
        <div style="padding: 30px 20px;">
            
            <!-- Greeting -->
            <p style="color: #333; font-size: 16px; line-height: 1.6; margin: 0 0 20px 0;">
                Olá! 👋<br>
                Sua análise do arquivo <strong>{job['filename']}</strong> foi concluída com sucesso.
            </p>
            
            <!-- Results Summary Card -->
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); border-radius: 12px; padding: 20px; margin: 25px 0; color: white;">
                <h2 style="margin: 0 0 15px 0; font-size: 18px; font-weight: 600; display: flex; align-items: center;">
                    📊 Resumo dos Resultados
                </h2>
                <div style="display: grid; gap: 12px;">
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">Total analisado:</span>
                        <span style="font-weight: bold; font-size: 18px;">{summary.get('total_analyzed', 0):,} ARTs</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🔴 Alto risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('high_risk', 0):,}</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🟡 Médio risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('medium_risk', 0):,}</span>
                    </div>
                    <div style="background: rgba(255, 255, 255, 0.2); border-radius: 8px; padding: 12px; display: flex; justify-content: space-between; align-items: center;">
                        <span style="font-weight: 500;">🟢 Baixo risco:</span>
                        <span style="font-weight: bold; font-size: 16px;">{summary.get('low_risk', 0):,}</span>
                    </div>
                </div>
            </div>
            
            <!-- Call to Action -->
            <div style="text-align: center; margin: 30px 0;">
                <a href="{results_url}" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; text-decoration: none; padding: 15px 30px; border-radius: 8px; font-weight: 600; font-size: 16px; display: inline-block; box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);">
                    � Ver Resultados Detalhados
                </a>
            </div>
            
            <!-- Additional Info -->
            <div style="background-color: #f8f9fa; border-left: 4px solid #667eea; padding: 15px; border-radius: 0 8px 8px 0; margin: 25px 0;">
                <h3 style="margin: 0 0 8px 0; color: #333; font-size: 16px; font-weight: 600;">💾 Download dos Resultados</h3>
                <p style="margin: 0; color: #666; font-size: 14px;">
                    Você pode visualizar os resultados online ou baixar o arquivo CSV completo através do link acima.
                </p>
            </div>
            
            <!-- Next Steps -->
            <div style="background-color: #e8f4fd; border-left: 4px solid #3498db; padding: 15px; border-radius: 0 8px 8px 0; margin: 25px 0;">
                <h3 style="margin: 0 0 8px 0; color: #2c3e50; font-size: 16px; font-weight: 600;">🎯 Próximos Passos</h3>
                <ul style="margin: 0; padding-left: 20px; color: #34495e; font-size: 14px;">
                    <li>Analise os resultados de alto e médio risco</li>
                    <li>Use os filtros para focar em casos específicos</li>
                    <li>Adicione ARTs ao itinerário para visitas</li>
                    <li>Baixe o relatório para análises offline</li>
                </ul>
            </div>
            
        </div>
        
        <!-- Footer -->
        <div style="background-color: #2c3e50; color: white; padding: 20px; text-align: center; border-radius: 0 0 8px 8px;">
            <p style="margin: 0 0 10px 0; font-size: 16px; font-weight: 600;">
                Sistema VIA - Análise de Fraudes em ARTs
            </p>
            <p style="margin: 0; font-size: 14px; color: #bdc3c7;">
                Este é um email automático. Em caso de dúvidas, entre em contato com o suporte.
            </p>
        </div>
        
    </div>
</body>
</html>
            """.strip()
            
            # Envia o email
            email_sent = send_email(job["email"], subject, body)
            
            # Atualiza o status do email baseado no resultado
            final_email_status = "completed" if email_sent else "failed"
            JOB_MANAGER.update_job(job_id,
                stages={
                    "email_notification": {"status": final_email_status, "progress": 100 if email_sent else 0}
                }
            )
            
            if email_sent:
                print(f"Completion email sent to: {job['email']}")
                return True
            else:
                print(f"Failed to send email to: {job['email']}")
                return False
            
        except Exception as e:
            print(f"Failed to send completion email: {e}")
            traceback.print_exc()
            
            # Atualiza o status como falhou em caso de erro
            JOB_MANAGER.update_job(job_id,
                stages={
                    "email_notification": {"status": "failed", "progress": 0}
                }
            )
            return False
    
    def resume_job(self, job_id: str, from_stage: str = None):
        """
        Retoma um job falhado a partir do último estágio completado
        """
        job = JOB_MANAGER.get_job(job_id)
        
        if not job:
            raise Exception("Job não encontrado")
        
        print(f"Resuming job {job_id} from stage: {from_stage or 'auto-detect'}")
        
        # Se especificou um estágio específico
        if from_stage == "email_notification":
            try:
                self._send_completion_email(job)
                return
            except Exception as e:
                raise Exception(f"Erro ao reenviar email: {str(e)}")
        
        # Auto-detecta de onde retomar baseado nos stages
        stages = job.get("stages", {})
        
        # Determina o próximo estágio a executar
        stage_order = ["file_validation", "distance_analysis", "text_analysis", "file_generation", "email_notification"]
        next_stage = None
        
        for stage in stage_order:
            stage_status = stages.get(stage, {}).get("status", "pending")
            if stage_status in ["pending", "failed"]:
                next_stage = stage
                break
        
        if not next_stage:
            raise Exception("Todos os estágios já foram completados")
        
        # Marca job como processing novamente
        JOB_MANAGER.update_job(job_id, 
            status="processing",
            error=None  # Remove erro anterior
        )
        
        # Executa a partir do estágio identificado
        try:
            if next_stage == "file_validation":
                # Se falhou na validação, reprocessa tudo
                self._process_job(job)
            elif next_stage == "distance_analysis":
                self._resume_from_distance_analysis(job)
            elif next_stage == "text_analysis":
                self._resume_from_text_analysis(job)
            elif next_stage == "file_generation":
                self._resume_from_file_generation(job)
            elif next_stage == "email_notification":
                self._send_completion_email(job)
                
        except Exception as e:
            # Se falhar na retomada, marca como falhado novamente
            JOB_MANAGER.update_job(job_id,
                status="failed",
                completed_at=datetime.now().isoformat(),
                error=f"Erro na retomada: {str(e)}"
            )
            raise e
    
    def _resume_from_distance_analysis(self, job: Dict[str, Any]):
        """Retoma a partir da análise de distância"""
        job_id = job["job_id"]
        df = self._load_job_data(job)
        
        if df is None:
            raise Exception("Não foi possível carregar os dados do arquivo")
        
        # Executa análise de distância
        print(f"Resuming distance analysis for job {job_id}")
        distance_results = self._perform_distance_analysis(df, job_id)
        
        # Continua com análise de texto
        text_results = self._perform_text_analysis(df, job_id)
        
        # Combina resultados e gera arquivo
        self._generate_results_file(df, distance_results, text_results, job)
        
        # Envia email
        self._send_completion_email(job)
    
    def _resume_from_text_analysis(self, job: Dict[str, Any]):
        """Retoma a partir da análise de texto"""
        job_id = job["job_id"]
        df = self._load_job_data(job)
        
        if df is None:
            raise Exception("Não foi possível carregar os dados do arquivo")
        
        # Carrega resultados de distância se existirem
        distance_results = {}  # TODO: implementar cache de resultados intermediários
        
        # Executa análise de texto
        print(f"Resuming text analysis for job {job_id}")
        text_results = self._perform_text_analysis(df, job_id)
        
        # Gera arquivo
        self._generate_results_file(df, distance_results, text_results, job)
        
        # Envia email
        self._send_completion_email(job)
    
    def _resume_from_file_generation(self, job: Dict[str, Any]):
        """Retoma a partir da geração de arquivo"""
        job_id = job["job_id"]
        df = self._load_job_data(job)
        
        if df is None:
            raise Exception("Não foi possível carregar os dados do arquivo")
        
        # TODO: Carregar resultados intermediários do cache
        distance_results = {}
        text_results = {}
        
        print(f"Resuming file generation for job {job_id}")
        self._generate_results_file(df, distance_results, text_results, job)
        
        # Envia email
        self._send_completion_email(job)

# Singleton global
BACKGROUND_WORKER = BackgroundWorker()

# Auto-start quando o módulo é importado
BACKGROUND_WORKER.start()