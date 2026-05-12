def make_decision(analysis_result: str) -> str:
    if "просрочки" in analysis_result.lower() or "задержки" in analysis_result.lower():
        return "Рекомендуется проверить документы и отправить уведомление."
    return "Система считает, что срочных действий не требуется."