from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "raw" / "online_retail_II.xlsx"

print("Checking dataset location...")

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

print("Dataset found!")
print(f"File size: {DATA_FILE.stat().st_size / (1024 * 1024):.2f} MB")

excel_file = pd.ExcelFile(DATA_FILE)

print("\nAvailable sheets:")
print(excel_file.sheet_names)

df = pd.read_excel(DATA_FILE, sheet_name=0, nrows=10)

print("\nFirst 10 rows:")
print(df.to_string(index=False))

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)