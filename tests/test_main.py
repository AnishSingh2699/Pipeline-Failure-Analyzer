import psycopg
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_history_returns_503_when_database_fails():

    with patch(
        "app.main.get_pipeline_history",
        side_effect=psycopg.OperationalError("Database unavailable")
    ):
        response = client.get("/history")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is currently unavailable. Please try again later."


def test_analyze_returns_503_when_database_fails():

    with patch(
        "app.main.analyze_latest_run",
        side_effect=psycopg.OperationalError("Database unavailable")
    ):
        response = client.get("/analyze")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is currently unavailable. Please try again later."