import os
import pandas as pd

df = pd.read_csv("data/ventas_original.csv")
original = df.copy()
reporte = {"registros_originales": len(df), "columnas": len(df.columns)}
print("Registros cargados:", len(df))

# 1. Duplicados
reporte["duplicados_eliminados"] = int(df.duplicated().sum())
df = df.drop_duplicates()


# 2. Formatos inconsistentes
for col in ["producto", "categoria", "region"]:
    df[col] = df[col].str.strip().str.title()

df["fecha"] = pd.to_datetime(df["fecha"], format="mixed", dayfirst=True, errors="coerce")
reporte["fechas_invalidas"] = int(df["fecha"].isna().sum())
df = df.dropna(subset=["fecha"])