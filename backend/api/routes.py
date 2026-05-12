from fastapi import APIRouter, UploadFile, File
from backend.api.schemas import (
    ChatRequest,
    ChatResponse,
    QueryRequest,
    QueryResponse,
    SearchResponse,
    AgentTaskRequest,
    AgentTaskResponse,
    UploadDocumentResponse,
)
from backend.rag.rag_pipeline import answer_with_rag
from backend.rag.retriever import search_documents, ingest_document_text
from backend.agents.agent_orchestrator import run_agent_workflow
from backend.monitoring.metrics import metrics
from backend.memory.short_term import save_message
from backend.multimodal.multimodal_pipeline import process_multimodal_input

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    metrics["chat_requests"] += 1
    save_message("user", request.message)
    return ChatResponse(response=f"Вы написали: {request.message}")


@router.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    metrics["query_requests"] += 1
    save_message("user", request.query)

    answer = answer_with_rag(request.query)

    save_message("assistant", answer)

    return QueryResponse(answer=answer)

@router.post("/search", response_model=SearchResponse)
def search(request: QueryRequest):
    metrics["search_requests"] += 1
    results = search_documents(request.query)
    return SearchResponse(results=results)


@router.post("/agent_task", response_model=AgentTaskResponse)
def agent_task(request: AgentTaskRequest):
    metrics["agent_requests"] += 1
    result = run_agent_workflow(request.task)
    return AgentTaskResponse(result=result["result"], steps=result["steps"])

@router.post("/upload_document", response_model=UploadDocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")

    ingest_document_text(text)

    metrics["uploaded_documents"] += 1

    return UploadDocumentResponse(
        filename=file.filename,
        message=f"Документ '{file.filename}' успешно загружен",
        status="success"
    )

@router.post("/multimodal")
async def multimodal(
    text: str = None,
    audio: UploadFile = File(None),
    image: UploadFile = File(None)
):
    audio_path = None
    image_path = None

    # save audio
    if audio:
        audio_path = f"/tmp/{audio.filename}"
        with open(audio_path, "wb") as f:
            f.write(await audio.read())

    # save image
    if image:
        image_path = f"/tmp/{image.filename}"
        with open(image_path, "wb") as f:
            f.write(await image.read())

    return process_multimodal_input(
        text=text,
        audio_path=audio_path,
        image_path=image_path
    )


# METRICS

@router.get("/metrics")
def get_metrics():
    return metrics