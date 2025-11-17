#!/usr/bin/env python3
"""
Teste simples das importações principais
"""

try:
    print("Testando send_email import...")
    from services.send_email import send_email
    print("✅ send_email OK")
    
    print("Testando background_worker import...")
    from services.background_worker import BACKGROUND_WORKER
    print("✅ background_worker OK")
    
    print("Testando async_batch import...")
    from routers.async_batch import router as async_batch_router
    print("✅ async_batch OK")
    
    print("\n🎉 Todos os imports principais estão funcionando!")
    print("Agora o app.py deve funcionar.")
    
except Exception as e:
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()