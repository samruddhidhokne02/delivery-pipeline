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
