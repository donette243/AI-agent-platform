from backend.rag.retriever import search_documents
from backend.llm_router.router import generate_with_default_model
from backend.guardrails.validation import validate_output

MAX_CONTEXT_CHARS = 4000


def answer_with_rag(query: str) -> str:

    docs = search_documents(query, limit=3)

    if not docs:
        return "Недостаточно данных в документах."

    context = "\n\n".join(docs)

    context = context[:MAX_CONTEXT_CHARS]

    prompt = f"""
Ты — строгая система ответов на основе документов (RAG).

ПРАВИЛА:
1. Отвечай ТОЛЬКО используя контекст ниже.
2. НИЧЕГО не придумывай.
3. Если ответа нет в контексте, напиши:
   "Недостаточно данных в документах."
4. Не добавляй медицинские или технические утверждения вне контекста.
5. Ответ должен быть кратким и точным.

Контекст:
{context}

Вопрос:
{query}
""".strip()

    answer = generate_with_default_model(prompt)

    return validate_output(answer)