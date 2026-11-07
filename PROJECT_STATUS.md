# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Status

**Last updated:** 2026-11-07  
**Owner:** Anish Singh  
**Project path:** `D:\Pipeline-Failure-Analyzer`  
**GitHub:**  
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

---

## 1. Purpose of this file

This document records the project's architecture, development progress, environment, implementation details, known limitations, testing status, academic context, and future backlog.

When continuing project work:

- Do not restart the project from scratch.
- Preserve the existing architecture and working functionality unless a deliberate change is discussed.
- Explain new concepts incrementally.
- The user is learning Python, PostgreSQL, and React from a beginner level.
- The user prefers practical explanations and wants to understand code rather than blindly copy and paste it.
- For Python explanations, **do not compare Python to Java or C++**.
- Avoid unnecessary refactoring or polishing when working on a new feature.
- Keep postponed improvements in a backlog rather than derailing the current task.
- Use a warm, informal, direct tone without exaggerated praise.
- Work flexibly around the user's shifts and available time.
- When the project reaches the demo/viva stage, provide a comprehensive walkthrough of the code so the user can explain the implementation confidently.
- When updating this document, preserve existing project knowledge and historical context.
- When the user asks for a complete replacement, provide the entire updated document rather than scattered edits.
- Stop or reduce the scope of a session when the user is tired. The priority is understanding and steady progress.

---

## 2. Project and academic context

The project is being developed for the user's Wipro–BITS WILP / MTech dissertation.

### Chosen topic

**Azure DevOps Pipeline Failure Analyzer**

Original motivation:

> Avoid manually reading large Azure DevOps pipeline logs and identify the likely cause of a pipeline failure automatically.

This is a genuine software development project, not a documentation-only project.

### Technology stack

- Azure DevOps REST API
- Python
- FastAPI
- Rule-based failure analysis as the baseline
- React + Vite
- PostgreSQL
- A more intelligent analysis layer to be considered after the baseline is properly evaluated

The project should be realistic enough for an academic demonstration while remaining understandable enough for the user to explain and defend every component.

The user does not want an unnecessarily complicated, high-end AI system or paid subscriptions for the core project.

### Academic requirements

The BITS dissertation instructions reviewed in September 2026 indicated that the outline should cover:

- Problem definition
- Purpose and expected outcome
- Methodology
- Literature review/background
- Benefits
- A detailed 16-week project plan with activities, durations, and deliverables

The mid-semester evaluation occurs at approximately eight weeks and the final evaluation at approximately sixteen weeks.

Supervisor interaction, presentations, viva, technical content, report quality, and the ability to discuss alternatives, benefits, and limitations are relevant.

An administrative inconsistency existed in the supplied instructions regarding the number of examiners. This did not affect the technical roadmap.

### Academic timeline

As of November 7, 2026:

- The project abstract has been submitted through the academic portal.
- The project title is **Azure DevOps Pipeline Failure Analyzer**.
- The outline presentation and viva were completed successfully.
- The examiner described the performance as **"Good"**, the highest evaluation given by that examiner.
- The application has a working end-to-end baseline.
- The current development phase focuses on reliability, automated testing, analyzer evaluation, realistic pipeline examples, and preparation for the final demonstration.
- The planned document submission period is **December 2–11, 2026**.
- The exact final evaluation arrangements should be checked against the latest academic instructions.

The remaining work should focus on reliability, measurable analyzer performance, realistic examples, documentation, and demo/viva preparation rather than rebuilding completed features.

---

## 3. Current architecture

The project has a working path from Azure DevOps to PostgreSQL and back to the React dashboard.

```text
                    Azure DevOps
                         |
                         v
                  Latest Pipeline Run
                         |
                         v
                  Azure DevOps REST API
                         |
                         v
                    FastAPI Backend
                         |
                         v
                    Python Analyzer
                         |
                         v
                     PostgreSQL
                         |
                         v
                 Analysis History API
                         |
                         v
                   React Dashboard
```

The `/analyze` endpoint retrieves and analyzes the latest pipeline run. Failed-run analysis results are stored in PostgreSQL when a suitable failure log is found.

The `/history` endpoint retrieves previously stored analysis records from PostgreSQL and returns them to React.

The React dashboard displays the latest analysis separately from historical records. The history section currently displays the five newest records.

The analyzer currently uses keyword-based rules and matching-priority logic. It is a baseline implementation, not a trained machine-learning model.

### Main application flow

1. The user opens the React dashboard.
2. React requests historical analysis records from FastAPI.
3. The user requests an analysis of the latest pipeline.
4. FastAPI calls the service layer.
5. The service retrieves the latest Azure DevOps pipeline run.
6. If the run failed, the service retrieves its timeline and logs.
7. The failed task's log content is identified.
8. The Python analyzer classifies the failure.
9. The analysis is stored in PostgreSQL.
10. FastAPI returns the result to React.
11. React displays the result and refreshes the history.

The current architecture separates the frontend, API layer, service logic, Azure DevOps integration, analyzer, and database operations.

---

## 4. Local development environment

Project directory:

```text
D:\Pipeline-Failure-Analyzer
```

Expected project structure:

```text
D:\Pipeline-Failure-Analyzer
|
+-- app/
|   +-- __init__.py
|   +-- main.py
|   +-- analyzer.py
|   +-- azure_devops.py
|   +-- service.py
|   +-- database.py
|
+-- tests/
|   +-- __init__.py
|   +-- test_analyzer.py
|   +-- test_dataset.py
|   +-- test_database.py
|   +-- test_main.py
|   +-- test_service.py
|
+-- datasets/
|   +-- pipeline_logs.json
|
+-- evaluate_dataset.py
+-- pipeline.log
+-- .gitignore
+-- README.md
+-- requirements.txt
+-- PROJECT_STATUS.md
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

The structure above reflects the known project files. Verify the actual directory before making structural changes.

### Installed environment and tools

- Python 3.13.15
- pip 26.2.1
- Git 2.55.0.windows.5
- Node.js 24.21.0
- npm 12.0.2
- Docker Desktop 29.7.2
- Docker Compose 5.5.1
- WSL 2.7.14.0
- FastAPI 0.141.1
- Uvicorn 0.53.0
- requests 2.34.2
- React + Vite
- PostgreSQL 18
- pgAdmin 4
- Python PostgreSQL driver: `psycopg[binary]`
- pytest 9.1.1
- httpx2 2.16.0

The project uses a Python virtual environment:

```text
.venv
```

The user generally works in PowerShell from the project directory.

Start the backend from the project root:

```powershell
uvicorn app.main:app --reload
```

Start the frontend from the `frontend` directory:

```powershell
npm run dev
```

The local frontend normally runs at:

```text
http://localhost:5173
```

The backend normally runs at:

```text
http://127.0.0.1:8000
```

Run the automated tests from the project root:

```powershell
pytest
```

Run the dataset evaluation from the project root:

```powershell
python evaluate_dataset.py
```

### Current root requirements.txt

```text
fastapi
uvicorn
requests
psycopg[binary]
httpx2
```

`httpx2` was added because the installed Starlette TestClient implementation requires it.

The corresponding `httpcore2` dependency is installed automatically by pip.

The root requirements file contains the main application and testing dependencies rather than every package installed in the virtual environment.

---

## 5. Git and GitHub status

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

### Important project commits

Earlier milestones, oldest to newest:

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
a8f90de Optimize pipeline failure log retrieval
1011807 Improve history handling and database cleanup
```

