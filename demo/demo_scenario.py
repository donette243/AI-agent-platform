import requests

API_URL = "http://localhost:8000"

query = "Почему этот платёж задержан?"
response = requests.post(f"{API_URL}/query", json={"query": query}, timeout=60)

print("ДЕМО СЦЕНАРИЙ")
print("Вопрос:", query)
print("Ответ:", response.json())