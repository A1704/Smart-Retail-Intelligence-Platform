
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_DIR / "data" / "staging" / "retail_transactions.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "retail_transactions_transformed.csv"


def transform_retail_data():
    print("Starting retail data transformation...\n")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Read data in chunks to manage memory
    chunks = []

    for chunk in pd.read_csv(INPUT_FILE, chunksize=100_000):
        # Standardize data types
        chunk["Invoice"] = chunk["Invoice"].astype("string")
        chunk["StockCode"] = chunk["StockCode"].astype("string")
        chunk["Description"] = chunk["Description"].astype("string")
        chunk["Country"] = chunk["Country"].astype("string")

        chunk["Quantity"] = pd.to_numeric(
            chunk["Quantity"], errors="coerce"
        ).astype("Int64")

        chunk["Price"] = pd.to_numeric(
            chunk["Price"], errors="coerce"
        )

        chunk["Customer ID"] = pd.to_numeric(
            chunk["Customer ID"], errors="coerce"
        ).astype("Int64")

        chunk["InvoiceDate"] = pd.to_datetime(
            chunk["InvoiceDate"], errors="coerce"
        )

        # Data quality flags
        chunk["is_cancellation"] = (
            chunk["Invoice"].str.startswith("C", na=False)
        )

        chunk["is_return"] = chunk["Quantity"] < 0

        chunk["is_invalid_price"] = (
            chunk["Price"].isna() | (chunk["Price"] <= 0)
        )

        chunk["has_missing_customer"] = (
            chunk["Customer ID"].isna()
        )

        chunk["has_missing_description"] = (
            chunk["Description"].isna()
        )

        # Derived column
        chunk["Revenue"] = (
            chunk["Quantity"] * chunk["Price"]
        )

        chunks.append(chunk)

    # Combine transformed chunks
    transformed_df = pd.concat(chunks, ignore_index=True)

    # Save transformed dataset
    transformed_df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8"
    )

    print("Transformation completed successfully!")
    print(f"Total records: {len(transformed_df):,}")
    print(f"Total columns: {len(transformed_df.columns)}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    transform_retail_data()
