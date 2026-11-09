# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Handoff / Status

**Last updated:** 2026-11-09  
**Owner:** Anish Singh  
**Project path:** `D:\Pipeline-Failure-Analyzer`  
**GitHub:**  
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

------------------------------------------------------------------------

## 1. Purpose of this file

This file is a handoff/context document for continuing the **Azure DevOps Pipeline Failure Analyzer** project in a new ChatGPT conversation if the original project chat becomes unavailable, paused, or limited.

When continuing from this file:

- Do not restart the project from scratch.
- Preserve the current architecture and working functionality unless a deliberate change is discussed.
- Explain new concepts incrementally.
- The user is learning Python and PostgreSQL from a beginner level.
- The user prefers practical, direct explanations and wants to understand the code rather than blindly copy/paste it.
- For Python explanations, **do not compare Python to Java or C++**. The user explicitly finds those comparisons overwhelming.
- Do not unnecessarily polish/restructure working code when the current task is a new feature.
- Keep postponed improvements as backlog items rather than derailing the current milestone.

------------------------------------------------------------------------

## 2. Project / academic context

The project is being developed as the user's Wipro BITS WILP / MTech dissertation project.

### Chosen topic

**Azure DevOps Pipeline Failure Analyzer**

Original motivation:

> Avoid manually reading large Azure DevOps pipeline logs and identify the likely cause of a pipeline failure automatically.

The project is intended to be a genuine development project, not just documentation.

The user wants:

- Azure DevOps integration
- Python/FastAPI backend
- Rule-based failure analysis as a baseline
- React frontend
- PostgreSQL database
- Historical analysis storage
- Later, a more intelligent analysis layer
- Realistic / enterprise-like Azure DevOps pipeline logs for the official demonstration
- A project simple enough that the user can understand and defend every component in a viva

The user does **not** want an unnecessarily high-end AI system.

------------------------------------------------------------------------

## 3. Academic requirements learned so far

The BITS dissertation documents reviewed during September 2026 indicate:

- The outline must define the problem, purpose/outcome, methodology, literature review/background, benefits, and a detailed 16-week plan.
- The 16-week plan should contain identifiable activities, durations, and tangible deliverables.
- The mid-semester evaluation occurs after approximately 8 weeks.
- The final evaluation occurs after approximately 16 weeks.
- Supervisor interaction, presentation, viva, report quality, technical content, creative/rational thinking, and ability to discuss alternatives/benefits/limitations matter.
- The project should therefore produce measurable technical evidence as development progresses.

There was an administrative inconsistency in the supplied BITS instructions concerning the number of examiners:

- Immediate outline instructions mentioned **1 Wipro supervisor + 1 Wipro examiner**.
- Other mid/final instructions referred to **two examiners**.

This did **not** change the technical project roadmap.

------------------------------------------------------------------------

## 4. Current high-level architecture

Current architecture:

```text
Azure DevOps
     |
     v
Pipeline Run
     |
     v
Azure DevOps REST API
     |
     v
Python / FastAPI Backend
     |
     v
Log Analyzer
     |
     v
React Frontend
```

Target architecture after PostgreSQL:

```text
Azure DevOps
     |
     v
FastAPI
     |
     v
Analyzer
     |
     +------> PostgreSQL
     |          |
     |          v
     |       History
     |
     v
React Dashboard
```

The multi-pipeline extension is now being developed. The intended dashboard will show multiple pipelines and their latest run information, with detailed analysis performed only when a user selects a particular failed run.

------------------------------------------------------------------------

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

------------------------------------------------------------------------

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

Important historical commits:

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

Later evaluation and analyzer improvements were also committed.

Latest confirmed pushed commit before the current multi-pipeline work:

```text
42c66dc Expand evaluation dataset and add classification metrics
```

The current multi-pipeline overview changes have not yet been committed.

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

Windows Git has previously produced harmless LF/CRLF warnings for some frontend files.

------------------------------------------------------------------------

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

The project is currently connected to Azure DevOps through REST API calls.

The current PAT is stored in the terminal environment and has **not** been pasted into ChatGPT.

Current environment variable:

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

The current PAT was created with Build read-only scope. The latest known expiry is January 19, 2027.

------------------------------------------------------------------------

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

Important concepts already explained to the user:

