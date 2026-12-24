import csv
import os
import sys


def validate_csv(file_path):
    required_columns = {
        "run_id",
        "stage",
        "status",
        "duration_seconds",
        "version"
    }

    print("Delivery Pipeline - CSV Validation")
    print("-----------------------------------")

    print(f"Running as user ID: {os.getuid()}")
    print(f"Input file: {file_path}")

    if not os.path.exists(file_path):
        print("ERROR: Input file not found.")
        return False

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("ERROR: Input file is empty.")
                return False

            if not required_columns.issubset(reader.fieldnames):
                print("ERROR: Required columns are missing.")
                return False

            records = list(reader)

            if not records:
                print("ERROR: No data records found.")
                return False

            for row_number, row in enumerate(records, start=2):
                try:
                    duration = int(row["duration_seconds"])
                except (ValueError, TypeError):
                    print(f"ERROR: Invalid duration at row {row_number}.")
                    return False

                if duration < 0:
                    print(f"ERROR: Negative duration at row {row_number}.")
                    return False

            print(f"SUCCESS: {len(records)} records validated.")
            print("CSV validation completed successfully.")
            return True

    except (OSError, csv.Error) as error:
        print(f"ERROR: {error}")
        return False


if __name__ == "__main__":
    input_file = os.getenv(
        "INPUT_FILE",
        "/app/data/working-data.csv"
    )

    if not validate_csv(input_file):
        sys.exit(1)