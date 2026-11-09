
from app.service import analyze_latest_run, get_pipeline_overview
from app.azure_devops import format_pipeline_data
from unittest.mock import patch
from requests.exceptions import RequestException, Timeout


def test_no_pipeline_runs_found():

    with patch("app.service.get_latest_run", return_value=None):
        result = analyze_latest_run()

    assert result["status"] == "Not Available"
    assert result["message"] == "No pipeline runs were found in Azure DevOps."


def test_azure_devops_timeout():

    with patch("app.service.get_latest_run", side_effect=Timeout):
        result = analyze_latest_run()

    assert result["status"] == "Error"
    assert result["message"] == "Azure DevOps request timed out. Please try again."


def test_azure_devops_request_failure():

    with patch("app.service.get_latest_run", side_effect=RequestException):
        result = analyze_latest_run()

    assert result["status"] == "Error"
    assert result["message"] == "Unable to communicate with Azure DevOps. Check the connection or access permissions."


def test_timeout_while_retrieving_pipeline_logs():

    failed_run = {
        "id": 123,
        "name": "Test Pipeline",
        "result": "failed"
    }

    with patch("app.service.get_latest_run", return_value=failed_run), \
         patch("app.service.get_run_timeline", side_effect=Timeout):

        result = analyze_latest_run()

    assert result["status"] == "Error"
    assert result["message"] == "Azure DevOps request timed out. Please try again."


def test_format_pipeline_data():

    pipelines = [
        {
            "id": 1,
            "name": "Pipeline-A",
            "latestBuild": {
                "id": 101,
                "buildNumber": "20261109.1",
                "status": "completed",
                "result": "failed"
            }
        },
        {
            "id": 2,
            "name": "Pipeline-B"
        },
        {
            "id": 3,
            "name": "Pipeline-C",
            "latestBuild": {
                "id": 103,
                "buildNumber": "20261109.3",
                "status": "inProgress"
            }
        }
    ]

    result = format_pipeline_data(pipelines)

    assert len(result) == 3

    assert result[0] == {
        "pipeline_id": 1,
        "pipeline_name": "Pipeline-A",
        "latest_run": {
            "run_id": 101,
            "run_name": "20261109.1",
            "status": "completed",
            "result": "failed"
        }
    }

    assert result[1] == {
        "pipeline_id": 2,
        "pipeline_name": "Pipeline-B",
        "latest_run": None
    }

    assert result[2]["pipeline_id"] == 3
    assert result[2]["latest_run"]["status"] == "inProgress"
    assert result[2]["latest_run"]["result"] is None


def test_get_pipeline_overview():

    pipelines = [
        {
            "id": 1,
            "name": "Pipeline-A",
            "latestBuild": {
                "id": 101,
                "buildNumber": "20261109.1",
                "status": "completed",
                "result": "succeeded"
            }
        }
    ]

    with patch("app.service.get_all_pipelines", return_value=pipelines):
        result = get_pipeline_overview()

    assert result[0]["pipeline_id"] == 1
    assert result[0]["pipeline_name"] == "Pipeline-A"
    assert result[0]["latest_run"]["result"] == "succeeded"