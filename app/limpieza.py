import os
import pandas as pd

df = pd.read_csv("data/ventas_original.csv")
original = df.copy()
reporte = {"registros_originales": len(df), "columnas": len(df.columns)}
print("Registros cargados:", len(df))