
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def inspect():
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

    df = pd.read_csv(
        INPUT_FILE,
        usecols=columns,
        dtype="string",
        keep_default_na=False
    )

    print("Finding transaction combinations across sheets...\n")

    sheet_counts = (
        df.groupby(columns[:-1], dropna=False)["source_sheet"]
        .nunique()
    )

    cross_sheet_keys = sheet_counts[sheet_counts > 1]

    print(
        "Combinations appearing in both sheets:",
        f"{len(cross_sheet_keys):,}"
    )

    merged = df.merge(
        cross_sheet_keys.reset_index()[columns[:-1]],
        on=columns[:-1],
        how="inner"
    )

    print("\nSample cross-sheet matching records:\n")

    print(
        merged.sort_values(
            columns[:-1]
        ).head(20).to_string(index=False)
    )

    print("\nRecords by source sheet:")
    print(merged["source_sheet"].value_counts().to_string())


if __name__ == "__main__":
    inspect()
