from app.azure_devops import (
    get_latest_run,
    get_run_logs,
    get_run_timeline,
    get_failed_task_content,
    get_all_pipelines,
    format_pipeline_data,
    get_pipeline_run,
    get_pipeline_runs,
)

from app.analyzer import analyze_log
from app.database import get_connection
from requests.exceptions import RequestException, Timeout


def analyze_latest_run():
    try:
        run = get_latest_run()

    except Timeout:
        return {
            "status": "Error",
            "message": "Azure DevOps request timed out. Please try again.",
        }

    except RequestException:
        return {
            "status": "Error",
            "message": "Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        }

    if run is None:
        return {
            "status": "Not Available",
            "message": "No pipeline runs were found in Azure DevOps.",
        }

    if run["result"] != "failed":
        return {
            "status": "Succeeded",
            "message": "Pipeline completed successfully.",
        }

    try:
        timeline = get_run_timeline(run["id"])
        logs = get_run_logs(run["id"])
        failure_log = get_failed_task_content(timeline, logs)

    except Timeout:
        return {
            "status": "Error",
            "message": "Azure DevOps request timed out. Please try again.",
        }

    except RequestException:
        return {
            "status": "Error",
            "message": "Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        }

    if failure_log is None:
        return {
            "status": "Failed",
            "message": "Pipeline failed, but no failure log was found.",
        }

    analysis = analyze_log(failure_log)

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
    INSERT INTO pipeline_runs (
        pipeline_id,
        pipeline_name,
        run_id,
        run_name,
        status,
        category,
        matched_pattern,
        evidence,
        analyzed_at
    )
    VALUES (
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        CURRENT_TIMESTAMP
    )
    """,
            (
                run["pipeline"]["id"],
                run["pipeline"]["name"],
                run["id"],
                run["name"],
                "Failed",
                analysis["category"],
                analysis["matched_pattern"],
                analysis["evidence"],
            ),
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

    return {
        "status": "Failed",
        "run_id": run["id"],
        "run_name": run["name"],
        "analysis": analysis,
    }


def analyze_selected_run(pipeline_id, run_id):
    try:
        run = get_pipeline_run(pipeline_id, run_id)

    except Timeout:
        return {
            "status": "Error",
            "message": "Azure DevOps request timed out. Please try again.",
        }

    except RequestException:
        return {
            "status": "Error",
            "message": "Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        }

    if run["result"] != "failed":
        return {
            "status": "Not Failed",
            "message": "The selected pipeline run has not failed.",
        }

    try:
        timeline = get_run_timeline(run_id)
        logs = get_run_logs(run_id, pipeline_id)
        failure_log = get_failed_task_content(timeline, logs)

    except Timeout:
        return {
            "status": "Error",
            "message": "Azure DevOps request timed out. Please try again.",
        }

    except RequestException:
        return {
            "status": "Error",
            "message": "Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        }

    if failure_log is None:
        return {
            "status": "Failed",
            "message": "Pipeline failed, but no failure log was found.",
        }

    analysis = analyze_log(failure_log)

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
    INSERT INTO pipeline_runs (
        pipeline_id,
        pipeline_name,
        run_id,
        run_name,
        status,
        category,
        matched_pattern,
        evidence,
        analyzed_at
    )
    VALUES (
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        %s,
        CURRENT_TIMESTAMP
    )
    """,
            (
                run["pipeline"]["id"],
                run["pipeline"]["name"],
                run["id"],
                run["name"],
                "Failed",
                analysis["category"],
                analysis["matched_pattern"],
                analysis["evidence"],
            ),
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

    return {
        "status": "Failed",
        "run_id": run["id"],
        "run_name": run["name"],
        "analysis": analysis,
    }


def get_pipeline_overview():
    pipelines = get_all_pipelines()
    return format_pipeline_data(pipelines)


def get_pipeline_run_history(pipeline_id):
    return get_pipeline_runs(pipeline_id)