- `f":{pat}"` creates a string like `:PAT`.
- Azure DevOps uses the PAT as the password portion of Basic Authentication.
- `.encode()` converts the string into bytes.
- `base64.b64encode()` encodes those bytes using Base64.
- `.decode()` converts the encoded bytes back into a string.
- `headers` is a Python dictionary containing the HTTP Authorization header.
- `requests.get(url, headers=headers)` sends that header.
- Base64 is **encoding, not encryption**.

Supervisor-level explanation:

> We're authenticating to Azure DevOps using a Personal Access Token. We take the PAT from the environment variable, prepend a colon because Azure DevOps uses the PAT as the password portion of Basic Authentication, encode the resulting `:PAT` string using Base64, and then send it in the HTTP Authorization header with the Basic authentication scheme.

------------------------------------------------------------------------

## 9. Current Python analyzer

### `app/analyzer.py`

The analyzer is intentionally a **rule-based baseline**.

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

Regression tests cover TypeScript and npm examples where a concrete diagnostic should win over a generic build summary.

This remains a deliberately simple heuristic, not general semantic understanding of logs.

The user understands the following Python concepts:

- `splitlines()`
- Dictionaries
- Nested loops
- `.lower()`
- Substring matching with `in`
- `return`
- `None`
- Function parameters and return values

Do not unnecessarily rewrite the analyzer while working on multi-pipeline support.

------------------------------------------------------------------------

## 10. Azure DevOps integration

### `app/azure_devops.py`

The original Azure DevOps integration includes:

- `get_latest_run()` — retrieves the latest run for the original fixed pipeline ID `1`.
- `get_run_logs(run_id)` — retrieves log metadata for the run.
- `get_run_timeline(build_id)` — calls the Azure DevOps Build Timeline API and returns timeline records.
- `get_failed_task_log(timeline)` — finds a failed task and returns its log ID.
- `get_log_content(log)` — obtains a signed content URL and downloads the log text.
- `get_failed_task_content(timeline, logs)` — matches the failed task's log ID to the returned log metadata and downloads that log.
- `find_failure_log(logs)` — old sequential-search implementation retained temporarily as a reference; the current service does not call it.

### Timeline-based log retrieval optimization (completed 2026-10-20)

Previously, `find_failure_log()` downloaded logs one by one until it found one containing `##[error]`. Each log needed two HTTP requests: one to get signed-content metadata and another to download the log. This led to roughly 21.29 seconds for one observed failed run.

The current flow uses the timeline to identify the failed task first. In the test run, the timeline identified the task `Simulate authentication failure`, with `result: failed`, `errorCount: 1`, and log ID `7`. The service then downloads that log only.

Observed comparison (timings vary with network/API response time):

```text
Before: 21.29 seconds
After:   3.36 seconds
Improvement: approximately 84% less elapsed time (about 6.3x faster)
```

The user tested the frontend again and confirmed the analysis completed in about 3 seconds, showing the Authentication category and the correct evidence line:

```text
2026-09-25T10:12:12.8136806Z ERROR: Authentication failed while accessing the deployment service.
```

The timeline-based flow is working and committed.

The old `find_failure_log()` function is currently unused by the service and can be removed later after confirming it is not used elsewhere.

Concurrency was tried and reverted because it was slower in the observed test. Check for an unused `ThreadPoolExecutor` import in `app/azure_devops.py` and remove it if it is still present.

### Multi-pipeline retrieval (started 2026-11-09)

New functions have now been added:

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

The function retrieves pipeline definitions, requests their latest build information, and handles pagination through the `x-ms-continuationtoken` response header.

The function continues requesting pages until no continuation token is returned.

`format_pipeline_data()` converts the raw Azure DevOps response into a smaller structure:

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

If a pipeline has no runs, its `latest_run` value is `null`.

If a run is in progress and has no result yet, its result is `null`.

Important distinction:

- `status` describes the execution state, such as `completed` or `inProgress`.
- `result` describes the outcome, such as `succeeded`, `failed`, `canceled`, or `partiallySucceeded`.

The real Azure DevOps project currently contains only one pipeline, so real multi-page retrieval has not yet been observed. Pagination is covered by a mocked automated test.

------------------------------------------------------------------------

## 11. Current service layer

### `app/service.py`

The existing failed-run flow in `analyze_latest_run()`:

