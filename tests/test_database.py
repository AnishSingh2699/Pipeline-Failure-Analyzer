from unittest.mock import Mock, patch
from app.database import get_pipeline_history
from types import SimpleNamespace


def test_database_resources_close_when_query_fails():

    connection = Mock()
    cursor = Mock()

    connection.cursor.return_value = cursor
    cursor.execute.side_effect = Exception("Database query failed")

    with patch("app.database.get_connection", return_value=connection):

        try:
            get_pipeline_history()
        except Exception:
            pass

    cursor.close.assert_called_once()
    connection.close.assert_called_once()


def test_get_pipeline_history_returns_pipeline_identity():

    connection = Mock()
    cursor = Mock()

    connection.cursor.return_value = cursor

    cursor.fetchall.return_value = [
        (
            1,
            2,
            "Pipeline-B",
            15,
            "Pipeline-Build-15",
            "Failed",
            "Dependency",
            "no module named",
            "No module named requests",
            None,
        )
    ]

    cursor.description = [
        SimpleNamespace(name=name)
        for name in [
            "id",
            "pipeline_id",
            "pipeline_name",
            "run_id",
            "run_name",
            "status",
            "category",
            "matched_pattern",
            "evidence",
            "analyzed_at",
        ]
    ]

    with patch("app.database.get_connection", return_value=connection):
        result = get_pipeline_history()

    assert result[0]["pipeline_id"] == 2
    assert result[0]["pipeline_name"] == "Pipeline-B"

    cursor.close.assert_called_once()
    connection.close.assert_called_once()
