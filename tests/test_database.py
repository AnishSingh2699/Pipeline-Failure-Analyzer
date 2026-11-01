
from unittest.mock import Mock, patch
from app.database import get_pipeline_history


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
