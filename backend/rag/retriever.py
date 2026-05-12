import uuid

from qdrant_client.models import PointStruct

from backend.embeddings.embedding_model import get_embedding
from backend.vector_db.qdrant_client import (
    client,
    COLLECTION_NAME,
)


SIMILARITY_THRESHOLD = 0.35


def chunk_text(
    text: str,
    chunk_size: int = 500
) -> list[str]:

    text = text.strip()

    if not text:
        return []

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]

        if chunk.strip():
            chunks.append(chunk)

    return chunks


def ingest_document_text(text: str) -> None:

    chunks = chunk_text(text)

    points = []

    for chunk in chunks:

        vector = get_embedding(chunk)

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={
                    "text": chunk
                }
            )
        )

    if points:
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )


def search_documents(
    query: str,
    limit: int = 3
) -> list[str]:

    query_vector = get_embedding(query)

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit
    ).points

    filtered = []

    for r in results:

        if r.score >= SIMILARITY_THRESHOLD:

            text = r.payload.get("text", "")

            if text:
                filtered.append(text)

    return filtered