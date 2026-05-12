from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

_model = SentenceTransformer(MODEL_NAME, cache_folder="/app/models")

def get_embedding(text: str) -> list[float]:
    if not text or not text.strip():
        return [0.0] * 384

    try:
        embedding = _model.encode(text, show_progress_bar=False)
        return embedding.tolist()

    except Exception:
        
        return [0.0] * 384