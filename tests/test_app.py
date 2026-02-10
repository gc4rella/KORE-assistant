from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home_page():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "KORE IoT Voice Assistant" in resp.text


def test_chat_endpoint():
    resp = client.post("/api/chat", json={"message": "How can I activate sim?", "account_id": "acct_1"})
    assert resp.status_code == 200
    assert "activate" in resp.json()["answer"].lower()
