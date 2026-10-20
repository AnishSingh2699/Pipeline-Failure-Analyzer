from fastapi import FastAPI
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
    return analyze_latest_run()

@app.get("/history")
def history():
    return get_pipeline_history()