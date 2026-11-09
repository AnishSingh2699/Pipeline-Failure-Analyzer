# PROJECT_STATUS.md

## Azure DevOps Pipeline Failure Analyzer --- Project Handoff / Status

**Last updated:** 2026-11-08\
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
|   +-- analyzer.py
|   +-- azure_devops.py
|   +-- database.py
|   +-- main.py
|   +-- service.py

+-- tests/
|   +-- __init__.py
|   +-- test_analyzer.py
|   +-- test_database.py
|   +-- test_dataset.py
|   +-- test_main.py
|   +-- test_service.py
|
+-- pipeline.log
+-- .gitignore
+-- README.md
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
46f5b67 Add pipeline analysis history dashboard
a8f90de Optimize pipeline failure log retrieval
```

Latest known Git state:

``` text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Latest successful push (2026-10-20):

``` text
46f5b67..a8f90de main -> main
```

The latest commit is `a8f90de Optimize pipeline failure log retrieval`.
It was pushed successfully to `origin/main`. After the push, `git status`
reported that the branch was up to date and the working tree was clean.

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

Current functions:

- `get_latest_run()` — retrieves the latest run for pipeline ID `1`.
- `get_run_logs(run_id)` — retrieves log metadata for the run.
- `get_run_timeline(build_id)` — calls the Azure DevOps Build Timeline API
  and returns the timeline records.
- `get_failed_task_log(timeline)` — finds the first record where
  `type == "Task"` and `result == "failed"`, then returns its log ID.
- `get_log_content(log)` — obtains a signed content URL and downloads the
  log text.
- `get_failed_task_content(timeline, logs)` — matches the failed task's
  log ID to the returned log metadata and downloads only that log.
- `find_failure_log(logs)` — old sequential-search implementation kept
  temporarily as a fallback/reference; the current service no longer calls it.

Authentication still uses the `AZDO_PAT` environment variable and Basic
Authentication header described above. Do not paste the PAT into chat or
commit it to Git.

### Timeline-based log retrieval optimization (completed 2026-10-20)

Previously, `find_failure_log()` downloaded logs one by one until it found
one containing `##[error]`. Each log needed two HTTP requests: one to get
signed-content metadata and another to download the log. This led to
roughly 21.29 seconds for one observed failed run.

The current flow uses the timeline to identify the failed task first. In
the test run, the timeline identified the task `Simulate authentication
failure`, with `result: failed`, `errorCount: 1`, and log ID `7`. The
service then downloads that log only.

Observed comparison (timings vary with network/API response time):

``` text
Before: 21.29 seconds
After:   3.36 seconds
Improvement: approximately 84% less elapsed time (about 6.3x faster)
```

After removing temporary timing prints, the user tested the frontend
again and confirmed the analysis still completed in about 3 seconds,
showing the `Authentication` category and the correct evidence line:

``` text
2026-09-25T10:12:12.8136806Z ERROR: Authentication failed while accessing the deployment service.
```

The timeline-based flow is working and committed. The old
`find_failure_log()` function is currently unused by the service and can
be removed later after confirming it is not used elsewhere. Check for an
unused `ThreadPoolExecutor` import in `app/azure_devops.py` and remove it
if it is still present; concurrency was tried and reverted because it
was slower in the observed test.

------------------------------------------------------------------------

## 11. Current service layer

### `app/service.py`

Current failed-run flow in `analyze_latest_run()`:

1. Get the latest run with `get_latest_run()`.
2. If the run did not fail, return the successful-run response without
   downloading logs.
3. For a failed run, fetch its timeline with `get_run_timeline(run["id"])`.
4. Fetch the log metadata list with `get_run_logs(run["id"])`.
5. Call `get_failed_task_content(timeline, logs)` to retrieve only the
   log associated with the first failed task.
6. Pass the retrieved log text to `analyze_log()`.
7. Save the analysis to PostgreSQL table `pipeline_runs`.
8. Return the run details and analysis to the frontend.

Temporary `time.perf_counter()` instrumentation and timing prints have
been removed from both `app/service.py` and `app/azure_devops.py`. The
working optimization should not be replaced with the old
`find_failure_log(logs)` call; doing so would download logs sequentially
again and undo the performance improvement.

