
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "raw" / "online_retail_II.xlsx"

excel = pd.ExcelFile(DATA_FILE)

for sheet in excel.sheet_names:
    print("\n" + "=" * 60)
    print(f"PROFILE: {sheet}")
    print("=" * 60)

    df = pd.read_excel(DATA_FILE, sheet_name=sheet)

    print(f"\nTotal rows: {len(df):,}")
    print(f"Total columns: {len(df.columns)}")

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum():,}")

    print(f"\nNegative quantities: {(df['Quantity'] < 0).sum():,}")
    print(f"Zero or negative prices: {(df['Price'] <= 0).sum():,}")

    invoice_text = df["Invoice"].astype(str).str.strip()
    cancelled = invoice_text.str.upper().str.startswith("C")
    print(f"Cancelled invoices: {cancelled.sum():,}")

    print("\nQuantity summary:")
    print(df["Quantity"].describe())

    print("\nPrice summary:")
    print(df["Price"].describe())

    del df

print("\nDataset profiling completed!")
