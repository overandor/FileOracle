from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_query():
    response = client.post("/query", json={"query": "test query"})
    assert response.status_code == 200
    assert "Echo: test query" in response.json()["response"]

def test_graph():
    response = client.get("/graph")
    assert response.status_code == 200
    data = response.json()
    assert "nodes" in data
    assert "edges" in data
