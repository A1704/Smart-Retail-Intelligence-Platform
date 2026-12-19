
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)


def investigate_duplicates():
    print("Investigating duplicate invoice-product combinations...\n")

    df = pd.read_csv(
        INPUT_FILE,
        usecols=["Invoice", "StockCode"],
        dtype="string"
    )

    # Find repeated invoice-product combinations
    duplicate_mask = df.duplicated(
        subset=["Invoice", "StockCode"],
        keep=False
    )

    duplicate_combinations = df[duplicate_mask]

    print(f"Total records: {len(df):,}")
    print(
        "Rows belonging to repeated invoice-product combinations: "
        f"{len(duplicate_combinations):,}"
    )

    print(
        "Unique repeated invoice-product combinations: "
        f"{duplicate_combinations.drop_duplicates().shape[0]:,}"
    )

    print("\nSample repeated combinations:")

    print(
        duplicate_combinations
        .drop_duplicates()
        .head(15)
        .to_string(index=False)
    )


if __name__ == "__main__":
    investigate_duplicates()
