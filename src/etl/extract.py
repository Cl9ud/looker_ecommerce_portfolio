# src/etl/extract.py
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
STAGED_DIR = Path("data/staged")
STAGED_DIR.mkdir(parents=True, exist_ok=True)

def load_csv(filename):
    return pd.read_csv(RAW_DIR / filename)

if __name__ == "__main__":
    print("Extrayendo datos de CSV...")
    orders = load_csv("orders.csv")
    products = load_csv("products.csv")
    customers = load_csv("customers.csv")

    # Guardar como parquet
    orders.to_parquet(STAGED_DIR / "orders.parquet", index=False)
    products.to_parquet(STAGED_DIR / "products.parquet", index=False)
    customers.to_parquet(STAGED_DIR / "customers.parquet", index=False)

    print("Datos extraídos y guardados en Parquet en data/staged")
