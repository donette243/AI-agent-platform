from pydantic import BaseModel, Field
from typing import List


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)


class ChatResponse(BaseModel):
    response: str
    status: str = "success"


class QueryRequest(BaseModel):
    query: str = Field(min_length=2)


class QueryResponse(BaseModel):
    answer: str
    source: str = "rag_pipeline"
    status: str = "success"


class SearchResponse(BaseModel):
    results: List[str]


class AgentTaskRequest(BaseModel):
    task: str = Field(min_length=2)


class AgentTaskResponse(BaseModel):
    result: str
    steps: List[str]
    status: str = "success"


class UploadDocumentResponse(BaseModel):
    filename: str
    message: str
    status: str = "success"