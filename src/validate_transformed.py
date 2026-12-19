
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)


def validate_transformed_data():
    print("Validating transformed dataset...\n")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    expected_rows = 1_067_371
    expected_columns = 15

    total_rows = 0
    counts = {
        "is_cancellation": 0,
        "is_return": 0,
        "is_invalid_price": 0,
        "has_missing_customer": 0,
        "has_missing_description": 0,
    }

    missing_revenue = 0

    for chunk in pd.read_csv(INPUT_FILE, chunksize=100_000):

        total_rows += len(chunk)

        for column in counts:
            values = (
                chunk[column]
                .astype("string")
                .str.lower()
            )
            counts[column] += int(values.eq("true").sum())

        missing_revenue += int(chunk["Revenue"].isna().sum())

        if total_rows == len(chunk):
            columns = list(chunk.columns)

    print(f"Total rows: {total_rows:,}")
    print(f"Total columns: {len(columns)}")

    print("\nData quality flag counts:")

    for column, count in counts.items():
        print(f"{column}: {count:,}")

    print(f"\nMissing Revenue values: {missing_revenue:,}")

    if total_rows != expected_rows:
        raise ValueError("Row count mismatch!")

    if len(columns) != expected_columns:
        raise ValueError("Column count mismatch!")

    print("\nTransformation validation passed!")


if __name__ == "__main__":
    validate_transformed_data()