1. Get the latest run with `get_latest_run()`.
2. If the run did not fail, return the successful-run response without downloading logs.
3. For a failed run, fetch its timeline with `get_run_timeline(run["id"])`.
4. Fetch the log metadata list with `get_run_logs(run["id"])`.
5. Call `get_failed_task_content(timeline, logs)` to retrieve only the log associated with the first failed task.
6. Pass the retrieved log text to `analyze_log()`.
7. Save the analysis to PostgreSQL table `pipeline_runs`.
8. Return the run details and analysis to the frontend.

Temporary `time.perf_counter()` instrumentation and timing prints have been removed from both `app/service.py` and `app/azure_devops.py`.

The working optimization should not be replaced with the old `find_failure_log(logs)` call; doing so would download logs sequentially again and undo the performance improvement.

The user has confirmed that the frontend still displays the correct Authentication category and evidence after this change.

### New pipeline overview service (2026-11-09)

A new function was added:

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

The existing `analyze_latest_run()` function remains unchanged.

The pipeline overview service currently retrieves metadata only. It does not download logs, analyze failures, or write to PostgreSQL.

Dynamic analysis of a selected pipeline/run is a later development stage.

------------------------------------------------------------------------

## 12. Current FastAPI backend

### `app/main.py`

The backend uses FastAPI and CORS configuration for the React frontend.

Existing endpoints:

```text
GET /
GET /analyze
GET /history
```

A new endpoint was added on 2026-11-09:

```text
GET /pipelines
```

It calls:

```python
get_pipeline_overview()
```

The new endpoint handles Azure DevOps request failures:

| Condition | HTTP response |
|---|---:|
| Successful retrieval | 200 |
| Azure DevOps request timeout | 504 |
| Other Azure DevOps request failure | 502 |

The existing `/analyze` and `/history` endpoints remain in place.

Database errors on the existing database-backed endpoints return HTTP 503 with the message:

```text
Database is currently unavailable. Please try again later.
```

Run the backend with:

```powershell
uvicorn app.main:app --reload
```

FastAPI's automatically generated Swagger UI is available at:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows endpoints to be inspected and tested through a browser without manually constructing HTTP requests.

The `/pipelines` endpoint was manually tested through Swagger UI on November 9, 2026. It returned HTTP 200 and the expected pipeline metadata.

------------------------------------------------------------------------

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

### `frontend/src/main.jsx`

```jsx
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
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

------------------------------------------------------------------------

## 14. Current frontend behavior

`frontend/src/App.jsx` currently has these states:

1. Loading
2. Error
3. Success
4. Failure / waiting

The application calls:

```text
http://127.0.0.1:8000/analyze
http://127.0.0.1:8000/history
```

The dashboard includes the pipeline analysis view and a history section backed by the FastAPI `/history` endpoint and PostgreSQL.

The history UI has already been implemented and committed; it is not a pending task.

The user specifically liked the loading state replacing the result area while Azure DevOps is being queried.

Current intended behavior:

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

A previous bug occurred where the success response caused the failure UI to access:

```text
analysis.analysis.category
```

even though successful responses do not have `analysis`.

That was fixed by giving success its own conditional branch.

Current failure UI has successfully displayed:

```text
LATEST PIPELINE
20260925.2
Failed

FAILURE CATEGORY
AUTHENTICATION
authentication failed

EVIDENCE
2026-09-25T10:12:12.8136806Z ERROR: Authentication failed while accessing the deployment service.

ANALYZE AGAIN
```

------------------------------------------------------------------------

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

**Do not spend time polishing/removing this CSS during backend multi-pipeline work unless necessary.**

Success styling was intentionally deferred.

------------------------------------------------------------------------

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

The analyzer correctly classified it as:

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

The analyzer correctly classified it as:

```text
Network
```

### Successful pipeline

```yaml
- script: |
    echo "Pipeline completed successfully."
  displayName: 'Simulate successful pipeline'
