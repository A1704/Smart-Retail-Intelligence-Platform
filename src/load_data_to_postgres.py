
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Load environment variables
load_dotenv()

# Database connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(connection_url)

CSV_PATH = "data/processed/retail_transactions_analytical.csv"
TABLE_NAME = "retail_transactions"
BATCH_SIZE = 10000

# CSV-to-database column mapping
column_mapping = {
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "price",
    "Customer ID": "customer_id",
    "Country": "country",
    "source_sheet": "source_sheet",
    "is_cancellation": "is_cancellation",
    "is_return": "is_return",
    "is_invalid_price": "is_invalid_price",
    "has_missing_customer": "has_missing_customer",
    "has_missing_description": "has_missing_description",
    "Revenue": "revenue",
}

# Read CSV in batches
total_loaded = 0

try:
    for chunk in pd.read_csv(
        CSV_PATH,
        chunksize=BATCH_SIZE,
        dtype={
            "Invoice": "string",
            "StockCode": "string",
            "Description": "string",
            "Customer ID": "Int64",
            "Country": "string",
            "source_sheet": "string",
        },
        parse_dates=["InvoiceDate"],
    ):
        chunk = chunk.rename(columns=column_mapping)

        # Convert pandas missing values to SQL NULL
        chunk = chunk.astype(object).where(pd.notna(chunk), None)

        # Append batch to PostgreSQL
        chunk.to_sql(
            name=TABLE_NAME,
            con=engine,
            schema="public",
            if_exists="append",
            index=False,
            method="multi",
            chunksize=1000,
        )

        total_loaded += len(chunk)
        print(f"Loaded {total_loaded:,} records...")

    print("\nData loading completed successfully!")
    print(f"Total records loaded: {total_loaded:,}")

except Exception as error:
    print("\nData loading failed:")
    print(error)

finally:
    engine.dispose()
