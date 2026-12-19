
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "processed"

ORIGINAL_FILE = DATA_DIR / "retail_transactions_transformed.csv"
ANALYTICAL_FILE = DATA_DIR / "retail_transactions_analytical.csv"
AUDIT_FILE = DATA_DIR / "deduplication_audit.csv"

KEY_COLUMNS = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "Price",
    "Customer ID",
    "Country"
]


def validate():
    print("Validating analytical dataset...\n")

    original = pd.read_csv(ORIGINAL_FILE)
    analytical = pd.read_csv(ANALYTICAL_FILE)
    audit = pd.read_csv(AUDIT_FILE)

    print("Original rows:", f"{len(original):,}")
    print("Analytical rows:", f"{len(analytical):,}")
    print("Audit rows:", f"{len(audit):,}")

    # Check row-count reconciliation.
    assert len(original) == len(analytical) + len(audit)

    # Check excluded records came only from the earlier sheet.
    assert (
        audit["source_sheet"] == "Year 2009-2010"
    ).all()

    # Check expected source-sheet counts.
    expected_counts = {
        "Year 2009-2010": 502938,
        "Year 2010-2011": 541910
    }

    actual_counts = analytical["source_sheet"].value_counts().to_dict()

    assert actual_counts == expected_counts

    # Check that no exact transaction combination
    # remains in both source sheets.
    source_counts = (
        analytical.groupby(KEY_COLUMNS, dropna=False)["source_sheet"]
        .nunique()
    )

    remaining_cross_sheet = (source_counts > 1).sum()

    assert remaining_cross_sheet == 0

    print("\nSource sheet counts:")
    print(analytical["source_sheet"].value_counts().to_string())

    print(
        "\nRemaining cross-sheet matching combinations:",
        f"{remaining_cross_sheet:,}"
    )

    print("\nAll analytical dataset validations passed!")


if __name__ == "__main__":
    validate()
