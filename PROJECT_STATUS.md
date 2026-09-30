# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer --- Project Handoff / Status

**Last updated:** 2026-09-30
**Owner:** Anish Singh\
**Project path:** `D:\Pipeline-Failure-Analyzer`\
**GitHub:**
`https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git`

------------------------------------------------------------------------

## 1. Purpose of this file

This file is a handoff/context document for continuing the **Azure
DevOps Pipeline Failure Analyzer** project in a new ChatGPT conversation
if the original project chat becomes unavailable, paused, or limited.

When continuing from this file:

-   Do not restart the project from scratch.
-   Preserve the current architecture and working functionality unless a
    deliberate change is discussed.
-   Explain new concepts incrementally.
-   The user is learning Python and PostgreSQL from a beginner level.
-   The user prefers practical, direct explanations and wants to
    understand the code rather than blindly copy/paste it.
-   For Python explanations, **do not compare Python to Java or C++**.
    The user explicitly finds those comparisons overwhelming.
-   Do not unnecessarily polish/restructure working code when the
    current task is a new feature.
-   Keep postponed improvements as backlog items rather than derailing
    the current milestone.

------------------------------------------------------------------------

## 2. Project / academic context

The project is being developed as the user's Wipro BITS WILP / MTech
dissertation project.

### Chosen topic

**Azure DevOps Pipeline Failure Analyzer**

Original motivation:

> Avoid manually reading large Azure DevOps pipeline logs and identify
> the likely cause of a pipeline failure automatically.

The project is intended to be a genuine development project, not just
documentation.

The user wants:

-   Azure DevOps integration
-   Python/FastAPI backend
-   Rule-based failure analysis as a baseline
-   React frontend
-   PostgreSQL database
-   Historical analysis storage
-   Later, a more intelligent analysis layer
-   Realistic / enterprise-like Azure DevOps pipeline logs for the
    official demonstration
-   A project simple enough that the user can understand and defend
    every component in a viva

The user does **not** want an unnecessarily high-end AI system.

------------------------------------------------------------------------

## 3. Academic requirements learned so far

The BITS dissertation documents reviewed during September 2026 indicate:

-   The outline must define the problem, purpose/outcome, methodology,
    literature review/background, benefits, and a detailed 16-week plan.
-   The 16-week plan should contain identifiable activities, durations,
    and tangible deliverables.
-   The mid-semester evaluation occurs after approximately 8 weeks.
-   The final evaluation occurs after approximately 16 weeks.
-   Supervisor interaction, presentation, viva, report quality,
    technical content, creative/rational thinking, and ability to
    discuss alternatives/benefits/limitations matter.
-   The project should therefore produce measurable technical evidence
    as development progresses.

There was an administrative inconsistency in the supplied BITS
instructions concerning the number of examiners:

-   Immediate outline instructions mentioned **1 Wipro supervisor + 1
    Wipro examiner**.
-   Other mid/final instructions referred to **two examiners**.

This did **not** change the technical project roadmap.

------------------------------------------------------------------------

## 4. Current high-level architecture

Current architecture:

``` text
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

``` text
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

Eventually the React dashboard should be able to show current analysis
and historical pipeline analyses.

------------------------------------------------------------------------

## 5. Current local environment

Project:

``` text
D:\Pipeline-Failure-Analyzer
```

Expected project structure:

``` text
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

Installed versions / tools:

-   Python 3.13.15
-   pip 26.2.1
-   Git 2.55.0.windows.5
-   Node 24.21.0
-   npm 12.0.2
-   Docker Desktop 29.7.2
-   Docker Compose 5.5.1
-   WSL 2.7.14.0
-   FastAPI 0.141.1
-   Uvicorn 0.53.0
-   requests 2.34.2
-   React + Vite frontend
-   PostgreSQL 18 has now been installed
-   pgAdmin 4 is installed and working

The project uses a Python virtual environment:

``` text
.venv
```

The user generally works from PowerShell in the project directory.

------------------------------------------------------------------------

## 6. Git / GitHub status

Git branch:

``` text
main
```

GitHub repository:

``` text
https://github.com/AnishSingh2699/Pipeline-Failure-Analyzer.git
```

Git identity:

``` text
Name: Anish Singh
Email: anishs2699@gmail.com
```

Important commits so far:

``` text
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

