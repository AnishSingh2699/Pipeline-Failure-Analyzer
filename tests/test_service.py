
from app.service import analyze_latest_run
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
