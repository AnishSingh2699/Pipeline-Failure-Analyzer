from unittest.mock import Mock, patch

from app.azure_devops import get_all_pipelines, get_pipeline_run

def test_get_all_pipelines_handles_pagination():

    first_response = Mock()
    first_response.json.return_value = {
        "value": [
            {"id": 1, "name": "Pipeline-A"},
            {"id": 2, "name": "Pipeline-B"}
        ]
    }
    first_response.headers = {
        "x-ms-continuationtoken": "next-page-token"
    }

    second_response = Mock()
    second_response.json.return_value = {
        "value": [
            {"id": 3, "name": "Pipeline-C"}
        ]
    }
    second_response.headers = {}

    responses = [first_response, second_response]
    request_params = []

    def mock_get(url, headers, params, timeout):
        request_params.append(params.copy())
        return responses.pop(0)

    with patch("app.azure_devops.requests.get", side_effect=mock_get) as mock_request:
        result = get_all_pipelines()

    assert mock_request.call_count == 2

    assert result == [
        {"id": 1, "name": "Pipeline-A"},
        {"id": 2, "name": "Pipeline-B"},
        {"id": 3, "name": "Pipeline-C"}
    ]

    assert "continuationToken" not in request_params[0]
    assert request_params[1]["continuationToken"] == "next-page-token"

@patch("app.azure_devops.requests.get")
def test_get_pipeline_run(mock_get):

    mock_response = Mock()

    mock_response.json.return_value = {
        "id": 15,
        "name": "Pipeline-A",
        "state": "completed",
        "result": "failed"
    }

    mock_get.return_value = mock_response

    result = get_pipeline_run(2, 15)

    assert result == {
        "id": 15,
        "name": "Pipeline-A",
        "state": "completed",
        "result": "failed"
    }

    mock_get.assert_called_once()

    called_url = mock_get.call_args[0][0]

    assert "/_apis/pipelines/2/runs/15" in called_url