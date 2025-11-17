#!/usr/bin/env python3
"""
Script de teste para o sistema de processamento assíncrono
"""

import sys
import os
import pandas as pd
import tempfile
from pathlib import Path

# Adiciona o diretório da API ao path
sys.path.append(str(Path(__file__).parent))

from services.job_manager import JOB_MANAGER
from services.background_worker import BACKGROUND_WORKER
import asyncio
import uuid
from datetime import datetime

def test_job_manager():
    """Testa funcionalidades básicas do JobManager"""
    print("🧪 Testando JobManager...")
    
    # Cria um job de teste
    job_id = str(uuid.uuid4())
    job_data = {
        "job_id": job_id,
        "filename": "test_file.xlsx",
        "email": "test@example.com",
        "status": "queued",
        "created_at": datetime.now().isoformat(),
        "total_rows": 100,
        "progress": 0,
        "stages": {
            "file_validation": {"status": "pending", "progress": 0},
            "distance_analysis": {"status": "pending", "progress": 0},
            "text_analysis": {"status": "pending", "progress": 0},
            "file_generation": {"status": "pending", "progress": 0},
            "email_notification": {"status": "pending", "progress": 0}
        }
    }
    
    # Teste 1: Criar job
    try:
        JOB_MANAGER.create_job(job_data)
        print("✅ Job criado com sucesso")
    except Exception as e:
        print(f"❌ Erro ao criar job: {e}")
        return False
    
    # Teste 2: Buscar job
    try:
        retrieved_job = JOB_MANAGER.get_job(job_id)
        assert retrieved_job is not None
        assert retrieved_job["job_id"] == job_id
        print("✅ Job recuperado com sucesso")
    except Exception as e:
        print(f"❌ Erro ao recuperar job: {e}")
        return False
    
    # Teste 3: Atualizar job
    try:
        JOB_MANAGER.update_job(job_id, status="processing", progress=50)
        updated_job = JOB_MANAGER.get_job(job_id)
        assert updated_job["status"] == "processing"
        assert updated_job["progress"] == 50
        print("✅ Job atualizado com sucesso")
    except Exception as e:
        print(f"❌ Erro ao atualizar job: {e}")
        return False
    
    # Teste 4: Listar jobs
    try:
        jobs = JOB_MANAGER.list_jobs()
        assert len(jobs) > 0
        print(f"✅ Lista de jobs recuperada: {len(jobs)} jobs encontrados")
    except Exception as e:
        print(f"❌ Erro ao listar jobs: {e}")
        return False
    
    print("🎉 JobManager: Todos os testes passaram!")
    return True

def test_background_worker():
    """Testa se o background worker está rodando"""
    print("\n🧪 Testando Background Worker...")
    
    try:
        is_running = BACKGROUND_WORKER.is_running
        thread_alive = BACKGROUND_WORKER.worker_thread and BACKGROUND_WORKER.worker_thread.is_alive()
        
        print(f"Worker status: {'🟢 Rodando' if is_running else '🔴 Parado'}")
        print(f"Thread status: {'🟢 Ativa' if thread_alive else '🔴 Inativa'}")
        
        if is_running and thread_alive:
            print("✅ Background Worker está funcionando corretamente")
            return True
        else:
            print("❌ Background Worker não está funcionando")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao verificar Background Worker: {e}")
        return False

def create_test_data():
    """Cria um arquivo de dados de teste"""
    print("\n🧪 Criando dados de teste...")
    
    try:
        # Cria dados de teste
        test_data = {
            'NR_ART': [f'ART{i:06d}' for i in range(1, 11)],
            'OBSERVACAO_ART': [
                'Construção de edificação residencial unifamiliar',
                'Projeto estrutural de ponte',
                'Instalação elétrica predial',
                'Sistema de abastecimento de água',
                'Pavimentação asfáltica',
                'Construção de muro de contenção',
                'Projeto de drenagem urbana',
                'Instalação de sistema de esgoto',
                'Construção de galpão industrial',
                'Projeto de paisagismo'
            ],
            'TITULO_PRINCIPAL': [
                'Obra Residencial',
                'Infraestrutura',
                'Elétrica',
                'Hidráulica',
                'Pavimentação',
                'Contenção',
                'Drenagem',
                'Saneamento',
                'Industrial',
                'Paisagismo'
            ],
            'CEP_PROF': ['01234-567'] * 10,
            'CEP_OBRA': ['09876-543'] * 10,
            'CIDADE_PROF': ['São Paulo'] * 10,
            'CIDADE_OBRA': ['Santos'] * 10,
            'UF_PROF': ['SP'] * 10,
            'UF_OBRA': ['SP'] * 10,
            'VL_PAGO': [1500.0, 2000.0, 1200.0, 1800.0, 2500.0, 1600.0, 2200.0, 1400.0, 3000.0, 1100.0],
            'DT_REGISTRO_ART': ['2024-01-15'] * 10
        }
        
        df = pd.DataFrame(test_data)
        
        # Salva como CSV temporário
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.csv')
        df.to_csv(temp_file.name, index=False)
        temp_file.close()
        
        print(f"✅ Arquivo de teste criado: {temp_file.name}")
        print(f"📊 {len(df)} linhas de dados de teste")
        
        return temp_file.name
        
    except Exception as e:
        print(f"❌ Erro ao criar dados de teste: {e}")
        return None

