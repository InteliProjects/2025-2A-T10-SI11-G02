#!/usr/bin/env python3
"""
Script para configurar o ambiente e garantir que todos os diretórios necessários existem
"""

import os
from pathlib import Path

def setup_directories():
    """Cria todos os diretórios necessários para o sistema funcionar"""
    print("🔧 Configurando diretórios do sistema...")
    
    # Diretórios base
    base_dirs = [
        "jobs",
        "results", 
        "job_results",
        "job_results/jobs",
        "job_results/results"
    ]
    
    for dir_path in base_dirs:
        full_path = Path(dir_path)
        full_path.mkdir(exist_ok=True, parents=True)
        print(f"✅ Diretório criado/verificado: {full_path.absolute()}")
    
    print("🎉 Configuração de diretórios concluída!")

def verify_imports():
    """Verifica se todas as importações necessárias funcionam"""
    print("\n🧪 Verificando importações...")
    
    try:
        print("1. Testando config...")
        from config import Config
        print("✅ Config importado")
        
        print("2. Testando send_email...")
        from services.send_email import send_email
        print("✅ Send Email importado")
        
        print("3. Testando job_manager...")
        from services.job_manager import JOB_MANAGER
        print("✅ Job Manager importado")
        
        print("4. Testando background_worker...")
        from services.background_worker import BACKGROUND_WORKER
        print("✅ Background Worker importado")
        
        print("5. Testando async_batch router...")
        from routers.async_batch import router
        print("✅ Async Batch Router importado")
        
        print("\n🎉 Todas as importações funcionaram!")
        return True
        
    except Exception as e:
        print(f"\n❌ Erro de importação: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Configurando sistema de processamento assíncrono")
    print("=" * 60)
    
    setup_directories()
    success = verify_imports()
    
    if success:
        print("\n✅ Sistema configurado e pronto para uso!")
    else:
        print("\n❌ Há problemas que precisam ser resolvidos.")
        exit(1)