
# Task 01 - Repository Workflow Report

## 1. Overview

This task implements a Git-based repository workflow with automated CSV validation and a protected release branch.

## 2. Input Dataset

- File: `practice-data.csv`
- Location: `data/original/`
- Records: 24
- Columns: 5
- Encoding: UTF-8 compatible CSV

## 3. Processing Workflow

1. Store the original CSV in `data/original/`.
2. Validate required columns.
3. Check for empty and duplicate run IDs.
4. Validate non-negative integer durations.
5. Export validated records to `data/output/`.

## 4. Validation Evidence

| Test Case | Expected | Observed |
|---|---|---|
| Valid CSV | Pass | Pass |
| Missing column | Fail | Fail as expected |
| Duplicate run ID | Fail | Fail as expected |

Unit test result: 3 tests passed.

## 5. Git Workflow

`feature/task-01` → `develop` → `main`

Changes are integrated through pull requests.

## 6. CI/CD

GitHub Actions automatically runs CSV validation and unit tests.

## 7. Assumptions

- The supplied practice CSV is the original input.
- The output is a validated copy of the input.
- No production systems or real credentials are used.

## 8. Limitations

- Validation checks the defined CSV rules only.
- No database or external service is involved.
- The workflow is intended for local practice and GitHub CI.

## 9. Reproduction

Run from the repository root:

```powershell
python scripts/validate_data.py
python -m unittest discover -s tests -v
```
