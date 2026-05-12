from ollama import Client

_client = Client(
    host="http://host.docker.internal:11434"
)


def generate_with_default_model(
    prompt: str
) -> str:

    try:

        response = _client.chat(
            model="phi3:mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"Ошибка LLM: {str(e)}"