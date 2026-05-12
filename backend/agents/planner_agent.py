def plan_task(user_task: str) -> list[str]:
    task = user_task.lower()

    if "анализ" in task and "документ" in task:
        return ["retrieve_documents", "analyze_content", "summarize"]
    if "просроч" in task or "задерж" in task:
        return ["retrieve_documents", "analyze_content", "make_decision"]
    return ["retrieve_documents", "summarize"]