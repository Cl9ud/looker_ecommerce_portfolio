# src/models/train_fraud.py
import pandas as pd
from sklearn.ensemble import IsolationForest
from pathlib import Path

PROCESSED_DIR = Path("data/processed")

df = pd.read_parquet(PROCESSED_DIR / "orders_processed.parquet")

# Seleccionamos features numéricas simples
features = df[["quantity", "price", "total_price"]].fillna(0)

# Modelo de detección de outliers (fraude)
clf = IsolationForest(contamination=0.01, random_state=42)
df["fraud_flag"] = clf.fit_predict(features)

# -1 = posible fraude, 1 = normal
df.to_parquet(PROCESSED_DIR / "orders_fraud.parquet", index=False)
print("Detección de fraude realizada. Guardado en data/processed/orders_fraud.parquet")
