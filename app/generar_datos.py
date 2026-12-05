"""Genera un dataset SINTETICO de ventas con errores intencionales.
Procedencia: datos generados con Python (NumPy/Pandas), semilla 42."""
import os
import numpy as np
import pandas as pd

np.random.seed(42)
n = 500

catalogo = {
    "Laptop": "Computo",
    "Monitor": "Computo",
    "Mouse": "Perifericos",
    "Teclado": "Perifericos",
    "Audifonos": "Accesorios",
    "Webcam": "Accesorios",
}
regiones = ["Norte", "Sur", "Centro", "Este", "Oeste"]

productos = np.random.choice(list(catalogo.keys()), n)

df = pd.DataFrame({
    "id_venta": range(1, n + 1),
    "fecha": pd.date_range("2024-01-01", periods=n, freq="D").strftime("%Y-%m-%d"),
    "producto": productos,
    "categoria": [catalogo[p] for p in productos],
    "region": np.random.choice(regiones, n),
    "cantidad": np.random.randint(1, 20, n),
    "precio_unitario": np.random.uniform(100, 5000, n).round(2),
    "descuento": np.random.choice([0, 5, 10, 15, 20], n),
})
df["total"] = (df["cantidad"] * df["precio_unitario"] * (1 - df["descuento"] / 100)).round(2)

# ---- Errores intencionales (para demostrar la limpieza) ----
df.loc[5:10, "cantidad"] = np.nan
df.loc[20:25, "precio_unitario"] = np.nan
df.loc[30, "cantidad"] = -5
df.loc[31, "precio_unitario"] = -100
df.loc[40:45, "region"] = ["norte", "NORTE", " Sur", "sur ", "CENTRO", "este"]
df.loc[50, "fecha"] = "15/03/2024"

# ---- Duplicados y guardado ----
df = pd.concat([df, df.iloc[100:110]], ignore_index=True)

os.makedirs("data", exist_ok=True)
df.to_csv("data/ventas_original.csv", index=False)
print("Dataset original generado:", df.shape)