import pytest
from fastapi.testclient import TestClient
from app.main import app
from typing import Dict

@pytest.fixture
def test_client():
    return TestClient(app)

@pytest.fixture
def submission_data() -> Dict:
    return {"title": "Test", "payload": {"x": 1}}

def test_create_submission(test_client: TestClient, submission_data: Dict):
    r = test_client.post("/api/v1/submitData", json=submission_data)
    assert r.status_code == 201
    result = r.json()
    assert "id" in result
    assert result["title"] == "Test"

def test_get_submission(test_client: TestClient, submission_data: Dict):
    # Создаем submission для теста
    create_response = test_client.post("/api/v1/submitData", json=submission_data)
    assert create_response.status_code == 201
    submission_id = create_response.json()["id"]

    # Получаем submission
    r = test_client.get(f"/api/v1/submitData/{submission_id}")
    assert r.status_code == 200
    result = r.json()
    assert result["id"] == submission_id
    assert result["title"] == "Test"
    assert "created_at" in result
    assert "updated_at" in result

def test_get_submission_not_found(test_client: TestClient):
    r = test_client.get("/api/v1/submitData/nonexistent_id")
    assert r.status_code == 404  # ✨ Проверяем, что возвращается 404