from app.azure_devops import (
    get_latest_run,
    get_run_logs,
    find_failure_log,
    get_run_timeline,
    get_failed_task_content,
)

from app.analyzer import analyze_log
from app.database import get_connection


def analyze_latest_run():
    run = get_latest_run()

    if run["result"] != "failed":
        return {
            "status": "Succeeded",
            "message": "Pipeline completed successfully.",
        }

    timeline = get_run_timeline(run["id"])
    logs = get_run_logs(run["id"])
    failure_log = get_failed_task_content(timeline, logs)

    if failure_log is None:
        return {
            "status": "Failed",
            "message": "Pipeline failed, but no failure log was found.",
        }

    analysis = analyze_log(failure_log)
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
    """
    INSERT INTO pipeline_runs (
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
        CURRENT_TIMESTAMP
    )
    """,
    (
        run["id"],
        run["name"],
        "Failed",
        analysis["category"],
        analysis["matched_pattern"],
        analysis["evidence"],
    )
)

    connection.commit()
    cursor.close()
    connection.close()

    
    return {
        "status": "Failed",
        "run_id": run["id"],
        "run_name": run["name"],
        "analysis": analysis,
    }