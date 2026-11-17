# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Handoff / Status

**Last updated:** 2026-11-17  
**Owner:** Anish Singh  
**Project path:** `D:\Pipeline-Failure-Analyzer`  
**GitHub:**  
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

---

## 1. Purpose of this file

This file is a handoff/context document for continuing the **Azure DevOps Pipeline Failure Analyzer** project in a new ChatGPT conversation.

When continuing from this file:

- Do not restart the project from scratch.
- Preserve the current architecture and working functionality unless a deliberate change is discussed.
- Explain new concepts incrementally.
- The user is learning Python and PostgreSQL from a beginner level.
- The user prefers practical, direct explanations and wants to understand the code rather than blindly copy/paste it.
- For Python explanations, **do not compare Python to Java or C++**.
- Do not unnecessarily polish or restructure working code when the current task is a new feature.
- Keep postponed improvements as backlog items rather than derailing the current milestone.

**Current priority:** Complete the analyzer improvement checkpoint: review the changes, save this status document, stage the intended files, commit and push. After that, continue validating the analyzer and prepare for the mid-semester report.

---

## 2. Project / academic context

The project is being developed as the user's Wipro BITS WILP / MTech dissertation project.

### Chosen topic

**Azure DevOps Pipeline Failure Analyzer**

Original motivation:

> Avoid manually reading large Azure DevOps pipeline logs and identify the likely cause of a pipeline failure automatically.

The project is intended to be a genuine development project, not just documentation.

The intended features are:

- Azure DevOps integration.
- Python/FastAPI backend.
- Rule-based failure analysis as a baseline.
- React frontend.
- PostgreSQL database.
- Historical analysis storage.
- Multi-pipeline support.
- Selected pipeline/run analysis.
- Later, a more intelligent analysis layer.
- Realistic enterprise-like Azure DevOps pipeline logs for the official demonstration.

The user does not want an unnecessarily high-end AI system.

### Academic timeline

- Mid-semester report submission window: December 2–11, 2026.
- Proposal presentation/viva went well.
- Examiner described the work as good.
- Current priority is implementation before report preparation.

---

## 3. Academic requirements learned so far

The BITS dissertation documents reviewed during September 2026 indicate:

- The outline must define the problem, purpose/outcome, methodology, literature review/background, benefits, and a detailed 16-week plan.
- The 16-week plan should contain identifiable activities, durations, and tangible deliverables.
- The mid-semester evaluation occurs after approximately 8 weeks.
- The final evaluation occurs after approximately 16 weeks.
- Supervisor interaction, presentation, viva, report quality, technical content, creative/rational thinking, and ability to discuss alternatives/benefits/limitations matter.

There was an administrative inconsistency in the supplied BITS instructions concerning the number of examiners:

- Immediate outline instructions mentioned 1 Wipro supervisor + 1 Wipro examiner.
- Other mid/final instructions referred to two examiners.

This did not change the technical project roadmap.

---

## 4. Current high-level architecture

Current architecture:

```text
Azure DevOps
     |
     v
Pipeline Definitions / Runs
     |
     v
Azure DevOps REST API
     |
     v
Python / FastAPI Backend
     |
     +------> Pipeline Overview
     |
     +------> Pipeline Run History
                  |
                  v
              Selected Run
                  |
                  v
              Timeline / Logs
                  |
                  v
              Log Analyzer
                  |
                  +------> PostgreSQL
                  |          |
                  |          v
                  |       History
                  |
                  v
              React Frontend
                  |
                  v
          Interactive Dashboard
```

The backend supports:

- Retrieving pipeline metadata.
- Retrieving the latest run for each pipeline.
- Retrieving runs belonging to a selected pipeline.
- Retrieving a specific run from a selected pipeline.
- Analyzing a selected failed run.
- Saving analysis results with pipeline identity.
- Returning history with pipeline identity.

The React dashboard now consumes the multi-pipeline endpoints and supports interactive pipeline and run selection.

---

## 5. Current local environment

Project:

```text
D:\Pipeline-Failure-Analyzer
```

Expected project structure:

```text
D:\Pipeline-Failure-Analyzer
|
+-- app/
|   +-- __init__.py
|   +-- analyzer.py
|   +-- azure_devops.py
|   +-- database.py
|   +-- main.py
|   +-- service.py
|
+-- tests/
|   +-- __init__.py
|   +-- test_analyzer.py
|   +-- test_azure_devops.py
|   +-- test_database.py
|   +-- test_dataset.py
|   +-- test_main.py
|   +-- test_service.py
|
+-- datasets/
|   +-- pipeline_logs.json
|   +-- challenge_logs.json
|   +-- unseen_logs.json
|
+-- migrations/
|   +-- 001_add_pipeline_identity.sql
|
+-- pipeline.log
+-- .gitignore
+-- README.md
+-- PROJECT_STATUS.md
+-- requirements.txt
+-- evaluate_dataset.py
+-- test_challenge.py
|
+-- frontend/
    +-- .gitignore
    +-- README.md
    +-- eslint.config.js
    +-- index.html
    +-- package-lock.json
    +-- package.json
    +-- public/
    +-- src/
        +-- App.css
        +-- App.jsx
        +-- index.css
        +-- main.jsx
        +-- assets/
```

Installed versions / tools:

- Python 3.13.15
- pip 26.2.1
- Git 2.55.0.windows.5
- Node 24.21.0
- npm 12.0.2
- Docker Desktop 29.7.2
- Docker Compose 5.5.1
- WSL 2.7.14.0
- FastAPI 0.141.1
- Uvicorn 0.53.0
- requests 2.34.2
- React + Vite frontend
- PostgreSQL 18
- pgAdmin 4

The project uses a Python virtual environment:

```text
.venv
```

The user generally works from PowerShell in the project directory.

### Running the backend

```powershell
uvicorn app.main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### Running the frontend

From the frontend directory:

```powershell
cd frontend
npm run dev
```

Frontend development URL:

```text
http://localhost:5173
```

Backend URL:

```text
http://127.0.0.1:8000
```

### Testing

Run the complete Python test suite:

```powershell
pytest
```

Run the main analyzer evaluation:

```powershell
python evaluate_dataset.py
```

Run the additional challenge evaluation:

```powershell
python test_challenge.py
```

---

## 6. Git / GitHub status

Git branch:

```text
main
```

GitHub repository:

```text
https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git
```

Git identity:

```text
Name: Anish Singh
Email: anishs2699@gmail.com
```

Important historical commits include:

```text
5c4a50d Initial project structure
5dd934d Add initial log analyzer and tests
ea8a124 Process pipeline logs line by line
b7be0b8 Capture matching log evidence
a358a6d Test first matching failure
ee0746a Added FastAPI backend and React frontend
24d3220 Replace Vite demo with project UI skeleton
0d437a6 Build React dashboard UI
0dc0d1c Add frontend pipeline states
46f5b67 Add pipeline analysis history dashboard
a8f90de Optimize pipeline failure log retrieval
a3f14a8 Add multi-pipeline overview endpoint and tests
3749568 Add selected pipeline run analysis
```

Later analyzer, evaluation, reliability, database, and frontend improvements were also committed.

### Latest confirmed committed checkpoint

```text
Commit: 1868d15
Message: Display pipeline details in analysis history
Branch: main
Remote: origin/main
```

The latest confirmed push succeeded, and the working tree was clean at that checkpoint.

### Current uncommitted work — November 17, 2026

The latest `git status` showed:

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
    modified: app/analyzer.py
    modified: tests/test_analyzer.py

Untracked files:
    datasets/challenge_logs.json
    datasets/unseen_logs.json
    test_challenge.py

no changes added to commit
```

