from fastapi import FastAPI

from backend.api.routes import router

from backend.vector_db.qdrant_client import (
    init_qdrant_collection
)

from backend.monitoring.logging import (
    setup_logger
)

logger = setup_logger()

app = FastAPI(
    title="AI Agent Platform Russia",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():

    logger.info("Инициализация системы")

    init_qdrant_collection()

    logger.info("Qdrant готов")


@app.get("/")
def root():
    return {
        "message": "AI Agent Platform работает"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


app.include_router(router)