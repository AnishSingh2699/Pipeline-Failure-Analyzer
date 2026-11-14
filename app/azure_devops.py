import os
import base64
import requests

ORGANIZATION = "anish-devops"
PROJECT = "Pipeline-Failure-Analyzer"
PIPELINE_ID = 1
REQUEST_TIMEOUT = 15

pat = os.environ["AZDO_PAT"]

auth_string = base64.b64encode(f":{pat}".encode()).decode()

headers = {"Authorization": f"Basic {auth_string}"}


def get_latest_run(pipeline_id=PIPELINE_ID):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{pipeline_id}/runs?api-version=7.1"
    )

    response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    data = response.json()

    if not data["value"]:
        return None

    return data["value"][0]


def get_pipeline_runs(pipeline_id):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{pipeline_id}/runs?api-version=7.1"
    )

    response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    data = response.json()

    return data["value"]


def get_pipeline_run(pipeline_id, run_id):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{pipeline_id}/runs/{run_id}"
        f"?api-version=7.1"
    )

    response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    return response.json()


def get_run_logs(run_id, pipeline_id=PIPELINE_ID):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{pipeline_id}/runs/{run_id}/logs"
        f"?api-version=7.1"
    )

    response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    return response.json()["logs"]


def get_run_timeline(build_id):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/build/builds/{build_id}/timeline"
        f"?api-version=7.1"
    )

    response = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    return response.json()


def get_failed_task_log(timeline):
    for record in timeline["records"]:
        if record["type"] == "Task" and record["result"] == "failed":
            return record["log"]["id"]

    return None


def get_log_content(log):
    log_url = log["url"] + "?$expand=signedContent&api-version=7.1"

    response = requests.get(log_url, headers=headers, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    log_data = response.json()

    signed_url = log_data["signedContent"]["url"]

    content_response = requests.get(signed_url, timeout=REQUEST_TIMEOUT)

    content_response.raise_for_status()

    return content_response.text


def get_failed_task_content(timeline, logs):
    failed_log_id = get_failed_task_log(timeline)

    if failed_log_id is None:
        return None

    for log in logs:
        if log["id"] == failed_log_id:
            return get_log_content(log)

    return None


def find_failure_log(logs):
    for log in logs:
        content = get_log_content(log)

        if "##[error]" in content:
            return content

    return None


def get_all_pipelines():
    url = f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}/_apis/build/definitions"

    params = {"includeLatestBuilds": "true", "$top": 100, "api-version": "7.1"}

    pipelines = []

    while True:
        response = requests.get(
            url, headers=headers, params=params, timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        pipelines.extend(data["value"])

        continuation_token = response.headers.get("x-ms-continuationtoken")

        if not continuation_token:
            break

        params["continuationToken"] = continuation_token

    return pipelines


def format_pipeline_data(pipelines):
    formatted_pipelines = []

    for pipeline in pipelines:
        latest_build = pipeline.get("latestBuild")

        if latest_build:
            latest_run = {
                "run_id": latest_build["id"],
                "run_name": latest_build["buildNumber"],
                "status": latest_build["status"],
                "result": latest_build.get("result"),
            }
        else:
            latest_run = None

        formatted_pipelines.append(
            {
                "pipeline_id": pipeline["id"],
                "pipeline_name": pipeline["name"],
                "latest_run": latest_run,
            }
        )

    return formatted_pipelines