The latest `git diff --stat` for tracked files showed:

```text
app/analyzer.py        |  39 ++++++---
tests/test_analyzer.py | 214 +++++++++++++++++++++++++++++++++++++++++++++++++
2 files changed, 243 insertions(+), 10 deletions(-)
```

The three untracked files are not included in `git diff --stat`.

### Files intended for the next analyzer commit

```text
app/analyzer.py
tests/test_analyzer.py
datasets/challenge_logs.json
datasets/unseen_logs.json
test_challenge.py
PROJECT_STATUS.md
```

The challenge datasets and script should be tracked so that the additional evaluation can be reproduced on another machine.

**Do not assume the working tree is unchanged. Run `git status` again before staging.**

### Previous dashboard milestone

The interactive multi-pipeline dashboard was committed and pushed before the current analyzer work.

The dashboard changes are not part of the current uncommitted analyzer checkpoint.

### Next Git actions

After saving this updated status file:

1. Run `git status`.
2. Review the final changes.
3. Stage only the six intended analyzer/status files.
4. Review the staged summary and whitespace.
5. Commit.
6. Push to `origin/main`.

Suggested commit message:

```text
Improve analyzer coverage and false-positive handling
```

Do not reset or rewrite previous commits.

`.gitignore` includes at least:

```text
.venv/
__pycache__/
.pytest_cache/
.env
.env.*
.vscode
frontend/node_modules/
frontend/dist/
```

---

## 7. Azure DevOps environment

Organization:

```text
anish-devops
```

Project:

```text
Pipeline-Failure-Analyzer
```

Original pipeline ID:

```text
1
```

The project is connected to Azure DevOps through REST API calls.

The current PAT is stored in the terminal environment and has not been pasted into ChatGPT.

Environment variable:

```text
AZDO_PAT
```

Example of setting it in PowerShell:

```powershell
$env:AZDO_PAT = "YOUR_ACTUAL_PAT"
```

Verify:

```powershell
if ($env:AZDO_PAT) {
    Write-Host "PAT is set"
} else {
    Write-Host "PAT is NOT set"
}
```

Do NOT ask the user to paste the PAT.

If the terminal is closed, the session-level environment variable disappears.

The latest known PAT expiry is January 19, 2027, with Build read-only scope.

---

## 8. Authentication implementation

In `app/azure_devops.py`:

```python
pat = os.environ["AZDO_PAT"]

auth_string = base64.b64encode(
    f":{pat}".encode()
).decode()

headers = {
    "Authorization": f"Basic {auth_string}"
}
```

Important concepts already explained:

- `f":{pat}"` creates a string like `:PAT`.
- Azure DevOps uses the PAT as the password portion of Basic Authentication.
- `.encode()` converts the string into bytes.
- `base64.b64encode()` encodes those bytes using Base64.
- `.decode()` converts the encoded bytes back into a string.
- `headers` is a Python dictionary containing the HTTP Authorization header.
- `requests.get(url, headers=headers)` sends that header.
- Base64 is encoding, not encryption.

Supervisor-level explanation:

> We're authenticating to Azure DevOps using a Personal Access Token. We take the PAT from the environment variable, prepend a colon because Azure DevOps uses the PAT as the password portion of Basic Authentication, encode the resulting `:PAT` string using Base64, and then send it in the HTTP Authorization header with the Basic authentication scheme.

---

## 9. Current Python analyzer

### `app/analyzer.py`

The analyzer is intentionally a rule-based baseline.

Current categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

The analyzer:

- Splits the log into lines.
- Converts text to lowercase for matching.
- Checks predefined failure patterns.
- Selects a likely failure category.
- Returns the matching pattern and evidence line.
- Returns `Unknown` when no supported pattern is identified.

The user deliberately removed broad patterns such as:

```text
npm install
pip install
```

because they could create false positives.

The current analyzer has additional selection logic beyond simple first-match classification.

Its priority tuple is:

```text
(severity, diagnostic_score, line_number, keyword_length)
```

The selection logic considers:

- Error severity.
- Whether a match is a concrete diagnostic or a generic summary.
- The position of the matching line.
- Keyword specificity.

The current `generic_summaries` list contains:

```python
generic_summaries = [
    "build failed",
    "compilation failed",
]
```

Specific diagnostic matches are preferred over generic summaries when severity is equal.

This remains a deliberately simple heuristic, not general semantic understanding of logs.

### Additional patterns added — November 17, 2026

The analyzer has been expanded with additional diagnostic patterns.

**Dependency:**

```text
could not locate the requested wheel
no artifact matching
required library from the configured artifact repository
```

**Authentication:**

```text
service principal was rejected
identity provider refused to issue an access token
federated identity assertion was not accepted
```

**Network:**

```text
could not establish a route
closed the tcp session before returning
returned servfail
```

**Build:**

```text
compiler stopped while parsing
linker could not resolve external symbols
resource generation task terminated with exit code
```

The exact matching strings are maintained in `app/analyzer.py`.

### Unknown failure evidence

Previously, an Unknown result did not preserve a relevant error line.

The analyzer now tracks error-severity evidence:

```python
if severity == 2:
    unknown_evidence = line
```

If no known pattern matches, the returned result now includes:

```python
{
    "category": "Unknown",
    "matched_pattern": None,
    "evidence": unknown_evidence
}
```

This allows the dashboard or API consumer to display an actual error line even when the analyzer cannot identify its category.

**Current limitation:** `unknown_evidence` retains the last severity-2 line encountered, not necessarily the most diagnostically useful line. This is acceptable for the current baseline and can be improved later.

### Pattern specificity and false-positive handling

Some newly introduced patterns initially matched overly broad phrases.

The following were narrowed after negative tests exposed false positives:

| Earlier pattern | Current pattern |
|---|---|
| `dns lookup` | `returned servfail` |
| `closed the tcp session` | `closed the tcp session before returning` |
| `resource generation task terminated` | `resource generation task terminated with exit code` |

The intention is to avoid classifying successful operations as failures merely because their wording appears in an error message.

Severity handling is also tested. An INFO line containing a known failure phrase should not override a separate ERROR line whose failure is not recognized by the current rules.

This is still phrase-based classification. It does not understand arbitrary quoted text or fully interpret the semantic context of every log line.

Do not unnecessarily rewrite the analyzer while working on unrelated features.

---

## 10. Azure DevOps integration

### `app/azure_devops.py`

The Azure DevOps integration includes:

- `get_latest_run(pipeline_id=PIPELINE_ID)` — retrieves the latest run for a specified pipeline. The default remains the original pipeline ID 1.
- `get_pipeline_run(pipeline_id, run_id)` — retrieves a specific run from a selected pipeline.
- `get_run_logs(run_id, pipeline_id=PIPELINE_ID)` — retrieves log metadata for a run belonging to a specified pipeline.
- `get_run_timeline(build_id)` — calls the Azure DevOps Build Timeline API and returns timeline records.
- `get_failed_task_log(timeline)` — finds a failed task and returns its log ID.
- `get_log_content(log)` — obtains a signed content URL and downloads the log text.
- `get_failed_task_content(timeline, logs)` — matches the failed task's log ID to the returned log metadata and downloads that log.
- `find_failure_log(logs)` — old sequential-search implementation retained temporarily as a reference; the current service does not call it.