```

The API returned:

```json
{
  "status": "Succeeded",
  "message": "Pipeline completed successfully."
}
```

------------------------------------------------------------------------

## 17. Performance optimization (completed 2026-10-20)

The initial failure-analysis path took about 21.29 seconds in one measured run because it downloaded several logs sequentially. Each log required two HTTP requests to retrieve its content.

The user inspected Azure DevOps timeline records and confirmed that the timeline identifies failed tasks, including their log IDs. The service was updated to use this timeline and retrieve only the log for the first failed task.

Observed result:

```text
Before optimization: 21.29 seconds
After optimization:   3.36 seconds
After cleanup test:   about 3 seconds
```

This is an observed improvement of approximately 84% for that test, not a guaranteed fixed runtime. Azure DevOps/network response times vary.

The correct Authentication classification and evidence were verified in the frontend after the optimization and after temporary timing/debug prints were removed.

The following are still possible future improvements, not required for the immediate multi-pipeline stage:

- Handle multiple failed tasks and unusual/missing timeline log fields.
- Remove unused legacy `find_failure_log()` once no other caller needs it.
- Review whether the current request timeout configuration needs further refinement.

------------------------------------------------------------------------

## 18. PostgreSQL and persistence (implemented)

PostgreSQL 18 is installed and pgAdmin 4 works. The server instance is named `ps18`; the project database is `pipeline_analyzer`.

The project uses the `pipeline_runs` table to store failed-run analysis results.

The current schema contains:

```text
id
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The current insert uses these analysis fields:

```text
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The FastAPI service connects through `app/database.py`, saves a failed run's analysis, commits the transaction, and closes the cursor and connection. The history retrieval code returns stored records ordered with the newest analysis first.

The current API includes `GET /history`, and the React dashboard displays the stored history. These are completed features, not pending tasks.

### Future database change for multiple pipelines

The current database schema does not yet identify which pipeline produced each analysis.

When the dynamic multi-pipeline analysis stage is ready, the database will need additional pipeline identification fields, such as:

```text
pipeline_id
pipeline_name
```

Existing historical records must be preserved and associated with the original pipeline:

```text
pipeline_id = 1
pipeline_name = Pipeline-Failure-Analyzer
```

No database migration has been performed for this feature yet.

**Do not modify the database until the dynamic selected-pipeline backend stage is ready.**

The user is new to PostgreSQL and benefits from short explanations of SQL/database concepts when new changes require them. Do not re-teach or rebuild the database from scratch.

------------------------------------------------------------------------

## 19. Current testing and verification

The project has a growing automated test suite covering:

- Analyzer pattern matching and evidence selection.
- Analyzer severity and diagnostic specificity.
- Regression scenarios involving Docker, npm, TypeScript, and mixed log messages.
- Dataset evaluation.
- Database behavior.
- Service behavior.
- API responses and error handling.
- Pipeline overview formatting.
- Azure DevOps pagination.

Latest full test result reported by the user on November 9, 2026:

```text
pytest

106 passed in 1.57s
```

Breakdown:

| Test file | Tests |
|---|---:|
| `test_analyzer.py` | 39 |
| `test_azure_devops.py` | 1 |
| `test_database.py` | 1 |
| `test_dataset.py` | 54 |
| `test_main.py` | 5 |
| `test_service.py` | 6 |
| **Total** | **106** |

### Evaluation dataset

Latest evaluation dataset result reported on November 9, 2026:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%
```

The evaluation script also reports category-wise precision, recall, F1-score, and macro-average metrics.

Important evaluation qualification:

- The 100% result applies only to the current 54 curated synthetic examples.
- These examples are controlled test cases, not a representative sample of real enterprise pipeline logs.
- Do not present the result as 100% real-world accuracy.

------------------------------------------------------------------------

## 20. Planned enterprise-like pipeline

For the official demonstration, the current tiny test pipeline should eventually be replaced or supplemented by a more realistic pipeline.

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

Possible deliberately generated failure categories:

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

------------------------------------------------------------------------

## 21. Important backlog / future improvements

These are intentionally postponed.

### Analyzer

- Reduce false positives further.
- Support more failure patterns.
- Improve classification logic based on evaluation findings.
- Eventually add more intelligent analysis.
- Consider handling multiple failure indicators more intelligently.

### Azure DevOps integration

- Extend the existing functions to accept a dynamic `pipeline_id`.
- Retrieve and analyze a selected `run_id`.
- Handle multiple failed tasks and unusual/missing timeline log fields robustly.
- Potentially retrieve richer structured run/stage information.
- Validate pagination against a project containing more than one page of pipeline definitions.
- Continue improving API error handling where necessary.

### Database

- Add `pipeline_id` and `pipeline_name` to analysis history.
- Preserve and migrate existing records.
- Add history filters/search if useful.
- Track recurring failure patterns across historical analyses.

### React

- Display multiple pipelines and their latest run statuses.
- Allow selection of a failed pipeline/run for analysis.
- Make previous analyses easy to inspect.
- Define sensible behavior for re-analyzing an already analyzed run to avoid confusing duplicate history entries.
- Add a Retry button/action for API errors if still useful.
- Improve success UI if needed.
- Add more polished failure-category presentation if useful.
- Possibly add pipeline/stage visualization.
- Defer cosmetic polish unless it supports a feature or demo.

