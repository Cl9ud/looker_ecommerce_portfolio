# src/etl/load.py
import pandas as pd
from pathlib import Path

PROCESSED_DIR = Path("data/processed")

def load_processed(filename):
    return pd.read_parquet(PROCESSED_DIR / filename)

if __name__ == "__main__":
    df = load_processed("orders_processed.parquet")
    print("Datos cargados para modelado. Filas:", len(df))
