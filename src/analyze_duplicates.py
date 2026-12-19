
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)


def analyze_duplicates():
    print("Performing global duplicate analysis...\n")

    seen_hashes = set()

    total_rows = 0
    duplicate_rows = 0
    cancellation_duplicates = 0
    return_duplicates = 0

    for chunk in pd.read_csv(
        INPUT_FILE,
        chunksize=100_000,
        dtype="string",
        keep_default_na=False
    ):
        total_rows += len(chunk)

        # Generate a consistent hash for each complete row
        row_hashes = pd.util.hash_pandas_object(
            chunk,
            index=False
        ).to_numpy()

        # Parse CSV boolean flags correctly
        cancellations = (
            chunk["is_cancellation"].str.lower() == "true"
        )

        returns = (
            chunk["is_return"].str.lower() == "true"
        )

        for row_hash, is_cancel, is_return in zip(
            row_hashes, cancellations, returns
        ):
            if row_hash in seen_hashes:
                duplicate_rows += 1

                if is_cancel:
                    cancellation_duplicates += 1

                if is_return:
                    return_duplicates += 1

            else:
                seen_hashes.add(row_hash)

    print(f"Total records: {total_rows:,}")
    print(f"Global exact duplicate rows: {duplicate_rows:,}")
    print(
        f"Duplicate cancellation rows: "
        f"{cancellation_duplicates:,}"
    )
    print(f"Duplicate return rows: {return_duplicates:,}")

    print("\nGlobal duplicate analysis completed!")


if __name__ == "__main__":
    analyze_duplicates()