### Pipeline

- Build a realistic multi-stage pipeline.
- Add realistic failure scenarios.
- Capture richer logs.

### Project quality

- Continue adding tests around service/database behavior.
- Improve error handling where needed.
- Improve configuration management.
- Keep secrets out of Git.
- Add documentation only where it supports the implementation.

------------------------------------------------------------------------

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
[✓] Performance reduced from ~21.29 sec to ~3.36 sec in the observed test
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
[✓] Full test suite: 106 passed
[✓] Azure DevOps pipeline definitions retrieval
[✓] Pipeline metadata formatting
[✓] Pipeline overview service
[✓] GET /pipelines endpoint
[✓] Pagination support and mocked pagination test
[✓] Swagger UI verification of /pipelines
[ ] Update and commit current PROJECT_STATUS.md
[ ] Commit and push multi-pipeline overview backend
[ ] Dynamic selected pipeline/run analysis
[ ] Database migration for pipeline identification
[ ] React multi-pipeline dashboard
[ ] End-to-end multi-pipeline validation
[ ] Enterprise-like multi-stage demo pipeline
[ ] Mid-semester report preparation
```

------------------------------------------------------------------------

## 23. Historical checkpoint (2026-10-20)

This section is retained as project history. Its next-step instructions were superseded by later development.

At that point, PostgreSQL persistence and the history UI were working, and the timeline-based failed-task log retrieval optimization had been completed.

The latest commit at that historical checkpoint was:

```text
Commit: a8f90de
Message: Optimize pipeline failure log retrieval
Branch: main
Remote: origin/main
Status: up to date with origin/main; working tree clean
```

The next proposed task at that time was to implement a frontend Retry action for API errors. That task was not the next priority after subsequent analyzer evaluation and multi-pipeline planning.

------------------------------------------------------------------------

## 24. User preferences for this project

- Warm, buddy-like tone is good.
- Be direct when something is unnecessary.
- Avoid corporate jargon.
- Avoid exaggerated praise.
- Explain technical concepts in simple language.
- The user is comfortable being told when something is a bad idea.
- The user wants to understand what each piece of code does.
- The user often wants to type code manually instead of blindly copying it.
- Re-explain concepts when needed; forgetting details between sessions is normal.
- **Python explanations only. No Java/C++ comparisons.**
- PostgreSQL is new to the user, so start from fundamentals when introducing new database concepts.
- Avoid dumping a huge implementation all at once.
- Keep the current task focused.
- If a polish/refactor idea is not necessary for the current milestone, put it on the backlog and continue.
- Do not assume a rigid daily schedule or push ahead when the user wants to pause.
- Preserve the full project history in this status file. The user prefers a detailed handoff document rather than a heavily shortened summary.

------------------------------------------------------------------------

## 25. Current project update (2026-11-08)

> This section is retained as the November 8 checkpoint. Section 26 supersedes it wherever the project state or roadmap has changed.

### Current implementation status

The project had progressed substantially since the October 20 checkpoint.

The working baseline included:

- Azure DevOps integration using the `AZDO_PAT` environment variable.
- Timeline-based failed-task log retrieval, avoiding the older sequential scan of every log.
- FastAPI backend, React dashboard, PostgreSQL persistence, and history UI.
- Backend handling for Azure DevOps timeouts/request failures and database errors, with transaction rollback and resource cleanup.
- Analyzer categories: `Dependency`, `Authentication`, `Network`, `Build`, and `Unknown`.
- Rule-based analyzer that returns a likely category, matched pattern, and evidence line for recognized failures.
- Analyzer handling for severity levels, informational/warning lines, specific diagnostics versus generic build summaries, and multiple failure indicators according to the current test-covered rules.
- Expanded synthetic test coverage for Docker and npm failure scenarios.
- A separate curated evaluation dataset and `evaluate_dataset.py` script.

### Evaluation results as of November 8

```text
Total examples: 34
Correct predictions: 34
Incorrect predictions: 0
Accuracy: 100.00%
```

The 34-example dataset at that point contained:

| Category | Correct / Total |
|---|---:|
| Dependency | 6 / 6 |
| Authentication | 7 / 7 |
| Network | 7 / 7 |
| Build | 6 / 6 |
| Unknown | 8 / 8 |

Important qualification:

- The 100% result applied only to the 34 curated examples available at that time.
- These were controlled/synthetic examples, not a representative sample of real enterprise pipeline logs.
- The dataset was subsequently expanded to 54 examples on November 9.

### Analyzer selection logic update

The analyzer previously selected a match using severity, line position, then keyword length. A regression case showed that a later generic line such as `Compilation failed.` could override a more useful TypeScript compiler diagnostic.

The selection priority was updated to:

```text
(severity, diagnostic_score, line_number, keyword_length)
```

The current `generic_summaries` list contains:

```python
generic_summaries = [
    "build failed",
    "compilation failed",
]
```

Specific diagnostic matches are preferred over these generic summaries when severity is equal.

Regression tests cover TypeScript and npm examples where a concrete diagnostic should win over a generic build summary.

This remains a deliberately simple heuristic, not general semantic understanding of logs.

### Recent test scenario additions

Docker scenarios include:

- Missing file in Docker build context (`Build`).
- Docker registry authentication failures (`Authentication`).
- Registry DNS resolution failures (`Network`).
- Docker daemon connection failures (`Network` under the current broad category design).
- Image push permission denied (`Authentication`).
- Missing Python dependency during Docker build (`Dependency`).
- Invalid Dockerfile instruction (`Build`).

npm/TypeScript scenarios include:

- Dependency tree resolution failure (`Dependency`).
- Missing npm build script (`Build`).
- npm registry 401 response (`Authentication`).
- npm registry `ECONNREFUSED` (`Network`).
- Unavailable package version (`Dependency`).
- TypeScript compiler diagnostic followed by a generic compilation summary (`Build`, with the concrete diagnostic selected).

Additional analyzer tests cover informational/warning lines, genuine errors followed by recovery messages, multiple error categories, and error-versus-warning severity.

The analyzer currently preserves genuine failure evidence even if a later log line says a retry succeeded; it does not determine whether the overall pipeline eventually recovered or succeeded. That distinction remains a possible future capability.

### Git checkpoint as of November 8

The latest previously confirmed pushed commit at that point was:

```text
d174073 Improve analyzer and add dataset evaluation
```

The November 8 Docker/npm scenario additions, analyzer selection-priority change, and additional regression tests were made after that checkpoint.

These were subsequently incorporated into later commits. The latest confirmed pushed commit is now `42c66dc`, recorded in Section 6 and Section 26.

------------------------------------------------------------------------

## 26. Current project update (2026-11-09)

> This section supersedes the November 8 checkpoint and earlier roadmap notes wherever they conflict. Previous sections are retained as development history.

### 26.1 Evaluation framework completed

The evaluation dataset and evaluation script were expanded.

Current evaluation dataset:

```text
Total examples: 54
Correct predictions: 54
Incorrect predictions: 0
Accuracy: 100.00%
```

The evaluation script now reports:

- Overall accuracy
- Category-wise accuracy
- Precision
- Recall
- F1-score
- Macro-average metrics

The dataset contains curated examples for the five current categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

Important qualification: the 100% result applies only to these 54 curated synthetic examples. It must not be presented as 100% accuracy on real-world enterprise pipeline logs.

### 26.2 Latest Git checkpoint before multi-pipeline work

The latest confirmed pushed commit is:

```text
Commit: 42c66dc
Message: Expand evaluation dataset and add classification metrics
Branch: main
Remote: origin/main
```

This commit included the expanded evaluation dataset and classification metrics.

The working tree was clean immediately after this commit.

### 26.3 Multiple-pipeline support — first backend stage implemented

The project has now started moving from a fixed single-pipeline design towards a multi-pipeline dashboard.

The agreed design is:

1. Retrieve the available pipelines in the configured Azure DevOps project.
2. Retrieve lightweight information about each pipeline's latest run.
3. Display pipeline names and run statuses on the future dashboard.
4. Allow the user to select a failed pipeline/run for detailed analysis.
5. Retrieve logs and perform analysis only for the selected run.

The application will not download logs for every pipeline just to display their statuses.

The initial implementation will use manual refresh rather than continuous polling. No additional paid service is required.

### 26.4 Azure DevOps pipeline retrieval

New functions were added to `app/azure_devops.py`:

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

The function:

- Retrieves pipeline definitions.
- Requests the latest build information.
- Uses `$top=100` for the page size.
- Checks the `x-ms-continuationtoken` response header.
- Requests additional pages when a continuation token is returned.
- Combines the pipeline definitions from all retrieved pages.

Pagination has been implemented, but the real Azure DevOps project currently contains only one pipeline. Multi-page behavior has therefore been verified using mocked responses rather than a real second page.

`format_pipeline_data()` converts the raw Azure DevOps response into a smaller structure for the backend/frontend.

Example response:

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

A pipeline without any runs returns:

```json
{
  "pipeline_id": 2,
  "pipeline_name": "Empty-Test-Pipeline",
  "latest_run": null
}
```

The distinction between run status and result is important:

- `status` describes the execution state, such as `completed` or `inProgress`.
- `result` describes the outcome, such as `succeeded`, `failed`, `canceled`, or `partiallySucceeded`.

An in-progress run may not have a result yet.

### 26.5 Service layer update

In `app/service.py`, a new wrapper was added:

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

The existing `analyze_latest_run()` implementation remains unchanged.

The pipeline overview service currently retrieves metadata only. It does not download logs, analyze failures, or write to PostgreSQL.

Dynamic analysis of a selected pipeline/run is a later development stage.

### 26.6 New FastAPI endpoint

In `app/main.py`, a new endpoint was added:

```text
GET /pipelines
```

It calls:

```python
get_pipeline_overview()
```

The endpoint also handles Azure DevOps request errors:

| Condition | HTTP response |
|---|---:|
| Successful retrieval | 200 |
| Azure DevOps request timeout | 504 |
| Other Azure DevOps request failure | 502 |

The existing `/analyze` and `/history` endpoints remain in place.

The endpoint was manually tested through FastAPI's Swagger UI:

```text
http://127.0.0.1:8000/docs
```

The `/pipelines` endpoint returned HTTP 200 and the expected pipeline metadata.

Swagger UI is FastAPI's automatically generated interactive API documentation. It allows endpoints to be inspected and tested from a browser without manually constructing HTTP requests.

### 26.7 Automated tests added

Three test files were extended or created.

`tests/test_service.py`

Two new tests:

- `test_format_pipeline_data`
- `test_get_pipeline_overview`

These cover multiple pipelines, pipelines without runs, in-progress runs, and the service wrapper.

`tests/test_main.py`

Three new tests:

- `test_pipelines_returns_200`
- `test_pipelines_returns_504_when_azure_devops_times_out`
- `test_pipelines_returns_502_when_azure_devops_request_fails`

These verify the endpoint's response and error handling.

`tests/test_azure_devops.py`

A new test file was created containing:

- `test_get_all_pipelines_handles_pagination`

This simulates two API pages and verifies that the continuation token is included in the second request and all pipeline definitions are collected.

The tests use mocked responses, so they do not depend on live Azure DevOps calls or the PAT.

### 26.8 Latest verified test results

As reported by the user on November 9, 2026:

```text
pytest

