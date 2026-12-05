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

fecha_iso = pd.to_datetime(df["fecha"], format="%Y-%m-%d", errors="coerce")
fecha_dmy = pd.to_datetime(df["fecha"], format="%d/%m/%Y", errors="coerce")
df["fecha"] = fecha_iso.fillna(fecha_dmy)

# 3. Registros invalidos
mask_inv = (df["cantidad"] < 0) | (df["precio_unitario"] < 0)
reporte["invalidos_eliminados"] = int(mask_inv.sum())
df = df[~mask_inv]

# 4. Valores nulos
reporte["nulos_detectados"] = int(df.isnull().sum().sum())
df["cantidad"] = df["cantidad"].fillna(df["cantidad"].median())
df["precio_unitario"] = df["precio_unitario"].fillna(df["precio_unitario"].median())

# ---- TRANSFORMACIONES ----
df["cantidad"] = df["cantidad"].astype(int)
df["total"] = (df["cantidad"] * df["precio_unitario"] * (1 - df["descuento"] / 100)).round(2)
df["mes"] = df["fecha"].dt.month
df["dia_semana"] = df["fecha"].dt.dayofweek
df["rango_precio"] = pd.cut(df["precio_unitario"], bins=[0, 1000, 3000, 10000],
                            labels=["Bajo", "Medio", "Alto"])
df["ingreso_alto"] = (df["total"] > df["total"].median()).astype(int)

reporte["registros_finales"] = len(df)

os.makedirs("data", exist_ok=True)
df.to_csv("data/ventas_limpio.csv", index=False)

# ---- COMPARACION ORIGINAL vs LIMPIO ----
print("\n=== REPORTE DE LIMPIEZA ===")
for k, v in reporte.items():
    print(f"{k}: {v}")
comparacion = pd.DataFrame({
    "nulos_original": original.isnull().sum(),
    "nulos_limpio": df.isnull().sum(),
}).fillna(0).astype(int)
print("\n=== NULOS: ANTES vs DESPUES ===")
print(comparacion)
print("\nRegiones antes:", sorted(original["region"].dropna().unique()))
print("Regiones despues:", sorted(df["region"].unique()))
print("\nArchivo limpio guardado en data/ventas_limpio.csv")