The status-document history includes:

```text
e4d85d5 Update project status
194deae Update project status 2
```

`e4d85d5` was an accidentally shortened status-document update. The comprehensive status document was subsequently restored and status-document updates continued in later commits.

### Latest confirmed reliability code commit

```text
2811070 Improve backend reliability and add error handling tests
```

This was the latest confirmed code commit in the November 1 status document.

The analyzer improvements and evaluation work described in this November 7 update were developed after that checkpoint. Their exact commit and push status must be verified before committing further changes.

**Do not assume the current working tree is clean or that all recent analyzer changes have been pushed.**

### Earlier confirmed push

The reliability commit was successfully pushed:

```text
08a87f9..2811070  main -> main
```

### Git safety

The `.gitignore` includes at least:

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

The Azure DevOps PAT and PostgreSQL password must never be committed.

The project should continue using normal incremental commits. Do not reset or roll back working features merely to make the project appear less complete for an academic evaluation.

Before staging changes:

```powershell
git status
```

Inspect modifications when necessary:

```powershell
git diff
```

After committing:

```powershell
git push origin main
```

The next Git session should first verify the current working tree and remote synchronization.

---

## 6. Azure DevOps environment

Organization:

```text
anish-devops
```

Project:

```text
Pipeline-Failure-Analyzer
```

Pipeline ID:

```text
1
```

The application connects to Azure DevOps through REST API calls.

The Personal Access Token is stored in the terminal environment variable:

```text
AZDO_PAT
```

Set it in PowerShell when needed:

```powershell
$env:AZDO_PAT = "YOUR_ACTUAL_PAT"
```

Check whether it is set without displaying the token:

```powershell
if ($env:AZDO_PAT) {
    Write-Host "PAT is set"
} else {
    Write-Host "PAT is NOT set"
}
```

The actual PAT has not been shared in ChatGPT. **Never ask the user to paste it.**

### Current PAT details

The PAT was recreated on October 21, 2026.

- Organization scope: `anish-devops`
- Permission: Build read-only
- Expiry: **January 19, 2027**
- Duration: 90 days

A session-level environment variable disappears when the relevant terminal session closes. The token must remain secret and must not be stored in source code or project documentation.

---

## 7. Azure DevOps authentication

In `app/azure_devops.py`, authentication is implemented using the PAT and HTTP Basic Authentication:

```python
pat = os.environ["AZDO_PAT"]

auth_string = base64.b64encode(
    f":{pat}".encode()
).decode()

headers = {
    "Authorization": f"Basic {auth_string}"
}
```

Concepts already explained:

- `f":{pat}"` constructs a string containing a colon followed by the PAT.
- Azure DevOps uses the PAT as the password portion of Basic Authentication.
- `.encode()` converts the string to bytes.
- `base64.b64encode()` encodes those bytes.
- `.decode()` converts the encoded result back to a string.
- `headers` is a Python dictionary containing the HTTP Authorization header.
- `requests.get(url, headers=headers)` sends the request with that header.
- Base64 is encoding, not encryption.

Supervisor-level explanation:

> We're authenticating to Azure DevOps using a Personal Access Token. We retrieve the PAT from an environment variable, prepend a colon because Azure DevOps uses the PAT as the password portion of Basic Authentication, encode the resulting string using Base64, and send it in the HTTP Authorization header.

---

## 8. Current Python analyzer

File:

```text
app/analyzer.py
```

The analyzer uses a dictionary of failure categories and keywords. It processes the log line by line and selects a matching result based on priority.

It is still a rule-based baseline, not a trained AI/ML model.

### Current categories and known patterns

The current analyzer includes these categories and patterns:

**Dependency**
- `module not found`
- `no matching distribution`
- `package not found`
- `no module named`
- `could not find a version that satisfies the requirement`
- `unable to resolve package dependency`
- `is missing from the environment`

**Authentication**
- `authentication failed`
- `unauthorized access`
- `access denied`
- `invalid token`
- `server rejected the supplied credentials`
- `access token has expired`

**Network**
- `connection timed out`
- `connection refused`
- `network unreachable`
- `failed to establish a connection`
- `unable to reach the destination host`

**Build**
- `build failed`
- `compilation failed`
- `compile error`
- `build error`
- `compiler encountered an unexpected token`
- `unable to generate the application package`

**Unknown**

Returned when no supported category pattern is matched.

Before editing the analyzer, inspect the actual file and preserve its current implementation.

### Current matching behaviour

The analyzer:

1. Splits the input log into individual lines.
2. Processes each line and normalizes it for matching.
3. Determines a severity/priority value for the line.
4. Checks the line against the configured category keywords.
5. Builds a priority tuple for each match.
6. Retains the best match rather than immediately returning the first match.
7. Returns the category, matched pattern, and original evidence line.
8. Returns `Unknown` if no suitable match is found.

The current priority tuple is:

```python
(severity, line_number, len(keyword))
```

This means:

- Higher severity takes priority.
- If severity is equal, a later matching line takes priority.
- If severity and line number are equal, a longer matching keyword takes priority.

This is a heuristic. A later error can sometimes be a consequence of an earlier root cause, so later-line priority is not guaranteed to identify the true root cause.

### Current severity handling

The current severity logic is:

```python
if line_lower.startswith(("info:", "warning:")):
    if "error:" in line_lower or "fatal:" in line_lower:
        severity = 2
    else:
        severity = 0
elif any(marker in line_lower for marker in ("error:", "##[error]", "fatal:", "##[fatal]")):
    severity = 2
elif any(marker in line_lower for marker in ("##[warning]", "##[section]")):
    severity = 0
else:
    severity = 1
```

After severity is calculated, the analyzer now skips lines with severity `0` before checking their category keywords:

```python
if severity == 0:
    continue

for category, keywords in patterns.items():
    for keyword in keywords:
        ...
```

### Why informational lines are skipped

Dataset example ID 34 exposed a false positive.

The log contained:

```text
INFO: Troubleshooting reference: authentication failed errors can occur when deployment credentials expire.
```

The phrase `authentication failed` matched the Authentication category even though it was only informational documentation. The actual pipeline was cancelled by the release manager.

The analyzer initially predicted `Authentication` instead of the expected `Unknown`.

