
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_analytical.csv"
)

AUDIT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "deduplication_audit.csv"
)

ORIGINAL_COLUMNS = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "Price",
    "Customer ID",
    "Country"
]


def create_analytical_dataset():
    print("Creating analytical dataset...\n")

    df = pd.read_csv(
        INPUT_FILE,
        dtype="string",
        keep_default_na=False
    )

    # Count each exact transaction combination by source sheet.
    counts = (
        df.groupby(
            ORIGINAL_COLUMNS + ["source_sheet"],
            dropna=False
        )
        .size()
        .unstack(fill_value=0)
    )

    first_sheet = "Year 2009-2010"
    second_sheet = "Year 2010-2011"

    # Identify combinations that occur in both sheets.
    cross_sheet_keys = counts[
        (counts[first_sheet] > 0) &
        (counts[second_sheet] > 0)
    ].reset_index()[ORIGINAL_COLUMNS]

    # Match those combinations back to the original rows.
    df = df.merge(
        cross_sheet_keys.assign(is_cross_sheet_match=True),
        on=ORIGINAL_COLUMNS,
        how="left"
    )

    df["is_cross_sheet_match"] = (
        df["is_cross_sheet_match"].fillna(False)
    )

    # Exclude only the earlier-sheet copies of verified matches.
    exclude_mask = (
        df["is_cross_sheet_match"] &
        (df["source_sheet"] == first_sheet)
    )

    excluded = df[exclude_mask].copy()
    analytical = df[~exclude_mask].copy()

    analytical = analytical.drop(
        columns=["is_cross_sheet_match"]
    )

    # Save analytical dataset.
    analytical.to_csv(OUTPUT_FILE, index=False)

    # Save row-level exclusion audit.
    excluded.to_csv(AUDIT_FILE, index=False)

    print("Original records:", f"{len(df):,}")
    print("Excluded records:", f"{len(excluded):,}")
    print("Analytical records:", f"{len(analytical):,}")

    print("\nExcluded records by source:")
    print(excluded["source_sheet"].value_counts().to_string())

    print("\nFiles created:")
    print(OUTPUT_FILE)
    print(AUDIT_FILE)

    print("\nAnalytical dataset creation completed.")


if __name__ == "__main__":
    create_analytical_dataset()
