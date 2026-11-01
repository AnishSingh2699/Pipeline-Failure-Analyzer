from fastapi import FastAPI, HTTPException
import psycopg
from fastapi.middleware.cors import CORSMiddleware


from app.service import analyze_latest_run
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
            detail="Database is currently unavailable. Please try again later."
        )

@app.get("/history")
def history():
    try:
        return get_pipeline_history()

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database is currently unavailable. Please try again later."
        )