The matching loop was changed so that lines with severity `0` are skipped.

This fixed the example without breaking the existing automated tests.

### Important limitation of the latest change

Skipping every `INFO:` and `WARNING:` line is a heuristic and may be too aggressive.

Some systems may log genuine failures with an informational or warning prefix. Those genuine errors could now be ignored.

This must be tested with additional examples before considering the behaviour final.

The next analyzer task is to test whether a genuine failure can appear in an informational or warning-prefixed line and whether the current approach hides it.

### Other analyzer limitations

- The analyzer does not understand the semantic meaning of a message.
- A keyword appearing in documentation or an informational message can still cause a false positive if the line is not skipped.
- It does not currently combine multiple evidence lines.
- It does not currently calculate a confidence score.
- Later matching lines can override earlier matching lines of equal severity, even when the earlier line may be the root cause.
- The severity logic is heuristic rather than a complete interpretation of Azure DevOps log semantics.

Broad patterns such as `npm install` and `pip install` were deliberately removed because they can cause false positives when those commands appear in ordinary informational messages.

### Python concepts already explained

The user understands the following concepts:

- `splitlines()`
- Dictionaries and lists
- Nested loops
- `.lower()`
- Substring matching using `in`
- `return`
- `None`
- Function parameters and return values

New concepts should be explained as they are introduced. The user is comfortable asking questions later about unfamiliar Python code.

Keep the analyzer straightforward for now. Do not rewrite it unnecessarily during unrelated tasks.

---

## 9. Azure DevOps integration

File:

```text
app/azure_devops.py
```

The module provides functions to retrieve pipeline runs, log metadata, log contents, and failure-related information.

Authentication is established using the `AZDO_PAT` environment variable.

Relevant functions include:

```python
def get_latest_run():
    ...
```

```python
def get_run_logs(run_id):
    ...
```

```python
def get_run_timeline(build_id):
    ...
```

```python
def get_log_content(log):
    ...
```

```python
def get_failed_task_content(timeline, logs):
    ...
```

```python
def find_failure_log(logs):
    ...
```

The current service uses timeline-based failure-log retrieval rather than relying solely on scanning every log.

The old `find_failure_log()` helper still exists in `app/azure_devops.py`, but it is no longer imported by `app/service.py`. It can remain as a legacy/fallback helper until its future use is reviewed.

### Current log-retrieval flow

1. Retrieve the latest pipeline run.
2. Check whether the run failed.
3. Retrieve its timeline and log metadata.
4. Identify the failed task through the timeline.
5. Retrieve the corresponding log content.
6. Pass that content to the analyzer.

This is more efficient than downloading every log and scanning them sequentially.

### Request timeouts

A shared timeout constant is configured:

```python
REQUEST_TIMEOUT = 15
```

All five Azure DevOps HTTP requests use this timeout.

This prevents requests from waiting indefinitely when Azure DevOps or the network becomes unresponsive.

The signed-content URL request also uses the timeout. It does not use the PAT authorization headers because the content URL is handled separately.

### Performance optimization

The earlier implementation searched through pipeline logs sequentially to locate failure evidence.

The timeline-based implementation:

1. Retrieves the pipeline timeline.
2. Identifies the failed task.
3. Retrieves that task's log directly.

A previous comparison showed:

- Original sequential approach: approximately 21.29 seconds.
- Timeline-based approach: approximately 3.36 seconds.
- Improvement: approximately 84% faster.
- Approximately 6.3 times faster in that sample.

These are observed sample timings, not guaranteed execution times.

### Error handling

Azure DevOps calls in the service are handled for:

- Request timeouts.
- General `requests` request failures.

The user receives an appropriate error response instead of an unhandled exception for these expected API/network failures.

No pipeline runs are also handled separately.

Potential future improvements include stronger handling for missing timeline fields, multiple failed tasks, and additional Azure DevOps API edge cases.

---

## 10. Current service layer and persistence

File:

```text
app/service.py
```

The service retrieves the latest pipeline run, identifies the failed task's log, analyzes it, and stores the result in PostgreSQL.

### Current service flow

```text
get_latest_run()
       |
       v
Is a pipeline run available?
       |
       +---- No ----> Return Not Available response
       |
       v
Is the pipeline result failed?
       |
       +---- No ----> Return Succeeded response
       |
       +---- Yes
              |
              v
       Retrieve timeline and logs
              |
              v
       Find failed task content
              |
              v
       Was failure log found?
              |
              +---- No ----> Return explanatory response
              |
              +---- Yes
                     |
                     v
                analyze_log()
                     |
                     v
              Open PostgreSQL connection
                     |
                     v
                Insert analysis
                     |
                     v
                   Commit
                     |
                     v
               Return analysis
```

### Azure DevOps error handling

The service catches:

- `Timeout`
- `RequestException`

Timeouts are caught before the more general request exception.

The service handles errors both when retrieving the latest pipeline run and when retrieving timeline/log information.

Timeout response:

```text
Azure DevOps request timed out. Please try again.
```

Other request failure response:

```text
Unable to communicate with Azure DevOps. Check the connection or access permissions.
```

### No pipeline runs

If `get_latest_run()` returns `None`, the service returns:

```json
{
  "status": "Not Available",
  "message": "No pipeline runs were found in Azure DevOps."
}
```

This is different from a successful pipeline or a failed pipeline without a usable failure log.

### Database transaction handling

The insertion in `app/service.py` uses a `try`/`except`/`finally` structure.

The current pattern is:

```python
connection = get_connection()
cursor = None

try:
    cursor = connection.cursor()

    # Execute the INSERT statement here.

    connection.commit()

except Exception:
    connection.rollback()
    raise

finally:
    if cursor is not None:
        cursor.close()

    connection.close()
```

The actual `INSERT` statement and its parameters remain in the `try` block.

This improves transaction safety and resource cleanup:

- If an exception occurs during insertion, `rollback()` attempts to undo the uncommitted transaction.
- `raise` propagates the error rather than silently pretending the operation succeeded.
- The `finally` block attempts to close the cursor if it was successfully created.
- The database connection is closed whether the insertion succeeds or fails.

### Database error propagation

Database exceptions are allowed to propagate from the service layer to FastAPI.

The `/analyze` endpoint in `app/main.py` catches `psycopg.Error` and returns HTTP 503.

This keeps database-specific HTTP handling at the API layer.

### Current behavior

- Successful runs return a success response without analyzing a failure log or inserting a history row.
- Failed runs retrieve the timeline and logs.
- The service identifies the failed task's content.
- If no suitable failure log is found, the service returns a message.
- If a failure log is found, the analyzer classifies it.
- The analysis is inserted into PostgreSQL and committed.
- The cursor and connection are closed in the cleanup block.
- A new history row is created every time a failed run is successfully analyzed.