106 passed in 1.57s
```

Test breakdown:

| Test file | Tests passed |
|---|---:|
| `test_analyzer.py` | 39 |
| `test_azure_devops.py` | 1 |
| `test_database.py` | 1 |
| `test_dataset.py` | 54 |
| `test_main.py` | 5 |
| `test_service.py` | 6 |
| **Total** | **106** |

No existing tests failed after introducing the pipeline overview functionality.

### 26.9 Current Git working-tree state

The multi-pipeline backend changes have not yet been committed.

Last reported `git status`:

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
    modified: app/azure_devops.py
    modified: app/main.py
    modified: app/service.py
    modified: tests/test_main.py
    modified: tests/test_service.py

Untracked files:
    tests/test_azure_devops.py
```

`git diff --stat` reported:

```text
app/azure_devops.py   | 61 ++++++++++++++++++++++++++++++++++++++-
app/main.py           | 20 ++++++++++++-
app/service.py        |  9 +++++-
tests/test_main.py    | 42 ++++++++++++++++++++++++++-
tests/test_service.py | 80 ++++++++++++++++++++++++++++++++++++++++++++++++++-
5 files changed, 207 insertions(+), 5 deletions(-)
```

The untracked `tests/test_azure_devops.py` file is not included in `git diff --stat` until it is staged.

