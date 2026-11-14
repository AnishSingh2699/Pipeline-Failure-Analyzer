from fastapi import FastAPI, HTTPException
import psycopg
from fastapi.middleware.cors import CORSMiddleware
from requests.exceptions import RequestException, Timeout


from app.service import (
    analyze_latest_run,
    analyze_selected_run,
    get_pipeline_overview,
    get_pipeline_run_history,
)
from app.database import get_pipeline_history

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Pipeline Failure Analyzer API is running"}


@app.get("/analyze")
def analyze():
    try:
        return analyze_latest_run()

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database is currently unavailable. Please try again later.",
        )


@app.get("/history")
def history():
    try:
        return get_pipeline_history()

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database is currently unavailable. Please try again later.",
        )


@app.get("/pipelines")
def pipelines():
    try:
        return get_pipeline_overview()

    except Timeout:
        raise HTTPException(
            status_code=504, detail="Azure DevOps request timed out. Please try again."
        )

    except RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        )


@app.get("/analyze/{pipeline_id}/{run_id}")
def analyze_selected(pipeline_id: int, run_id: int):
    try:
        return analyze_selected_run(pipeline_id, run_id)

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database is currently unavailable. Please try again later.",
        )


@app.get("/pipelines/{pipeline_id}/runs")
def pipeline_runs(pipeline_id: int):
    try:
        return get_pipeline_run_history(pipeline_id)

    except Timeout:
        raise HTTPException(
            status_code=504, detail="Azure DevOps request timed out. Please try again."
        )

    except RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Azure DevOps. Check the connection or access permissions.",
        )