Repeated analysis of the same run therefore creates duplicate history records. This is known and intentionally deferred.

---

## 11. PostgreSQL configuration and database layer

PostgreSQL 18 and pgAdmin 4 are installed and working.

Database:

```text
pipeline_analyzer
```

Schema:

```text
public
```

Table:

```text
pipeline_runs
```

Table columns:

| Column | Purpose |
|---|---|
| `id` | Integer identity primary key |
| `run_id` | Azure DevOps pipeline run ID |
| `run_name` | Pipeline run name |
| `status` | Analysis status |
| `category` | Identified failure category |
| `matched_pattern` | Matched keyword; nullable |
| `evidence` | Evidence line; nullable |
| `analyzed_at` | Timestamp of the analysis |

The database password is supplied through the environment variable:

```text
POSTGRES_PASSWORD
```

Do not ask the user to share the actual password.

### `app/database.py`

The file contains a reusable connection function and a history retrieval function.

The connection function follows this pattern:

```python
def get_connection():
    return psycopg.connect(
        host=host,
        port=port,
        dbname=database,
        user=username,
        password=password
    )
```

The history function queries the database and converts the returned rows into dictionaries.

The query uses:

```sql
ORDER BY analyzed_at DESC, id DESC
```

This orders the newest analysis timestamps first. If two records have the same timestamp, `id DESC` places the record with the higher ID first.

The history function:

1. Opens a database connection.
2. Creates a cursor.
3. Executes a `SELECT` query.
4. Retrieves rows using `fetchall()`.
5. Gets the returned column names from the cursor description.
6. Converts each row into a dictionary using `dict(zip(...))`.
7. Closes the cursor and connection.
8. Returns the history list.

### Database resource cleanup

`get_pipeline_history()` uses `try/finally`.

The cursor is initialized to `None` before the `try` block.

This ensures:

- The cursor is closed if it was successfully created.
- The database connection is closed even if the SQL query or result processing raises an exception.

A dedicated test verifies that both the cursor and connection are closed when the query fails.

### Database exception handling

The database module does not silently hide PostgreSQL errors.

Exceptions propagate to the API layer, where the relevant endpoints catch `psycopg.Error` and return HTTP 503.

---

## 12. Current FastAPI backend

File:

```text
app/main.py
```

The application uses FastAPI and CORS middleware.

### Working endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Confirms the API is running |
| `GET /analyze` | Analyzes the latest Azure DevOps pipeline run |
| `GET /history` | Retrieves stored analysis records from PostgreSQL |

CORS has been configured for the Vite frontend at:

```text
http://localhost:5173
```

A `/favicon.ico` 404 was observed previously and is harmless.

### Database HTTP error handling

Both `/analyze` and `/history` catch:

```python
psycopg.Error
```

If a PostgreSQL operation fails, FastAPI raises:

```python
HTTPException(
    status_code=503,
    detail="Database is currently unavailable. Please try again later."
)
```

The HTTP response is therefore:

```text
503 Service Unavailable
```

with the detail:

```text
Database is currently unavailable. Please try again later.
```

This handles database connection and query errors without exposing the underlying database exception through the API response.

### FastAPI testing

`tests/test_main.py` uses FastAPI's `TestClient` to test the API endpoints.

The tests simulate PostgreSQL operational failures by mocking the database/service functions.

They verify that:

- `/history` returns HTTP 503 when the database fails.
- `/analyze` returns HTTP 503 when the database fails.

The test client currently requires `httpx2`, which is included in the project requirements.

---

## 13. React frontend and history implementation

The frontend is built with React and Vite.

Main entry flow:

```text
index.html
    ↓
main.jsx
    ↓
<App />
```

`frontend/src/main.jsx`:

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

The user has learned the basic React concepts used in this project:

- Components
- JSX
- `useState`
- `useEffect`
- `onClick`
- `{value}` expressions
- Conditional rendering
- `fetch`
- Async functions and `await`
- Loading, error, success, and failure states
- Vite and hot module replacement

### Current frontend state

The main component tracks:

- `analysis`: latest pipeline analysis response
- `loading`: whether the latest analysis request is running
- `error`: an analysis error message, if present
- `history`: records returned from `/history`
- `historyLoading`: whether the history request is loading

The current component imports:

```jsx
import { useState, useEffect } from 'react'
```

### Analysis request error handling

The `analyzePipeline()` function checks `response.ok` after requesting `/analyze`.

If the server returns an unsuccessful HTTP status, the frontend raises an error containing the response status. The existing `catch` block updates the `error` state, and the error screen is displayed.

This prevents the UI from treating every HTTP response as a successful analysis.

### Backend error status handling

The frontend also checks the returned analysis status.

The current conditional rendering handles:

- Loading
- Frontend request error
- Successful pipeline execution
- Backend `Error` response
- `Not Available` response
- Failed pipeline analysis

The `Error` branch displays an appropriate error card and retry option.

The `Not Available` branch displays a separate message when Azure DevOps contains no pipeline runs.

### History request error handling

The `fetchHistory()` function checks `response.ok` after requesting `/history`.

If the response is unsuccessful, it throws an error which is caught and logged in the browser console.

The UI does not yet display a separate history-specific error message. That remains a backlog item.

### History loading behavior

The component uses:

```jsx
const [historyLoading, setHistoryLoading] = useState(true)
```

`fetchHistory()` sets the state to `true` when a request begins and resets it to `false` in a `finally` block.

The `analyzePipeline()` function also sets history loading to `true` at the start of a new analysis. After receiving the analysis response, it updates the latest analysis and awaits a history refresh.

As a result, the history section can display:

```text
Loading analysis history...
```

while the analysis is in progress and while history is being refreshed.

The history loading indicator was tested manually and works.

### History refresh

The analysis flow includes:

```jsx
setAnalysis(data)
await fetchHistory()
```

The history refresh occurs after the analysis response is received. The frontend then displays the latest saved records returned by the backend.

### Displaying the newest five records

The history section uses:

```jsx
history.slice(0, 5).map((item) => (
  // Render each history card
))
```

The frontend therefore displays at most five records at a time.

This does **not** delete or limit the database history. The backend still retrieves the stored records, and PostgreSQL remains the source of truth.

### Retry button

The analysis error screen includes a `RETRY` button which calls `analyzePipeline()` again.

The retry button was tested manually and is working.

### Current frontend behavior

The dashboard has:

- A dark dashboard-style interface.
- A latest pipeline analysis area.
- Loading, error, success, and failure displays for the analysis area.
- A separate backend `Error` display.
- A separate `Not Available` display.
- An **ANALYZE AGAIN** button.
- A **RETRY** button on the analysis error screen.
- An **Analysis History** section below the latest analysis.
- History loading feedback.
- History cards showing pipeline name, status, category, matched pattern, evidence, and analysis timestamp.
- A maximum of five visible history cards.
- History retrieved from PostgreSQL through FastAPI.
- History refreshed after an analysis request completes.

