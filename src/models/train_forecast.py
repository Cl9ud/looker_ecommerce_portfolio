# src/models/train_forecast.py
import pandas as pd
from prophet import Prophet
from pathlib import Path

PROCESSED_DIR = Path("data/processed")

# Cargar datos
df = pd.read_parquet(PROCESSED_DIR / "orders_processed.parquet")

# Agregar por día
daily_sales = df.groupby("order_date")["total_price"].sum().reset_index()
daily_sales.rename(columns={"order_date": "ds", "total_price": "y"}, inplace=True)

# Crear modelo Prophet
model = Prophet()
model.fit(daily_sales)

# Hacer predicciones para 30 días
future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)

# Guardar forecast
forecast.to_csv(PROCESSED_DIR / "forecast.csv", index=False)
print("Forecast generado y guardado en data/processed/forecast.csv")
