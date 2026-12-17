
import csv
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
VALIDATION_DIR = PROJECT_ROOT / "validation"

EXPECTED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate_csv(file_path):
    if not file_path.exists():
        raise ValueError("Input file does not exist")

    if file_path.stat().st_size == 0:
        raise ValueError("Input file is empty")

    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError("CSV columns are missing or incorrect")

        rows = list(reader)

    if not rows:
        raise ValueError("Input contains no records")

    run_ids = []

    for row in rows:
        if any(not value.strip() for value in row.values()):
            raise ValueError("Missing value detected")

        run_ids.append(row["run_id"])

        try:
            duration = int(row["duration_seconds"])
        except ValueError:
            raise ValueError("Duration must be an integer")

        if duration < 0:
            raise ValueError("Negative duration is invalid")

    if len(run_ids) != len(set(run_ids)):
        raise ValueError("Duplicate run ID detected")

    return rows


class PipelineValidationTests(unittest.TestCase):

    def test_normal_input(self):
        rows = validate_csv(DATA_DIR / "practice-data.csv")
        self.assertEqual(len(rows), 24)

    def test_empty_input(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            validate_csv(VALIDATION_DIR / "empty-test-input.csv")

    def test_constraint_violation(self):
        with self.assertRaisesRegex(ValueError, "Negative duration"):
            validate_csv(VALIDATION_DIR / "constraint-test-input.csv")


if __name__ == "__main__":
    unittest.main()