`PROJECT_STATUS.md` is being updated for this milestone. It has not yet been committed.

### 26.10 Current architecture and scope boundaries

Completed in this milestone:

```text
Azure DevOps pipeline definitions
        |
        v
get_all_pipelines()
        |
        v
format_pipeline_data()
        |
        v
get_pipeline_overview()
        |
        v
GET /pipelines
        |
        v
Pipeline metadata JSON
```

Not yet implemented:

- Selecting a pipeline from the frontend.
- Selecting a specific run.
- Passing a dynamic `pipeline_id` and `run_id` through the analysis service.
- Dynamic Azure DevOps timeline and log retrieval.
- Database changes to associate historical records with pipeline IDs and names.
- React dashboard changes for displaying multiple pipelines.

**Important:** The database and frontend have deliberately not been modified during this first backend stage.

### 26.11 Updated roadmap

The next stages are:

1. **Complete and commit the pipeline overview backend.** Review the changed files, update this status document, run the full test suite, and commit the completed work.

2. **Implement selected pipeline/run analysis.** Extend the Azure DevOps functions and service so analysis accepts a selected `pipeline_id` and `run_id`, rather than relying exclusively on the original hard-coded pipeline ID.

3. **Database migration.** Add pipeline identification fields to historical analysis records while preserving existing data. Associate existing records with pipeline ID 1 and its current pipeline name.