### Dynamic pipeline ID support

The original Azure DevOps retrieval functions used a fixed `PIPELINE_ID`.

They have now been updated to accept a pipeline ID while preserving backwards compatibility.

Current signatures:

```python
def get_latest_run(pipeline_id=PIPELINE_ID):
```

```python
def get_run_logs(run_id, pipeline_id=PIPELINE_ID):
```

This means existing calls such as:

```python
get_latest_run()
get_run_logs(run_id)
```

continue to work using pipeline ID 1.

New calls can specify a different pipeline:

```python
get_latest_run(2)
get_run_logs(15, 2)
```

### Specific run retrieval

A function was added:

```python
def get_pipeline_run(pipeline_id, run_id):
```

It retrieves the exact run selected by the user through the Azure DevOps Pipelines API.

### Timeline-based log retrieval optimization (completed 2026-10-20)

Previously, `find_failure_log()` downloaded logs one by one until it found one containing `##[error]`. Each log needed two HTTP requests: one to get signed-content metadata and another to download the log.

Observed timings:

```text
Before: 21.29 seconds
After:   3.36 seconds
Improvement: approximately 84% less elapsed time
```

The current flow uses the timeline to identify the failed task first, then downloads only its log.

The old `find_failure_log()` function is currently unused by the service and can be removed later after confirming it is not used elsewhere.

Concurrency was tried and reverted because it was slower in the observed test.

### Multi-pipeline retrieval

Functions:

```python
get_all_pipelines()
format_pipeline_data(pipelines)
```

`get_all_pipelines()` uses the Azure DevOps Build Definitions List API:

```text
GET https://dev.azure.com/{organization}/{project}/_apis/build/definitions
```

Parameters:

```text
includeLatestBuilds=true
$top=100
api-version=7.1
```

It handles pagination using the `x-ms-continuationtoken` response header.

`format_pipeline_data()` converts the raw Azure DevOps response into a smaller structure.

Example:

```json
[
  {
    "pipeline_id": 1,
    "pipeline_name": "Pipeline-Failure-Analyzer",
    "latest_run": {
      "run_id": 8,
      "run_name": "20261029.1",
      "status": "completed",
      "result": "failed"
    }
  }
]
```

If a pipeline has no runs, `latest_run` is `null`.

If a run is in progress, its result may be `null`.

Important distinction:

- `status` describes the execution state, such as `completed` or `inProgress`.
- `result` describes the outcome, such as `succeeded`, `failed`, `canceled`, or `partiallySucceeded`.

Pagination has been tested with mocked responses. The real Azure DevOps project currently contains only one pipeline, so real multi-page retrieval has not yet been observed.

### Pipeline run history retrieval — completed November 14, 2026

A function was added:

```python
def get_pipeline_runs(pipeline_id):
```

It retrieves the runs belonging to a particular pipeline using the Azure DevOps Pipelines Runs API:

```text
GET /_apis/pipelines/{pipeline_id}/runs?api-version=7.1
```

It returns the run records from the API response.

This is separate from the pipeline overview endpoint:

- `/pipelines` retrieves pipeline definitions and their latest-run summaries.
- `/pipelines/{pipeline_id}/runs` retrieves the run history for one selected pipeline.

The service layer includes:

```python
get_pipeline_run_history(pipeline_id)
```

which calls the Azure DevOps run retrieval function.

### Live run-history verification — November 14, 2026

The user tested:

```text
http://127.0.0.1:8000/pipelines/1/runs
```

The API returned four runs, newest first:

| Run ID | Run name | State | Result |
|---:|---|---|---|
| 8 | 20261029.1 | completed | failed |
| 6 | 20260925.1 | completed | succeeded |
| 4 | 20260924.1 | completed | succeeded |
| 1 | 20260920.1 | completed | succeeded |

This confirms that the run-history endpoint works against the actual Azure DevOps project.

### Live latest-run metadata verification — November 11, 2026

The user ran:

```powershell
python -c "from app.azure_devops import get_latest_run; run = get_latest_run(); print(run.get('pipeline'))"
```

Actual response contained:

```python
{
    'id': 1,
    'name': 'Pipeline-Failure-Analyzer',
    'folder': '\\'
}
```

This confirms that the actual latest-run response includes:

```python
run["pipeline"]["id"]
run["pipeline"]["name"]
```

The database insertion code can therefore use these fields rather than relying only on mocked test data.

---

## 11. Current service layer

### `app/service.py`

There are two analysis paths.

### Existing latest-run analysis

```python
analyze_latest_run()
```

The flow:

1. Call `get_latest_run()`.
2. If no run exists, return the appropriate response.
3. If the latest run did not fail, return the success response without downloading logs.
4. For a failed run, fetch its timeline.
5. Fetch its log metadata.
6. Retrieve the failed task's log using `get_failed_task_content()`.
7. Pass the log text to `analyze_log()`.
8. Save the result to PostgreSQL.
9. Return the run details and analysis.

The existing `/analyze` endpoint continues to use this function.

### Pipeline overview service

A wrapper:

```python
get_pipeline_overview()
```

It calls:

```text
get_all_pipelines()
        |
        v
format_pipeline_data()
        |
        v
Formatted pipeline overview
```

This retrieves metadata only. It does not download logs or analyze failures.

### Pipeline run history service

A wrapper:

```python
get_pipeline_run_history(pipeline_id)
```

It retrieves the run history for the selected pipeline using:

```python
get_pipeline_runs(pipeline_id)
```

### Selected-run analysis

A service function:

```python
analyze_selected_run(pipeline_id, run_id)
```

Its flow:

```text
Selected pipeline_id + run_id
             |
             v
       get_pipeline_run()
             |
             v
       Check run result
             |
       Is it failed?
          /       \
        No         Yes
        |           |
        v           v
   Return       Retrieve timeline
   Not Failed        |
                     v
                Retrieve logs
                     |
                     v
             Extract failed task log
                     |
                     v
                 analyze_log()
                     |
                     v
              Save to PostgreSQL
                     |
                     v
              Return analysis
```

The function handles:

- Azure DevOps timeouts.
- Other Azure DevOps request failures.
- Runs that have not failed.
- Failed runs without a retrievable failure log.
- Database insertion.
- Transaction rollback on database errors.
- Cursor and connection cleanup.

For selected runs, the log retrieval call is:

```python
logs = get_run_logs(run_id, pipeline_id)
```

The timeline call remains:

```python
timeline = get_run_timeline(run_id)
```

### PostgreSQL pipeline identity persistence — completed November 11, 2026

Both analysis paths save pipeline identity with each history record.

The database INSERT includes:

```text
pipeline_id
pipeline_name
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The values for pipeline identity come from the Azure DevOps run response:

```python
run["pipeline"]["id"]
run["pipeline"]["name"]
```

This was implemented in both:

```python
analyze_latest_run()
analyze_selected_run(pipeline_id, run_id)
```

Both paths were covered by automated tests.

---

## 12. Current FastAPI backend

### `app/main.py`

The backend uses FastAPI and CORS configuration for the React frontend.

Current endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API health/message |
| GET | `/analyze` | Analyze the latest run of the original pipeline |
| GET | `/analyze/{pipeline_id}/{run_id}` | Analyze a specific selected pipeline run |
| GET | `/history` | Retrieve analysis history |
| GET | `/pipelines` | Retrieve pipeline overview |
| GET | `/pipelines/{pipeline_id}/runs` | Retrieve runs belonging to a selected pipeline |

### Selected-run endpoint

```text
GET /analyze/{pipeline_id}/{run_id}
```

Example:

```text
GET /analyze/1/8
```

This endpoint accepts integer path parameters and calls the selected-run service function.

The existing `/analyze` endpoint remains unchanged.

### Pipeline run-history endpoint

```text
GET /pipelines/{pipeline_id}/runs
```

Example:

```text
GET /pipelines/1/runs
```

It returns the runs for the requested pipeline.

The endpoint handles:

| Condition | HTTP response |
|---|---:|
| Successful request | 200 |
| Azure DevOps timeout | 504 |
| Other Azure DevOps request failure | 502 |

### Error handling

The backend handles relevant failures:

| Condition | HTTP response |
|---|---:|
| Successful request | 200 |
| Azure DevOps timeout | 504 |
| Other Azure DevOps request failure | 502 |
| Database failure on database-backed endpoints | 503 |
| Invalid path parameter types | 422 |

The selected-run service returns structured error results for Azure DevOps failures. Database exceptions are handled by the FastAPI endpoint.

### Swagger UI

FastAPI automatically generates interactive API documentation.

URL:

```text
http://127.0.0.1:8000/docs
```

The user has tested:

- `GET /pipelines`
- `GET /pipelines/1/runs`
- `GET /analyze/{pipeline_id}/{run_id}`
- `GET /history`

The user particularly likes Swagger UI and finds it useful for manually testing endpoints without constructing HTTP requests.

### Real selected-run verification — November 11, 2026

The user tested:

```text
GET /analyze/1/8
```

Swagger returned:

```text
HTTP 200
```

Response:

```json
{
  "status": "Failed",
  "run_id": 8,
  "run_name": "20261029.1",
  "analysis": {
    "category": "Authentication",
    "matched_pattern": "authentication failed",
    "evidence": "2026-10-29T03:51:47.7890436Z ERROR: Authentication failed while accessing the deployment service."
  }
}
```

This confirms that the selected-run endpoint works against the actual Azure DevOps project.

---

## 13. React frontend

The frontend is React + Vite.

Main flow:

```text
index.html
   ↓
main.jsx
   ↓
<App />
```

The user has learned the basic React concepts used here:

- Component
- JSX
- `useState`
- `onClick`
- `{value}`
- Conditional rendering
- `fetch`
- Async functions
- Loading/error/success states
- HMR

The frontend now consumes the multi-pipeline and selected-run endpoints.

---

## 14. Current frontend behavior — November 14, 2026

### Multi-pipeline overview

`frontend/src/App.jsx` now retrieves pipeline overview data from:

```text
GET /pipelines
```

The dashboard displays:

- Available pipelines.
- Pipeline name.
- Pipeline ID.
- Latest run name.
- Latest execution status.
- Latest result.
- A refresh control.

The refresh button calls the pipeline retrieval function again and refreshes only the pipeline overview section. It does not reload the entire page.

The frontend handles loading, error, and empty states for the pipeline overview.

### Pipeline selection

Pipeline cards are interactive.

When the user selects a pipeline:

1. The selected pipeline is stored in React state.
2. The selected styling is applied to its card.
3. Previous run selection and analysis state are cleared.
4. The frontend retrieves that pipeline's runs.

### Pipeline run history

The frontend calls:

```text
GET /pipelines/{pipeline_id}/runs
```

The dashboard displays the selected pipeline's runs, including:

- Run name.
- Run ID.
- Execution state.
- Result.

Run cards are interactive. The user can select a run, and the selected run receives a visible selection style.

### Selected-run analysis

The dashboard includes an **ANALYZE SELECTED RUN** button below the runs grid.

The button uses the selected pipeline ID and selected run ID.

It calls:

```text
GET /analyze/{pipeline_id}/{run_id}
```

The analysis result is displayed in the existing analysis area.

The button is disabled when no run is selected or analysis is already in progress.

### Successful and failed run handling

The frontend now handles the different selected-run response types.

For a failed run, the dashboard displays the failure analysis, including:

- Failure category.
- Matched pattern.
- Evidence.

For a run that has not failed, the backend returns:

```json
{
  "status": "Not Failed",
  "message": "The selected pipeline run has not failed."
}
```

The frontend displays a separate status card:

```text
NO FAILURE TO ANALYZE
```

This prevents the frontend from trying to access failure-analysis fields that are not present in a successful-run response.

The earlier blank-page issue was caused by the frontend falling through to the failure-analysis rendering branch and trying to access:

```javascript
analysis.analysis.category
```

for a response that did not contain `analysis`.

A dedicated `Not Failed` conditional branch fixed this issue.

### Analyze Again

The existing **ANALYZE AGAIN** functionality continues to work.

It analyzes the latest run using the original `/analyze` endpoint.

This is distinct from **ANALYZE SELECTED RUN**, which analyzes the specific pipeline/run selected in the dashboard.

### Current frontend state variables

The current implementation includes state for:

```text
analysis
loading
error
history
historyLoading
pipelines
pipelinesLoading
pipelinesError
selectedPipeline
pipelineRuns
runsLoading
runsError
selectedRun
```

The exact implementation should be inspected in `frontend/src/App.jsx` before changing it.

### Current frontend styling

The frontend uses a dark dashboard-style UI.

The pipeline overview, run cards, selected states, refresh button, and status sections have corresponding CSS in:

```text
frontend/src/App.css
```

The dashboard has been tested manually with the existing Azure DevOps pipeline.

### Manual frontend validation — November 14, 2026

The user verified the following:

| Interaction | Result |
|---|---|
| Load pipeline overview | Working |
| Refresh pipeline overview | Working |
| Select a pipeline | Working |
| Retrieve pipeline runs | Working |
| Select Run ID 8 (failed) | Working |
| Analyze selected failed run | Working |
| Select Run ID 6 (succeeded) | Working |
| Analyze selected successful run | Working |
| Display `NO FAILURE TO ANALYZE` | Working |
| Select other available runs | Working |
| Use Analyze Again | Working |
| Switch between failed and successful run analysis | Working |

The user specifically confirmed that:

- Selecting Run ID 6 no longer causes the page to go blank.
- Selecting Run ID 8 still displays the correct failure analysis.
- The button below the runs grid analyzes the currently selected run, not necessarily the first run displayed.
- Analyze Again continues to work.

The frontend multi-pipeline milestone is functionally complete for the current one-pipeline Azure DevOps environment.

### Remaining frontend validation

Actual multi-pipeline behavior still needs to be verified by creating or connecting another Azure DevOps pipeline.

The current project contains only one real pipeline, so selecting between multiple real pipeline definitions has not yet been tested.

---

## 15. Azure DevOps test pipelines

The user has tested multiple controlled pipeline outcomes.

### Authentication failure

```yaml
trigger:
- main

