import psycopg
from unittest.mock import patch
from fastapi.testclient import TestClient
from app.main import app
from requests.exceptions import RequestException, Timeout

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

def test_pipelines_returns_200():

    pipeline_data = [
        {
            "pipeline_id": 1,
            "pipeline_name": "Pipeline-A",
            "latest_run": {
                "run_id": 101,
                "run_name": "20261109.1",
                "status": "completed",
                "result": "failed"
            }
        }
    ]

    with patch("app.main.get_pipeline_overview", return_value=pipeline_data):
        response = client.get("/pipelines")

    assert response.status_code == 200
    assert response.json() == pipeline_data


def test_pipelines_returns_504_when_azure_devops_times_out():

    with patch("app.main.get_pipeline_overview", side_effect=Timeout):
        response = client.get("/pipelines")

    assert response.status_code == 504
    assert response.json()["detail"] == "Azure DevOps request timed out. Please try again."


def test_pipelines_returns_502_when_azure_devops_request_fails():

    with patch("app.main.get_pipeline_overview", side_effect=RequestException):
        response = client.get("/pipelines")

    assert response.status_code == 502
    assert response.json()["detail"] == "Unable to communicate with Azure DevOps. Check the connection or access permissions."

def test_analyze_selected_run_returns_200():

    analysis_data = {
        "status": "Failed",
        "run_id": 15,
        "run_name": "Pipeline-Build-15",
        "analysis": {
            "category": "Dependency",
            "matched_pattern": "no module named",
            "evidence": "No module named requests"
        }
    }

    with patch(
        "app.main.analyze_selected_run",
        return_value=analysis_data
    ) as mock_analyze:

        response = client.get("/analyze/2/15")

    assert response.status_code == 200
    assert response.json() == analysis_data

    mock_analyze.assert_called_once_with(2, 15)

def test_analyze_selected_run_returns_503_when_database_fails():

    with patch(
        "app.main.analyze_selected_run",
        side_effect=psycopg.OperationalError("Database unavailable")
    ):
        response = client.get("/analyze/2/15")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is currently unavailable. Please try again later."

