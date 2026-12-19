
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def analyze_frequency():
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

    print("Analyzing exact transaction-line frequency...\n")

    df = pd.read_csv(
        INPUT_FILE,
        usecols=columns,
        dtype="string",
        keep_default_na=False
    )

    frequencies = (
        df.groupby(columns, dropna=False)
        .size()
        .reset_index(name="occurrences")
    )

    repeated = frequencies[
        frequencies["occurrences"] > 1
    ].sort_values(
        "occurrences",
        ascending=False
    )

    print(f"Distinct transaction combinations: {len(frequencies):,}")
    print(f"Repeated transaction combinations: {len(repeated):,}")

    print("\nFrequency distribution:")
    print(repeated["occurrences"].value_counts().sort_index())

    print("\nTop 15 most frequently repeated transaction lines:")
    print(repeated.head(15).to_string(index=False))


if __name__ == "__main__":
    analyze_frequency()