The user has confirmed that the frontend still displays the correct
Authentication category and evidence after this change.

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
GET /history
```

`GET /history` returns saved analyses from PostgreSQL for the React
history section.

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
http://127.0.0.1:8000/history
```

The dashboard includes the pipeline analysis view and a history section
backed by the FastAPI `/history` endpoint and PostgreSQL. The history UI
has already been implemented and committed; it is not a pending task.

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

## 17. Performance optimization (completed 2026-10-20)

The initial failure-analysis path took about 21.29 seconds in one
measured run because it downloaded several logs sequentially. Each log
required two HTTP requests to retrieve its content.

The user inspected Azure DevOps timeline records and confirmed that the
timeline identifies failed tasks, including their log IDs. The service
was updated to use this timeline and retrieve only the log for the first
failed task.

Observed result:

``` text
Before optimization: 21.29 seconds
After optimization:   3.36 seconds
After cleanup test:   about 3 seconds
```

This is an observed improvement of approximately 84% for that test, not
a guaranteed fixed runtime. Azure DevOps/network response times vary.
The correct Authentication classification and evidence were verified in
the frontend after the optimization and after temporary timing/debug
prints were removed.

The following are still possible future improvements, not required for
the next session:

- Add HTTP request timeouts.
- Handle Azure DevOps API failures more gracefully.
- Handle multiple failed tasks and unusual/missing timeline log fields.
- Remove unused legacy `find_failure_log()` once no other caller needs it.

------------------------------------------------------------------------

## 18. PostgreSQL and persistence (implemented)

PostgreSQL 18 is installed and pgAdmin 4 works. The server instance is
named `ps18`; the project database is `pipeline_analyzer`.

The project uses the `pipeline_runs` table to store failed-run analysis
results. The current insert uses these columns:

``` text
run_id
run_name
status
category
matched_pattern
evidence
analyzed_at
```

The FastAPI service connects through `app/database.py`, saves a failed
run's analysis, commits the transaction, and closes the cursor and
connection. The history retrieval code returns stored records ordered
with the newest analysis first.

The current API includes `GET /history`, and the React dashboard displays
the stored history. These are completed features, not pending tasks.

The user is new to PostgreSQL and benefits from short explanations of
SQL/database concepts when new changes require them. Do not re-teach or
rebuild the database from scratch.

------------------------------------------------------------------------

## 19. Current testing and verification

- The existing analyzer test suite previously reported **7 passing tests**.
- The user has manually verified successful pipeline handling.
- Authentication failure is classified as `Authentication` with the
  correct matching pattern and evidence line.
- Network failure has been tested and classified as `Network`.
- The `/history` endpoint and React history view were implemented and
  committed before the latest performance optimization.
- After the 2026-10-20 timeline optimization, the frontend again showed
  the expected Authentication category and evidence, and analysis took
  about 3 seconds.
- No new `pytest` run was reported during the latest optimization
  session; run tests when convenient before a larger change.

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

-   Add request timeouts.
-   Handle API failures more gracefully.
-   Handle multiple failed tasks and unusual/missing timeline log fields.
-   Potentially retrieve richer structured run/stage information.

### Database

-   Add history filters/search if useful.
-   Track recurring failure patterns across historical analyses.

### React

-   Add a Retry button/action for API errors so users can retry without
    reloading the page (next proposed task).
-   Improve success UI if needed.
-   Add more polished failure-category presentation if useful.
-   Possibly add pipeline/stage visualization.
-   Defer cosmetic polish unless it supports a feature or demo.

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
[✓] Latest optimization committed and pushed
[✓] Git working tree clean after push
[ ] Frontend retry action for API errors
[ ] Add request timeouts / improve API error handling
[ ] Handle multiple failed tasks and missing timeline log fields robustly
[ ] More service/database tests as needed
[ ] Enterprise-like multi-stage demo pipeline
[ ] Expand analyzer patterns and improve intelligence later
[ ] Final evaluation, documentation, and polish
```

### Latest Git checkpoint (2026-10-20)

``` text
Commit: a8f90de
Message: Optimize pipeline failure log retrieval
Branch: main
Remote: origin/main
Status: up to date with origin/main; working tree clean
```

The commit changed `app/azure_devops.py` and `app/service.py` and was
successfully pushed to GitHub. The project status document itself was
updated separately as a handoff artifact and may need to be copied into
the local project root if the user keeps a local copy there.

------------------------------------------------------------------------

## 23. How to continue this project in a new ChatGPT conversation

If the original project chat becomes unavailable, upload or paste this
file and say:

> "This is the current PROJECT_STATUS.md for my Azure DevOps Pipeline
> Failure Analyzer. Continue from the exact current checkpoint. I am
> learning Python and PostgreSQL, so explain things incrementally. Do
> not compare Python to Java/C++. Don't restart completed work."

The current checkpoint is:

``` text
PostgreSQL persistence + history UI working
    ↓
