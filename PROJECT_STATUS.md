# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer — Project Handoff / Status

**Last updated:** 2026-10-20  
**Owner:** Anish Singh  
**Project path:** `D:\Pipeline-Failure-Analyzer`  
**GitHub:**  
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

---

## 1. Purpose of this file

This is the project's handoff and continuity document. Use it to continue work in a new ChatGPT conversation if the original project chat becomes unavailable, paused, or limited.

When continuing:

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

The project now has a working path from Azure DevOps to PostgreSQL and back to the React dashboard.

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

The React dashboard displays the latest analysis separately from the historical records.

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

Important existing commits, oldest to newest:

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

### Current Git status — 2026-10-20

The history feature has been implemented locally, but **the latest changes have not yet been committed or pushed**.

The most recent `git status` showed:

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
    modified: app/database.py
    modified: app/main.py
    modified: frontend/src/App.css
    modified: frontend/src/App.jsx

no changes added to commit
```

The latest test run returned:

```text
7 passed in 0.19s
```

The four modified files are the intended changes for the history milestone.

The user reviewed `git diff`. Git produced harmless LF/CRLF line-ending warnings for the frontend files.

### Pending commit

After reviewing the final diff and confirming the tests still pass, stage and commit the four intended files:

```powershell
git add app/database.py app/main.py frontend/src/App.jsx frontend/src/App.css
git commit -m "Add pipeline analysis history dashboard"
git status
git log -1 --oneline
```

Then, if the commit is correct, push it:

```powershell
git push origin main
```

Do not claim the commit or push has happened until the commands succeed.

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

Explicitly staging the four intended files avoids accidentally committing secrets or unrelated changes.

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

Check whether it is set:

```powershell
if ($env:AZDO_PAT) {
    Write-Host "PAT is set"
} else {
    Write-Host "PAT is NOT set"
}
```

The actual PAT has not been shared in ChatGPT. **Never ask the user to paste it.**

The PAT has Build read-only scope and a 30-day expiration. A session-level environment variable disappears when the relevant terminal session closes.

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

Current implementation:

```python
import os
import base64

import requests


ORGANIZATION = "anish-devops"
PROJECT = "Pipeline-Failure-Analyzer"
PIPELINE_ID = 1

pat = os.environ["AZDO_PAT"]

auth_string = base64.b64encode(f":{pat}".encode()).decode()

headers = {
    "Authorization": f"Basic {auth_string}"
}


def get_latest_run():
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{PIPELINE_ID}/runs?api-version=7.1"
    )

    response = requests.get(url, headers=headers)

    response.raise_for_status()

    data = response.json()

    return data["value"][0]


def get_run_logs(run_id):
    url = (
        f"https://dev.azure.com/{ORGANIZATION}/{PROJECT}"
        f"/_apis/pipelines/{PIPELINE_ID}/runs/{run_id}/logs"
        f"?api-version=7.1"
    )

    response = requests.get(url, headers=headers)

    response.raise_for_status()

    return response.json()["logs"]


def get_log_content(log):
    log_url = log["url"] + "?$expand=signedContent&api-version=7.1"

    response = requests.get(log_url, headers=headers)

    response.raise_for_status()

    log_data = response.json()

    signed_url = log_data["signedContent"]["url"]

    content_response = requests.get(signed_url)

    content_response.raise_for_status()

    return content_response.text


def find_failure_log(logs):
    for log in logs:
        content = get_log_content(log)

        if "##[error]" in content:
            return content

    return None
```

These functions have been tested independently:

- `get_latest_run()` works.
- `get_run_logs()` works and returned 11 log metadata objects.
- `get_log_content()` worked for a specific log.
- `find_failure_log()` works.

A failed run can require many sequential API requests. Performance improvements are deferred to the backlog.

---

## 10. Current service layer and persistence

File:

```text
app/service.py
```

The service retrieves the latest pipeline run, finds a failure log when needed, analyzes it, and stores the result in PostgreSQL.

Current implementation:

```python
from app.azure_devops import (
    get_latest_run,
    get_run_logs,
    find_failure_log,
)

from app.analyzer import analyze_log
from app.database import get_connection


