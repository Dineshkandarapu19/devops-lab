
# Task 01 - Git Branch Workflow

## 1. Objective

Establish a structured Git branching workflow with a protected release branch and automated CSV validation.

## 2. Branch Strategy

| Branch | Purpose |
|---|---|
| main | Stable release branch |
| develop | Integration and testing |
| feature/task-01 | Task development |

## 3. Workflow Diagram

```mermaid
flowchart TD
    A[feature/task-01] -->|Pull Request| B[develop]
    B -->|Pull Request| C[main]
    C --> D[Protected Release]
```

## 4. Workflow Rules

1. Development work happens in feature branches.
2. Changes are submitted to develop through pull requests.
3. Automated validation runs during CI.
4. Changes reach main through pull requests.
5. Direct pushes to main are restricted.
6. Force pushes and branch deletion are disabled for main.

## 5. Automated Validation

GitHub Actions runs:

- CSV validation using `scripts/validate_data.py`.
- Unit tests using Python unittest.

## 6. Validation Results

Three unit tests passed:

| Test | Expected Result | Observed Result |
|---|---|---|
| Valid CSV | Accept and export | Passed |
| Missing required column | Reject CSV | Passed |
| Duplicate run_id | Reject CSV | Passed |

Original dataset: 24 records.

Output: `data/output/validated-practice-data.csv`

## 7. Limitations

- Uses a local synthetic/practice dataset.
- Output is a validated copy; records are not transformed.
- CI uses GitHub-hosted runners.