pool:
  vmImage: ubuntu-latest

steps:
- script: echo Hello, world!
  displayName: 'Run a one-line script'

- script: |
    echo "ERROR: Authentication failed while accessing the deployment service."
    exit 1
  displayName: 'Simulate authentication failure'
```

Correct category:

```text
Authentication
```

### Network failure

```yaml
- script: |
    echo "ERROR: Connection timed out while connecting to the database."
    exit 1
  displayName: 'Simulate network failure'
```

Correct category:

```text
Network
```

### Successful pipeline

```yaml
- script: |
    echo "Pipeline completed successfully."
  displayName: 'Simulate successful pipeline'
```

Expected API response for the original latest-run endpoint:

```json
{
  "status": "Succeeded",
  "message": "Pipeline completed successfully."
}
```

---

## 16. Performance optimization

Completed October 20, 2026.

The initial failure-analysis path took about 21.29 seconds in one measured run because it downloaded logs sequentially.

The current flow uses the timeline to identify the failed task and downloads only that task's log.

Observed comparison:

```text
Before optimization: 21.29 seconds
After optimization:   3.36 seconds
Improvement: approximately 84%
```

This is an observed improvement, not a guaranteed fixed runtime. Azure DevOps and network response times vary.

The correct Authentication classification and evidence were verified in the frontend after optimization.

The following remain possible future improvements:

- Handle multiple failed tasks.
- Handle unusual or missing timeline log fields more robustly.
- Remove unused legacy `find_failure_log()` after confirming it is not used elsewhere.
- Review timeout configuration if required.

---

## 17. PostgreSQL and persistence

PostgreSQL 18 is installed and pgAdmin 4 works.

Database:

```text
pipeline_analyzer
```

Server instance:

```text
ps18
```

The project uses the `pipeline_runs` table to store failed-run analysis results.

### Current schema

```text
id
pipeline_id
pipeline_name
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The service:

- Opens a database connection.
- Creates a cursor.
- Inserts the analysis.
- Commits the transaction.
- Rolls back if insertion fails.
- Closes the cursor and connection.

The `/history` endpoint retrieves stored records, and the React dashboard displays them.

### Multi-pipeline database migration — completed November 11, 2026

The original table did not identify which pipeline produced an analysis.

The following columns were added:

```text
pipeline_id INTEGER NOT NULL
pipeline_name TEXT NOT NULL
```

The existing historical records were preserved and associated with the original pipeline:

```text
pipeline_id = 1
pipeline_name = 'Pipeline-Failure-Analyzer'
```

The migration script is stored in:

```text
migrations/001_add_pipeline_identity.sql
```

Migration content:

```sql
BEGIN;

ALTER TABLE pipeline_runs
ADD COLUMN pipeline_id INTEGER,
ADD COLUMN pipeline_name TEXT;

UPDATE pipeline_runs
SET
    pipeline_id = 1,
    pipeline_name = 'Pipeline-Failure-Analyzer';

ALTER TABLE pipeline_runs
ALTER COLUMN pipeline_id SET NOT NULL,
ALTER COLUMN pipeline_name SET NOT NULL;

COMMIT;
```

**Important:** This migration has already been applied to the current database. Do not execute it again against that database. It is retained in the repository to document the schema change and support reproduction on a fresh copy of the original schema.

### Historical records

Before migration, the table contained 52 records.

All 52 were preserved and assigned pipeline ID 1 and the original pipeline name.

A fresh analysis was then performed through the selected-run API. The database returned a new record with ID 53.

Repeated analyses are intentionally retained as separate history records. No deduplication has been implemented.

### Updated history query

`get_pipeline_history()` now retrieves:

```text
id
pipeline_id
pipeline_name
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The history response automatically includes the new pipeline identity fields.

### Manual history verification — November 11, 2026

The user opened:

```text
http://127.0.0.1:8000/history
```

The endpoint returned existing records with the new fields.

Example:

```json
{
  "id": 52,
  "pipeline_id": 1,
  "pipeline_name": "Pipeline-Failure-Analyzer",
  "run_id": 8,
  "run_name": "20261029.1",
  "status": "Failed",
  "category": "Authentication",
  "matched_pattern": "authentication failed",
  "evidence": "2026-10-29T03:51:47.7890436Z ERROR: Authentication failed while accessing the deployment service."
}
```

### Fresh database insertion verification — November 11, 2026

The user executed:

```text
GET /analyze/1/8
```

Swagger returned HTTP 200 and the expected Authentication analysis.

Refreshing `/history` showed a new record with the expected pipeline identity.

This confirms that the selected-run analysis path successfully saves pipeline identity to PostgreSQL and that the history endpoint returns it.

---

## 18. Current testing and evaluation

### Latest full test result — November 17, 2026

The user ran:

```powershell
pytest
```

Result:

```text
============================================== test session starts ===============================================
platform win32 -- Python 3.13.15, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Pipeline-Failure-Analyzer
plugins: anyio-4.15.1
collected 136 items

tests\test_analyzer.py ...........................................................                          [ 43%]
tests\test_azure_devops.py ..                                                                               [ 44%]
tests\test_database.py ..                                                                                   [ 46%]
tests\test_dataset.py ......................................................                                [ 86%]
tests\test_main.py .......                                                                                  [ 91%]
tests\test_service.py ............                                                                          [100%]

136 passed in 5.85s
```

All 136 automated tests passed.

### Main evaluation dataset

The user ran:

```powershell
python evaluate_dataset.py
```

Result:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%

Category-wise accuracy:
Dependency: 10/10 (100.00%)
Authentication: 10/10 (100.00%)
Network: 10/10 (100.00%)
Build: 10/10 (100.00%)
Unknown: 14/14 (100.00%)

Classification metrics:
Category          Precision      Recall         F1-score
Dependency        100.00         100.00         100.00
Authentication    100.00         100.00         100.00
Network           100.00         100.00         100.00
Build             100.00         100.00         100.00
Unknown           100.00         100.00         100.00

Macro Average:
Precision: 100.00%
Recall:    100.00%
F1-score:  100.00%

Misclassified examples:
No misclassified examples.
```

The result applies only to the current 54 curated synthetic examples, not a representative sample of real enterprise pipeline logs.

### Additional challenge dataset

Two additional datasets are now present:

```text
datasets/challenge_logs.json
datasets/unseen_logs.json
```

`challenge_logs.json` contains five examples, one per category.

`unseen_logs.json` contains ten examples, two per category.

The additional evaluation script is:

```text
test_challenge.py
```

It loads `datasets/unseen_logs.json`, calls `analyze_log()` for each example, and prints:

- Example ID.
- Expected category.
- Predicted category.
- Matched pattern.
- Evidence.

Latest result from:

```powershell
python test_challenge.py
```

All ten examples received their expected category:

| Category | Correct | Total |
|---|---:|---:|
| Dependency | 2 | 2 |
| Authentication | 2 | 2 |
| Network | 2 | 2 |
| Build | 2 | 2 |
| Unknown | 2 | 2 |
| **Total** | **10** | **10** |

The Unknown examples remained Unknown and retained their error evidence.

