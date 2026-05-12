def validate_output(text: str) -> str:
    cleaned = text.strip()

    if not cleaned:
        return "Ответ пуст. Недостаточно данных."

    banned = ["As an AI", "I cannot", "I'm sorry"]
    for phrase in banned:
        cleaned = cleaned.replace(phrase, "")

    return cleaned.strip()