4. **React multi-pipeline dashboard.** Display available pipelines and their latest run statuses. Allow selection of a failed run for detailed analysis.

5. **End-to-end validation.** Verify multiple pipelines, successful/failed/in-progress runs, pipelines without runs, pagination, API errors, database history, and selected-run analysis.

6. **Mid-semester report preparation.** Document architecture, implementation, methodology, evaluation, screenshots, limitations, and future work.

Continue one stage at a time. Do not modify the database or frontend until the dynamic selected-run backend stage is ready.

### 26.12 Current milestone summary

```text
[✓] Evaluation dataset expanded to 54 examples
[✓] Precision, recall, F1-score and macro metrics added
[✓] Full test suite: 106 passed
[✓] Azure DevOps pipeline definitions retrieval
[✓] Latest pipeline build metadata retrieval
[✓] Pagination support using continuation tokens
[✓] Pipeline response formatting
[✓] Pipeline overview service
[✓] GET /pipelines endpoint
[✓] Swagger UI verification
[✓] Automated formatting and service tests
[✓] Automated API success/error tests
[✓] Mocked pagination test
[ ] Update and commit PROJECT_STATUS.md
[ ] Commit and push multi-pipeline overview backend
[ ] Dynamic selected pipeline/run analysis
[ ] Database migration for pipeline identification
[ ] React multi-pipeline dashboard
[ ] End-to-end multi-pipeline validation
[ ] Mid-semester report preparation
```

**Exact continuation point:**

The first backend stage of multi-pipeline support is implemented and tested. The next immediate task is to finish documenting and committing this stage. After that, proceed to dynamic analysis of a selected pipeline and run.

Do not restart the evaluation work, recreate the existing `/pipelines` endpoint, or modify the database/frontend prematurely.

------------------------------------------------------------------------

## 27. How to continue this project in a new ChatGPT conversation

If the original project chat becomes unavailable, upload or paste this file and say:

> "This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline Failure Analyzer. Continue from the exact current checkpoint. I am learning Python and PostgreSQL, so explain things incrementally. Do not compare Python to Java/C++. Don't restart completed work."

The current checkpoint is:

```text
Evaluation dataset expanded to 54 examples
    |
    v
Evaluation metrics implemented
    |
    v
106 automated tests passing
    |
    v
Multi-pipeline overview backend implemented
    |
    v
GET /pipelines verified through Swagger UI
    |
    v
NEXT: finish documentation and commit this backend milestone
    |
    v
Then implement dynamic selected pipeline/run analysis
```

Start from this checkpoint. Do not recreate completed integrations, database persistence, history API, or React history UI.

------------------------------------------------------------------------

## 28. How to work with the user

- Continue from the latest checkpoint rather than assuming older sections describe the current implementation.
- Check `git status` before committing or modifying existing work.
- Inspect the actual code before suggesting changes.
- Explain one small step at a time.
- Let the user type and understand code.
- Do not make unnecessary changes just to improve code style.
- Keep database and frontend work separate until the current backend stage is complete.
- Do not ask for or expose the Azure DevOps PAT.
- Run relevant tests after code changes and the full test suite before committing.
- Preserve this document's historical detail when updating it in future sessions.

------------------------------------------------------------------------