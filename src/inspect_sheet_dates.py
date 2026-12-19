
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def inspect_dates():
    df = pd.read_csv(
        INPUT_FILE,
        usecols=["InvoiceDate", "source_sheet"],
        parse_dates=["InvoiceDate"]
    )

    print("Date range by source sheet:\n")

    for sheet, group in df.groupby("source_sheet"):
        print(f"Sheet: {sheet}")
        print(f"Rows: {len(group):,}")
        print(f"Earliest date: {group['InvoiceDate'].min()}")
        print(f"Latest date: {group['InvoiceDate'].max()}")
        print()

    print("Overall date range:")
    print("Earliest:", df["InvoiceDate"].min())
    print("Latest:", df["InvoiceDate"].max())


if __name__ == "__main__":
    inspect_dates()