Latest known Git state:

``` text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

The latest successful push was:

``` text
0d437a6..0dc0d1c main -> main
```

Windows Git produced harmless LF/CRLF warnings for some frontend files.

`.gitignore` includes at least:

``` text
.venv/
__pycache__/
.pytest_cache/
.env
.env.*
.vscode
frontend/node_modules/
frontend/dist/
```

------------------------------------------------------------------------

## 7. Azure DevOps environment

Organization:

``` text
anish-devops
```

Project:

``` text
Pipeline-Failure-Analyzer
```

Pipeline ID:

``` text
1
```

The project is currently connected to Azure DevOps through REST API
calls.

The current PAT is stored in the terminal environment and has **not**
been pasted into ChatGPT.

Current environment variable:

``` text
AZDO_PAT
```

Example of setting it in PowerShell:

``` powershell
$env:AZDO_PAT = "YOUR_ACTUAL_PAT"
```

Verify:

``` powershell
if ($env:AZDO_PAT) {
    Write-Host "PAT is set"
} else {
    Write-Host "PAT is NOT set"
}
```

Do NOT ask the user to paste the PAT.

If the terminal is closed, the session-level environment variable
disappears.

The current PAT was created with Build read-only scope and a 30-day
expiration.

------------------------------------------------------------------------

## 8. Authentication implementation

In `app/azure_devops.py`:

``` python
pat = os.environ["AZDO_PAT"]

auth_string = base64.b64encode(
    f":{pat}".encode()
).decode()

headers = {
    "Authorization": f"Basic {auth_string}"
}
```

Important concepts already explained to the user:

-   `f":{pat}"` creates a string like `:PAT`
-   Azure DevOps uses the PAT as the password portion of Basic
    Authentication
-   `.encode()` converts the string into bytes
-   `base64.b64encode()` encodes those bytes
-   `.decode()` converts the encoded bytes back into a string
-   `headers` is a Python dictionary containing the HTTP Authorization
    header
-   `requests.get(url, headers=headers)` sends that header
-   Base64 is **encoding, not encryption**

Supervisor-level explanation:

> We're authenticating to Azure DevOps using a Personal Access Token. We
> take the PAT from the environment variable, prepend a colon because
> Azure DevOps uses the PAT as the password portion of Basic
> Authentication, encode the resulting `:PAT` string using Base64, and
> then send it in the HTTP Authorization header with the Basic
> authentication scheme.

------------------------------------------------------------------------

## 9. Current Python analyzer

### `app/analyzer.py`

Current baseline analyzer:

``` python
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

This is intentionally a **rule-based baseline**.

The user deliberately removed broad patterns such as:

``` text
npm install
pip install
```

because they could create false positives.

Current analyzer behavior:

-   Splits the log into lines.
-   Checks each line.
-   Converts the line to lowercase.
-   Checks categories and keywords.
-   Returns immediately on the first matching failure.
-   Returns the matched category, pattern, and evidence line.
-   Returns `Unknown` when nothing matches.

The user understands the following concepts:

-   `splitlines()`
-   dictionaries
-   nested loops
-   `.lower()`
-   substring matching with `in`
-   `return`
-   `None`
-   function parameters and return values

Do not unnecessarily rewrite the analyzer while working on PostgreSQL.

------------------------------------------------------------------------

## 10. Azure DevOps integration

### `app/azure_devops.py`

Current implementation:

``` python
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

Each function has been tested independently:

-   `get_latest_run()` works.
-   `get_run_logs()` works and returned 11 log metadata objects.
-   `get_log_content()` worked for a specific log.
-   `find_failure_log()` works.

------------------------------------------------------------------------

## 11. Current service layer

### `app/service.py`

``` python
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

Important behavior:

-   Successful pipeline:
    -   stops after checking the run result
    -   does not download logs
