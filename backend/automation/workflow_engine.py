def execute_workflow(action: str) -> str:
    if action == "send_email":
        return "Письмо отправлено."
    if action == "create_ticket":
        return "Тикет создан."
    if action == "update_crm":
        return "CRM обновлён."
    return "Неизвестное действие."