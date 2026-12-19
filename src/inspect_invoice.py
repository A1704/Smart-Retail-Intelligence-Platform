
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)


def inspect_invoice():
    invoice_id = "489517"

    df = pd.read_csv(
        INPUT_FILE,
        dtype={"Invoice": "string"}
    )

    invoice_data = df[df["Invoice"] == invoice_id]

    print(f"Invoice: {invoice_id}")
    print(f"Total rows: {len(invoice_data)}\n")

    columns = [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Revenue"
    ]

    print(invoice_data[columns].to_string(index=False))


if __name__ == "__main__":
    inspect_invoice()
