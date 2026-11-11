import os
import psycopg

password = os.environ["POSTGRES_PASSWORD"]

host = "localhost"
port = 5432
database = "pipeline_analyzer"
username = "postgres"


def get_connection():
    return psycopg.connect(
        host=host, port=port, dbname=database, user=username, password=password
    )


def get_pipeline_history():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
                SELECT
                    id,
                    pipeline_id,
                    pipeline_name,
                    run_id,
                    run_name,
                    status,
                    category,
                    matched_pattern,
                    evidence,
                    analyzed_at
                FROM pipeline_runs
                ORDER BY analyzed_at DESC, id DESC

            """)

        rows = cursor.fetchall()

        column_names = [column.name for column in cursor.description]

        history = [dict(zip(column_names, row)) for row in rows]

        return history

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
