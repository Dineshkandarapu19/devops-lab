import csv
import tempfile
import unittest
from pathlib import Path

from scripts.validate_data import validate_and_export


class TestCSVValidation(unittest.TestCase):

    def create_csv(self, folder, filename, headers, rows):
        path = Path(folder) / filename

        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(rows)

        return path

    def test_valid_csv(self):
        with tempfile.TemporaryDirectory() as temp:
            input_file = self.create_csv(
                temp,
                "valid.csv",
                ["run_id", "stage", "status", "duration_seconds", "version"],
                [["RUN-001", "processing", "pending", 20, "Version 1"]]
            )

            output_file = Path(temp) / "output.csv"

            validate_and_export(input_file, output_file)

            self.assertTrue(output_file.exists())

    def test_missing_column(self):
        with tempfile.TemporaryDirectory() as temp:
            input_file = self.create_csv(
                temp,
                "missing.csv",
                ["run_id", "stage", "status"],
                [["RUN-001", "processing", "pending"]]
            )

            with self.assertRaises(ValueError):
                validate_and_export(input_file, Path(temp) / "output.csv")

    def test_duplicate_run_id(self):
        with tempfile.TemporaryDirectory() as temp:
            input_file = self.create_csv(
                temp,
                "duplicate.csv",
                ["run_id", "stage", "status", "duration_seconds", "version"],
                [
                    ["RUN-001", "processing", "pending", 20, "Version 1"],
                    ["RUN-001", "complete", "closed", 30, "Version 2"]
                ]
            )

            with self.assertRaises(ValueError):
                validate_and_export(input_file, Path(temp) / "output.csv")


if __name__ == "__main__":
    unittest.main()