def analyze_latest_run():
    run = get_latest_run()

    if run["result"] != "failed":
        return {
            "status": "Succeeded",
            "message": "Pipeline completed successfully.",
        }

    logs = get_run_logs(run["id"])
    failure_log = find_failure_log(logs)

    if failure_log is None:
        return {
            "status": "Failed",
            "message": "Pipeline failed, but no failure log was found.",
        }

    analysis = analyze_log(failure_log)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO pipeline_runs (
            run_id,
            run_name,
            status,
            category,
            matched_pattern,
            evidence,
            analyzed_at
        )
        VALUES (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            CURRENT_TIMESTAMP
        )
        """,
        (
            run["id"],
            run["name"],
            "Failed",
            analysis["category"],
            analysis["matched_pattern"],
            analysis["evidence"],
        )
    )

    connection.commit()
    cursor.close()
    connection.close()

    return {
        "status": "Failed",
        "run_id": run["id"],
        "run_name": run["name"],
        "analysis": analysis,
    }
```

Current behavior:

- Successful runs return a success response without downloading logs or inserting a history row.
- Failed runs retrieve logs and search for a log containing `##[error]`.
- If no suitable failure log is found, the service returns a message.
- If a failure log is found, the analyzer classifies it.
- The analysis is inserted into PostgreSQL and committed.
- The cursor and connection are closed after insertion.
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

The file currently contains a reusable connection function and the new history retrieval function:

```python
import os
import psycopg

password = os.environ["POSTGRES_PASSWORD"]

host = "localhost"
port = 5432
database = "pipeline_analyzer"
username = "postgres"


def get_connection():
    return psycopg.connect(
        host=host,
        port=port,
        dbname=database,
        user=username,
        password=password
    )


def get_pipeline_history():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            run_id,
            run_name,
            status,
            category,
            matched_pattern,
            evidence,
            analyzed_at
        FROM pipeline_runs
        ORDER BY analyzed_at DESC
        """
    )

    rows = cursor.fetchall()

    column_names = [column.name for column in cursor.description]

    history = [
        dict(zip(column_names, row))
        for row in rows
    ]

    cursor.close()
    connection.close()

    return history
```

The history query returns all saved analysis records, newest first.

The function:

1. Opens a database connection.
2. Creates a cursor.
3. Executes a `SELECT` query.
4. Retrieves all rows using `fetchall()`.
5. Gets the returned column names from `cursor.description`.
6. Converts each row into a dictionary using `dict(zip(...))`.
7. Closes the cursor and connection.
8. Returns the history list.

The resulting list of dictionaries can be serialized by FastAPI into JSON.

A future improvement is to ensure the database connection and cursor are closed even if the query raises an exception. This is not the current milestone's priority.

---

## 12. Current FastAPI backend

File:

```text
app/main.py
```

Current implementation:

```python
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
```

### Working endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Confirms the API is running |
| `GET /analyze` | Analyzes the latest Azure DevOps pipeline run |
| `GET /history` | Retrieves stored analysis records from PostgreSQL |

CORS has been configured for the Vite frontend at `http://localhost:5173`.

A `/favicon.ico` 404 was observed previously and is harmless.

---

## 13. React frontend and current history implementation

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

### Current `frontend/src/App.jsx` additions

The component imports both React hooks:

```jsx
import { useState, useEffect } from 'react'
```

It has a history state:

```jsx
const [history, setHistory] = useState([])
```

It fetches the stored history from the backend:

```jsx
const fetchHistory = async () => {
  try {
    const response = await fetch('http://127.0.0.1:8000/history')
    const data = await response.json()

    setHistory(data)
  } catch (err) {
    console.error("Unable to fetch history:", err)
  }
}
```

The component loads history when the dashboard first opens:

```jsx
useEffect(() => {
  fetchHistory()
}, [])
```

The empty dependency array means the effect runs when the component mounts, with the usual React Strict Mode development caveat that it may run more than once during development.

The `analyzePipeline` function also calls `fetchHistory()` after successfully receiving and setting the latest analysis response:

```jsx
setAnalysis(data)
await fetchHistory()
```

This refreshes the history after an analysis request completes.

### History rendering

The history section is rendered below the latest-analysis area:

```jsx
<section className='history-section'>
  <h2>Analysis History</h2>

  {history.length === 0 ? (
    <p>No analysis history found.</p>
  ) : (
    history.map((item) => (
      <div className='history-card' key={item.id}>
        <h3>{item.run_name}</h3>
        <p>Status: {item.status}</p>
        <p>Category: {item.category}</p>
        <p>Pattern: {item.matched_pattern}</p>
        <p>Evidence: {item.evidence}</p>
        <p>Analyzed at: {item.analyzed_at}</p>
      </div>
    ))
  )}
</section>
```

The history state is a JavaScript array. Each `item` represents an object corresponding to one database record returned by the `/history` endpoint.

### Current frontend behavior

The dashboard has:

- A dark dashboard-style interface.
- A latest pipeline analysis area.
- Loading, error, success, and failure displays for the analysis area.
- An **ANALYZE AGAIN** button.
- An **Analysis History** section below the latest analysis.
- Styled history cards showing pipeline name, status, category, matched pattern, evidence, and analysis timestamp.
- History retrieved from the actual PostgreSQL database through FastAPI.

### Current known UI limitation

The latest-analysis area displays its loading state while a pipeline analysis is running. **The history section does not currently display its own loading state.**

The history section can remain visible with its previous data while the latest analysis is loading. This is acceptable for now and has been deliberately postponed for a later UI improvement.

The history refresh is requested after `setAnalysis(data)` in `analyzePipeline`. The loading indicator currently applies to the main analysis area, not the history section.

