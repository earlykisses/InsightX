import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "upi_transactions_2024.csv"

df = None

def normalize_columns(dataframe: pd.DataFrame):
    df = dataframe.copy()

    df = df.rename(columns={
        "transaction type": "transaction_type",
        "transaction_status": "transaction_status",
        "amount (INR)": "amount"
    })

    return df

def load_data():
    global df
    if df is None:
        raw = pd.read_csv(DATA_PATH)
        df = normalize_columns(raw)
        print("✅ Data loaded:", df.shape)
    return df
