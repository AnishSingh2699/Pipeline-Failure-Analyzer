# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Status

**Last updated:** 2026-10-21  
**Owner:** Anish Singh  
**Project path:** `D:\Pipeline-Failure-Analyzer`  
**GitHub:**  
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

---

## 1. Purpose of this file

This document records the project's current architecture, development progress, environment, implementation details, known limitations, and future backlog.

When continuing project work:

- Do not restart the project from scratch.
- Preserve the existing architecture and working functionality unless a deliberate change is discussed.
- Explain new concepts incrementally.
- The user is learning Python, PostgreSQL, and React from a beginner level.
- The user prefers practical explanations and wants to understand the code rather than blindly copy and paste it.
- For Python explanations, **do not compare Python to Java or C++**. Those comparisons are overwhelming for the user.
- Avoid unnecessary refactoring or polishing when working on a new feature.
- Keep postponed improvements in a backlog rather than derailing the current milestone.
- The user prefers a warm, informal, buddy-like tone, direct explanations, and no exaggerated praise.
- Work flexibly around the user's shifts and available time. Do not impose a rigid daily schedule.
- When the project reaches the demo/viva stage, provide a comprehensive walkthrough of the code so the user can explain the implementation confidently.
- When updating this document, preserve existing project knowledge and historical context. Do not replace the full document with a shortened summary.

---

## 2. Project and academic context

The project is being developed for the user's Wipro–BITS WILP / MTech dissertation.

### Chosen topic

**Azure DevOps Pipeline Failure Analyzer**

Original motivation:

> Avoid manually reading large Azure DevOps pipeline logs and identify the likely cause of a pipeline failure automatically.

This is a genuine software development project, not a documentation-only project.

The intended technology stack is:

- Azure DevOps REST API
- Python
- FastAPI
- Rule-based failure analysis as the baseline
- React + Vite
- PostgreSQL
- A more intelligent analysis layer at a later stage

The project should be sufficiently realistic for an academic demonstration while remaining understandable enough for the user to explain and defend every component in a viva.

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

The `/analyze` endpoint retrieves and analyzes the latest pipeline run. Failed-run analysis results are stored in PostgreSQL.

The `/history` endpoint retrieves previously stored analysis records from PostgreSQL and returns them to React.

The React dashboard displays the latest analysis separately from historical records. The history section currently displays the five newest records.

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
|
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

Installed environment and tools:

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
```

More recent commits:

```text
a8f90de Optimize pipeline failure log retrieval
1011807 Improve history handling and database cleanup
e4d85d5 Update project status
```

### Latest code commit

The latest code commit is:

```text
1011807 Improve history handling and database cleanup
```

The commit includes the recent improvements to database history ordering, backend transaction cleanup, and frontend history/error handling.

### Status-document recovery

The status document was accidentally shortened and committed as `e4d85d5`. The original, more comprehensive version was subsequently restored locally from commit `1011807`.

**Important:** The restored document is the version to preserve. The current local copy has not yet been committed as the corrected replacement.

The remote branch was successfully pushed to `e4d85d5` before the restoration. The working tree should therefore be checked before any further commit or push.

Check the current state:

```powershell
git status
git log -3 --oneline
```

After updating this document, review its diff to confirm that the original content is preserved.

### Test status

The most recent automated test run completed successfully:

```text
7 passed in 0.30s
```

The test suite currently contains seven analyzer tests. These tests do not yet provide comprehensive coverage of the database and service layer.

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

Explicitly stage intended files rather than blindly staging everything when unrelated changes or sensitive files may be present.

The Azure DevOps PAT and PostgreSQL password must never be committed.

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

Current baseline implementation:

```python
def analyze_log(log: str) -> dict:
    """
    Analyze a pipeline log and identify a likely failure category.
    """

    lines = log.splitlines()

    patterns = {
        "Dependency": [
            "module not found",
            "no matching distribution",
            "package not found",
        ],
        "Authentication": [
            "authentication failed",
            "unauthorized",
            "access denied",
            "invalid token",
        ],
        "Network": [
            "connection timed out",
            "connection refused",
            "network unreachable",
        ],
        "Build": [
            "build failed",
            "compilation failed",
            "compile error",
            "build error",
        ],
    }

    for line in lines:
        line_lower = line.lower()

        for category, keywords in patterns.items():
            for keyword in keywords:
                if keyword in line_lower:
                    return {
                        "category": category,
                        "matched_pattern": keyword,
                        "evidence": line,
                    }

    return {
        "category": "Unknown",
        "matched_pattern": None,
    }
```

This is intentionally a rule-based baseline.

Behavior:

1. Split the log into lines.
2. Check each line.
3. Convert the current line to lowercase.
4. Compare it with the configured failure keywords.
5. Return the first matching category, keyword, and original evidence line.
6. Return `Unknown` if nothing matches.

Broad patterns such as `npm install` and `pip install` were deliberately removed because they can cause false positives.

The user understands the following Python concepts:

- `splitlines()`
- Dictionaries and lists
- Nested loops
- `.lower()`
- Substring matching using `in`
- `return`
- `None`
- Function parameters and return values

Keep the analyzer straightforward for now. Do not rewrite it unnecessarily during unrelated tasks.

---

## 9. Azure DevOps integration

File:

```text
app/azure_devops.py
```

The module provides functions to retrieve pipeline runs, log metadata, log contents, and failure-related information.

Authentication is established using the `AZDO_PAT` environment variable.

The earlier log-retrieval approach included functions such as:

```python
def get_latest_run():
    ...