The frontend changes have been manually tested, and the user confirmed that the loading behavior, retry button, and history refresh work.

---

## 14. Frontend styling status

File:

```text
frontend/src/App.css
```

The dashboard uses a dark theme with:

- Dark page background
- Dark cards
- Muted text
- Red failure indicators
- Styled evidence sections
- Rounded corners and borders
- Responsive adjustments for smaller screens

Existing classes include:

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

The history feature added:

```text
.history-section
.history-card
```

The history cards match the dashboard's dark styling and display the records in separate cards.

A responsive media query adjusts page padding and card padding on smaller screens.

Older CSS classes such as `.analysis`, `.analysis-grid`, and `.analysis-card` remain from earlier iterations. They are not currently causing a problem because the current JSX does not render those elements.

Do not remove unused CSS or conduct unrelated styling refactors unless necessary.

---

## 15. Current PostgreSQL history data

The `/history` endpoint was opened successfully in the browser at:

```text
http://127.0.0.1:8000/history
```

It returned JSON containing actual database records.

Example records observed during earlier testing included:

| ID | Run name | Status | Category |
|---:|---|---|---|
| 3 | `20260925.2` | Failed | Authentication |
| 2 | `20260925.2` | Failed | Authentication |
| 1 | `20260929.1` | Failed | Authentication |

These are example records from earlier testing, not a guarantee of the database's current contents.

The first two records refer to repeated analyses of the same Azure DevOps run. Their different `analyzed_at` timestamps reflect separate analysis requests.

This confirms that the history endpoint reads persisted database records rather than using hardcoded frontend examples.

The database history query uses the additional `id DESC` tie-breaker. The frontend displays five newest records.

Duplicate handling remains a future design decision.

---

## 16. Azure DevOps test pipelines

The user has tested controlled pipeline outcomes.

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

The analyzer classified this as:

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

The analyzer classified this as:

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

### Additional analyzer examples

The analyzer's automated tests and labelled dataset include representative examples for:

- A missing Python module.
- A package version that cannot be resolved.
- A compilation failure.
- Network connection failures.
- Authentication failures.
- Informational messages that mention known error phrases.
- Unknown failures and pipeline cancellations.
- Azure DevOps error/fatal markers and priority scenarios.

These analyzer tests exercise the rule-based function directly. They do not mean that every example has been executed as a separate live Azure DevOps pipeline.

The next stage should broaden the test data using realistic CI/CD log excerpts, including ordinary messages that resemble errors but are not actual failures.

---

## 17. Performance issue to remember

Failed-pipeline analysis was relatively slow because the earlier integration could make approximately 24 sequential Azure DevOps requests:

- One request to retrieve the latest run.
- One request to retrieve log metadata.
- Potentially one request for signed-content metadata for each log.
- Potentially another request to download each log's content.

There were approximately 11 log entries in the tested run.

The timeline-based log retrieval improvement reduced observed analysis time from approximately 21.29 seconds to approximately 3.36 seconds in testing. Later observations were around three seconds. These are observed measurements, not a guarantee of performance under all conditions.

Successful runs are faster because the service stops after checking the run result.

Potential later optimizations:

- Reduce unnecessary log requests.
- Stop searching earlier where possible.
- Review whether any legacy log-retrieval functions can be removed.
- Improve handling of multiple failed tasks.
- Retrieve more structured run or stage information where useful.

Do not optimize this before the current milestone unless the user explicitly wants to.

---

## 18. PostgreSQL milestone — completed baseline

PostgreSQL 18 and pgAdmin 4 are installed and working.

Completed:

- Created database `pipeline_analyzer`.
- Used the default `public` schema.
- Created the `pipeline_runs` table.
- Verified the table structure using `information_schema.columns`.
- Performed a manual test insert.
- Installed `psycopg[binary]`.
- Implemented `get_connection()` in `app/database.py`.
- Verified Python-to-PostgreSQL connectivity.
- Updated `app/service.py` to persist failed-run analysis results.
- Committed the database transaction and closed the cursor and connection after insertion.
- Improved the insertion flow to roll back on exceptions and close resources in a `finally` block.
- Verified the complete Azure DevOps → analyzer → PostgreSQL flow through `/analyze`.
- Verified that application-generated records appear in PostgreSQL.
- Updated `requirements.txt` to include the PostgreSQL dependency.
- Added cleanup logic to the history retrieval function.
- Added an automated test for history-query resource cleanup.
- Added FastAPI handling for PostgreSQL errors.

### Important database behavior

The current application stores the analyzed result, not the complete raw Azure DevOps logs.

A new history record is inserted each time a failed run is successfully analyzed.

Successful runs are not currently inserted into the history table.

Both behaviors can be refined later.

---

## 19. PostgreSQL history retrieval — completed

The history retrieval endpoint and React display are implemented and manually tested.

Completed:

- Added `get_pipeline_history()` to `app/database.py`.
- Selected all eight table columns from `pipeline_runs`.
- Sorted records by `analyzed_at DESC, id DESC`.
- Converted database rows to dictionaries using column names from the cursor description.
- Added the `GET /history` endpoint to `app/main.py`.
- Opened `/history` in the browser and confirmed it returned actual stored JSON records.
- Added React state to store the returned history.
- Added `fetchHistory()` to retrieve history from FastAPI.
- Used `useEffect()` to load history when the dashboard opens.
- Rendered each record using `history.map()`.
- Used `item.id` as the React key.
- Added history cards to the dashboard.
- Styled the history cards in `App.css`.
- Added a history refresh after the latest analysis response is received.
- Added an independent history loading state.
- Displayed a loading message while history is being fetched.
- Added HTTP status checks for analysis and history requests.
- Added a Retry button to the analysis error screen.
- Limited the visible history cards to the five newest records.
- Confirmed that the database retains the stored records beyond the five displayed in React.
- Added `try/finally` resource cleanup to `get_pipeline_history()`.
- Added an automated test to verify cursor and connection cleanup when a history query fails.
- Added HTTP 503 handling for PostgreSQL errors in the `/history` endpoint.

### Latest history behavior

The database returns history sorted by:

```sql
ORDER BY analyzed_at DESC, id DESC
```

React displays the first five records.

The history loading indicator works during initial loading and subsequent refreshes.

A separate visible history error state is still a backlog item.

---

## 20. PostgreSQL learning plan

The user is learning PostgreSQL from the beginning. Continue explaining database concepts incrementally and practically.

### Phase 1 — PostgreSQL basics: COMPLETED

- Created `pipeline_analyzer`.
- Learned database, schema, and table concepts.
- Used pgAdmin Query Tool.
- Learned basic SQL:
  - `CREATE TABLE`
  - `INSERT`
  - `SELECT`
  - `WHERE`
  - `ORDER BY`
