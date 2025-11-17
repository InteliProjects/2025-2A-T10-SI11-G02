from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends, Query
from fastapi.responses import JSONResponse, FileResponse
from typing import Optional
import pandas as pd
import uuid
from datetime import datetime
import tempfile
import os
import io

from services.job_manager import JOB_MANAGER
from services.background_worker import BACKGROUND_WORKER

router = APIRouter(prefix="/async-batch", tags=["Async Batch Analysis"])

@router.post("/submit")
async def submit_batch_job(
    file: UploadFile = File(...),
    email: str = Form(...),
    filename: Optional[str] = Form(None)
):
    """
    Submete um job de análise em lote para processamento assíncrono
    """
    try:
        # Validações básicas
        if not file.filename.endswith(('.xlsx', '.csv', '.xls', '.parquet')):
            raise HTTPException(status_code=400, detail="Arquivo deve ser .xlsx, .xls, .csv ou .parquet")
        
        if not email or "@" not in email:
            raise HTTPException(status_code=400, detail="Email válido é obrigatório")
        
        # Le o arquivo
        content = await file.read()
        
        # Valida formato e carrega dados
        try:
            if file.filename.endswith('.xlsx') or file.filename.endswith('.xls'):
                df = pd.read_excel(content, engine='openpyxl')
            elif file.filename.endswith('.parquet'):
                df = pd.read_parquet(io.BytesIO(content))
            else:
                df = pd.read_csv(io.StringIO(content.decode('utf-8')))
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Erro ao ler arquivo: {str(e)}")
        
        # Validações do DataFrame
        if df.empty:
            raise HTTPException(status_code=400, detail="Arquivo está vazio")
        
        required_columns = ['NR_ART']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise HTTPException(
                status_code=400, 
                detail=f"Colunas obrigatórias ausentes: {missing_columns}"
            )
        
        # Verifica se há colunas de texto para análise
        text_columns = ['OBSERVACAO_ART', 'TITULO_PRINCIPAL']
        has_text_data = any(col in df.columns for col in text_columns)
        
        if not has_text_data:
            raise HTTPException(
                status_code=400,
                detail="Arquivo deve conter pelo menos uma coluna de texto: OBSERVACAO_ART ou TITULO_PRINCIPAL"
            )
        
        # Salva arquivo temporariamente para processamento
        temp_file_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix='.parquet') as temp_file:
                temp_file_path = temp_file.name
                df.to_parquet(temp_file_path)
        except Exception as e:
            if temp_file_path and os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
            raise HTTPException(status_code=500, detail=f"Erro ao salvar arquivo temporário: {str(e)}")
        
        # Cria o job
        job_id = str(uuid.uuid4())
        display_filename = filename or file.filename
        
        job_data = {
            "job_id": job_id,
            "filename": display_filename,
            "email": email,
            "status": "queued",
            "created_at": datetime.now().isoformat(),
            "total_rows": len(df),
            "progress": 0,
            "temp_file_path": temp_file_path,  # Para o worker usar
            "stages": {
                "file_validation": {"status": "completed", "progress": 100},
                "distance_analysis": {"status": "pending", "progress": 0},
                "text_analysis": {"status": "pending", "progress": 0},
                "file_generation": {"status": "pending", "progress": 0},
                "email_notification": {"status": "pending", "progress": 0}
            }
        }
        
        JOB_MANAGER.create_job(job_data)
        
        return JSONResponse({
            "success": True,
            "job_id": job_id,
            "message": f"Job criado com sucesso. {len(df):,} linhas serão processadas.",
            "estimated_time": f"{max(5, len(df) // 1000)} minutos",
            "email_notification": True
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")

@router.get("/status/{job_id}")
async def get_job_status(job_id: str):
    """
    Retorna o status atual de um job
    """
    job = JOB_MANAGER.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    
    # Remove dados internos antes de retornar
    response_data = job.copy()
    response_data.pop('temp_file_path', None)
    
    return JSONResponse(response_data)

@router.get("/jobs")
async def list_jobs(
    status: Optional[str] = Query(None, description="Filtrar por status"),
    limit: int = Query(50, ge=1, le=100, description="Número máximo de jobs"),
    offset: int = Query(0, ge=0, description="Offset para paginação")
):
    """
    Lista jobs com paginação e filtros
    """
    jobs = JOB_MANAGER.list_jobs(status=status, limit=limit, offset=offset)
    
    # Remove dados internos
    clean_jobs = []
    for job in jobs:
        clean_job = job.copy()
        clean_job.pop('temp_file_path', None)
        clean_jobs.append(clean_job)
    
    return JSONResponse({
        "jobs": clean_jobs,
        "total": len(clean_jobs),
        "limit": limit,
        "offset": offset
    })

@router.delete("/jobs/{job_id}")
async def cancel_job(job_id: str):
    """
    Cancela um job (apenas se ainda não iniciado)
    """
    job = JOB_MANAGER.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    
    if job["status"] in ["processing", "completed"]:
        raise HTTPException(status_code=400, detail="Job não pode ser cancelado neste status")
    
    try:
        # Remove arquivo temporário se existir
        temp_file = job.get('temp_file_path')
        if temp_file and os.path.exists(temp_file):
            os.unlink(temp_file)
        
        # Marca como cancelado
        JOB_MANAGER.update_job(job_id, 
            status="cancelled",
            completed_at=datetime.now().isoformat(),
            error="Cancelado pelo usuário"
        )
        
        return JSONResponse({
            "success": True,
            "message": "Job cancelado com sucesso"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao cancelar job: {str(e)}")

@router.get("/results/{job_id}")
async def get_job_results(job_id: str):
    """
    Retorna informações sobre os resultados de um job
    """
    job = JOB_MANAGER.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    
    if job["status"] != "completed":
        raise HTTPException(status_code=400, detail="Job ainda não foi concluído")
    
    if not job.get("result_file"):
        raise HTTPException(status_code=404, detail="Arquivo de resultados não encontrado")
    
    # Retorna metadata dos resultados
    return JSONResponse({
        "job_id": job_id,
        "filename": job["filename"],
        "status": job["status"],
        "completed_at": job["completed_at"],
        "result_file": job["result_file"],
        "summary": job.get("result_summary", {}),
        "download_url": f"/async-batch/download/{job_id}"
    })

@router.get("/download/{job_id}")
async def download_results(job_id: str):
    """
    Faz download do arquivo CSV de resultados
    """
    job = JOB_MANAGER.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    
    if job["status"] != "completed":
        raise HTTPException(status_code=400, detail="Job ainda não foi concluído")
    
    result_file = job.get("result_file")
    if not result_file:
        raise HTTPException(status_code=404, detail="Arquivo de resultados não encontrado")
    
    file_path = JOB_MANAGER.results_dir / result_file
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Arquivo não encontrado no disco")
    
    return FileResponse(
        path=str(file_path),
        filename=result_file,
        media_type='text/csv'
    )

@router.get("/results/{job_id}/data")
async def get_result_data(
    job_id: str,
    page: int = Query(1, ge=1, description="Página (começa em 1)"),
    page_size: int = Query(100, ge=10, le=1000, description="Itens por página"),
    search: Optional[str] = Query(None, description="Termo de busca"),
    risk_level: Optional[str] = Query(None, description="Filtrar por nível de risco"),
    min_fraud_prob: Optional[float] = Query(None, ge=0, le=100, description="Probabilidade mínima de fraude"),
    max_fraud_prob: Optional[float] = Query(None, ge=0, le=100, description="Probabilidade máxima de fraude")
):
    """
    Retorna dados paginados dos resultados de um job com filtros
    """
    filters = {}
    if search:
        filters['search'] = search
    if risk_level:
        filters['risk_level'] = risk_level
    if min_fraud_prob is not None:
        filters['min_fraud_prob'] = min_fraud_prob
    if max_fraud_prob is not None:
        filters['max_fraud_prob'] = max_fraud_prob
    
    try:
        result = JOB_MANAGER.get_result_data(
            job_id=job_id,
            page=page,
            page_size=page_size,
            filters=filters
        )
        
        if result is None:
            raise HTTPException(status_code=500, detail="Erro ao processar resultados")
            
        return JSONResponse(result)
        
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Resultados não encontrados")
    except Exception as e:
        print(f"Error in get_result_data endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Erro ao carregar resultados: {str(e)}")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"Error in get_result_data endpoint: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Erro ao carregar resultados: {str(e)}")

@router.get("/worker/status")
async def get_worker_status():
    """
    Retorna status do background worker
    """
    return JSONResponse({
        "is_running": BACKGROUND_WORKER.is_running,
        "current_job": BACKGROUND_WORKER.current_job_id,
        "worker_thread_alive": BACKGROUND_WORKER.worker_thread.is_alive() if BACKGROUND_WORKER.worker_thread else False
    })

@router.post("/worker/restart")
async def restart_worker():
    """
    Reinicia o background worker (admin only)
    """
    try:
        BACKGROUND_WORKER.stop()
        BACKGROUND_WORKER.start()
        
        return JSONResponse({
            "success": True,
            "message": "Worker reiniciado com sucesso"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao reiniciar worker: {str(e)}")

@router.post("/resume/{job_id}")
async def resume_job(job_id: str):
    """
    Retoma um job falhado a partir do último estágio completado
    """
    job = JOB_MANAGER.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job não encontrado")
    
    if job["status"] not in ["failed", "completed"]:
        # Verificar se existe arquivo de resultado (indica que job foi concluído)
        result_file_path = JOB_MANAGER.get_result_file_path(job_id)
        has_result_file = result_file_path and result_file_path.exists()
        
        # Se tem arquivo de resultado mas status não é completed, corrigir status
        if has_result_file:
            print(f"Corrigindo status do job {job_id}: encontrado arquivo de resultado mas status é {job['status']}")
            
            # Atualizar status para completed
            JOB_MANAGER.update_job_status(
                job_id=job_id,
                status="completed",
                completed_at=datetime.now().isoformat(),
                result_file=result_file_path.name
            )
            
            # Atualizar stages que podem estar incompletos
            stages = job.get("stages", {})
            stages["file_validation"]["status"] = "completed"
            stages["file_validation"]["progress"] = 100
            stages["distance_analysis"]["status"] = "completed" 
            stages["distance_analysis"]["progress"] = 100
            stages["text_analysis"]["status"] = "completed"
            stages["text_analysis"]["progress"] = 100
            stages["file_generation"]["status"] = "completed"
            stages["file_generation"]["progress"] = 100
            
            # Email pode ter falhado
            if stages["email_notification"]["status"] == "pending":
                stages["email_notification"]["status"] = "failed"
                
            JOB_MANAGER.update_job_stages(job_id, stages)
            
            # Recarregar job atualizado
            job = JOB_MANAGER.get_job(job_id)
        else:
            # Se não tem arquivo mas status não permite resume, rejeitar
            if job["status"] not in ["queued", "processing"]:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Job não pode ser retomado. Status atual: {job['status']}"
                )
    
    # Se job estava completed mas email falhou, só reenviar email
    if job["status"] == "completed":
        email_stage = job.get("stages", {}).get("email_notification", {})
        if email_stage.get("status") == "failed":
            try:
                # Reenviar apenas o email
                BACKGROUND_WORKER.resume_job(job_id, from_stage="email_notification")
                
                return JSONResponse({
                    "success": True,
                    "message": "Reenviando email de notificação",
                    "job_id": job_id
                })
            except Exception as e:
                raise HTTPException(status_code=500, detail=f"Erro ao reenviar email: {str(e)}")
        else:
            raise HTTPException(status_code=400, detail="Job já foi concluído com sucesso")
    
    # Para jobs falhados, determinar de onde retomar
    try:
        BACKGROUND_WORKER.resume_job(job_id)
        
        return JSONResponse({
            "success": True,
            "message": "Job retomado com sucesso",
            "job_id": job_id
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao retomar job: {str(e)}")

@router.post("/fix-orphaned-jobs")
async def fix_orphaned_jobs():
    """
    Corrige jobs órfãos que foram concluídos mas o status não foi atualizado
    """
    fixed_jobs = []
    
    try:
        # Lista todos os jobs
        jobs = JOB_MANAGER.list_jobs()
        
        for job in jobs:
            job_id = job["job_id"]
            
            # Verifica se é um job órfão (tem resultado mas status incorreto)
            if job.get("status") in ["queued", "processing"]:
                result_file_path = JOB_MANAGER.get_result_file_path(job_id)
                
                if result_file_path and result_file_path.exists():
                    print(f"Corrigindo job órfão {job_id}: status {job['status']} mas tem arquivo de resultado")
                    
                    # Atualizar status para completed
                    JOB_MANAGER.update_job_status(
                        job_id=job_id,
                        status="completed",
                        completed_at=datetime.now().isoformat(),
                        result_file=result_file_path.name,
                        progress=100
                    )
                    
                    # Atualizar stages
                    stages = job.get("stages", {})
                    stages["file_validation"]["status"] = "completed"
                    stages["file_validation"]["progress"] = 100
                    stages["distance_analysis"]["status"] = "completed" 
                    stages["distance_analysis"]["progress"] = 100
                    stages["text_analysis"]["status"] = "completed"
                    stages["text_analysis"]["progress"] = 100
                    stages["file_generation"]["status"] = "completed"
                    stages["file_generation"]["progress"] = 100
                    
                    # Email provavelmente falhou se stage está pending
                    if stages["email_notification"]["status"] == "pending":
                        stages["email_notification"]["status"] = "failed"
                        
                    JOB_MANAGER.update_job_stages(job_id, stages)
                    
                    fixed_jobs.append({
                        "job_id": job_id,
                        "old_status": job["status"],
                        "new_status": "completed",
                        "result_file": result_file_path.name
                    })
        
        return JSONResponse({
            "success": True,
            "message": f"Corrigidos {len(fixed_jobs)} jobs órfãos",
            "fixed_jobs": fixed_jobs
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao corrigir jobs órfãos: {str(e)}")

@router.post("/fix-completed-jobs")
async def fix_completed_jobs():
    """
    Corrige jobs que estão com todos stages completos mas status ainda 'processing'
    """
    fixed_jobs = []
    
    try:
        # Lista todos os jobs
        jobs = JOB_MANAGER.list_jobs()
        
        for job in jobs:
            job_id = job["job_id"]
            
            # Verifica se precisa de correção
            if (job.get("status") == "processing" and 
                job.get("progress") == 100):
                
                stages = job.get("stages", {})
                all_completed = all(
                    stage.get("status") == "completed" 
                    for stage in stages.values()
                )
                
                if all_completed:
                    # Corrige o status
                    JOB_MANAGER.update_job(job_id,
                        status="completed",
                        completed_at=datetime.now().isoformat()
                    )
                    
                    fixed_jobs.append(job_id)
                    print(f"Fixed job {job_id}")
        
        return JSONResponse({
            "success": True,
            "message": f"Fixed {len(fixed_jobs)} jobs",
            "fixed_jobs": fixed_jobs
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao corrigir jobs: {str(e)}")