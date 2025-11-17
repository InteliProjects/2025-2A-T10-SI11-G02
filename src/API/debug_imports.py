#!/usr/bin/env python3
"""
Teste de importações passo a passo
"""

import sys
import traceback

def test_import(module_name, import_statement):
    """Testa uma importação específica"""
    try:
        exec(import_statement)
        print(f"✅ {module_name}")
        return True
    except Exception as e:
        print(f"❌ {module_name}: {e}")
        return False

def main():
    print("🧪 Testando importações passo a passo...\n")
    
    tests = [
        ("Config", "from config import Config"),
        ("Job Manager", "from services.job_manager import JOB_MANAGER"),
        ("Send Email", "from services.send_email import send_email"),
        ("RNN Singleton", "from services.rnn import DL_SINGLETON"),
        ("Distance Model", "from services.distance import DistanceModel"),
    ]
    
    results = []
    for name, import_stmt in tests:
        result = test_import(name, import_stmt)
        results.append((name, result))
    
    print("\n" + "="*50)
    print("Testando Background Worker...")
    
    try:
        from services.background_worker import BACKGROUND_WORKER
        print("✅ Background Worker importado com sucesso!")
        print(f"Worker status: {'🟢 Rodando' if BACKGROUND_WORKER.is_running else '🔴 Parado'}")
        
        results.append(("Background Worker", True))
    except Exception as e:
        print(f"❌ Background Worker: {e}")
        traceback.print_exc()
        results.append(("Background Worker", False))
    
    print("\n" + "="*50)
    print("Testando Async Batch Router...")
    
    try:
        from routers.async_batch import router
        print("✅ Async Batch Router importado com sucesso!")
        results.append(("Async Batch Router", True))
    except Exception as e:
        print(f"❌ Async Batch Router: {e}")
        traceback.print_exc()
        results.append(("Async Batch Router", False))
    
    print("\n" + "="*50)
    print("RESUMO:")
    passed = 0
    for name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {name}")
        if success:
            passed += 1
    
    print(f"\nTotal: {passed}/{len(results)} importações passaram")
    
    if passed == len(results):
        print("🎉 Tudo funcionando!")
        return True
    else:
        print("⚠️ Há problemas que precisam ser resolvidos")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)