-   Failed pipeline:
    -   gets logs
    -   finds a log containing `##[error]`
    -   sends that content to the analyzer
-   Failed pipeline with no usable failure log:
    -   returns a specific message
-   Analyzer cannot classify:
    -   returns `Unknown`

------------------------------------------------------------------------

## 12. Current FastAPI backend

### `app/main.py`

``` python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.service import analyze_latest_run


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
```

Run with:

``` powershell
uvicorn app.main:app --reload
```

Known working endpoints:

``` text
GET /
GET /analyze
```

CORS was fixed successfully for the React frontend.

`/favicon.ico` returning 404 was observed and is harmless.

------------------------------------------------------------------------

## 13. React frontend

The frontend is React + Vite.

Main flow:

``` text
index.html
   ↓
main.jsx
   ↓
<App />
```

### `frontend/src/main.jsx`

``` jsx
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

-   component
-   JSX
-   `useState`
-   `onClick`
-   `{value}`
-   conditional rendering
-   `fetch`
-   async functions
-   loading/error/success states
-   HMR

------------------------------------------------------------------------

## 14. Current frontend behavior

`frontend/src/App.jsx` currently has these states:

1.  Loading
2.  Error
3.  Success
4.  Failure / waiting

The application calls:

``` text
http://127.0.0.1:8000/analyze
```

The user specifically liked the loading state replacing the result area
while Azure DevOps is being queried.

Current intended behavior:

``` text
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

A previous bug occurred where the success response caused the failure UI
to access:

``` text
analysis.analysis.category
```

even though successful responses do not have `analysis`.

That was fixed by giving success its own conditional branch.

Current failure UI has successfully displayed:

``` text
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

``` text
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

``` text
.analysis
.analysis-grid
.analysis-card
```

This is not currently a problem because the JSX no longer renders those
elements.

**Do not spend time polishing/removing this CSS during PostgreSQL work
unless necessary.**

Success styling was intentionally deferred.

------------------------------------------------------------------------

## 16. Azure DevOps test pipelines

The user has tested multiple controlled pipeline outcomes.

### Authentication failure

``` yaml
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

``` text
Authentication
```

### Network failure

``` yaml
- script: |
    echo "ERROR: Connection timed out while connecting to the database."
    exit 1
  displayName: 'Simulate network failure'
```

The analyzer correctly classified it as:

``` text
Network
```

### Successful pipeline

``` yaml
- script: |
    echo "Pipeline completed successfully."
  displayName: 'Simulate successful pipeline'
