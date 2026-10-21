# Azure DevOps Pipeline Failure Analyzer — Project Status

**Last updated:** 21 October 2026  
**Current phase:** Backend reliability, history handling, and database integration  
**Repository:** `AnishSingh2699/Pipeline-Failure-Analyzer`  
**Branch:** `main`  
**Latest local code commit:** `1011807` — Improve history handling and database cleanup  
**Latest pushed commit before current work:** `a8f90de` — Optimize pipeline failure log retrieval

---

## 1. Project Overview

The Azure DevOps Pipeline Failure Analyzer is a practical MTech/WILP project intended to reduce the time spent manually reading lengthy Azure DevOps pipeline logs.

The application retrieves the latest pipeline run, identifies a failed task and its log, analyzes the log using explainable rule-based patterns, and presents the result through a React dashboard. Failed-run analysis results are stored in PostgreSQL so previous analyses can be reviewed.

The initial version uses rule-based analysis rather than a complex AI model. This keeps the project understandable, testable, affordable to run, and suitable for a live demonstration and viva.

### Main objectives

- Retrieve pipeline information and logs from Azure DevOps.
- Identify the failed task and retrieve its relevant log.
- Classify failures into understandable categories.
- Show the matched pattern and evidence behind a classification.
- Store failed-run analysis results in PostgreSQL.
- Display the latest analyses through a React dashboard.
- Improve reliability and eventually add more comprehensive automated tests.

---

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Frontend | React, Vite, JavaScript |
| Database | PostgreSQL 18 |
| Database administration | pgAdmin |
| Pipeline integration | Azure DevOps REST API |
| HTTP requests | Python `requests` |
| Testing | pytest |
| Version control | Git and GitHub |
| Optional development infrastructure | Docker Desktop, Docker Compose, WSL 2 |

The application is developed locally on Windows. Docker is installed, but the current application workflow does not depend on running every component inside containers.

---

## 3. Local Development Environment

Project directory:

`D:\Pipeline-Failure-Analyzer`

The project uses a Python virtual environment named `.venv`.

Versions last confirmed:

- Python 3.13.15
- pip 26.2.1
- Git 2.55.0.windows.5
- Node.js 24.21.0
- npm 12.0.2
- FastAPI 0.141.1
- Uvicorn 0.53.0
- requests 2.34.2
- pytest 9.1.1
- PostgreSQL 18
- Docker Desktop 29.7.2
- Docker Compose 5.5.1
- WSL 2.7.14.0

These are the last recorded versions and may change as the environment is updated.

### Backend

From the project root, activate the virtual environment if it is not already active:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start FastAPI using:

```powershell
uvicorn app.main:app --reload
```

The API is available locally at:

`http://127.0.0.1:8000`

FastAPI's interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

### Frontend

Open a separate terminal:

```powershell
cd D:\Pipeline-Failure-Analyzer\frontend
npm run dev
```

The Vite development server normally runs at:

`http://localhost:5173`

### Tests

From the project root, with the virtual environment activated:

```powershell
pytest
```

The latest confirmed test run on 21 October 2026 completed successfully:

**7 tests passed in 0.30 seconds.**

The existing tests primarily cover the analyzer. Database transaction handling and frontend behavior are not yet comprehensively covered by automated tests.

---

## 4. Azure DevOps Configuration

The Azure DevOps organization is:

`anish-devops`

The project is:

`Pipeline-Failure-Analyzer`

The pipeline ID is:

`1`

The application uses the Azure DevOps REST API to retrieve the latest run, its timeline, log metadata, and the selected failed-task log.

### Personal Access Token

The application reads its Azure DevOps Personal Access Token from the environment variable:

`AZDO_PAT`

The PAT was recreated on 21 October 2026.

Recorded configuration:

- Organization: `anish-devops`
- Permission: Build — Read
- Expiration: 19 January 2027

**Security:** Never write the PAT into source code, `PROJECT_STATUS.md`, Git commits, screenshots, or other shared files. Do not paste the token into ChatGPT. Set it in the local environment when needed.