def test_file_processing():
    """Testa o processamento de arquivo básico"""
    print("\n🧪 Testando processamento de arquivo...")
    
    # Cria arquivo de teste
    test_file = create_test_data()
    if not test_file:
        return False
    
    try:
        # Carrega o arquivo
        df = pd.read_csv(test_file)
        print(f"✅ Arquivo carregado: {len(df)} linhas")
        
        # Verifica colunas obrigatórias
        required_cols = ['NR_ART']
        text_cols = ['OBSERVACAO_ART', 'TITULO_PRINCIPAL']
        
        missing_required = [col for col in required_cols if col not in df.columns]
        has_text_data = any(col in df.columns for col in text_cols)
        
        if missing_required:
            print(f"❌ Colunas obrigatórias ausentes: {missing_required}")
            return False
        
        if not has_text_data:
            print(f"❌ Nenhuma coluna de texto encontrada: {text_cols}")
            return False
        
        print("✅ Validação de colunas passou")
        
        # Simula criação de job
        job_id = str(uuid.uuid4())
        job_data = {
            "job_id": job_id,
            "filename": "test_file.csv",
            "email": "test@example.com",
            "status": "queued",
            "created_at": datetime.now().isoformat(),
            "total_rows": len(df),
            "progress": 0,
            "temp_file_path": test_file,  # Para teste, usa o arquivo CSV diretamente
            "stages": {
                "file_validation": {"status": "completed", "progress": 100},
                "distance_analysis": {"status": "pending", "progress": 0},
                "text_analysis": {"status": "pending", "progress": 0},
                "file_generation": {"status": "pending", "progress": 0},
                "email_notification": {"status": "pending", "progress": 0}
            }
        }
        
        JOB_MANAGER.create_job(job_data)
        print(f"✅ Job de teste criado: {job_id[:8]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro no processamento de arquivo: {e}")
        return False
    finally:
        # Limpa arquivo temporário
        try:
            if test_file and os.path.exists(test_file):
                os.unlink(test_file)
        except:
            pass

def test_directory_structure():
    """Testa se a estrutura de diretórios está correta"""
    print("\n🧪 Testando estrutura de diretórios...")
    
    try:
        # Verifica se o diretório de resultados existe
        results_dir = JOB_MANAGER.results_dir
        jobs_dir = JOB_MANAGER.jobs_dir
        
        print(f"📁 Diretório de jobs: {jobs_dir}")
        print(f"📁 Diretório de resultados: {results_dir}")
        
        if results_dir.exists() and jobs_dir.exists():
            print("✅ Estrutura de diretórios está correta")
            return True
        else:
            print("❌ Alguns diretórios não existem")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao verificar estrutura: {e}")
        return False

def main():
    """Executa todos os testes"""
    print("🚀 Iniciando testes do sistema de processamento assíncrono")
    print("=" * 60)
    
    test_results = []
    
    # Executa testes
    test_results.append(("Directory Structure", test_directory_structure()))
    test_results.append(("Job Manager", test_job_manager()))
    test_results.append(("Background Worker", test_background_worker()))
    test_results.append(("File Processing", test_file_processing()))
    
    # Relatório final
    print("\n" + "=" * 60)
    print("📋 RELATÓRIO FINAL DOS TESTES")
    print("=" * 60)
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{test_name:<20}: {status}")
        if result:
            passed += 1
    
    print("-" * 60)
    print(f"Total: {passed}/{total} testes passaram")
    
    if passed == total:
        print("🎉 Todos os testes passaram! Sistema está funcionando.")
        return True
    else:
        print("⚠️  Alguns testes falharam. Verifique os logs acima.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)