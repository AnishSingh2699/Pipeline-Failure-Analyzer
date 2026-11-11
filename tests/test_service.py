from app.service import analyze_latest_run, analyze_selected_run, get_pipeline_overview
from app.azure_devops import format_pipeline_data
from unittest.mock import Mock, patch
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
    assert (
        result["message"]
        == "Unable to communicate with Azure DevOps. Check the connection or access permissions."
    )


def test_timeout_while_retrieving_pipeline_logs():

    failed_run = {"id": 123, "name": "Test Pipeline", "result": "failed"}

    with patch("app.service.get_latest_run", return_value=failed_run), patch(
        "app.service.get_run_timeline", side_effect=Timeout
    ):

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
                "result": "failed",
            },
        },
        {"id": 2, "name": "Pipeline-B"},
        {
            "id": 3,
            "name": "Pipeline-C",
            "latestBuild": {
                "id": 103,
                "buildNumber": "20261109.3",
                "status": "inProgress",
            },
        },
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
            "result": "failed",
        },
    }

    assert result[1] == {
        "pipeline_id": 2,
        "pipeline_name": "Pipeline-B",
        "latest_run": None,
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
                "result": "succeeded",
            },
        }
    ]

    with patch("app.service.get_all_pipelines", return_value=pipelines):
        result = get_pipeline_overview()

    assert result[0]["pipeline_id"] == 1
    assert result[0]["pipeline_name"] == "Pipeline-A"
    assert result[0]["latest_run"]["result"] == "succeeded"


def test_analyze_selected_run_not_failed():

    selected_run = {"id": 15, "name": "Pipeline-Build-15", "result": "succeeded"}

    with patch("app.service.get_pipeline_run", return_value=selected_run), patch(
        "app.service.get_run_timeline"
    ) as mock_timeline, patch("app.service.get_run_logs") as mock_logs:

        result = analyze_selected_run(2, 15)

    assert result["status"] == "Not Failed"
    assert result["message"] == "The selected pipeline run has not failed."

    mock_timeline.assert_not_called()
    mock_logs.assert_not_called()


def test_selected_run_azure_devops_timeout():

    with patch("app.service.get_pipeline_run", side_effect=Timeout):
        result = analyze_selected_run(2, 15)

    assert result["status"] == "Error"
    assert result["message"] == "Azure DevOps request timed out. Please try again."


def test_selected_run_azure_devops_request_failure():

    with patch("app.service.get_pipeline_run", side_effect=RequestException):
        result = analyze_selected_run(2, 15)

    assert result["status"] == "Error"
    assert (
        result["message"]
        == "Unable to communicate with Azure DevOps. Check the connection or access permissions."
    )


def test_selected_run_timeout_while_retrieving_logs():

    failed_run = {"id": 15, "name": "Pipeline-Build-15", "result": "failed"}

    with patch("app.service.get_pipeline_run", return_value=failed_run), patch(
        "app.service.get_run_timeline", side_effect=Timeout
    ):

        result = analyze_selected_run(2, 15)

    assert result["status"] == "Error"
    assert result["message"] == "Azure DevOps request timed out. Please try again."


def test_analyze_selected_failed_run():

    failed_run = {
        "id": 15,
        "name": "Pipeline-Build-15",
        "result": "failed",
        "pipeline": {"id": 2, "name": "Pipeline-B"},
    }

    expected_analysis = {
        "category": "Dependency",
        "matched_pattern": "no module named",
        "evidence": "No module named requests",
    }

    mock_connection = Mock()
    mock_cursor = Mock()

    mock_connection.cursor.return_value = mock_cursor

    with patch("app.service.get_pipeline_run", return_value=failed_run), patch(
        "app.service.get_run_timeline"
    ) as mock_timeline, patch("app.service.get_run_logs") as mock_logs, patch(
        "app.service.get_failed_task_content", return_value="No module named requests"
    ), patch(
        "app.service.analyze_log", return_value=expected_analysis
    ), patch(
        "app.service.get_connection", return_value=mock_connection
    ):

        result = analyze_selected_run(2, 15)

    assert result["status"] == "Failed"
    assert result["run_id"] == 15
    assert result["run_name"] == "Pipeline-Build-15"
    assert result["analysis"] == expected_analysis

    mock_timeline.assert_called_once_with(15)
    mock_logs.assert_called_once_with(15, 2)

    mock_cursor.execute.assert_called_once()

    insert_query = mock_cursor.execute.call_args[0][0]
    insert_values = mock_cursor.execute.call_args[0][1]

    assert "pipeline_id" in insert_query
    assert "pipeline_name" in insert_query
    assert insert_values[:4] == (
        2,
        "Pipeline-B",
        15,
        "Pipeline-Build-15",
    )

    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()



def test_analyze_latest_failed_run():

    failed_run = {
        "id": 20,
        "name": "20261111.1",
        "result": "failed",
        "pipeline": {
            "id": 1,
            "name": "Pipeline-Failure-Analyzer"
        }
    }

    expected_analysis = {
        "category": "Authentication",
        "matched_pattern": "authentication failed",
        "evidence": "Authentication failed while accessing the deployment service."
    }

    mock_connection = Mock()
    mock_cursor = Mock()
    mock_connection.cursor.return_value = mock_cursor

    with patch(
        "app.service.get_latest_run",
        return_value=failed_run
    ), patch(
        "app.service.get_run_timeline"
    ), patch(
        "app.service.get_run_logs"
    ), patch(
        "app.service.get_failed_task_content",
        return_value="Authentication failed while accessing the deployment service."
    ), patch(
        "app.service.analyze_log",
        return_value=expected_analysis
    ), patch(
        "app.service.get_connection",
        return_value=mock_connection
    ):

        result = analyze_latest_run()

    assert result["status"] == "Failed"
    assert result["run_id"] == 20
    assert result["analysis"] == expected_analysis

    insert_values = mock_cursor.execute.call_args[0][1]

    assert insert_values[:4] == (
        1,
        "Pipeline-Failure-Analyzer",
        20,
        "20261111.1",
    )

    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()