The current PowerShell session has been configured with `$env:AZDO_PAT`. Environment variables set this way are session-specific unless configured elsewhere.

The `.gitignore` file excludes `.env` files to help prevent secrets from being committed.

---

## 5. Repository Structure

The main project files include:

```text
Pipeline-Failure-Analyzer/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── analyzer.py
│   ├── azure_devops.py
│   ├── service.py
│   └── database.py
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── ...
├── tests/
│   └── test_analyzer.py
├── .gitignore
├── PROJECT_STATUS.md
└── ...
```

This is a simplified view of the important files, not an exhaustive listing.

### Responsibilities

- `app/main.py`: FastAPI application and API routes.
- `app/azure_devops.py`: Azure DevOps API requests, run retrieval, timeline inspection, and log retrieval.
- `app/analyzer.py`: Rule-based log analysis.
- `app/service.py`: Coordinates pipeline retrieval, analysis, and database persistence.
- `app/database.py`: Database connection and history retrieval helpers.
- `frontend/src/App.jsx`: Dashboard state, API requests, analysis results, and history display.
- `frontend/src/App.css`: Dashboard styling.
- `tests/test_analyzer.py`: Analyzer tests.

---

## 6. Current Application Architecture

The main workflow is:

1. The React dashboard requests analysis from the FastAPI backend.
2. The backend retrieves the latest Azure DevOps pipeline run.
3. If the pipeline succeeded, the backend returns a success response.
4. If the pipeline failed, the service retrieves the run timeline and log metadata.
5. The service identifies a failed task and retrieves its log content.
6. The analyzer examines the selected log and classifies the failure.
7. The service saves the analysis result to PostgreSQL.
8. The backend returns the analysis to the frontend.
9. The frontend displays the failure category, matched pattern, and evidence.
10. The frontend refreshes analysis history from the backend.

The current API routes include:

- `GET /` — basic application/root endpoint.
- `GET /analyze` — analyze the latest pipeline run.
- `GET /history` — retrieve stored analysis history.

The exact response format and behavior should be verified against the current source if the API is modified later.

---

## 7. Azure DevOps Integration

The Azure DevOps integration has been implemented and tested against the configured project and pipeline.

The integration includes helpers for:

- Retrieving the latest pipeline run.
- Retrieving log metadata for a run.
- Retrieving a run's timeline.
- Identifying a failed task.
- Retrieving the selected failed task's log content.

The current service uses the timeline-based retrieval path rather than downloading and scanning every available log to find the failure.

### Performance improvement

An earlier test took approximately 21.29 seconds. After optimizing the retrieval process, a later measurement was approximately 3.36 seconds, with subsequent runs around three seconds.

That is roughly an 84% reduction in the measured example, or about 6.3 times faster.

These are observed measurements, not a guarantee of fixed performance. Azure DevOps response times and network conditions can vary.

### Remaining integration considerations

- Missing or unexpected timeline fields.
- Runs with multiple failed tasks.
- Failures where the expected log metadata is unavailable.
- HTTP timeouts and API errors.
- Clearer handling of authentication and permission failures.

---

## 8. Failure Analyzer

The analyzer is implemented in `app/analyzer.py`.

It uses rule-based matching to identify recognizable error patterns in the selected log. The first matching rule determines the classification.

Current categories:

- Dependency
- Authentication
- Network
- Build
- Unknown

The result includes the category, matched pattern, and evidence from the log where applicable.

The analyzer is intentionally kept understandable. The patterns remain in code for now rather than being moved to a separate configuration system.

### Important behavior

- Dependency errors should be matched using specific dependency-related patterns.
- Authentication errors should be distinguished from unrelated failures.
- Network failures should be recognized using relevant connection or request errors.
- Build failures should be classified only when a suitable build-related pattern matches.
- Unknown is the fallback when no recognized pattern matches.

Broad package-install commands such as `npm install` and `pip install` were removed as overly general indicators because they could incorrectly classify unrelated log messages.

