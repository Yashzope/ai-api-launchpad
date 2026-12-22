import requests

BASE = "http://127.0.0.1:5000"

r = requests.post(
    f"{BASE}/documents",
    json={"title": "RAG Notes", "content": "Hybrid retrieval", "tags": ["ai"]},
)
print("1. POST /documents ->", r.status_code, r.json())

r = requests.get(f"{BASE}/documents")
print("2. GET /documents ->", r.status_code, r.json())

r = requests.get(f"{BASE}/documents", params={"tag": "ai"})
print("3. GET /documents?tag=ai ->", r.status_code, r.json())

r = requests.get(f"{BASE}/documents", params={"tag": "ml"})
print("4. GET /documents?tag=ml ->", r.status_code, r.json())

r = requests.post(f"{BASE}/predict", json={"text": "test prompt"})
print("5. POST /predict (no key) ->", r.status_code, r.json())

r = requests.post(
    f"{BASE}/predict",
    headers={"x-api-key": "secret-key-123"},
    json={"text": "corrective rag checks retrieved docs"},
)
print("6. POST /predict (valid key) ->", r.status_code, r.json())

r = requests.delete(f"{BASE}/documents/1")
print("7. DELETE /documents/1 ->", r.status_code, r.json())

r = requests.delete(f"{BASE}/documents/1")
print("8. DELETE /documents/1 again ->", r.status_code, r.json())