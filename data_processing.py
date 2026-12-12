from pathlib import Path
import pandas as pd

EXPECTED_COLUMNS = [
    "transaction_id", "year", "transaction_time", "transaction_qty",
    "store_id", "store_location", "product_id", "unit_price",
    "product_category", "product_type", "product_detail"
]

def load_transactions(file_path=None):
    """Load and validate the extracted Afficionado Coffee Roasters dataset."""
    if file_path is None:
        file_path = Path(__file__).resolve().parent / "transactions.csv"
    data = pd.read_csv(file_path)

    missing = [column for column in EXPECTED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")

    for column in ["transaction_id", "year", "transaction_qty", "store_id", "product_id"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")
    data["transaction_time"] = data["transaction_time"].astype(str).str.strip()

    # Keep the source rows; don't invent or impute missing prices.
    data["revenue"] = data["transaction_qty"] * data["unit_price"]
    parsed_time = pd.to_datetime(data["transaction_time"], format="%H:%M:%S", errors="coerce")
    data["hour"] = parsed_time.dt.hour

    return data