Another known limitation: if the history request fails, the error is logged to the browser console. The UI does not yet have a separate visible history error state.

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

The history cards now match the dashboard's dark styling and display the records in separate, centered cards.

A responsive media query adjusts the page padding and card padding on smaller screens.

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

Duplicate handling is a future design decision.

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

Failed-pipeline analysis is relatively slow because the current integration can make approximately 24 sequential Azure DevOps requests:

- One request to retrieve the latest run.
- One request to retrieve log metadata.
- Potentially one request for signed-content metadata for each log.
- Potentially another request to download each log's content.

There were approximately 11 log entries in the tested run.

Successful runs are faster because the service stops after checking the run result.

This is not the current priority.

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

The original plan was to build a history retrieval endpoint and connect it to React. That work has now been implemented and tested manually.

Completed:

- Added `get_pipeline_history()` to `app/database.py`.
- Selected all eight table columns from `pipeline_runs`.
- Sorted records by `analyzed_at DESC`.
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
- Confirmed the history displays actual PostgreSQL records in the browser.

### Latest test result

The most recent test run completed successfully:

```text
7 passed in 0.19s
```

The history feature has not yet been committed or pushed to GitHub as of this handoff.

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

### Phase 5 — React history display: IMPLEMENTED

Connected React to the history endpoint and rendered styled history cards.

The current history display works. Its own loading and visible error states remain backlog items.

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

- Reduce unnecessary API requests.
- Improve analysis speed.
- Add request timeouts.
- Handle API failures more gracefully.
- Consider stage/job-level information.

### Database

- Decide how repeated analyses of the same pipeline run should be handled.
- Consider deduplication or distinguishing pipeline runs from analysis attempts.
- Decide whether successful pipeline runs should also be persisted.
- Add history filters, such as category, status, or date.
- Consider pagination if the history grows large.
- Ensure connections and cursors close even when queries fail.
- Add tests for service and database behavior.

### React frontend

- Add a separate loading indicator for the history section.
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
[✓] Authentication failure tested
[✓] Network failure tested
[✓] Successful pipeline tested
[✓] GitHub push for previous milestones
[✓] PostgreSQL installed
[✓] pgAdmin working
[✓] Create project database
[✓] Create pipeline_runs table
[✓] Connect Python to PostgreSQL
[✓] Persist failed-run analyses
[✓] Retrieve history from PostgreSQL
[✓] FastAPI GET /history endpoint
[✓] React history retrieval
[✓] React history cards
[✓] History card styling
[✓] Refresh history after analysis response
[✓] Seven existing automated tests pass
[ ] Commit history feature
[ ] Push history feature to GitHub
[ ] Add history-specific loading/error UI
[ ] Decide duplicate-history behavior
[ ] Decide successful-run persistence
[ ] Add database/service tests
[ ] Build enterprise-like pipeline
[ ] Improve analyzer intelligence
[ ] Final performance and UI polish
```

---

## 24. Exact current checkpoint

**Date:** 2026-10-20

The project has progressed beyond the original PostgreSQL persistence milestone.

### Working end-to-end functionality

- FastAPI communicates with Azure DevOps.
- The latest pipeline run is retrieved.
- Failed pipeline logs are retrieved and analyzed.
- The Python rule-based analyzer identifies the likely failure category and matching evidence.
- Failed-run analyses are stored in PostgreSQL.
- `GET /history` retrieves saved records from PostgreSQL.
- React retrieves the history and displays it in styled cards.
- The dashboard continues to display the latest analysis separately from history.
- History is requested again after the analysis response is received.
- The latest automated test run reports **7 passed**.

### Current local changes

The following files are modified and awaiting commit:

```text
app/database.py
app/main.py
frontend/src/App.jsx
frontend/src/App.css
```

The current branch is `main`, and before these local modifications the branch was up to date with `origin/main`.

The history feature has not yet been committed or pushed.

### Immediate next steps

1. Confirm the final code changes and run `pytest`.
2. Review `git diff` and `git status`.
3. Commit the four intended files.
4. Push to GitHub and verify the working tree is clean.
5. Continue with the next useful feature rather than spending too long polishing the current one.

The separate history loading indicator is deliberately postponed.

---

## 25. How to continue in a new ChatGPT conversation

If the original project chat becomes unavailable, provide this file and say:

> This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline Failure Analyzer. Continue from the exact current checkpoint. I am learning Python, PostgreSQL, and React, so explain things incrementally. Do not compare Python to Java/C++. Do not restart completed work. Keep improvements that are not necessary for the current milestone in the backlog.

The immediate checkpoint is:

```text
Azure DevOps integration
        ↓
Rule-based failure analysis
        ↓
PostgreSQL persistence
        ↓
FastAPI history endpoint
        ↓
React history cards
        ↓
Commit and push the current changes
```

---

## 26. User preferences for this project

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