**Important evaluation qualification:** The challenge examples were created during development, and analyzer rules were subsequently adjusted against them. They are useful regression/challenge examples, but they are no longer an independent unseen holdout set. Do not combine their result with the 54-example main dataset and claim independent real-world accuracy.

### False-positive regression tests

Additional tests were added to verify that broad phrases do not incorrectly classify successful operations as failures.

The tests include:

- A successful DNS lookup mentioned in an error line does not trigger Network classification.
- A TCP session that closes normally after successful data retrieval does not trigger Network classification.
- A resource-generation task that completed successfully does not trigger Build classification.
- A known Authentication phrase in an INFO line does not override an unrelated ERROR line.
- A known linker phrase in an INFO line does not override an unrelated ERROR line.
- A known Dependency phrase in an INFO line does not override an unrelated ERROR line.
- A known federated-identity phrase in an INFO line does not override an unrelated ERROR line.
- An Unknown failure retains the relevant error evidence.

The analyzer-specific test file currently contains 59 tests, all passing as part of the full suite.

These tests validate specific rule and severity-selection behaviour. They do not mean that the analyzer understands every possible semantic context in arbitrary logs.

### Frontend production build — November 14, 2026

The user ran:

```powershell
cd frontend
npm run build
```

Result:

```text
vite v8.3.0 building client environment for production...
✓ 17 modules transformed.
computing gzip size...
dist/index.html                   0.45 kB │ gzip:  0.29 kB
dist/assets/index-BWou4SIU.css    4.97 kB │ gzip:  1.37 kB
dist/assets/index-BmUgtvgH.js   226.92 kB │ gzip: 70.26 kB

✓ built in 1.90s
```

Production build succeeded before the current analyzer-only changes. No frontend files have been changed in the current analyzer checkpoint.

### Git whitespace check — previous dashboard checkpoint

The user previously ran:

```powershell
git diff --check
```

No whitespace errors were reported.

Git displayed LF-to-CRLF warnings for frontend files. These are line-ending warnings, not failed checks.

### Current validation summary

| Check | Latest result |
|---|---|
| Python automated tests | 136 passed |
| Main evaluation dataset | 54/54 correct |
| Main dataset macro precision/recall/F1 | 100% |
| Additional challenge dataset | 10/10 correct |
| Analyzer-specific tests | 59 passed |
| Frontend production build | Passed November 14 |
| Manual pipeline overview test | Passed |
| Manual pipeline run-history test | Passed |
| Manual failed-run analysis | Passed |
| Manual successful-run handling | Passed |
| Analyze Again | Passed |
| Pipeline refresh | Passed |
| Pipeline/run selection | Passed |

---

## 19. Planned enterprise-like pipeline

For the official demonstration, the current small test pipeline should eventually be supplemented by a more realistic pipeline.

Planned conceptual structure:

```text
Build
 ├── Checkout
 ├── Install dependencies
 ├── Compile
 └── Unit tests

Docker
 ├── Build image
 └── Push image

Deploy
 ├── Authenticate
 ├── Connect
 └── Deploy
```

Possible failure categories:

```text
Build
Dependency
Authentication
Network
Test
Docker
Deployment
```

The goal is realistic-looking Azure DevOps logs and multiple failure scenarios without introducing unnecessary complexity.

---

## 20. Important backlog / future improvements

These are intentionally postponed.

### Analyzer

- Reduce false positives further.
- Support more failure patterns.
- Improve classification logic based on evaluation findings.
- Eventually add more intelligent analysis.
- Consider handling multiple failure indicators more intelligently.
- Improve how Unknown evidence is selected; currently it retains the last severity-2 line.
- Add a genuinely independent evaluation dataset that is not used to tune the rules.

### Azure DevOps integration

- Validate pagination against a project containing more than one page of pipeline definitions.
- Handle multiple failed tasks and unusual/missing timeline log fields robustly.
- Potentially retrieve richer structured run/stage information.
- Remove unused legacy retrieval functions when safe.
- Continue improving API error handling where necessary.

### Database

- Add history filters/search if useful.
- Track recurring failure patterns across historical analyses.
- Decide how to handle repeated analysis of the same run to avoid confusing duplicate history entries.
- Consider a fresh-database setup procedure that applies the migration in the correct order.

### React

- Display pipeline identity in history more prominently if useful.
- Make previous analyses easy to inspect.
- Add a Retry action for API errors if still useful.
- Improve success UI if needed.
- Add more polished failure-category presentation if useful.
- Possibly add pipeline/stage visualization.
- Consider better handling of canceled or partially succeeded runs.

### Pipeline

- Create and test at least one additional Azure DevOps pipeline.
- Validate actual multi-pipeline selection.
- Build a realistic multi-stage pipeline.
- Add realistic failure scenarios.
- Capture richer logs.

### Project quality

- Continue adding tests around service/database behavior.
- Improve error handling where needed.
- Improve configuration management.
- Keep secrets out of Git.
- Add documentation only where it supports implementation.

---

## 21. Current project status summary

```text
[✓] Python environment
[✓] Git / GitHub repository
[✓] Docker environment
[✓] Node/npm
[✓] Basic Python analyzer and tests
[✓] Azure DevOps project and pipeline
[✓] Azure DevOps REST API integration and PAT authentication
[✓] Failure log retrieval and rule-based classification
[✓] Timeline-based failed-task log selection
[✓] Performance reduced from ~21.29 sec to ~3.36 sec in observed test
[✓] FastAPI backend and CORS
[✓] React dashboard loading/error/success/failure states
[✓] PostgreSQL installed and pgAdmin working
[✓] Project database and pipeline_runs persistence
[✓] GET /history endpoint
[✓] React history UI
[✓] Authentication failure tested
[✓] Network failure tested
[✓] Successful pipeline tested
[✓] Expanded analyzer regression tests
[✓] Evaluation dataset expanded to 54 examples
[✓] Evaluation metrics: precision, recall, F1-score and macro average
[✓] Azure DevOps pipeline definitions retrieval
[✓] Pipeline metadata formatting
[✓] Pipeline overview service
[✓] GET /pipelines endpoint
[✓] Pagination support and mocked pagination test
[✓] Swagger UI verification of /pipelines
[✓] Dynamic pipeline ID support in run retrieval functions
[✓] Specific pipeline run retrieval
[✓] Selected-run analysis service
[✓] GET /analyze/{pipeline_id}/{run_id} endpoint
[✓] Selected-run service and API tests
[✓] Real selected-run analysis verified through Swagger UI
[✓] PostgreSQL pipeline_id and pipeline_name migration
[✓] Historical records preserved and associated with pipeline 1
[✓] Latest-run analysis saves pipeline identity
[✓] Selected-run analysis saves pipeline identity
[✓] History endpoint returns pipeline identity
[✓] Database and service tests for pipeline identity
[✓] Live API response confirms pipeline metadata
[✓] Fresh selected-run analysis inserted into PostgreSQL
[✓] GET /pipelines/{pipeline_id}/runs endpoint
[✓] Pipeline run-history service
[✓] Live pipeline run-history retrieval verified
[✓] React multi-pipeline overview
[✓] Interactive pipeline selection
[✓] Pipeline run-history display
[✓] Interactive run selection
[✓] Selected-run analysis button
[✓] Successful-run handling in frontend
[✓] Failed-run analysis still works after successful-run handling fix
[✓] Pipeline section refresh without full-page reload
[✓] Analyze Again functionality verified
[✓] Manual frontend interaction tests completed
[✓] Full test suite: 136 passed on November 17
[✓] Main analyzer evaluation: 54/54 correct
[✓] Additional challenge evaluation: 10/10 correct
[✓] Analyzer false-positive regression tests
[✓] Unknown failure evidence preservation
[✓] Dashboard milestone committed and pushed
[ ] Save updated PROJECT_STATUS.md
[ ] Commit and push analyzer improvements and challenge datasets
[ ] Create and test an additional Azure DevOps pipeline
[ ] Validate actual multi-pipeline behavior
[ ] Enterprise-like multi-stage demo pipeline
[ ] Mid-semester report preparation
```

