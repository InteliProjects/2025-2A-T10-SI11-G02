#!/usr/bin/env python3
"""
Teste rápido de importações para verificar se não há erros
"""

try:
    print("Testando importações...")
    
    print("1. Testando config...")
    from config import Config
    print("✅ Config importado")
    
    print("2. Testando job_manager...")
    from services.job_manager import JOB_MANAGER
    print("✅ Job Manager importado")
    
    print("3. Testando send_email...")
    from services.send_email import send_email
    print("✅ Send Email importado")
    
    print("4. Testando background_worker...")
    from services.background_worker import BACKGROUND_WORKER
    print("✅ Background Worker importado")
    
    print("5. Testando async_batch router...")
    from routers.async_batch import router
    print("✅ Async Batch Router importado")
    
    print("\n🎉 Todas as importações funcionaram!")
    
    # Verifica se worker está rodando
    print(f"\nWorker Status: {'🟢 Rodando' if BACKGROUND_WORKER.is_running else '🔴 Parado'}")
    
except Exception as e:
    print(f"\n❌ Erro de importação: {e}")
    import traceback
    traceback.print_exc()