```

The API returned:

``` json
{
  "status": "Succeeded",
  "message": "Pipeline completed successfully."
}
```

------------------------------------------------------------------------

## 17. Performance issue to remember

Failure analysis is currently relatively slow.

A failed pipeline can cause approximately 24 sequential Azure DevOps
requests because:

-   one request gets the latest run
-   one gets log metadata
-   each log can require a request for signed content metadata
-   then another request downloads the actual content
-   there were around 11 log entries

Success is much faster because the service stops after checking the
latest run result.

This is **not the current priority**.

Later optimization possibilities:

-   reduce unnecessary log requests
-   stop searching earlier
-   cache data
-   use appropriate concurrency
-   add timeouts
-   improve API usage

Do not optimize this before the database milestone unless the user
explicitly wants to.

------------------------------------------------------------------------

## 18. PostgreSQL --- CURRENT MILESTONE

### PostgreSQL Progress — 2026-09-30

* PostgreSQL 18 installed and working.
* pgAdmin 4 installed and working.
* Created database: `pipeline_analyzer`
* Using default `public` schema.
* Created table: `pipeline_runs`
* Table structure:

  * `id` — INTEGER, auto-generated identity, PRIMARY KEY
  * `run_id` — INTEGER, Azure DevOps pipeline run ID
  * `run_name` — TEXT
  * `status` — TEXT
  * `category` — TEXT
  * `matched_pattern` — TEXT, nullable
  * `evidence` — TEXT, nullable
  * `analyzed_at` — TIMESTAMP
* Verified table structure using `information_schema.columns`.
* Performed a manual test insert successfully.
* Installed Python PostgreSQL driver: `psycopg[binary]`.
* Created `app/database.py` with a reusable `get_connection()` function.
* Verified that Python can connect successfully to the PostgreSQL database.
* Updated `app/service.py` to persist pipeline analysis results into `pipeline_runs`.
* The application now:

  1. Retrieves the latest Azure DevOps pipeline run.
  2. Retrieves its logs.
  3. Finds the failure log.
  4. Runs the Python analyzer.
  5. Inserts the analysis result into PostgreSQL.
  6. Commits the transaction.
  7. Closes the cursor and database connection.
* Verified the complete Azure DevOps → analyzer → PostgreSQL flow through the `/analyze` endpoint.
* Verified that Python-created records are persisted in PostgreSQL.
* Example successful application-generated records currently have `id = 2` and `id = 3`.
* Important design decision: currently storing the analyzed result rather than the complete raw Azure DevOps pipeline logs.
* Current behavior inserts a new history record each time `/analyze` is executed. Deduplication/history behavior can be designed later.
* `requirements.txt` updated to include the PostgreSQL dependency.
* Automated analyzer tests: **7 passed**.
* Next major step: build the PostgreSQL history retrieval/API layer and connect it to the React dashboard.

### Current exact stopping point

**Date:** 2026-09-30

The project currently has a working end-to-end backend flow:

**Azure DevOps → FastAPI → Python analyzer → PostgreSQL**

Current functionality:

* FastAPI backend successfully communicates with Azure DevOps.
* Azure DevOps pipeline runs and logs are retrieved successfully.
* The Python rule-based analyzer identifies failure categories and matching evidence.
* PostgreSQL 18 is connected to the Python backend using `psycopg[binary]`.
* `app/database.py` provides a reusable `get_connection()` function.
* `app/service.py` stores analyzed failed pipeline results in the `pipeline_runs` table.
* Database transactions are committed and the cursor/database connection are closed after insertion.
* React frontend successfully calls `/analyze` and displays the analysis result.
* PostgreSQL persistence was tested successfully:

  * Manual test row: `id = 1`
  * Application-generated rows: `id = 2` and `id = 3`
* `requirements.txt` now includes the PostgreSQL dependency.
* Automated analyzer tests currently pass: **7/7**.

Current known behavior:

* Each `/analyze` request currently creates a new database history record for the same pipeline run.
* Successful pipeline runs currently return before the database insertion logic, so only failed runs are being persisted.
* These behaviors are intentional for the current milestone and can be refined later.

### Next planned work

1. Design/review the PostgreSQL history retrieval flow.
2. Add a FastAPI endpoint to retrieve stored pipeline analyses.
3. Connect the React dashboard to the stored history.
4. Improve the dashboard using real historical analysis data.
5. Later consider deduplication, successful-run persistence, and analyzer improvements.

------------------------------------------------------------------------

## 19. PostgreSQL learning plan

The user has never worked with PostgreSQL before.

The database is being taught from zero, incrementally.

### Phase 1 --- PostgreSQL basics — COMPLETED

- Created `pipeline_analyzer`
- Understood database/schema/table concepts
- Used pgAdmin Query Tool
- Learned basic SQL relevant to the project:
  - `CREATE TABLE`
  - `INSERT`
  - `SELECT`
  - `WHERE`
  - `ORDER BY`
- Learned primary keys, identity columns, NULL values, constraints, and data types.

### Phase 2 --- Design our project table — COMPLETED

Created:

`pipeline_runs`

Fields:

- `id`
- `run_id`
- `run_name`
- `status`
- `category`
- `matched_pattern`
- `evidence`
- `analyzed_at`

### Phase 3 --- Python/FastAPI connection — COMPLETED

Connected:

FastAPI
↓
PostgreSQL

The application successfully stores analyzed failed pipeline results.

### Phase 4 --- Retrieve history — NEXT

Instead of only showing the latest analysis:

Azure DevOps
↓
Analyzer
↓
PostgreSQL
↓
History

### Phase 5 --- React history

Eventually show stored analyses in the dashboard.

### Phase 6 --- Later intelligence improvements

The current rule-based analyzer is a baseline.

Later the project can become more intelligent through improvements such as:

- better pattern matching
- multiple pieces of evidence
- confidence/priority logic
- recurring failure detection
- historical context
- smarter classification

Do not rush into AI/ML.

------------------------------------------------------------------------

## 20. Planned enterprise-like pipeline

For the official demonstration, the current tiny test pipeline should
eventually be replaced or supplemented by a more realistic pipeline.

Planned conceptual structure:

``` text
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

