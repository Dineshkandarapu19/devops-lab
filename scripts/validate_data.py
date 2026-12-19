import csv
import sys
from pathlib import Path

CSV_FILE = Path("data/original/practice-data.csv")

REQUIRED_COLUMNS = {
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
}


def validate_csv():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {CSV_FILE}")

    with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing headers")

        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        rows = list(reader)

    if not rows:
        raise ValueError("CSV contains no data rows")

    run_ids = [row["run_id"].strip() for row in rows]

    if any(not run_id for run_id in run_ids):
        raise ValueError("Empty run_id found")

    if len(run_ids) != len(set(run_ids)):
        raise ValueError("Duplicate run_id found")

    for row_number, row in enumerate(rows, start=2):
        try:
            duration = int(row["duration_seconds"])
        except (ValueError, TypeError):
            raise ValueError(
                f"Invalid duration_seconds at CSV row {row_number}"
            )

        if duration < 0:
            raise ValueError(
                f"Negative duration_seconds at CSV row {row_number}"
            )

    print("CSV validation passed!")
    print(f"Total records: {len(rows)}")
    print("Required columns: present")
    print("Run IDs: unique and non-empty")
    print("Durations: valid non-negative integers")


if __name__ == "__main__":
    try:
        validate_csv()
    except (ValueError, FileNotFoundError) as error:
        print(f"CSV validation failed: {error}")
        sys.exit(1)