- Learned primary keys, identity columns, NULL values, constraints, and data types.

### Phase 2 — Project table design: COMPLETED

Created `pipeline_runs` with:

- `id`
- `run_id`
- `run_name`
- `status`
- `category`
- `matched_pattern`
- `evidence`
- `analyzed_at`

### Phase 3 — Python/FastAPI database connection: COMPLETED

Connected FastAPI/Python to PostgreSQL and stored analysis results.

### Phase 4 — Retrieve history through FastAPI: COMPLETED

Implemented `get_pipeline_history()` and `GET /history`.

### Phase 5 — React history display: COMPLETED

Connected React to the history endpoint and rendered styled history cards.

The frontend includes a history loading state, refresh behavior, and a maximum of five displayed records.

### Phase 6 — Database resource cleanup and API error handling: COMPLETED

- Added resource cleanup to history retrieval.
- Added a test for cursor and connection cleanup.
- Added PostgreSQL exception handling in FastAPI.
- Added tests for HTTP 503 responses from `/history` and `/analyze`.

### Phase 7 — Later intelligence improvements

The rule-based analyzer is a baseline. Potential future improvements:

- Better pattern matching.
- Multiple pieces of evidence.
- Confidence or priority logic.
- Recurring failure detection.
- Historical context.
- A more intelligent classification layer.

Do not rush into AI/ML before the current application is reliable and understood.

---

## 21. Analyzer evaluation and labelled log dataset

This is the current active development area.

The project now has a labelled dataset and a separate evaluation script.

### Dataset

File:

```text
datasets/pipeline_logs.json
```

The dataset currently contains **34 synthetic labelled examples**.

The five categories are:

- Dependency
- Authentication
- Network
- Build
- Unknown

Current category distribution:

| Category | Examples |
|---|---:|
| Dependency | 6 |
| Authentication | 7 |
| Network | 7 |
| Build | 6 |
| Unknown | 8 |
| **Total** | **34** |

Each example includes:

- An ID
- An expected category
- A log excerpt
- A reason explaining the expected classification

The examples are deliberately designed to test the current rules and expose edge cases.

### Evaluation script

File:

```text
evaluate_dataset.py
```

Run it from the project root:

```powershell
python evaluate_dataset.py
```

The script evaluates the analyzer against the expected categories in the JSON dataset.

It reports:

- Total examples
- Correct predictions
- Incorrect predictions
- Overall accuracy
- Category-wise accuracy
- Confusion matrix
- Misclassified examples

### Latest evaluation result — November 7, 2026

```text
Total examples: 34
Correct predictions: 34
Incorrect predictions: 0
Accuracy: 100.00%

Category-wise accuracy:
Dependency: 6/6 (100.00%)
Authentication: 7/7 (100.00%)
Network: 7/7 (100.00%)
Build: 6/6 (100.00%)
Unknown: 8/8 (100.00%)

Confusion matrix:
Actual / Predicted    Dependency    Authentication    Network    Build    Unknown
Dependency            6              0                 0          0        0
Authentication        0              7                 0          0        0
Network               0              0                 7          0        0
Build                 0              0                 0          6        0
Unknown               0              0                 0          0        8

Misclassified examples:
No misclassified examples.
```

### Important interpretation

The current result is **100% accuracy on 34 synthetic examples**.

This is a useful development checkpoint, but it is not evidence of 100% real-world accuracy.

The examples are synthetic and have been constructed around the supported categories and rules. The dataset is currently small and may not represent the variety, ambiguity, formatting, and noise found in real enterprise pipeline logs.

The academic report must describe the evaluation honestly and distinguish:

- Results obtained on the current synthetic dataset.
- Results obtained on any future real-world or externally sourced dataset.
- The limitations of the rule-based analyzer.

Do not claim production accuracy or generalization from this result.

### Important edge cases already tested

The dataset and analyzer tests now cover cases such as:

- Documentation mentioning an authentication failure before a real network failure.
- Multiple supported failure signals in the same log.
- Earlier and later failure messages.
- Warning messages preceding a genuine error.
- Azure DevOps error and fatal markers.
- Error markers appearing in documentation.
- Informational troubleshooting messages mentioning known failure phrases.
- Pipeline cancellation without a supported technical failure.

### ID 34 — false-positive investigation

ID 34 contained:

```text
INFO: Troubleshooting reference: authentication failed errors can occur when deployment credentials expire.
```

The actual pipeline was cancelled by the release manager.

Initially, the analyzer predicted:

```text
Authentication
```

The expected result was:

```text
Unknown
```

The reason was that the phrase `authentication failed` was informational documentation, not an actual failure.

The analyzer was updated to skip lines assigned severity `0` before checking category keywords.

After this change, ID 34 was classified as `Unknown`, and the dataset returned to 34/34 correct predictions.

### Current known weakness from ID 34 fix

The current implementation skips all lines beginning with `INFO:` or `WARNING:` and certain Azure DevOps warning/section markers.

This can introduce false negatives if a genuine failure is logged with an `INFO:` or `WARNING:` prefix.

This is the next issue to investigate.

The next test should contain a genuine error in an informational or warning-prefixed line, ideally followed by a misleading secondary error. The goal is to determine whether the current filtering is too aggressive.

Do not simply change the expected category to make the evaluation pass. Expected labels must reflect the actual meaning of each test log.

### Recommended next evaluation work

1. Test genuine failures logged with `INFO:` or `WARNING:` prefixes.
2. Test cases where an earlier causal error is followed by a secondary error.
3. Add more difficult examples with multiple category signals.
4. Introduce realistic log formatting, timestamps, task names, stack traces, and command output.
5. Look for genuine CI/CD log examples or suitable public datasets.
6. Keep synthetic and external evaluation results clearly separated.
7. Consider precision, recall, and F1-score when the dataset becomes sufficiently representative.

For single-label multiclass classification, micro-averaged precision, recall, and F1-score equal accuracy. Macro-averaged and per-class results can provide more useful information about category-level performance.

### Potential research references

The following resources were identified during earlier research:

- **GHALogs:** a public GitHub Actions workflow-log dataset, with the dataset record available at `https://zenodo.org/records/14796970`. The complete dataset is very large, so downloading it in full is unnecessary for this project.
- **LogChunks:** research involving failed build logs and root-cause snippets from open-source Travis CI projects. Reference: `https://www.eurecom.eu/publication/7682`
- **Microsoft Azure Pipelines troubleshooting:** `https://learn.microsoft.com/en-us/azure/devops/pipelines/troubleshooting/troubleshooting?view=azure-devops`

These sources can support the background and evaluation methodology. Any academic report should accurately cite the original publications or documentation and distinguish published findings from the user's own experimental results.

---

## 22. Planned enterprise-like pipeline

