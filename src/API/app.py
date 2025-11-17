from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.get_arts import router as arts_router
from routers.predict import router as predict_router
from routers.enviar_roteiro import router as enviar_roteiro_router
from routers.batch_analysis import router as batch_analysis_router
from routers.async_batch import router as async_batch_router
from config import Config
import uvicorn

app = FastAPI(
    title="VIA - Sistema de Análise de ARTs",
    description="API para análise de fraudes e inconsistências em ARTs",
    version="1.0.0"
)

# Configura CORS para aceitar todas as origens
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Configurações para uploads grandes
    max_age=3600,
)

app.include_router(arts_router)
app.include_router(predict_router)
app.include_router(enviar_roteiro_router)
app.include_router(batch_analysis_router)
app.include_router(async_batch_router)

@app.get("/health")
async def health_check():
    """Endpoint para verificação de saúde da API"""
    return {"status": "healthy", "message": "API VIA está funcionando"}

if __name__ == "__main__":

    config = Config.get_uvicorn_config()
    uvicorn.run("app:app", reload=True, **config)