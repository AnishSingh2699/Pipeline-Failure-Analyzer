from app.azure_devops import (
    get_latest_run,
    get_run_logs,
    find_failure_log,
)

from app.analyzer import analyze_log


def analyze_latest_run():
    run = get_latest_run()

    if run["result"] != "failed":
        return {
            "status": "Succeeded",
            "message": "Pipeline completed successfully.",
        }

    logs = get_run_logs(run["id"])

    failure_log = find_failure_log(logs)

    if failure_log is None:
        return {
            "status": "Failed",
            "message": "Pipeline failed, but no failure log was found.",
        }

    analysis = analyze_log(failure_log)

    return {
        "status": "Failed",
        "run_id": run["id"],
        "run_name": run["name"],
        "analysis": analysis,
    }