``` text
Build
Dependency
Authentication
Network
Test
Docker
Deployment
```

The goal is realistic-looking Azure DevOps logs and multiple failure
scenarios without introducing unnecessary complexity.

------------------------------------------------------------------------

## 21. Important backlog / future improvements

These are intentionally postponed.

### Analyzer

-   Reduce false positives further.
-   Support more failure patterns.
-   Improve classification logic.
-   Eventually add more intelligent analysis.

### Azure DevOps integration

-   Reduce failure-analysis API calls.
-   Improve performance.
-   Add request timeouts.
-   Handle API failures more gracefully.
-   Potentially retrieve more structured run/stage information.

### Database

- Historical analyses.
- Query/filter history.
- Recurring failure tracking.
- Deduplication of repeated analysis records.
- Decide whether successful pipeline runs should also be persisted.

### React

-   Better success UI.
-   Analysis history.
-   Failure-category presentation.
-   More polished dashboard.
-   Better loading indication.
-   Possibly pipeline/stage visualization.

### Pipeline

-   Build realistic multi-stage pipeline.
-   Add realistic failure scenarios.
-   Capture richer logs.

### Project quality

-   Add tests around service/database behavior.
-   Improve error handling.
-   Improve configuration management.
-   Keep secrets out of Git.
-   Add documentation only where it supports the implementation.

------------------------------------------------------------------------

## 22. Current project status summary

``` text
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
[✓] Loading state
[✓] Error state
[✓] Success state
[✓] Failure state
[✓] Authentication failure tested
[✓] Network failure tested
[✓] Successful pipeline tested
[✓] GitHub push
[✓] PostgreSQL installed
[✓] pgAdmin working
[✓] Create project database
[✓] Create database table(s)
[✓] Learn/connect SQL
[✓] Connect FastAPI to PostgreSQL
[✓] Store analyses
[ ] Retrieve history
[ ] React history UI
[ ] Enterprise-like pipeline
[ ] Improve analyzer intelligence
[ ] Final performance/polish
```

------------------------------------------------------------------------

## 23. How to continue this project in a new ChatGPT conversation

If the original project chat becomes unavailable, upload or paste this
file and say:

> "This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline
> Failure Analyzer. Continue from the exact current checkpoint. I am
> learning Python and PostgreSQL, so explain things incrementally. Do
> not compare Python to Java/C++. Don't restart completed work."

The immediate next checkpoint is:

PostgreSQL persistence working
    ↓
Build history retrieval/API endpoint
    ↓
Connect PostgreSQL history to React
    ↓
Display historical analyses in the dashboard

------------------------------------------------------------------------

## 24. User preferences for this project

-   Warm, buddy-like tone is good.
-   Be direct when something is unnecessary.
-   Avoid corporate jargon.
-   Avoid exaggerated praise.
-   Explain technical concepts in simple language.
-   User is comfortable being told when something is a bad idea.
-   User wants to understand what each piece of code does.
-   User often wants to type code manually instead of blindly copying
    it.
-   Re-explain concepts when needed; forgetting details between sessions
    is normal.
-   **Python explanations only. No Java/C++ comparisons.**
-   PostgreSQL is completely new to the user, so start from
    fundamentals.
-   Avoid dumping a huge implementation all at once.
-   Keep the current task focused.
-   If a polish/refactor idea is not necessary for the current
    milestone, put it on the backlog and continue.
