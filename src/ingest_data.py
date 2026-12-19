
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_DIR / "data" / "raw" / "online_retail_II.xlsx"
OUTPUT_DIR = PROJECT_DIR / "data" / "staging"
OUTPUT_FILE = OUTPUT_DIR / "retail_transactions.csv"

def ingest_retail_data():
    print("Starting retail data ingestion...")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Read both sheets while preserving missing values
    sheets = pd.ExcelFile(INPUT_FILE).sheet_names
    dataframes = []

    for sheet in sheets:
        print(f"\nReading sheet: {sheet}")

        df = pd.read_excel(
            INPUT_FILE,
            sheet_name=sheet,
            dtype={
                "Invoice": "string",
                "StockCode": "string",
                "Description": "string",
                "Customer ID": "Int64",
                "Country": "string"
            }
        )

        # Track the original source sheet
        df["source_sheet"] = sheet

        print(f"Records loaded: {len(df):,}")

        dataframes.append(df)

    # Combine both sheets
    combined_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    # Basic ingestion validation
    expected_columns = 9

    if len(combined_df.columns) != expected_columns:
        raise ValueError("Unexpected number of columns.")

    if len(combined_df) != 1_067_371:
        raise ValueError(
            f"Unexpected row count: {len(combined_df):,}"
        )

    # Save combined dataset
    combined_df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8"
    )

    print("\nIngestion completed successfully!")
    print(f"Total records: {len(combined_df):,}")
    print(f"Total columns: {len(combined_df.columns)}")
    print(f"Output file: {OUTPUT_FILE}")

if __name__ == "__main__":
    ingest_retail_data()
