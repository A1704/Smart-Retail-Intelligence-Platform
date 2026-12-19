
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "retail_transactions_transformed.csv"
)

def check_multiplicity():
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
        usecols=columns + ["source_sheet"],
        dtype="string",
        keep_default_na=False
    )

    counts = (
        df.groupby(
            columns + ["source_sheet"],
            dropna=False
        )
        .size()
        .unstack(fill_value=0)
    )

    first = "Year 2009-2010"
    second = "Year 2010-2011"

    cross_sheet = counts[
        (counts[first] > 0) & (counts[second] > 0)
    ]

    print("Cross-sheet multiplicity audit\n")

    print("Matching combinations:", f"{len(cross_sheet):,}")

    print("\nOccurrences in each sheet:")

    print(
        "Exactly once in both sheets:",
        f"{((cross_sheet[first] == 1) & (cross_sheet[second] == 1)).sum():,}"
    )

    print(
        "Multiple occurrences in at least one sheet:",
        f"{((cross_sheet[first] > 1) | (cross_sheet[second] > 1)).sum():,}"
    )

    print("\nMultiplicity combinations:")
    print(
        cross_sheet.groupby([first, second])
        .size()
        .to_string()
    )


if __name__ == "__main__":
    check_multiplicity()
