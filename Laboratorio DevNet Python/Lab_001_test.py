import requests

# Pega aquí tu token temporal (dura 12 horas)
ACCESS_TOKEN = "OGMxMjEwMzQtZjhjZS00NWNhLTliNDgtZGEwYWRjODA0MjgyNmVhZWIzYjEtZWFk_P0A1_9027be2b-7520-4f9f-bda7-bd1a18172e70"
BASE_URL = "https://webexapis.com/v1/rooms"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

# 1. Crear una sala (POST)
payload = {
    "title": "Sala creada desde Python"
}
response_post = requests.post(BASE_URL, headers=headers, json=payload)
print("Status POST:", response_post.status_code)
print("Sala creada:", response_post.json())

# 2. Listar tus salas existentes (GET)
response_get = requests.get(BASE_URL, headers=headers)
print("\nStatus GET:", response_get.status_code)
for room in response_get.json().get("items", []):
    print(f"- {room['title']} (ID: {room['id']})")