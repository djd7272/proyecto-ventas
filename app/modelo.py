import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/ventas_limpio.csv")

# Variables de entrada y objetivo
FEATURES = ["cantidad", "precio_unitario", "descuento", "mes", "dia_semana"]
TARGET = "ingreso_alto"   # 1 = venta de ingreso alto, 0 = bajo

X = df[FEATURES]
y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
print(f"Entrenamiento: {len(X_train)} | Prueba: {len(X_test)}")