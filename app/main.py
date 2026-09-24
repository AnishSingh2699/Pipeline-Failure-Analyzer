from fastapi import FastAPI

from app.service import analyze_latest_run


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Pipeline Failure Analyzer API is running"}


@app.get("/analyze")
def analyze():
    return analyze_latest_run()