Timeline-based failed-task log retrieval working (~3 seconds)
    ↓
Commit a8f90de pushed; working tree clean
    ↓
NEXT: implement a frontend Retry action for API errors
```

Start from this checkpoint. Do not recreate the database, history API,
or React history UI. The user is tired after approximately two hours of
work and plans to resume in the next session. Begin with the retry-button
work by inspecting the current `frontend/src/App.jsx` error state and
Analyze handler; explain one small change at a time. Do not assume a
retry button already exists.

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


------------------------------------------------------------------------

## 25. Current project update (2026-11-08)

> This section supersedes the older checkpoint and roadmap notes above
> where they conflict. Earlier sections are retained as project history;
> they describe the state at the time they were written.

### Current implementation status

The project has progressed substantially since the October 20 checkpoint.
The current working baseline includes:

- Azure DevOps integration using the `AZDO_PAT` environment variable.
- Timeline-based failed-task log retrieval, avoiding the older sequential
  scan of every log.
- FastAPI backend, React dashboard, PostgreSQL persistence, and history UI.
- Backend handling for Azure DevOps timeouts/request failures and database
  errors, with transaction rollback and resource cleanup.
- Analyzer categories: `Dependency`, `Authentication`, `Network`, `Build`,
  and `Unknown`.
- Rule-based analyzer that returns a likely category, matched pattern,
  and evidence line for recognized failures.
- Analyzer handling for severity levels, informational/warning lines,
  specific diagnostics versus generic build summaries, and multiple
  failure indicators according to the current test-covered rules.
- Expanded synthetic test coverage for Docker and npm failure scenarios.
- A separate curated evaluation dataset and `evaluate_dataset.py` script.

### Latest verified test/evaluation results

As reported by the user on 2026-11-08:

```text
pytest
80 passed