### Current testing

The latest pytest run reports seven passing tests in `tests/test_analyzer.py`.

Potential future improvements include more test cases, better handling of overlapping patterns, and additional realistic log samples.

---

## 9. Database Design

The PostgreSQL database is named:

`pipeline_analyzer`

The primary history table is:

`pipeline_runs`

The recorded fields are:

| Field | Purpose |
|---|---|
| `id` | Database record identifier |
| `run_id` | Azure DevOps pipeline run ID |
| `run_name` | Pipeline run name |
| `status` | Pipeline status |
| `category` | Analyzer classification |
| `matched_pattern` | Pattern that matched the log |
| `evidence` | Relevant log evidence |
| `analyzed_at` | Time the analysis was stored |

The exact column types and constraints should be checked in the database schema before making migrations or changing insert logic.

### Current persistence behavior

The service stores analyzed failed runs after retrieving the relevant log and analyzing it.

Successful pipeline runs return a success response without inserting a history record under the current design. A failed run with no retrievable failure log also returns without the normal analysis insert.

Repeated analyses may produce multiple history records for the same Azure DevOps run. Deduplication has not been implemented.

### Database connection cleanup

On 21 October 2026, `app/service.py` was updated to make the insert process more robust:

- The cursor starts as `None`.
- The cursor is created inside a `try` block.
- The insert is committed after successful execution.
- An exception triggers `connection.rollback()` and is re-raised.
- The cursor is closed in `finally` if it was created.
- The database connection is closed in `finally`.

This helps ensure resources are released and failed inserts do not leave an uncommitted transaction.

The code change was manually exercised successfully. Dedicated automated tests for commit, rollback, and resource cleanup remain future work.

### History ordering

`get_pipeline_history()` in `app/database.py` now orders results by:

```sql
ORDER BY analyzed_at DESC, id DESC
```

This returns the newest analysis timestamps first. The ID provides a secondary ordering when timestamps match.

The backend continues to return the available history records; the frontend limits its visible list to five.

---

## 10. React Dashboard

The dashboard is implemented in `frontend/src/App.jsx`, with styling in `frontend/src/App.css`.

The current UI includes:

- Project title and online indicator.
- Pipeline analysis result.
- Failure status and category.
- Matched pattern.
- Log evidence.
- Analysis button.
- Retry button for analysis errors.
- Analysis history section.
- Loading and empty-history messages.

### Analysis states

The dashboard handles these main states:

- Initial/waiting state.
- Analysis in progress.
- Successful pipeline.
- Failed pipeline with analysis.
- Analysis API error with a Retry button.

While analysis is running, the result area displays `ANALYZING...` instead of continuing to show the previous result.

The Analyze Again button is disabled while a request is running to prevent duplicate clicks during that operation.

### API error handling

The frontend checks `response.ok` after both the `/analyze` and `/history` requests.

For analysis errors, the caught error is displayed in the dashboard and the Retry button allows the user to try again.

For history errors, the error is logged in the browser console. The page currently does not show a dedicated visible history-error message.

### History loading and display

The history section uses a separate `historyLoading` state.

- It begins in the loading state.
- `fetchHistory()` sets the loading state before making its request.
- The state is reset in `finally`, including when a request fails.
- Clicking Analyze Again sets the history section to loading immediately.
- After a successful analysis request, the frontend refreshes history.
- Only the five newest records returned by the backend are displayed using `history.slice(0, 5)`.
- If loading has finished and the returned history is empty, the dashboard shows `No analysis history found.`

The frontend behavior has been manually tested and confirmed working.

---

## 11. Current Git Checkpoint

The latest code commit created locally on 21 October 2026 is:

`1011807 Improve history handling and database cleanup`

It includes changes to:

- `app/database.py`
- `app/service.py`
- `frontend/src/App.jsx`

The preceding pushed commit was:

`a8f90de Optimize pipeline failure log retrieval`

At the last confirmed check after creating `1011807`:

- The local `main` branch was one commit ahead of `origin/main`.
- The code changes had been committed.
- `PROJECT_STATUS.md` remained modified and uncommitted.
- The code commit had not yet been confirmed pushed to GitHub.

After completing this status file, commit it separately and push both commits. Verify the final state using:

```powershell
git status
git log -2 --oneline
git push
git status
```

The expected final state, after a successful push and no additional edits, is a clean working tree with the local branch up to date with `origin/main`.

Do not mark the push complete until the command succeeds.

---

## 12. Recent Git History

The previously recorded commit history, newest to oldest before the latest October 21 work, includes:

- `a8f90de` — Optimize pipeline failure log retrieval
- `0dc0d1c` — Add frontend pipeline states
- `0d437a6` — Build React dashboard UI
- `24d3220` — Replace Vite demo with project UI skeleton
- `ee0746a` — Added FastAPI backend and React frontend
- `a358a6d` — Test first matching failure
- `b7be0b8` — Capture matching log evidence
- `ea8a124` — Process pipeline logs line by line
- `5dd934d` — Add initial log analyzer and tests
- `5c4a50d` — Initial project structure

The October 21 local code commit `1011807` is newer than this recorded history. Verify actual repository history with `git log` if a complete or exact list is needed.

---

## 13. Current Verification

Latest confirmed checks on 21 October 2026:

- `git status` showed the expected three code files and `PROJECT_STATUS.md` modified before the code commit.
- `pytest` completed successfully: **7 passed in 0.30 seconds**.
- The three code files were committed as `1011807`.
- The subsequent `git status` showed only `PROJECT_STATUS.md` still modified.
- The local branch was one commit ahead of `origin/main`.
- Manual testing confirmed the analysis result still displays correctly.
- Manual testing confirmed the history refreshes after analysis.
- Manual testing confirmed the Retry button is present and works.
- Manual testing confirmed history is displayed newest first and limited to five cards.

These checks do not establish that every API failure scenario, database transaction edge case, or frontend state has automated coverage.

---

## 14. `.gitignore` and Secret Handling

The project `.gitignore` includes entries for common local/generated files such as:

- `.venv/`
- `__pycache__/`
- `.pytest_cache/`
- `.env`
- `.env.*`
- `.vscode`
- `frontend/node_modules/`
- `frontend/dist/`

Continue to keep tokens, passwords, and database credentials out of tracked source files.

Before committing any new configuration or environment file, inspect `git status` and the staged diff.

---

## 15. Academic Project Context

This is a Wipro–BITS WILP/MTech project. The application is intended to be a working software project, not merely a written report.

The final demonstration should clearly explain:

1. The problem of manually reading long pipeline logs.
2. The application's architecture.
3. How Azure DevOps data is retrieved.
4. How the failed task and relevant log are selected.
5. How the rule-based analyzer classifies the log.
6. How evidence supports the result.
7. How the result is stored in PostgreSQL.
8. How the React dashboard presents the result and history.
9. The limitations of the current implementation.
10. Future improvements.

The project should remain explainable enough to demonstrate and defend in a viva. Avoid adding unnecessary complexity merely to make the implementation look more advanced.

---

## 16. Learning and Working Preferences

The user is learning Python and PostgreSQL while building the project and prefers to understand the implementation rather than paste large blocks of unexplained code.

When continuing development:

- Explain changes in small, beginner-friendly steps.
- Focus on Python explanations; do not introduce Java or C++ comparisons.
- Prefer one manageable task at a time.
- Test after each meaningful change.
- Explain what a change does and why it is needed.
- Avoid unnecessary refactoring and premature optimization.
- Keep optional improvements in a backlog rather than interrupting the current task.
- Respect the user's work shifts, energy, and available time rather than enforcing a rigid daily schedule.
- When preparing a handoff, provide the complete updated document rather than isolated replacement snippets.

The goal is both to build a functioning project and to understand how it works.

---

## 17. Known Limitations

Current limitations include:

- Failure analysis depends on the available rule-based patterns.
- Unrecognized errors fall into the Unknown category.
- The system currently selects a failed task's log through the implemented timeline workflow rather than comprehensively analyzing every failed task.
- Azure DevOps API failure and timeout handling can be improved.
- A missing or unexpected log/timeline field may need additional defensive handling.
- Repeated analyses can create duplicate history records.
- Only the latest five records are displayed in the dashboard.
- History-fetch failures are logged to the browser console rather than shown as a dedicated visible history error.
- Automated test coverage is concentrated on the analyzer.
- Database transaction handling and frontend interactions need more dedicated tests.

These are known areas for improvement, not reasons to discard the current implementation.

---

## 18. Prioritized Backlog

### Priority 1 — Backend reliability

- Inspect `get_connection()` in `app/database.py`.
- Understand how connection failures are handled.
- Consider request timeouts for Azure DevOps API calls.
- Improve handling of non-success HTTP responses and unexpected response bodies.
- Handle missing timeline records, log IDs, or log metadata gracefully.
- Decide how to handle multiple failed tasks.
- Improve user-visible errors when the backend cannot retrieve or analyze a run.

### Priority 2 — Database testing and robustness

- Add automated tests for successful inserts and commits.
- Add tests for insert failures, rollback, cursor closure, and connection closure.
- Consider whether repeated analysis of the same run should create duplicate history entries.
- Consider pagination if history becomes large.

### Priority 3 — Frontend improvements

- Add a visible error state for history-fetch failures.
- Consider showing a friendlier timestamp format.
- Improve the presentation of long evidence lines.
- Confirm that the layout behaves reasonably on different screen sizes.
- Continue testing loading, success, failure, and retry states.

### Priority 4 — Analyzer improvements

- Expand patterns using realistic logs.
- Add tests for each supported category and the Unknown fallback.
- Check for patterns that overlap or cause false positives.
- Keep classifications explainable through matched patterns and evidence.

### Priority 5 — Demonstration and academic readiness

- Create a reliable demonstration pipeline with representative failure scenarios.
- Prepare a short architecture explanation.
- Document the analyzer's strengths and limitations.
- Keep project documentation synchronized with the actual implementation.
- Prepare for questions about design decisions, database storage, API integration, testing, and future improvements.

This is a prioritized backlog, not a commitment to complete everything immediately.

---

## 19. Suggested Next Session

Start with the database connection helper in `app/database.py`.

1. Read and understand `get_connection()`.
2. Determine what happens if PostgreSQL is unavailable or the connection fails.
3. Make only a necessary, understandable improvement.
4. Test it before moving on.
5. Then review Azure DevOps HTTP error and timeout handling.

Do not begin a broad refactor. Keep the working analysis and history flow intact.

---

## 20. Quick Recovery Checklist

When resuming after a long gap or a new chat:

1. Open `D:\Pipeline-Failure-Analyzer`.
2. Read this file first.
3. Check the actual repository state:

   ```powershell
   git status
   git log -5 --oneline
   ```

4. Activate `.venv`.
5. Run `pytest`.
6. Start FastAPI and the React frontend if practical.
7. Confirm the current implementation before making changes.
8. Resume from the prioritized backlog.

If the repository has newer commits or uncommitted changes, trust the current source and Git state over stale details in this document.

---

## 21. Current Summary

The project has a working end-to-end path for retrieving the latest Azure DevOps run, analyzing a failed task's log, storing the analysis in PostgreSQL, and displaying the result in a React dashboard.

The dashboard also supports analysis retry and displays the five newest history records. The service now performs database rollback and cleanup on insert failures, and history ordering includes a secondary ID sort.

The latest confirmed automated test run has seven passing tests. The latest code commit is `1011807`, created locally on 21 October 2026. At the last confirmed check, the code commit was one commit ahead of GitHub and the status document still needed to be committed.

**Next action:** Save this document, commit `PROJECT_STATUS.md`, push both local commits, verify a clean working tree, and then resume backend reliability work by inspecting `get_connection()`.
