# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Handoff / Status

**Last updated:** 2026-11-11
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

**Current priority:** Complete React multi-pipeline integration, then validate the complete multi-pipeline flow. Mid-semester report preparation follows.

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
     +------> Selected Run Retrieval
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
```

The backend now supports:

- Retrieving pipeline metadata.
- Retrieving the latest run for each pipeline.
- Retrieving a specific run from a selected pipeline.
- Analyzing a selected failed run.
- Saving analysis results with pipeline identity.
- Returning history with pipeline identity.

The React dashboard has not yet been updated to use the multi-pipeline endpoints.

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
```

Later analyzer and evaluation improvements were also committed.

### Latest confirmed Git checkpoint

```text
Commit: 3749568
Message: Add selected pipeline run analysis
Branch: main
Remote: origin/main
```

The preceding multi-pipeline overview milestone was:

```text
a3f14a8 Add multi-pipeline overview endpoint and tests
```

### Current uncommitted work

The latest `git status` showed:

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
    modified: app/database.py
    modified: app/service.py
    modified: tests/test_database.py
    modified: tests/test_service.py

Untracked files:
    migrations/
```

These changes implement PostgreSQL pipeline identity support.

The current database migration milestone has **not yet been committed**.

`PROJECT_STATUS.md` is being updated as part of this milestone. Check the actual working tree before staging or committing:

```powershell
git status
```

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

Do not assume the working tree contains only the files listed here. Verify first.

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

Do not unnecessarily rewrite the analyzer while working on multi-pipeline support.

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

A new function was added:

```python
def get_pipeline_run(pipeline_id, run_id):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{pipeline_id}/runs/{run_id}"
        f"?api-version=7.1"
    )

    response = requests.get(
        url,
        headers=headers,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return response.json()
```

This retrieves the exact run selected by the user.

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

New functions:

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

### Live latest-run metadata verification — November 11, 2026

The user ran:

```powershell
python -c "from app.azure_devops import get_latest_run; run = get_latest_run(); print(run.get('pipeline'))"
```

Actual response:

```python
{
    'url': 'https://dev.azure.com/anish-devops/.../_apis/pipelines/1?revision=1',
    'id': 1,
    'revision': 1,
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

Two analysis paths exist.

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

### Pipeline identity persistence — completed November 11, 2026

Both analysis paths now save pipeline identity with each history record.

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

The actual latest-run response was also checked against Azure DevOps to confirm the `pipeline` object is present.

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

### Error handling

The endpoints handle relevant failures:

| Condition | HTTP response |
|---|---:|
| Successful request | 200 |
| Azure DevOps timeout on `/pipelines` | 504 |
| Other Azure DevOps request failure on `/pipelines` | 502 |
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
- `GET /analyze/{pipeline_id}/{run_id}`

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

The frontend has not yet been modified to consume the new multi-pipeline or selected-run endpoints.

---

## 14. Current frontend behavior

`frontend/src/App.jsx` currently calls:

```text
http://127.0.0.1:8000/analyze
http://127.0.0.1:8000/history
```

The dashboard includes the pipeline analysis view and a history section backed by FastAPI and PostgreSQL.

The history UI is already implemented.

Current behavior:

```text
User clicks ANALYZE AGAIN
        ↓
loading = true
        ↓
"ANALYZING..."
        ↓
FastAPI request
        ↓
Azure DevOps
        ↓
response
        ↓
success OR failure OR error
```

A previous bug where success responses tried to access `analysis.analysis.category` was fixed by giving success its own conditional branch.

### Planned frontend multi-pipeline behavior

The dashboard should:

1. Retrieve pipeline overview from `/pipelines`.
2. Display pipeline names and latest run statuses.
3. Allow the user to select a failed run.
4. Call `/analyze/{pipeline_id}/{run_id}` for that selection.
5. Display the returned analysis.
6. Continue displaying historical analysis, including pipeline identity.

Keep the initial UI implementation simple. Avoid adding polling or unnecessary dashboard complexity.

---

## 15. Current frontend styling status

The frontend currently has a dark dashboard-style UI.

Important classes include:

```text
.app
.header
.status
.pipeline-card
.pipeline-header
.failure-status
.failure-info
.evidence
.error-card
.loading-card
```

There is old unused starter CSS such as:

```text
.analysis
.analysis-grid
.analysis-card
```

This is not currently a problem because the JSX no longer renders those elements.

Do not spend time polishing/removing this CSS during backend multi-pipeline work unless necessary.

---

## 16. Azure DevOps test pipelines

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

Expected API response:

```json
{
  "status": "Succeeded",
  "message": "Pipeline completed successfully."
}
```

---

## 17. Performance optimization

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
- Remove unused legacy `find_failure_log()` after confirming there are no other callers.
- Review timeout configuration if required.

---

## 18. PostgreSQL and persistence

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

The migration was applied successfully in pgAdmin using a transaction.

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

The database therefore contained at least 53 records after the manual end-to-end verification.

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

Refreshing `/history` showed a new record:

```json
{
  "id": 53,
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

This confirms that the selected-run analysis path successfully saves pipeline identity to PostgreSQL and that the history endpoint returns it.

---

## 19. Current testing and evaluation

### Latest full test result — November 11, 2026

The user ran:

```powershell
pytest
```

Result:

```text
116 passed in 2.09s
```

Latest breakdown:

| Test file | Tests |
|---|---:|
| `test_analyzer.py` | 39 |
| `test_azure_devops.py` | 2 |
| `test_database.py` | 2 |
| `test_dataset.py` | 54 |
| `test_main.py` | 7 |
| `test_service.py` | 12 |
| **Total** | **116** |

All tests passed.

### New database and service tests

`tests/test_database.py` now includes:

- Database resource cleanup when a query fails.
- History retrieval returning pipeline identity fields.

`tests/test_service.py` now includes:

- Successful selected-run analysis saving pipeline ID and name.
- Successful latest-run analysis saving pipeline ID and name.

The service tests check that the database INSERT includes the expected pipeline identity and run information.

The targeted tests were run first:

```powershell
pytest tests/test_database.py tests/test_service.py -v
```

Result:

```text
14 passed in 0.52s
```

The full test suite was then run:

```powershell
pytest
```

Result:

```text
116 passed in 2.09s
```

### Live verification beyond automated tests

The following were also checked manually:

- Actual latest-run response contains `pipeline.id` and `pipeline.name`.
- `/history` returns pipeline identity for existing records.
- `/analyze/1/8` returns HTTP 200 against the real Azure DevOps project.
- A new analysis is inserted into PostgreSQL with the expected pipeline identity.
- `/history` returns that newly inserted record.

### Evaluation dataset

Latest evaluation:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%
```

The evaluation script reports:

- Overall accuracy.
- Category-wise accuracy.
- Precision.
- Recall.
- F1-score.
- Macro-average metrics.

Important qualification:

- The 100% result applies only to the current 54 curated synthetic examples.
- These are controlled test cases, not a representative sample of real enterprise pipeline logs.
- Do not present this result as 100% real-world accuracy.

---

## 20. Planned enterprise-like pipeline

For the official demonstration, the current small test pipeline should eventually be replaced or supplemented by a more realistic pipeline.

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

## 21. Important backlog / future improvements

These are intentionally postponed.

### Analyzer

- Reduce false positives further.
- Support more failure patterns.
- Improve classification logic based on evaluation findings.
- Eventually add more intelligent analysis.
- Consider handling multiple failure indicators more intelligently.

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

- Display multiple pipelines and their latest run statuses.
- Allow selection of a failed pipeline/run for analysis.
- Call the new selected-run endpoint.
- Display pipeline identity in history.
- Make previous analyses easy to inspect.
- Add a Retry action for API errors if still useful.
- Improve success UI if needed.
- Add more polished failure-category presentation if useful.
- Possibly add pipeline/stage visualization.

### Pipeline

- Build a realistic multi-stage pipeline.
- Add realistic failure scenarios.
- Capture richer logs.
- Create at least one additional Azure DevOps pipeline to validate actual multi-pipeline behavior.

### Project quality

- Continue adding tests around service/database behavior.
- Improve error handling where needed.
- Improve configuration management.
- Keep secrets out of Git.
- Add documentation only where it supports implementation.

---

## 22. Current project status summary

```text
[✓] Python environment
[✓] Git / GitHub repository
[✓] Docker environment
[✓] Node/npm
[✓] Basic Python analyzer and analyzer tests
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
[✓] Full test suite: 116 passed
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
[✓] All 52 historical records preserved and associated with pipeline 1
[✓] Latest-run analysis saves pipeline identity
[✓] Selected-run analysis saves pipeline identity
[✓] History endpoint returns pipeline identity
[✓] Database and service tests for pipeline identity
[✓] Live API response confirms pipeline metadata
[✓] Fresh selected-run analysis inserted into PostgreSQL
[ ] Update and commit current PROJECT_STATUS.md
[ ] Commit and push database pipeline identity milestone
[ ] React multi-pipeline dashboard
[ ] End-to-end multi-pipeline UI validation
[ ] Create and test an additional Azure DevOps pipeline
[ ] Enterprise-like multi-stage demo pipeline
[ ] Mid-semester report preparation
```

---

## 23. Historical checkpoint (2026-10-20)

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

## 24. User preferences for this project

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

---

## 25. Historical checkpoint (2026-11-08)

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

## 26. Historical project update (2026-11-10)

This section records the state before the PostgreSQL pipeline identity migration. Sections 18, 19, and 22 above contain the authoritative current state.

### 26.1 Evaluation framework

The evaluation dataset contained 54 curated examples.

Reported result:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%
```

The result applies only to the curated synthetic dataset, not real-world enterprise logs.

### 26.2 Multi-pipeline overview backend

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

### 26.3 Dynamic pipeline ID support

The original retrieval functions used a fixed pipeline ID.

They now accept a dynamic pipeline ID while retaining backwards compatibility:

```python
def get_latest_run(pipeline_id=PIPELINE_ID):
```

```python
def get_run_logs(run_id, pipeline_id=PIPELINE_ID):
```

### 26.4 Specific run retrieval

A new function was added:

```python
get_pipeline_run(pipeline_id, run_id)
```

It calls the Azure DevOps Pipelines API for the exact selected run.

### 26.5 Selected-run analysis service

A new function was added:

```python
analyze_selected_run(pipeline_id, run_id)
```

It retrieves the selected run, checks whether it failed, obtains its failed task log, analyzes it, and saves the result.

### 26.6 New selected-run API endpoint

Added:

```text
GET /analyze/{pipeline_id}/{run_id}
```

Example:

```text
GET /analyze/1/8
```

The endpoint was manually verified against the real Azure DevOps project.

### 26.7 Selected-run automated test coverage

Tests were added for selected-run retrieval, early exits, error handling, ID forwarding, analysis, and mocked database insertion.

### 26.8 Git checkpoint at that time

Latest confirmed pushed commit at the time:

```text
a3f14a8 Add multi-pipeline overview endpoint and tests
```

The selected-run analysis changes were subsequently committed as:

```text
3749568 Add selected pipeline run analysis
```

---

## 27. Current milestone and next development stages

The selected-run backend milestone is complete and committed.

The PostgreSQL multi-pipeline identity milestone has now been implemented and verified, but its code and migration documentation still need to be committed.

### Immediate next steps

1. Review the updated `PROJECT_STATUS.md`.
2. Save it in the project directory.
3. Run `git status`.
4. Stage the database changes, tests, migration script, and status document.
5. Review the staged changes.
6. Commit and push the database milestone.

Suggested commit message:

```text
Add multi-pipeline database support
```

The full test suite has already passed with 116 tests. It should be run again before committing if any additional code or documentation changes are made.

### Following development stages

1. **React multi-pipeline dashboard**
   - Retrieve `/pipelines`.
   - Display pipeline names and latest run statuses.
   - Allow selection of a pipeline and run.
   - Call `/analyze/{pipeline_id}/{run_id}`.
   - Display the selected analysis.
   - Include pipeline identity in history.

2. **End-to-end multi-pipeline validation**
   - Test the existing pipeline.
   - Create at least one additional Azure DevOps pipeline.
   - Test different failure categories.
   - Test successful and in-progress runs.
   - Test pipelines without runs.
   - Verify database history for multiple pipeline IDs.
   - Validate error handling and pagination.

3. **Enterprise-like demonstration pipeline**
   - Add realistic multi-stage build, dependency, Docker, and deployment steps.
   - Introduce controlled failure scenarios.

4. **Mid-semester report preparation**
   - Document architecture, methodology, implementation, evaluation, limitations, screenshots, and future work.
   - Preserve evidence of tests and real API verification.

---

## 28. How to continue this project in a new ChatGPT conversation

If the original project chat becomes unavailable, upload or paste this file and say:

> "This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline Failure Analyzer. Continue from the exact current checkpoint. I am learning Python and PostgreSQL, so explain things incrementally. Do not compare Python to Java/C++. Don't restart completed work."

Current checkpoint:

```text
Evaluation dataset: 54 examples
    |
    v
Evaluation metrics implemented
    |
    v
116 automated tests passing
    |
    v
Multi-pipeline overview backend implemented
    |
    v
Selected pipeline/run analysis implemented and committed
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
Live API and database insertion verified
    |
    v
NEXT: update status file, commit and push database milestone
    |
    v
Then implement React multi-pipeline dashboard
    |
    v
Then validate with multiple real Azure DevOps pipelines
```

Do not recreate completed integrations, the existing `/pipelines` endpoint, selected-run endpoint, database persistence, history API, or React history UI.

---

## 29. How to work with the user

- Continue from the latest checkpoint rather than assuming older sections describe the current implementation.
- Check `git status` before staging or committing.
- Inspect actual code before suggesting changes.
- Explain one small step at a time.
- Let the user type and understand code.
- Do not make unnecessary changes just to improve code style.
- Keep database and frontend work separate until the current backend stage is committed.
- Do not ask for or expose the Azure DevOps PAT.
- Run relevant tests after code changes and the full test suite before committing.
- Preserve this document's historical detail when updating it in future sessions.
- Prioritize development over detailed viva preparation until closer to the December report/presentation period.