python evaluate_dataset.py
Total examples: 34
Correct predictions: 34
Incorrect predictions: 0
Accuracy: 100.00%
```

The 34-example evaluation dataset currently reports:

| Category | Correct / Total |
|---|---:|
| Dependency | 6 / 6 |
| Authentication | 7 / 7 |
| Network | 7 / 7 |
| Build | 6 / 6 |
| Unknown | 8 / 8 |

Important evaluation qualification:

- The 100% result applies only to the current 34 curated examples.
- The evaluation dataset has not yet been expanded to include every
  recently added Docker, npm, false-positive, and mixed-severity test.
- These are controlled/synthetic examples, not a representative sample
  of real enterprise pipeline logs.
- Do not present this result as 100% real-world accuracy.

### Analyzer selection logic update

The analyzer previously selected a match using severity, line position,
then keyword length. A regression case showed that a later generic line
such as `Compilation failed.` could override a more useful TypeScript
compiler diagnostic.

The selection priority now includes a diagnostic-specificity component:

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

Specific diagnostic matches are preferred over these generic summaries
when severity is equal. Regression tests cover TypeScript and npm
examples where a concrete diagnostic should win over a generic build
summary. This remains a deliberately simple heuristic, not general
semantic understanding of logs.

### Recent test scenario additions

Docker scenarios include:

- Missing file in Docker build context (`Build`).
- Docker registry authentication failures (`Authentication`).
- Registry DNS resolution failures (`Network`).
- Docker daemon connection failures (`Network` under the current broad
  category design).
- Image push permission denied (`Authentication`).
- Missing Python dependency during Docker build (`Dependency`).
- Invalid Dockerfile instruction (`Build`).

npm/TypeScript scenarios include:

- Dependency tree resolution failure (`Dependency`).
- Missing npm build script (`Build`).
- npm registry 401 response (`Authentication`).
- npm registry `ECONNREFUSED` (`Network`).
- Unavailable package version (`Dependency`).
- TypeScript compiler diagnostic followed by a generic compilation
  summary (`Build`, with the concrete diagnostic selected).

Additional analyzer tests cover informational/warning lines, genuine
errors followed by recovery messages, multiple error categories, and
error-versus-warning severity. The analyzer currently preserves genuine
failure evidence even if a later log line says a retry succeeded; it does
not determine whether the overall pipeline eventually recovered or
succeeded. That distinction remains a possible future capability.

### Latest Git checkpoint known to the project

The latest previously confirmed pushed commit, before the November 8
work, was:

```text
d174073 Improve analyzer and add dataset evaluation
```

The November 8 Docker/npm scenario additions, analyzer selection-priority
change, and additional regression tests were made after that checkpoint.
They were not confirmed committed or pushed in the available session
context. Verify the actual local Git state before committing; do not
assume the working tree is clean or that the remote is current.

### Updated roadmap

The next development stages are:

1. **Improve evaluation framework and dataset.** Expand
   `datasets/pipeline_logs.json` to include representative positive,
   negative/Unknown, Docker, npm, and mixed-severity examples. Extend
   `evaluate_dataset.py` to report per-category precision, recall, and
   F1-score alongside accuracy and a confusion matrix. Keep the dataset
   curated and clearly label its limitations.
2. **Refine analyzer from evaluation findings.** Fix demonstrated false
   positives/negatives, improve evidence selection, and review ambiguous
   messages. Avoid adding keywords without a test-backed reason.
3. **Add multiple pipeline-run support.** Retrieve a list of recent runs
   from the configured Azure DevOps pipeline, allow the user to select a
   run, and pass its specific `run_id` through the existing timeline/log
   retrieval and analysis flow. Preserve each run's analysis in history.
   The analyzer itself should remain independent of Azure DevOps run IDs.
4. **Improve dashboard and history for multiple runs.** Display run
   identifiers/statuses, enable run selection, make previous analyses
   easy to inspect, and define sensible behavior for re-analyzing an
   already analyzed run to avoid confusing duplicate history entries.
5. **End-to-end validation.** Test successful and failed runs, missing
   logs, Azure DevOps timeouts/HTTP errors, database failures, independent
   analysis of multiple runs, and history consistency.
6. **Mid-semester report preparation.** Document the problem/objectives,
   literature review, architecture, methodology, technology choices,
   implementation, evaluation, screenshots/demo, limitations, and
   future work. The submission window previously noted is December
   2–11, 2026; reserve time for writing and review.

Do not attempt all stages at once. The immediate next task is to inspect
and improve `evaluate_dataset.py` and `datasets/pipeline_logs.json`.
The user has explicitly chosen to pause coding for the time being; this
roadmap is a handoff plan, not an instruction to start development now.

### Current milestone summary

```text
[✓] Working Azure DevOps → FastAPI → analyzer → PostgreSQL → React flow
[✓] Timeline-based failed-task log retrieval
[✓] Backend reliability/error handling improvements
[✓] Five analyzer categories
[✓] Docker and npm synthetic failure tests
[✓] Severity-aware and diagnostic-aware match selection
[✓] Additional false-positive and mixed-severity regression tests
[✓] Full test suite: 80 passed (latest user-reported run)
[✓] Curated evaluation dataset: 34/34 (100%; limited to that dataset)
[ ] Expand evaluation dataset to include newer test scenarios
[ ] Add precision, recall, F1-score, and confusion matrix reporting
[ ] Refine analyzer based on evaluation findings
[ ] Retrieve and select multiple Azure DevOps pipeline runs
[ ] Improve dashboard/history for selected and previously analyzed runs
[ ] End-to-end validation of expanded workflow
[ ] Prepare mid-semester report
```

### Handoff instructions for the next session

Continue from this November 8 checkpoint. First verify the local
repository state with `git status` and inspect the current files before
making changes. Then, when the user is ready to resume development,
start with `evaluate_dataset.py` and `datasets/pipeline_logs.json`.
Do not restart the project, recreate completed integrations, or
unnecessarily refactor working code. Keep explanations incremental and
let the user type and understand the code.