---

## 22. Historical checkpoint (2026-10-20)

At this point, PostgreSQL persistence and the history UI were working, and the timeline-based failed-task log retrieval optimization had been completed.

Latest commit at that historical checkpoint:

```text
Commit: a8f90de
Message: Optimize pipeline failure log retrieval
Branch: main
Remote: origin/main
Status: working tree clean
```

The next proposed task at that time was a frontend Retry action. That task was superseded by subsequent analyzer evaluation and multi-pipeline development.

---

## 23. Historical checkpoint (2026-11-08)

The project had progressed substantially since the October 20 checkpoint.

The working baseline included:

- Azure DevOps integration using the `AZDO_PAT` environment variable.
- Timeline-based failed-task log retrieval.
- FastAPI backend, React dashboard, PostgreSQL persistence, and history UI.
- Backend handling for Azure DevOps timeouts/request failures and database errors.
- Analyzer categories: `Dependency`, `Authentication`, `Network`, `Build`, and `Unknown`.
- Analyzer handling for severity, warnings, recovery messages, and specific diagnostics versus generic build summaries.
- Expanded synthetic test coverage for Docker and npm scenarios.
- A separate curated evaluation dataset and `evaluate_dataset.py`.

At that checkpoint, the evaluation dataset contained 34 examples, all correctly classified.

The dataset was subsequently expanded to 54 examples.

The analyzer selection priority was updated to:

```text
(severity, diagnostic_score, line_number, keyword_length)
```

This allowed a concrete TypeScript compiler diagnostic to take priority over a later generic `Compilation failed.` message when appropriate.

The following controlled scenarios were added or tested:

- Docker missing file in build context.
- Docker registry authentication failure.
- Registry DNS resolution failure.
- Docker daemon connection failure.
- Docker image push permission failure.
- Missing Python dependency during Docker build.
- Invalid Dockerfile instruction.
- npm dependency tree resolution failure.
- Missing npm build script.
- npm registry 401 response.
- npm registry connection refusal.
- Unavailable package version.
- TypeScript compiler diagnostic followed by generic compilation summary.

These changes were incorporated into later commits and are part of the current implementation.

---

## 24. Historical project update (2026-11-10)

This section records the state before the PostgreSQL pipeline identity migration.

### 24.1 Evaluation framework

The evaluation dataset contained 54 curated examples.

Reported result:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%
```

The result applies only to the curated synthetic dataset, not real-world enterprise logs.

### 24.2 Multi-pipeline overview backend

The first multi-pipeline backend stage was implemented.

Functions:

```python
get_all_pipelines()
format_pipeline_data(pipelines)
get_pipeline_overview()
```

New endpoint:

```text
GET /pipelines
```

The endpoint returns pipeline metadata, including the latest run's ID, name, status, and result.

Pagination uses the `x-ms-continuationtoken` response header.

The overview does not retrieve every pipeline's logs. Detailed log retrieval happens only when a specific run is selected for analysis.

The endpoint was verified through Swagger UI.

### 24.3 Dynamic pipeline ID support

The original retrieval functions used a fixed pipeline ID.

They now accept a dynamic pipeline ID while retaining backwards compatibility:

```python
def get_latest_run(pipeline_id=PIPELINE_ID):
```

```python
def get_run_logs(run_id, pipeline_id=PIPELINE_ID):
```

### 24.4 Specific run retrieval

A function was added:

```python
get_pipeline_run(pipeline_id, run_id)
```

It calls the Azure DevOps Pipelines API for the exact selected run.

### 24.5 Selected-run analysis service

A function was added:

```python
analyze_selected_run(pipeline_id, run_id)
```

It retrieves the selected run, checks whether it failed, obtains its failed task log, analyzes it, and saves the result.

### 24.6 New selected-run API endpoint

Added:

```text
GET /analyze/{pipeline_id}/{run_id}
```

Example:

```text
GET /analyze/1/8
```

The endpoint was manually verified against the real Azure DevOps project.

### 24.7 Selected-run automated test coverage

Tests were added for selected-run retrieval, early exits, error handling, ID forwarding, analysis, and mocked database insertion.

### 24.8 Git checkpoint at that time

The selected-run analysis changes were subsequently committed as:

```text
3749568 Add selected pipeline run analysis
```

---

## 25. Current milestone and next development stages

### Completed milestone: Interactive multi-pipeline dashboard

The backend and frontend now work together for the current Azure DevOps pipeline.

The implementation includes:

- Pipeline overview.
- Pipeline selection.
- Run-history retrieval.
- Run selection.
- Selected-run analysis.
- Successful-run handling.
- Refresh functionality.
- Existing Analyze Again functionality.

The user manually tested the available runs and confirmed that both failed and successful run flows work.

The dashboard milestone was subsequently committed and pushed. The latest confirmed commit is `1868d15`, which includes the later history display improvement.

### Current milestone: Analyzer coverage and false-positive improvements

The analyzer has been expanded with additional patterns for Dependency, Authentication, Network, and Build failures.

Unknown failures now retain error evidence.

Overly broad patterns were narrowed after negative tests exposed false-positive risks.

Additional regression tests and challenge datasets were added.

Latest verification:

```text
Full Python test suite: 136 passed
Main evaluation dataset: 54/54 correct
Additional challenge dataset: 10/10 correct
```

The challenge dataset is development data that has been used to tune the rules; it is not an independent validation set.

### Immediate next steps

1. Save this updated `PROJECT_STATUS.md`.
2. Run `git status`.
3. Review the analyzer and test changes.
4. Stage the two modified files, two challenge datasets, the challenge evaluation script, and this status document.
5. Review the staged changes.
6. Commit using:

```text
Improve analyzer coverage and false-positive handling
```

7. Push to `origin/main`.

### Following development stages

1. **Actual multi-pipeline validation**
   - Create or connect another Azure DevOps pipeline.
   - Confirm that `/pipelines` returns more than one pipeline.
   - Select each pipeline in the frontend.
   - Verify that each pipeline displays its own runs.
   - Analyze a failed run from the additional pipeline.
   - Verify the correct pipeline identity in PostgreSQL history.

2. **Enterprise-like demonstration pipeline**
   - Add realistic multi-stage build, dependency, Docker, and deployment steps.
   - Introduce controlled failure scenarios.
   - Capture representative logs.

3. **Mid-semester report preparation**
   - Document architecture, methodology, implementation, evaluation, limitations, screenshots, and future work.
   - Preserve evidence of tests and real API verification.

---

## 26. User preferences for this project

- Warm, buddy-like tone is good.
- Be direct when something is unnecessary.
- Avoid corporate jargon.
- Avoid exaggerated praise.
- Explain technical concepts in simple language.
- The user wants to understand what each piece of code does.
- The user often wants to type code manually instead of blindly copying/pasting.
- Do not compare Python to Java or C++.
- PostgreSQL is new to the user, so start from fundamentals when introducing new database concepts.
- Avoid dumping a huge implementation all at once.
- Keep the current task focused.
- If a polish/refactor idea is not necessary for the current milestone, put it on the backlog.
- Do not assume a rigid daily schedule or push ahead when the user wants to pause.
- Preserve this document's historical detail when updating it in future sessions.
- The user has explicitly said that detailed logic/viva preparation can happen closer to December. Prioritize development for now.
- If the user is mistaken, correct them directly rather than agreeing just to be agreeable.

---

## 27. How to continue this project in a new ChatGPT conversation

If the original project chat becomes unavailable, upload or paste this file and say:

> "This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline Failure Analyzer. Continue from the exact current checkpoint. I am learning Python and PostgreSQL, so explain things incrementally. Do not compare Python to Java/C++. Don't restart completed work."

Current checkpoint:

```text
Rule-based analyzer
    |
    v
