import json
import os
import uuid
import threading
import time
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
import pandas as pd
from pathlib import Path
from config import Config

class JobManager:
    def __init__(self, jobs_dir="job_results/jobs", results_dir="job_results/results"):
        # Usa caminhos relativos ao diretório da API
        base_path = Path(__file__).parent.parent  # Vai para src/API/
        self.jobs_dir = base_path / jobs_dir
        self.results_dir = base_path / results_dir
        
        # Cria diretórios se não existirem
        self.jobs_dir.mkdir(exist_ok=True, parents=True)
        self.results_dir.mkdir(exist_ok=True, parents=True)
        
        self.active_jobs = {}
        self.lock = threading.Lock()
        
        print(f"📁 JobManager inicializado:")
        print(f"   Jobs: {self.jobs_dir.absolute()}")
        print(f"   Results: {self.results_dir.absolute()}")
    
    def create_job(self, data_or_filename, total_rows=None, email=None) -> str:
        """
        Cria um novo job e retorna o job_id
        
        Args:
            data_or_filename: Pode ser um dict completo do job ou string do filename
            total_rows: Número de linhas (usado apenas se data_or_filename for string)
            email: Email (usado apenas se data_or_filename for string)
        """
        if isinstance(data_or_filename, dict):
            # Caso onde foi passado um dict completo
            job_data = data_or_filename.copy()
            if "job_id" not in job_data:
                job_data["job_id"] = str(uuid.uuid4())
            job_id = job_data["job_id"]
        else:
            # Caso onde foram passados parâmetros individuais (compatibilidade)
            filename = data_or_filename
            job_id = str(uuid.uuid4())
            
            job_data = {
                "job_id": job_id,
                "filename": filename,
                "email": email,
                "status": "queued",  # queued, processing, completed, failed
                "progress": 0,
                "total_rows": total_rows,
                "processed_rows": 0,
                "created_at": datetime.now().isoformat(),
                "started_at": None,
                "completed_at": None,
                "error": None,
                "result_file": None,
                "result_summary": {
                    "total_analyzed": 0,
                    "high_risk": 0,
                    "medium_risk": 0,
                    "low_risk": 0,
                    "has_distance_analysis": False
                },
                "stages": {
                    "file_validation": {"status": "pending", "progress": 0},
                    "distance_analysis": {"status": "pending", "progress": 0},
                    "text_analysis": {"status": "pending", "progress": 0},
                    "file_generation": {"status": "pending", "progress": 0},
                    "email_notification": {"status": "pending", "progress": 0}
                }
            }
        
        # Salva job info
        job_file = self.jobs_dir / f"{job_id}.json"
        with open(job_file, 'w', encoding='utf-8') as f:
            json.dump(job_data, f, indent=2, ensure_ascii=False)
        
        with self.lock:
            self.active_jobs[job_id] = job_data
        
        return job_id
    
    def update_job(self, job_id: str, **updates):
        """Atualiza informações do job"""
        job_file = self.jobs_dir / f"{job_id}.json"
        if not job_file.exists():
            return False
        
        with self.lock:
            # Atualiza em memória
            if job_id in self.active_jobs:
                job_data = self.active_jobs[job_id]
            else:
                with open(job_file, 'r', encoding='utf-8') as f:
                    job_data = json.load(f)
                self.active_jobs[job_id] = job_data
            
            # Atualiza campos
            for key, value in updates.items():
                if key == "stages" and isinstance(value, dict):
                    job_data["stages"].update(value)
                elif key == "result_summary" and isinstance(value, dict):
                    # Garante que result_summary existe antes de fazer update
                    if "result_summary" not in job_data:
                        job_data["result_summary"] = {}
                    job_data["result_summary"].update(value)
                else:
                    job_data[key] = value
            
            # Atualiza progress geral baseado nas stages
            if "stages" in updates:
                stages = job_data["stages"]
                total_progress = sum(stage["progress"] for stage in stages.values())
                job_data["progress"] = min(100, total_progress // len(stages))
                
                # Verificação automática de completion
                all_completed = all(
                    stage.get("status") == "completed" 
                    for stage in stages.values()
                )
                
                # Se todos os stages estão completos e job não está marked como completed, marcar
                if (all_completed and 
                    job_data.get("status") not in ["completed", "failed"] and
                    job_data.get("progress") == 100):
                    
                    job_data["status"] = "completed"
                    if not job_data.get("completed_at"):
                        job_data["completed_at"] = datetime.now().isoformat()
                    print(f"✅ Auto-completed job {job_id}")
            
            # Se status foi explicitamente definido como completed, garantir que completed_at existe
            if updates.get("status") == "completed" and not job_data.get("completed_at"):
                job_data["completed_at"] = datetime.now().isoformat()
            
            # Salva no arquivo
            with open(job_file, 'w', encoding='utf-8') as f:
                json.dump(job_data, f, indent=2, ensure_ascii=False)
        
        return True
    
    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Retorna informações do job"""
        with self.lock:
            if job_id in self.active_jobs:
                return self.active_jobs[job_id].copy()
        
        job_file = self.jobs_dir / f"{job_id}.json"
        if not job_file.exists():
            return None
        
        try:
            with open(job_file, 'r', encoding='utf-8') as f:
                job_data = json.load(f)
                with self.lock:
                    self.active_jobs[job_id] = job_data
                return job_data
        except Exception:
            return None
    
    def get_result_file_path(self, job_id: str) -> Optional[Path]:
        """Retorna o caminho do arquivo de resultado"""
        job = self.get_job(job_id)
        if not job or not job.get("result_file"):
            return None
        
        result_path = self.results_dir / job["result_file"]
        return result_path if result_path.exists() else None
    
    def get_result_data(self, job_id: str, page: int = 1, page_size: int = 50, 
                       filters: dict = None) -> Optional[Dict]:
        """Retorna dados paginados do resultado"""
        if filters is None:
            filters = {}
            
        result_file = self.get_result_file_path(job_id)
        if not result_file:
            raise FileNotFoundError(f"Arquivo de resultado não encontrado para job {job_id}")
        
        try:
            print(f"Loading result file: {result_file}")
            # Carrega o CSV
            df = pd.read_csv(result_file)
            print(f"CSV loaded with {len(df)} rows and columns: {list(df.columns)}")
            
            # Aplica filtros de busca
            search = filters.get('search')
            if search:
                # Verifica quais colunas existem para busca
                search_columns = []
                for col in ['ART', 'TITULO_ATIVIDADE', 'nr_art', 'text_analyzed']:
                    if col in df.columns:
                        search_columns.append(col)
                
                if search_columns:
                    search_mask = pd.Series([False] * len(df))
                    for col in search_columns:
                        search_mask = search_mask | df[col].astype(str).str.contains(search, case=False, na=False)
                    df = df[search_mask]
            
            # Aplica filtro de risco
            risk_level = filters.get('risk_level')
            if risk_level and risk_level != "Todos":
                # Verifica qual coluna de risco existe
                risk_column = None
                for col in ['RISK_LEVEL', 'Nivel_Risco', 'risk_level']:
                    if col in df.columns:
                        risk_column = col
                        break
                
                if risk_column:
                    df = df[df[risk_column] == risk_level]
            
            # Aplica filtros de probabilidade de fraude
            min_fraud_prob = filters.get('min_fraud_prob')
            max_fraud_prob = filters.get('max_fraud_prob')
            
            if min_fraud_prob is not None or max_fraud_prob is not None:
                # Verifica qual coluna de probabilidade existe
                prob_column = None
                for col in ['Probabilidade_Fraude', 'PREDICTION_SCORE', 'final_fraud_probability', 'prediction_score']:
                    if col in df.columns:
                        prob_column = col
                        break
                
                if prob_column:
                    if min_fraud_prob is not None:
                        df = df[pd.to_numeric(df[prob_column], errors='coerce') >= min_fraud_prob]
                    if max_fraud_prob is not None:
                        df = df[pd.to_numeric(df[prob_column], errors='coerce') <= max_fraud_prob]
            
            # Ordenar resultados: casos com predição de título primeiro, depois por confiança
            # Verificar qual coluna de predição de título existe
            titulo_column = None
            confianca_column = None
            
            for col in ['Predicao_Titulo', 'PREDICTED_TITLE', 'predicted_title']:
                if col in df.columns:
                    titulo_column = col
                    break
                    
            for col in ['Confianca_Titulo', 'CONFIDENCE_TITLE', 'confidence_title']:
                if col in df.columns:
                    confianca_column = col
                    break
            
            if titulo_column:
                # Criar coluna auxiliar para ordenação (1 se tem predição, 0 se não tem)
                df['_has_prediction'] = df[titulo_column].fillna('').astype(str).str.strip().ne('').astype(int)
                
                # Se temos coluna de confiança, ordenar também por confiança (descendente)
                if confianca_column:
                    # Converter confiança para numérico, colocando NaN como 0
                    df['_confianca_num'] = pd.to_numeric(df[confianca_column], errors='coerce').fillna(0)
                    # Ordenar por: 1) tem predição, 2) confiança (desc)
                    df = df.sort_values(['_has_prediction', '_confianca_num'], ascending=[False, False], kind='stable')
                    df = df.drop(['_has_prediction', '_confianca_num'], axis=1)
                else:
                    # Ordenar apenas por predição (descendente)
                    df = df.sort_values('_has_prediction', ascending=False, kind='stable')
                    df = df.drop('_has_prediction', axis=1)
            
            # Paginação
            total_rows = len(df)
            start_idx = (page - 1) * page_size
            end_idx = start_idx + page_size
            df_page = df.iloc[start_idx:end_idx]
            
            # Converte para lista de dicts
            # Substitui valores NaN/inf por None para compatibilidade com JSON
            df_page = df_page.fillna('')  # Substitui NaN por string vazia
            df_page = df_page.replace([float('inf'), float('-inf')], [None, None])  # Substitui inf por None
            
            results = df_page.to_dict('records')
            
            # Limpa valores problemáticos nos resultados
            for record in results:
                for key, value in record.items():
                    if pd.isna(value) or value in [float('inf'), float('-inf')]:
                        record[key] = None
                    elif isinstance(value, float) and (value != value):  # Check for NaN
                        record[key] = None
            
            return {
                "results": results,
                "pagination": {
                    "page": page,
                    "page_size": page_size,
                    "total_rows": total_rows,
                    "total_pages": (total_rows + page_size - 1) // page_size
                }
            }
        except Exception as e:
            print(f"Error reading result data for job {job_id}: {e}")
            print(f"Result file path: {result_file}")
            import traceback
            traceback.print_exc()
            raise Exception(f"Erro ao processar resultados: {str(e)}")
    
    def cleanup_old_jobs(self, days_old: int = 7):
        """Remove jobs antigos"""
        cutoff_date = datetime.now() - timedelta(days=days_old)
        
        for job_file in self.jobs_dir.glob("*.json"):
            try:
                with open(job_file, 'r', encoding='utf-8') as f:
                    job_data = json.load(f)
                
                created_at = datetime.fromisoformat(job_data["created_at"])
                if created_at < cutoff_date:
                    # Remove arquivo de job
                    job_file.unlink()
                    
                    # Remove arquivo de resultado se existir
                    if job_data.get("result_file"):
                        result_file = self.results_dir / job_data["result_file"]
                        if result_file.exists():
                            result_file.unlink()
                    
                    # Remove da memória
                    with self.lock:
                        self.active_jobs.pop(job_data["job_id"], None)
                    
                    print(f"Cleaned up old job: {job_data['job_id']}")
            except Exception as e:
                print(f"Error cleaning up job {job_file}: {e}")
    
    def list_jobs(self, status: str = None) -> List[Dict[str, Any]]:
        """Lista todos os jobs, opcionalmente filtrados por status"""
        jobs = []
        
        for job_file in self.jobs_dir.glob("*.json"):
            try:
                with open(job_file, 'r', encoding='utf-8') as f:
                    job_data = json.load(f)
                
                if status is None or job_data.get("status") == status:
                    jobs.append(job_data)
            except Exception:
                continue
        
        # Ordena por data de criação (mais recentes primeiro)
        jobs.sort(key=lambda x: x.get("created_at", ""), reverse=True)
        return jobs

# Singleton global
JOB_MANAGER = JobManager()