For the official demonstration, the current small test pipeline should eventually be supplemented or replaced by a more realistic pipeline.

Conceptual structure:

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

Potential failure categories:

```text
Build
Dependency
Authentication
Network
Test
Docker
Deployment
```

The aim is to demonstrate realistic Azure DevOps logs and multiple failure scenarios without introducing unnecessary complexity.

The project does not need a fully production-grade deployment platform to demonstrate its core contribution. A manageable pipeline with controlled failure scenarios and explainable analyzer results is preferable to a complex setup the user cannot confidently defend.

---

## 23. Backlog — future improvements

These items are intentionally postponed so the current development work stays focused.

### Analyzer

- Investigate whether skipping all `INFO:` and `WARNING:` lines hides genuine failures.
- Improve handling of informational messages and quoted error phrases without ignoring genuine errors.
- Reduce false positives further.
- Support additional failure patterns based on realistic examples.
- Improve classification logic.
- Evaluate whether later-line priority can select a downstream symptom instead of the root cause.
- Support multiple evidence lines.
- Consider confidence or priority scoring.
- Evaluate category-level performance using a broader labelled dataset.
- Explore a smarter analysis layer after the baseline is reliable and measured.

### Azure DevOps integration

- Handle missing timeline fields more gracefully.
- Consider how to process multiple failed tasks.
- Consider stage/job-level information.
- Review whether any legacy log-retrieval functions can be removed once their callers have been checked.
- Consider more detailed API error reporting where useful.

**Already completed:** Shared request timeouts and handling of Azure DevOps timeout/request exceptions.

### Database

- Review `get_connection()` and its configuration handling.
- Decide how repeated analyses of the same pipeline run should be handled.
- Consider deduplication or distinguishing pipeline runs from analysis attempts.
- Decide whether successful pipeline runs should also be persisted.
- Add history filters, such as category, status, or date.
- Consider pagination if the history grows large.
- Add further tests for service and database behavior where useful.

**Already completed:** History-query resource cleanup and an automated cleanup test. PostgreSQL errors are also handled at the FastAPI layer.

### React frontend

- Add a visible error state if history cannot be retrieved.
- Improve the success UI.
- Improve failure-category presentation.
- Consider filters and search for historical records.
- Continue dashboard polish only when useful.
- Avoid unnecessary CSS cleanup.

**Already completed:** Analysis error handling, backend `Error` and `Not Available` displays, analysis retry behavior, and history loading feedback.

### Pipeline

- Build a realistic multi-stage Azure DevOps pipeline.
- Add controlled failure scenarios.
- Capture richer logs.
- Demonstrate more categories than Authentication and Network.

### Project quality

- Improve error handling where needed.
- Improve configuration management.
- Keep secrets out of Git.
- Add targeted automated tests.
- Maintain a labelled log evaluation set.
- Measure analyzer performance and document the results.
- Add documentation where it supports implementation and academic demonstration.
- Prepare a full code walkthrough and viva explanation near the demo stage.

---

## 24. Project timeline and working approach

The remaining work should be planned around the December 2–11, 2026 document submission period and the user's regular work schedule.

### Late October / early November

Completed work:

1. Improved Azure DevOps request timeout handling.
2. Added service handling for Azure DevOps request failures.
3. Added handling for empty pipeline run results.
4. Added database resource cleanup.
5. Added PostgreSQL error handling in FastAPI.
6. Added automated service, database, and API tests.
7. Updated the frontend to display backend error and no-run states.
8. Added the required TestClient dependency.
9. Improved analyzer matching and priority handling.
10. Added a labelled JSON evaluation dataset.
11. Added an evaluation script with category-wise results and a confusion matrix.
12. Expanded the analyzer's automated tests.
13. Investigated and fixed an informational-message false positive.

### November

Priority:

1. Test whether the informational/warning filtering hides genuine failures.
2. Continue evaluating the analyzer against harder examples.
3. Expand representative log examples.
4. Review false positives and missed failures.
5. Introduce realistic CI/CD log excerpts where possible.
6. Review backend edge cases without unnecessary refactoring.
7. Decide whether a small history enhancement is worthwhile.
8. Develop realistic demonstration scenarios.
9. Begin assembling genuine screenshots and technical notes for the report.
10. Rehearse the end-to-end demo and prepare viva explanations.

### Late November to December

Priority:

1. Finalize the implementation and avoid unnecessary new features.
2. Prepare the dissertation report according to the academic requirements.
3. Capture screenshots from the working application.
4. Rehearse the end-to-end demo.
5. Review the code, design choices, limitations, and alternatives.
6. Prepare for likely viva questions.

This is a flexible plan, not a rigid daily schedule. If work is busy or the user is tired, complete a smaller task rather than forcing a long session.

---

## 25. Current project checklist

```text
[✓] Python environment
[✓] Git
[✓] GitHub repository
[✓] Docker environment
[✓] Node/npm
[✓] Basic Python analyzer
[✓] Azure DevOps project
[✓] Azure DevOps pipeline
[✓] Azure DevOps REST API integration
[✓] PAT authentication
[✓] Failure log retrieval
[✓] Timeline-based failed-task log retrieval
[✓] Failure classification
[✓] FastAPI backend
[✓] CORS
[✓] React frontend
[✓] Latest-analysis loading state
[✓] Latest-analysis error state
[✓] Latest-analysis success state
[✓] Latest-analysis failure state
[✓] Backend Error response display
[✓] No pipeline runs display
[✓] Analysis error Retry button
[✓] Analysis HTTP status check
[✓] History HTTP status check
[✓] Authentication failure tested
[✓] Network failure tested
[✓] Successful pipeline tested
[✓] PostgreSQL installed
[✓] pgAdmin working
[✓] Create project database
[✓] Create pipeline_runs table
[✓] Connect Python to PostgreSQL
[✓] Persist failed-run analyses
[✓] Database transaction rollback on insertion errors
[✓] Database cursor and connection cleanup after insertion
[✓] Retrieve history from PostgreSQL
[✓] FastAPI GET /history endpoint
[✓] React history retrieval
[✓] React history cards
[✓] History card styling
[✓] Refresh history after analysis response
[✓] History loading indicator
[✓] Show only five newest history records
[✓] Sort history newest-first with a tie-breaker
[✓] Azure DevOps request timeout configuration
[✓] Azure DevOps timeout handling
[✓] Azure DevOps request failure handling
[✓] No pipeline runs handling
[✓] Database history-query resource cleanup
[✓] Database cleanup automated test
[✓] FastAPI HTTP 503 handling for database failures
[✓] API HTTP 503 automated tests
[✓] Service error-handling tests
[✓] httpx2 added to requirements.txt
[✓] Analyzer matching priority improvements
[✓] Azure DevOps error/fatal marker tests
[✓] Informational and warning line filtering
[✓] Labelled JSON evaluation dataset
[✓] Dataset evaluation script
[✓] 34 synthetic evaluation examples
[✓] 100% accuracy on current synthetic dataset
[✓] 60 automated tests passing
[ ] Test genuine errors inside INFO/WARNING-prefixed lines
[ ] Test earlier root causes followed by secondary errors
[ ] Expand evaluation with harder and more realistic logs
[ ] Obtain suitable external log examples
[ ] Measure false positives and missed failures on a more representative dataset
[ ] Add visible history error UI
[ ] Review get_connection() configuration and reliability
[ ] Decide duplicate-history behavior
[ ] Decide successful-run persistence
[ ] Build enterprise-like pipeline
[ ] Improve analyzer intelligence based on evaluation
[ ] Final performance and UI polish
[ ] Prepare dissertation report
[ ] Prepare end-to-end demo and viva walkthrough
```

