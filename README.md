\# Delivery Pipeline – Repository Workflow



\## 1. Project Overview

This is a simulated Delivery Pipeline project created to demonstrate a Git repository workflow, branch management, validation, and a protected release path.



\## 2. Tools Used

\- Git

\- Windows PowerShell

\- CSV files

\- Notepad

\- Mermaid for workflow visualization



\## 3. Project Structure

\- `data/practice-data.csv` – Original supplied input file.

\- `data/working-data.csv` – Separate working copy.

\- `docs/assumptions.md` – Project assumptions.

\- `docs/workflow.md` – Repository workflow and diagram.

\- `validation/validation-results.csv` – Validation results.

\- `validation/empty-test-input.csv` – Synthetic empty-input test.

\- `validation/constraint-test-input.csv` – Synthetic constraint-violation test.

\- `evidence/` – Validation evidence files.



\## 4. Branch Workflow

The repository uses three branches:



\- `main` – Stable and release-ready version.

\- `develop` – Integration branch.

\- `feature/task-1` – Task development branch.



Changes are developed and tested in the feature branch, reviewed, merged into develop, and then merged into main.



\## 5. Release Protection

A local Git pre-commit hook blocks direct commits to the main branch.



The hook was tested:

\- Direct commit to main: Blocked.

\- Commit on feature branch: Allowed.



This demonstrates a local protected release workflow.



\## 6. Validation Results



| Test ID | Test Case | Result |

|---|---|---|

| T01 | Normal input | PASS |

| T02 | Missing or empty input | PASS |

| T03 | Constraint violation | PASS |



\### Validation Details

\- T01: Checked 24 records, missing values, duplicate run IDs, and invalid durations.

\- T02: Checked whether an empty input file is detected.

\- T03: Checked whether a negative duration value (-5) is detected as invalid.



Evidence is stored in the `evidence` folder.



\## 7. Assumptions

\- The supplied practice data is fictional.

\- The original input file remains unchanged.

\- The original column names are preserved.

\- `duration\_seconds` represents time in seconds.

\- Negative duration values are considered invalid.

\- Changes are made only to the working copy.



\## 8. Limitations

\- This project uses a local Git repository.

\- Hosted pull-request approvals are not configured.

\- Server-side branch protection is not configured.

\- The local pre-commit hook can be bypassed.

\- Validation rules are based on documented project assumptions.



\## 9. Conclusion

The repository workflow was created and tested successfully. Branch management, local release protection, and three validation cases were demonstrated with recorded evidence.




## 10. Reproducing the Local Hook
To enable the local protection hook in a fresh clone, copy hooks/pre-commit to .git/hooks/pre-commit. The hook blocks direct commits to main. This is local protection only and is not server-side branch protection.


---

## 11. Task 2 – Build CI Tests

### Objective
To implement automated lint and test gates for the simulated Delivery Pipeline project using GitHub Actions.

### Tools Used
- Python 3.13
- Python unittest
- Ruff 0.12.0
- GitHub Actions
- Windows PowerShell

### CI Configuration
The CI workflow is stored in `.github/workflows/ci.yml`.

It contains two independent jobs:

1. **Lint Gate:** Runs Ruff to check Python code quality.
2. **Test Gate:** Runs automated unit tests using Python unittest.

The workflow is configured to run on pushes to main, develop, and feature branches, and on pull requests targeting main or develop.

### Automated Validation Cases

| Test ID | Test Case | Expected Result |
|---|---|---|
| T01 | Normal input | 24 records accepted |
| T02 | Empty input | Input rejected with clear error |
| T03 | Negative duration | Invalid duration rejected |

### Test Results
- Automated tests: 3/3 passed.
- Ruff lint check: Passed.
- Evidence: `evidence/T2-lint-check.txt`
- Test evidence: `evidence/T2-automated-tests.txt`

### Assumptions
- The supplied practice data is synthetic.
- Original CSV data is not modified.
- `duration_seconds` must be a non-negative integer.
- Run IDs must be unique.
- CSV column names must match the expected schema.
- Version and other field values are checked for missing values; additional allowed-value rules are not assumed without a data dictionary.

### Limitations
- GitHub Actions hosted workflow run #1 completed successfully. Both Lint Gate and Test Gate passed.
  Evidence: `evidence/T2-github-actions-success.png`.
- Tests use the supplied local sample files.
- No production systems or real credentials are used.
- The project demonstrates a simulated delivery pipeline.

### Reproduction Steps
1. Install Python 3.13.
2. Install Ruff using `python -m pip install ruff`.
3. Run lint checks using `ruff check .`.
4. Run automated tests using `python -m unittest discover -s tests -v`.
5. Push changes to GitHub to trigger the configured CI workflow.


## Task 3 – Containerize Demo (SWYNEX DevOps Internship)

### Objective
Containerize the delivery pipeline CSV validation application using Docker, configure an environment variable, and run the application as a non-root user.

### Tools Used
- Docker Desktop
- Docker Engine
- Python 3.13
- Windows PowerShell
- Git and GitHub

### Files Created
- `Dockerfile` – Defines the Docker image and non-root user.
- `app.py` – Reads and validates CSV input.
- `evidence/T3-container-validation.txt` – Records observed validation results.

### Docker Configuration
- Base image: `python:3.13-slim`
- Working directory: `/app`
- Non-root user: `appuser`
- User ID: `10001`
- Environment variable: `INPUT_FILE`
- Default input: `/app/data/working-data.csv`

### Build Docker Image

```powershell
docker build -t delivery-pipeline-demo:task3 .




## Task 4 - Validate Deployment and Rollback

### Objective
Demonstrate a deployment failure and rollback to the previous stable version in a local simulated environment.

### Tools Used
- Windows PowerShell
- Git and GitHub
- Docker Desktop (for CSV validation tests)

### Deployment Simulation
- Version 1.0 was configured as healthy.
- Version 2.0 was configured with a synthetic unhealthy status.
- The health check detected the Version 2.0 failure.
- Rollback restored the active version to 1.0.
- Final health verification confirmed that Version 1.0 was healthy.

### Validation Tests
Three validation cases were executed:
- T01: Normal CSV input - 24 records validated.
- T02: Empty input - rejected with an error.
- T03: Negative duration - rejected with an error.

### Evidence Files
- `deployment/version-1/app-status.json`
- `deployment/version-2/app-status.json`
- `deployment/active-version.txt`
- `deployment/logs/rollback.log`
- `deployment/logs/T4-rollback-evidence.txt`
- `validation/validation-template.csv`

### Assumptions
- The practice data is fictional.
- Version 1.0 represents the previous stable version.
- Version 2.0 represents a simulated deployment failure.
- All deployment and rollback operations are performed locally.

### Limitations
This is a file-based rollback simulation. It does not use a real deployment platform, production server, live traffic, or a deployment orchestrator.
