from backend.rag.retriever import search_documents


def remember(query: str) -> list[str]:
    return search_documents(query, limit=5)