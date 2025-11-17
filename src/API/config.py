# config.py
import os

class Config:
    # Server configuration
    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", 8000))
    
    # Timeout configurations (in seconds)
    TIMEOUT_KEEP_ALIVE = int(os.getenv("TIMEOUT_KEEP_ALIVE", 900))  # 15 minutes
    TIMEOUT_GRACEFUL_SHUTDOWN = int(os.getenv("TIMEOUT_GRACEFUL_SHUTDOWN", 30))
    
    # Request limits
    LIMIT_MAX_REQUESTS = int(os.getenv("LIMIT_MAX_REQUESTS", 1000))
    LIMIT_CONCURRENCY = int(os.getenv("LIMIT_CONCURRENCY", 100))
    
    # Processing limits
    MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", 200))  # 200MB max file size
    BATCH_PROCESSING_TIMEOUT = int(os.getenv("BATCH_PROCESSING_TIMEOUT", 3600))  # 1 hour
    
    # Model cache settings
    MODEL_CACHE_SIZE = int(os.getenv("MODEL_CACHE_SIZE", 1000))
    
    # Batch processing settings
    BATCH_CHUNK_SIZE = int(os.getenv("BATCH_CHUNK_SIZE", 1000))  # Process 1000 texts at a time
    # Removido MAX_BATCH_SIZE - agora suporta arquivos de qualquer tamanho via processamento assíncrono
    # MAX_BATCH_SIZE = int(os.getenv("MAX_BATCH_SIZE", 50000))  # Deprecated - sem limite para async
    
    # Memory management
    ENABLE_GARBAGE_COLLECTION = os.getenv("ENABLE_GARBAGE_COLLECTION", "true").lower() == "true"
    
    @classmethod
    def get_uvicorn_config(cls):
        """Return uvicorn configuration dictionary"""
        return {
            "host": cls.HOST,
            "port": cls.PORT,
            "timeout_keep_alive": cls.TIMEOUT_KEEP_ALIVE,
            "timeout_graceful_shutdown": cls.TIMEOUT_GRACEFUL_SHUTDOWN,
            "limit_max_requests": cls.LIMIT_MAX_REQUESTS,
            "limit_concurrency": cls.LIMIT_CONCURRENCY,
        }