# src/etl/transform.py
import pandas as pd
from pathlib import Path

STAGED_DIR = Path("data/staged")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def load_parquet(filename):
    return pd.read_parquet(STAGED_DIR / filename)

if __name__ == "__main__":
    print("Transformando datos...")

    orders = load_parquet("orders.parquet")
    products = load_parquet("products.parquet")
    customers = load_parquet("customers.parquet")

    # Ejemplo: merge orders con productos
    df = orders.merge(products, on="product_id", how="left")
    df = df.merge(customers, on="customer_id", how="left")

    # Crear feature simple: total_price
    df["total_price"] = df["quantity"] * df["price"]

    # Convertir fecha
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Guardar procesado
    df.to_parquet(PROCESSED_DIR / "orders_processed.parquet", index=False)
    print("Datos transformados y guardados en data/processed")
