
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "staging" / "retail_transactions.csv"

def validate_staging():
    print("Validating staged retail dataset...\n")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    total_rows = 0
    sheet_counts = {}
    columns = None

    for chunk in pd.read_csv(INPUT_FILE, chunksize=100_000):
        total_rows += len(chunk)

        if columns is None:
            columns = list(chunk.columns)

        counts = chunk["source_sheet"].value_counts()

        for sheet, count in counts.items():
            sheet_counts[sheet] = sheet_counts.get(sheet, 0) + int(count)

    print(f"Total rows: {total_rows:,}")
    print(f"Total columns: {len(columns)}")
    print(f"Columns: {columns}")

    print("\nRecords by source sheet:")
    for sheet, count in sheet_counts.items():
        print(f"{sheet}: {count:,}")

    expected = 1_067_371

    if total_rows != expected:
        raise ValueError("Row count validation failed!")

    print("\nStaging validation passed!")

if __name__ == "__main__":
    validate_staging()
