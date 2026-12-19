
import csv
import sys
from pathlib import Path

INPUT_FILE = Path("data/original/practice-data.csv")
OUTPUT_FILE = Path("data/output/validated-practice-data.csv")

REQUIRED_COLUMNS = {
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
}


def validate_and_export(input_file=INPUT_FILE, output_file=OUTPUT_FILE):

    # Check whether input file exists
    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    # Read CSV data
    with input_file.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV is empty or missing headers")

        # Check required columns
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)

        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")

        rows = list(reader)
        columns = reader.fieldnames

    # Check for empty data
    if not rows:
        raise ValueError("CSV contains no data rows")

    # Check run IDs
    run_ids = [row["run_id"].strip() for row in rows]

    if any(not run_id for run_id in run_ids):
        raise ValueError("Empty run_id found")

    if len(run_ids) != len(set(run_ids)):
        raise ValueError("Duplicate run_id found")

    # Validate duration values
    for row_number, row in enumerate(rows, start=2):
        try:
            duration = int(row["duration_seconds"])
        except (ValueError, TypeError):
            raise ValueError(
                f"Invalid duration at CSV row {row_number}"
            )

        if duration < 0:
            raise ValueError(
                f"Negative duration at CSV row {row_number}"
            )

    # Generate output CSV
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    print("CSV validation passed!")
    print(f"Total records: {len(rows)}")
    print(f"Output generated: {output_file}")


if __name__ == "__main__":
    try:
        validate_and_export()
    except (ValueError, FileNotFoundError) as error:
        print(f"CSV validation failed: {error}")
        sys.exit(1)
