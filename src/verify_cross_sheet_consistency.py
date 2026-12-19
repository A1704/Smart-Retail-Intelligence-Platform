
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def verify_consistency():
    columns = [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Customer ID",
        "Country",
        "Revenue",
        "is_cancellation",
        "is_return",
        "is_invalid_price",
        "has_missing_customer",
        "has_missing_description"
    ]

    df = pd.read_csv(
        INPUT_FILE,
        usecols=columns + ["source_sheet"],
        dtype="string",
        keep_default_na=False
    )

    print("Verifying cross-sheet derived-field consistency...\n")

    # Group by original transaction fields and source sheet.
    grouped = (
        df.groupby(columns[:8] + ["source_sheet"], dropna=False)
        [columns[8:]]
        .first()
        .reset_index()
    )

    # Identify transaction combinations found in both sheets.
    counts = (
        grouped.groupby(columns[:8], dropna=False)["source_sheet"]
        .nunique()
    )

    cross_sheet_keys = counts[counts > 1].reset_index()[columns[:8]]

    matched = grouped.merge(
        cross_sheet_keys,
        on=columns[:8],
        how="inner"
    )

    # Compare derived fields across the two sheets.
    derived = columns[8:]

    comparison = (
        matched.groupby(columns[:8], dropna=False)[derived]
        .nunique(dropna=False)
    )

    inconsistent = comparison[
        (comparison > 1).any(axis=1)
    ]

    print("Cross-sheet combinations checked:", f"{len(comparison):,}")
    print("Combinations with consistent derived fields:",
          f"{len(comparison) - len(inconsistent):,}")
    print("Combinations with inconsistent derived fields:",
          f"{len(inconsistent):,}")

    if len(inconsistent) > 0:
        print("\nExamples of inconsistent combinations:")
        print(inconsistent.head(10).to_string())

    print("\nConsistency verification completed.")

if __name__ == "__main__":
    verify_consistency()