from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_stream_endpoint():
    with client.stream("GET", "/api/v1/stream?message=hola") as response:
        assert response.status_code == 200
        body = "".join(response.iter_text())

    assert "event: message" in body
    assert "LangGraph recibió: hola" in body
    assert "event: done" in body