Main evaluation dataset: 54 examples
    |
    v
Additional challenge dataset: 10 examples
    |
    v
136 automated tests passing
    |
    v
Main dataset: 54/54 correct
    |
    v
Challenge dataset: 10/10 correct
    |
    v
Unknown failure evidence preserved
    |
    v
False-positive regression tests passing
    |
    v
Multi-pipeline overview backend implemented
    |
    v
Selected pipeline/run analysis implemented
    |
    v
PostgreSQL pipeline identity migration applied
    |
    v
Both analysis paths save pipeline identity
    |
    v
History endpoint returns pipeline identity
    |
    v
Interactive React multi-pipeline dashboard implemented
    |
    v
Pipeline and run selection manually verified
    |
    v
Failed and successful run handling verified
    |
    v
Dashboard milestone committed and pushed
    |
    v
NEXT: save status file, commit and push analyzer improvements
    |
    v
Create another Azure DevOps pipeline
    |
    v
Validate actual multi-pipeline behavior
    |
    v
Build enterprise-like demonstration pipeline
    |
    v
Prepare mid-semester report
```

Do not recreate completed integrations, the existing `/pipelines` endpoint, pipeline run-history endpoint, selected-run endpoint, database persistence, history API, or interactive React dashboard.

---

## 28. Historical checkpoint (2026-11-11)

The PostgreSQL multi-pipeline identity milestone was implemented and verified.

The original `pipeline_runs` table was updated with `pipeline_id` and `pipeline_name`.

The migration was applied successfully, preserving all 52 existing records and assigning them to pipeline ID 1.

Both `analyze_latest_run()` and `analyze_selected_run()` now persist pipeline identity.

The history endpoint returns these fields.

Live Azure DevOps metadata was checked to confirm that the run response contains the pipeline ID and name.

A fresh selected-run analysis was performed and verified in PostgreSQL.

The selected-run backend endpoint and pipeline overview endpoint were already implemented and working.

The latest confirmed full test result at that checkpoint was 116 passing tests.

---

## 29. Historical checkpoint (2026-11-14) — Interactive dashboard implementation

The React multi-pipeline dashboard was completed and manually tested.

The following application files were modified:

```text
app/azure_devops.py
app/main.py
app/service.py
frontend/src/App.css
frontend/src/App.jsx
```

The new backend run-history retrieval function and endpoint were added, and the React frontend was updated to consume them.

The dashboard now allows users to navigate from pipeline overview to pipeline runs and then analyze a specific selected run.

The selected-run analysis flow supports both failed and non-failed runs without causing a frontend rendering error.

The existing Analyze Again flow remains functional.

### Verification

```text
Python tests: 116 passed in 4.02s
Frontend production build: passed
Git diff --check: no whitespace errors
```

Manual verification included selecting all four currently available runs, analyzing failed and successful runs, switching between selections, refreshing the pipeline overview, and using Analyze Again.

### Git checkpoint

The dashboard work and subsequent history display improvement were committed and pushed.

Latest confirmed commit:

```text
1868d15 Display pipeline details in analysis history
```

---

## 30. Historical checkpoint (2026-11-17) — Analyzer improvements and challenge evaluation

This section records the latest analyzer development work. The changes are currently uncommitted.

### 30.1 Additional diagnostic patterns

Additional patterns were added for Dependency, Authentication, Network, and Build failures.

The additions include wheel/artifact resolution, service principal rejection, identity-provider token issuance, federated identity assertion rejection, route establishment, TCP session closure, DNS SERVFAIL, compiler parsing, linker symbol resolution, and resource generation failures.

### 30.2 Unknown evidence preservation

The analyzer now returns an error evidence line even when no known category matches.

This allows an Unknown result to remain useful for initial troubleshooting.

Current limitation: the selected Unknown evidence is the last severity-2 line, not necessarily the most useful diagnostic line.

### 30.3 False-positive pattern tightening

Three patterns were narrowed after tests demonstrated that broad wording could match successful operations:

```text
dns lookup
    -> returned servfail

closed the tcp session
    -> closed the tcp session before returning

resource generation task terminated
    -> resource generation task terminated with exit code
```

### 30.4 Additional regression tests

The analyzer test file now contains 59 tests.

The new tests cover:

- Unknown error evidence.
- Additional Dependency patterns.
- Additional Authentication patterns.
- Additional Network patterns.
- Additional Build patterns.
- Successful DNS/TCP/resource-generation operations.
- INFO messages containing known failure phrases.
- Correct selection of actual ERROR evidence over unrelated INFO examples.

### 30.5 Additional datasets

Two datasets were added:

```text
datasets/challenge_logs.json
datasets/unseen_logs.json
```

`challenge_logs.json` contains five examples, one per category.

`unseen_logs.json` contains ten examples, two per category.

A new script was added:

```text
test_challenge.py
```

It evaluates the examples in `unseen_logs.json` against the analyzer and prints the expected category, predicted category, matched pattern, and evidence.

### 30.6 Latest evaluation

Full test suite:

```text
136 passed in 5.85s
```

Main evaluation dataset:

```text
54 examples
54 correct
100.00% accuracy
```

All five categories achieved 100% precision, recall, and F1-score on this curated synthetic dataset.

Additional challenge evaluation:

```text
10 examples
10 correct
```

Two examples per category were correctly classified.

The challenge examples were created during development and used to guide rule improvements. They are not an independent holdout set and should not be presented as proof of 100% real-world accuracy.

### 30.7 Current Git state

Latest known state:

```text
Branch: main
Remote: origin/main
Working tree: analyzer changes not yet committed
```

Modified:

```text
app/analyzer.py
tests/test_analyzer.py
```

Untracked:

```text
datasets/challenge_logs.json
datasets/unseen_logs.json
test_challenge.py
```

The updated `PROJECT_STATUS.md` must also be staged.

### 30.8 Next action

Save this updated status document, review the final changes, stage the six intended files, and commit/push the analyzer improvement milestone.

Suggested commit:

```text
Improve analyzer coverage and false-positive handling
```