---

## 26. Exact current checkpoint

**Date:** 2026-11-07

### Working end-to-end functionality

- FastAPI communicates with Azure DevOps.
- The latest pipeline run is retrieved.
- Failed pipeline logs are retrieved using timeline-based selection.
- The Python rule-based analyzer identifies the likely failure category and matching evidence.
- Failed-run analyses are stored in PostgreSQL.
- `GET /history` retrieves saved records from PostgreSQL.
- React retrieves history and displays it in styled cards.
- The dashboard displays the latest analysis separately from history.
- History is refreshed after analysis requests.
- The history loading indicator appears while analysis and history refresh are in progress.
- The dashboard displays no more than five history records at once.
- The analysis error screen includes a working Retry button.
- The frontend checks HTTP response status for analysis and history requests.
- The frontend displays separate states for backend errors and unavailable pipeline runs.
- Database insertion includes rollback and resource cleanup.
- History-query database resources are closed even when a query fails.
- The history query sorts by `analyzed_at DESC, id DESC`.
- Azure DevOps requests have a 15-second timeout.
- Azure DevOps timeout and request errors are handled in the service.
- FastAPI returns HTTP 503 for PostgreSQL errors on `/analyze` and `/history`.

### Current analyzer

- Five categories: Dependency, Authentication, Network, Build, and Unknown.
- Category matching uses configured keyword patterns.
- Matching priority considers severity, line position, and keyword length.
- Azure DevOps error and fatal markers are considered.
- Lines assigned severity `0` are skipped before category matching.
- Informational and warning lines are therefore excluded from matching under the current implementation.
- This last behaviour needs further testing because a genuine failure may sometimes be logged with an `INFO:` or `WARNING:` prefix.

### Automated testing

The project currently has five test files:

```text
tests/
    test_analyzer.py
    test_dataset.py
    test_database.py
    test_main.py
    test_service.py
```

Latest test run — November 7, 2026:

```text
============================================== test session starts ===============================================
platform win32 -- Python 3.13.15, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Pipeline-Failure-Analyzer
plugins: anyio-4.15.0
collected 60 items

tests\test_analyzer.py ...................                                                                  [ 31%]
tests\test_database.py .                                                                                    [ 33%]
tests\test_dataset.py ..................................                                                    [ 90%]
tests\test_main.py ..                                                                                       [ 93%]
tests\test_service.py ....                                                                                  [100%]

=============================================== 60 passed in 1.24s ===============================================
```

Test breakdown:

| Test file | Number of tests | Coverage |
|---|---:|---|
| `test_analyzer.py` | 19 | Analyzer rules, matching priority, severity markers, and edge cases |
| `test_dataset.py` | 34 | Labelled dataset evaluation examples |
| `test_database.py` | 1 | Database resource cleanup |
| `test_main.py` | 2 | HTTP 503 responses for database failures |
| `test_service.py` | 4 | Pipeline availability and Azure DevOps error handling |
| **Total** | **60** | |

All 60 automated tests passed in the latest run.

### Latest dataset evaluation

```text
Total examples: 34
Correct predictions: 34
Incorrect predictions: 0
Accuracy: 100.00%

Category-wise accuracy:
Dependency: 6/6 (100.00%)
Authentication: 7/7 (100.00%)
Network: 7/7 (100.00%)
Build: 6/6 (100.00%)
Unknown: 8/8 (100.00%)

Misclassified examples:
No misclassified examples.
```

This is 100% accuracy on the current 34-example synthetic dataset only. It does not establish real-world accuracy.

### Latest analyzer improvement

The latest change prevents informational and warning lines from producing category matches when their severity is `0`.

This was introduced after dataset example ID 34 exposed a false positive:

- A troubleshooting reference contained the phrase `authentication failed`.
- The actual pipeline was cancelled by the release manager.
- The analyzer initially predicted Authentication.
- The expected classification was Unknown.
- The analyzer was changed to skip severity-0 lines before matching.
- The example now predicts Unknown correctly.

The change passed all 60 automated tests and restored the dataset result to 34/34.

### Immediate next technical task

Test whether the new filtering rule is too aggressive.

Create a test containing a genuine failure inside an `INFO:` or `WARNING:`-prefixed line. Determine whether the analyzer should recognize it, and whether the current severity/filtering logic needs refinement.

Do not weaken the tests or change expected labels just to maintain 100%.

### Git checkpoint

Latest previously confirmed reliability commit:

```text
2811070
```

Commit message:

```text
Improve backend reliability and add error handling tests
```

The analyzer and dataset work described in this update was developed after that checkpoint.

**The exact current Git status, latest commit hash, and push status have not been verified as part of this update.**

Before making the next commit:

```powershell
git status
```

Review the changes:

```powershell
git diff
```

Once the working changes are reviewed and ready, use a descriptive commit message such as:

```text
Improve analyzer handling of informational log messages
```

Then push:

```powershell
git push origin main
```

Do not assume the working tree is clean until `git status` confirms it.

---

## 27. User preferences for this project

- Warm, informal, buddy-like tone.
- Be direct when something is unnecessary or incorrect.
- Avoid corporate jargon and exaggerated praise.
- Explain technical concepts in simple language.
- The user wants to understand each piece of code.
- The user often prefers typing code manually rather than blindly copying it.
- Re-explain concepts when needed; forgetting details between sessions is normal.
- **Python explanations only. Do not compare Python to Java/C++.**
- PostgreSQL and parts of React are new to the user, so teach from the relevant fundamentals.
- Avoid dumping huge implementations during ordinary coding steps.
- When the user explicitly asks for a complete replacement document, provide the entire updated file rather than asking them to make scattered edits.
- Keep the current task focused.
- If a polish or refactor is not necessary, add it to the backlog and continue with the project.
- Work flexibly around shifts and available time rather than enforcing a fixed schedule.
- At the demo/viva stage, help the user understand the complete project and prepare to explain the code, design choices, limitations, and alternatives.
- Respect when the user says they are tired. A good stopping point is better than forcing another task.
