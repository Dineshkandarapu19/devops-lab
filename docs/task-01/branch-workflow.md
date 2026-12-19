# Task 01 - Git Branch Workflow

## 1. Objective

Establish a structured Git branching workflow
with a protected release branch.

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
    B -->|Validation and Pull Request| C[main]
    C --> D[Protected Release]