from fastapi.testclient import TestClient

from services.api.app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ready_without_database(monkeypatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready", "database": "not_configured"}


def test_ready_with_database(monkeypatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready", "database": "ok"}


def test_ready_returns_503_when_database_is_unavailable(monkeypatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "sqlite:////definitely-missing-directory/ai-workforce.db")
    response = client.get("/ready")
    assert response.status_code == 503
    assert response.json()["detail"] == "database_unavailable"
