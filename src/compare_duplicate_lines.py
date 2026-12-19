
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)


def compare_duplicate_lines():
    print("Comparing repeated invoice-product lines...\n")

    columns = [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Customer ID",
        "Country"
    ]

    df = pd.read_csv(
        INPUT_FILE,
        usecols=columns,
        dtype="string",
        keep_default_na=False
    )

    # Find repeated invoice-product combinations
    repeated = df[
        df.duplicated(
            subset=["Invoice", "StockCode"],
            keep=False
        )
    ].copy()

    # Count occurrences of each complete transaction line
    repeated["occurrences"] = (
        repeated.groupby(columns, dropna=False)["Invoice"]
        .transform("size")
    )

    # Identify lines that match across every original field
    exact_line_mask = repeated["occurrences"] > 1

    exact_repeated_rows = repeated[exact_line_mask]

    different_line_rows = repeated[~exact_line_mask]

    print(f"Repeated invoice-product rows: {len(repeated):,}")

    print(
        "Rows matching another complete transaction line: "
        f"{len(exact_repeated_rows):,}"
    )

    print(
        "Rows with differing transaction details: "
        f"{len(different_line_rows):,}"
    )

    print("\nSample repeated lines with differing details:")

    print(
        different_line_rows.head(15).to_string(index=False)
    )


if __name__ == "__main__":
    compare_duplicate_lines()
