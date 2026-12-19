
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def audit():
    columns = [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Customer ID",
        "Country",
        "source_sheet"
    ]

    print("Auditing duplicate counts...\n")

    df = pd.read_csv(
        INPUT_FILE,
        usecols=columns,
        dtype="string",
        keep_default_na=False
    )

    original_columns = columns[:-1]

    # Duplicate rows across the eight original fields
    duplicates_without_source = df.duplicated(
        subset=original_columns,
        keep="first"
    ).sum()

    # Duplicate rows including source_sheet
    duplicates_with_source = df.duplicated(
        subset=columns,
        keep="first"
    ).sum()

    print(
        "Duplicate rows without source_sheet:",
        f"{duplicates_without_source:,}"
    )

    print(
        "Duplicate rows including source_sheet:",
        f"{duplicates_with_source:,}"
    )

    # Check combinations appearing in both source sheets
    source_counts = (
        df.groupby(original_columns, dropna=False)["source_sheet"]
        .nunique()
    )

    cross_sheet_groups = (source_counts > 1).sum()

    print(
        "Transaction combinations appearing in multiple sheets:",
        f"{cross_sheet_groups:,}"
    )

    print("\nSource sheet values:")
    print(df["source_sheet"].value_counts().to_string())


if __name__ == "__main__":
    audit()
