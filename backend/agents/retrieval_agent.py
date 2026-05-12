from backend.rag.retriever import search_documents


def retrieve_information(query: str) -> list[str]:
    return search_documents(query, limit=3)