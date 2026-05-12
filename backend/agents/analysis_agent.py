def analyze_information(documents: list[str]) -> str:
    if not documents:
        return "Недостаточно данных для анализа."

    text = "\n".join(documents)

    if "просроч" in text.lower() or "задерж" in text.lower():
        return "Обнаружены признаки задержки или просрочки."

    return "Анализ завершён. Явных аномалий не обнаружено."