```

```python
def get_run_logs(run_id):
    ...
```

```python
def get_log_content(log):
    ...
```

```python
def find_failure_log(logs):
    ...
```

The current service uses timeline-based failure-log retrieval rather than relying solely on scanning every log.

The current imports used by the service include:

```python
from app.azure_devops import (
    get_latest_run,
    get_run_logs,
    get_run_timeline,
    get_failed_task_content,
)
```

The old `find_failure_log()` helper still exists in `app/azure_devops.py`, but it is no longer imported by `app/service.py`. It can remain as a legacy/fallback helper until its future use is reviewed.

### Current log-retrieval flow

1. Retrieve the latest pipeline run.
2. Check whether the run failed.
3. Retrieve its timeline and log metadata.
4. Identify the failed task through the timeline.
5. Retrieve the corresponding log content.
6. Pass that content to the analyzer.

This is more efficient than downloading every log and scanning them sequentially.

### Existing verification

- `get_latest_run()` works.
- `get_run_logs()` works and previously returned 11 log metadata objects.
- Log retrieval was tested against controlled pipeline failures.
- Authentication and network failure examples were classified successfully.

The current integration still needs stronger handling for missing timeline fields, multiple failed tasks, HTTP timeouts, and API errors.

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

### Database transaction handling

The insertion in `app/service.py` now uses a `try`/`except`/`finally` structure.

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

What this improves:

- If an exception occurs during the insertion, `rollback()` attempts to undo the uncommitted transaction.
- `raise` propagates the error rather than silently pretending the operation succeeded.
- The `finally` block attempts to close the cursor if it was successfully created.
- The database connection is closed whether the insertion succeeds or fails.

This improves resource cleanup and transaction safety over the earlier implementation, which closed resources only along the successful execution path.

The current implementation was manually tested after restoring the return dictionary, and the frontend displayed the analysis correctly while the history updated.

### Current behavior

- Successful runs return a success response without downloading logs or inserting a history row.
- Failed runs retrieve the timeline and logs.
- The service identifies the failed task's content.
- If no suitable failure log is found, the service returns a message.
- If a failure log is found, the analyzer classifies it.
- The analysis is inserted into PostgreSQL and committed.
- The cursor and connection are closed in the cleanup block.
- A new history row is created every time a failed run is successfully analyzed.

Repeated analysis of the same Azure DevOps run therefore creates duplicate history records. This is known and intentionally deferred.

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

The connection function is:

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

The query now uses:

```sql
ORDER BY analyzed_at DESC, id DESC
```

This orders the newest analysis timestamps first. If two records have the same timestamp, `id DESC` places the record with the higher ID first.

The tie-breaker is useful because timestamps may match at the precision displayed or stored.

### History retrieval process

The function:

1. Opens a database connection.
2. Creates a cursor.
3. Executes a `SELECT` query.
4. Retrieves rows using `fetchall()`.
5. Gets the returned column names from the cursor description.
6. Converts each row into a dictionary using `dict(zip(...))`.
7. Closes the cursor and connection.
8. Returns the history list.

The resulting list of dictionaries can be serialized by FastAPI into JSON.

A future improvement is to ensure the database connection and cursor are closed even if the history query raises an exception. This remains a backlog item; the recent transaction-cleanup change applies to the insertion in `app/service.py`.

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

The frontend now checks the HTTP status of both `/analyze` and `/history` requests before attempting to use the returned JSON.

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

The database sorts the records newest-first using:

```sql
ORDER BY analyzed_at DESC, id DESC
```

### Retry button

The analysis error screen includes a `RETRY` button which calls `analyzePipeline()` again.

The retry button was tested manually and is working.

### Current frontend behavior

The dashboard has:

- A dark dashboard-style interface.
- A latest pipeline analysis area.
- Loading, error, success, and failure displays for the analysis area.
- An **ANALYZE AGAIN** button.
- A **RETRY** button on the analysis error screen.
- An **Analysis History** section below the latest analysis.
- History loading feedback.
- History cards showing pipeline name, status, category, matched pattern, evidence, and analysis timestamp.
- A maximum of five visible history cards.
- History retrieved from PostgreSQL through FastAPI.
- History refreshed after an analysis request completes.

The frontend changes have been manually tested, and the user confirmed that the loading behavior and retry button work.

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

Example records included:

| ID | Run name | Status | Category |
|---:|---|---|---|
| 3 | `20260925.2` | Failed | Authentication |
| 2 | `20260925.2` | Failed | Authentication |
| 1 | `20260929.1` | Failed | Authentication |

The first two records refer to repeated analyses of the same Azure DevOps run. Their different `analyzed_at` timestamps reflect separate analysis requests.

This confirms that the history endpoint reads persisted database records rather than using hardcoded frontend examples.

The database history query now includes the additional `id DESC` tie-breaker. The frontend displays only the five newest records.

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
- Add request timeouts.
- Improve API failure handling.
- Consider appropriate concurrency.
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

### Latest test result

The latest test run completed successfully:

```text
7 passed in 0.30s
```

The existing automated tests cover the analyzer. Database and service-specific automated tests remain to be added.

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

The frontend includes a history loading state, refresh behavior, and a maximum of five displayed records. A visible error state specific to history requests remains a backlog item.

### Phase 6 — Later intelligence improvements

The rule-based analyzer is a baseline. Potential future improvements:

- Better pattern matching.
- Multiple pieces of evidence.
- Confidence or priority logic.
- Recurring failure detection.
- Historical context.
- A more intelligent classification layer.

Do not rush into AI/ML before the current application is reliable and understood.

---

## 21. Planned enterprise-like pipeline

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

---

## 22. Backlog — future improvements

These items are intentionally postponed so the current development work stays focused.

### Analyzer

- Reduce false positives further.
- Support additional failure patterns.
- Improve classification logic.
- Consider multiple evidence lines.
- Explore a smarter analysis layer after the baseline is reliable.

### Azure DevOps integration

- Add request timeouts.
- Handle API failures more gracefully.
- Handle missing timeline fields.
- Consider how to process multiple failed tasks.
- Consider stage/job-level information.
- Review whether any legacy log-retrieval functions can be removed once their callers have been checked.

### Database

- Review `get_connection()` and its configuration handling.
- Ensure history-query connections and cursors close even when queries fail.
- Decide how repeated analyses of the same pipeline run should be handled.
- Consider deduplication or distinguishing pipeline runs from analysis attempts.
- Decide whether successful pipeline runs should also be persisted.
- Add history filters, such as category, status, or date.
- Consider pagination if the history grows large.
- Add tests for service and database behavior.

### React frontend

- Add a visible error state if history cannot be retrieved.
- Improve the success UI.
- Improve failure-category presentation.
- Consider filters and search for historical records.
- Continue dashboard polish only when useful.
- Avoid unnecessary CSS cleanup.

### Pipeline

- Build a realistic multi-stage Azure DevOps pipeline.
- Add controlled failure scenarios.
- Capture richer logs.
- Demonstrate more categories than Authentication and Network.

### Project quality

- Improve error handling.
- Improve configuration management.
- Keep secrets out of Git.
- Add targeted automated tests.
- Add documentation where it supports implementation and academic demonstration.
- Prepare a full code walkthrough and viva explanation near the demo stage.

---

## 23. Current project checklist

```text
[✓] Python environment
[✓] Git
[✓] GitHub repository
[✓] Docker environment
[✓] Node/npm
[✓] Basic Python analyzer
[✓] Analyzer tests
[✓] Azure DevOps project
[✓] Azure DevOps pipeline
[✓] Azure DevOps REST API integration
[✓] PAT authentication
[✓] Failure log retrieval
[✓] Failure classification
[✓] FastAPI backend
[✓] CORS
[✓] React frontend
[✓] Latest-analysis loading state
[✓] Latest-analysis error state
[✓] Latest-analysis success state
[✓] Latest-analysis failure state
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
[✓] Seven existing automated tests pass
[✓] Code commit 1011807 pushed to GitHub
[ ] Correct and push the full project status document
[ ] Add visible history error UI
[ ] Review get_connection() configuration and reliability
[ ] Add database/service tests
[ ] Decide duplicate-history behavior
[ ] Decide successful-run persistence
[ ] Build enterprise-like pipeline
[ ] Improve analyzer intelligence
[ ] Final performance and UI polish
```

---

## 24. Exact current checkpoint

**Date:** 2026-10-21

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
- Both frontend requests check the HTTP response status.
- Database insertion now includes rollback and resource cleanup.
- The history query sorts by `analyzed_at DESC, id DESC`.
- The latest automated test run reports **7 passed in 0.30 seconds**.

### Latest code commit

```text
1011807 Improve history handling and database cleanup
```

This commit has been pushed to GitHub.

### Status document

The status document was restored locally from commit `1011807` after an accidentally shortened replacement was committed as `e4d85d5`.

The original comprehensive content should be preserved. The corrected full document has not yet been committed and pushed.

Before pushing the status document, review:

```powershell
git status
git diff --stat -- PROJECT_STATUS.md
git diff -- PROJECT_STATUS.md
```

Confirm that the diff contains only the intended status updates and that the original project details remain present.

### Immediate next steps

1. Finish reviewing and committing the corrected full status document.
2. Inspect `get_connection()` in `app/database.py`.
3. Improve backend reliability incrementally.
4. Add targeted database/service tests.
5. Continue building the realistic pipeline and expanding the analyzer when appropriate.

Do not revisit completed features unless a problem is discovered or a deliberate improvement is needed.

---

## 25. User preferences for this project

- Warm, informal, buddy-like tone.
- Be direct when something is unnecessary.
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
