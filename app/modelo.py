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

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

modelos = {
    "Regresión Logística": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Árbol de Decisión": DecisionTreeClassifier(max_depth=6, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=150, random_state=42),
}
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

resultados = []
for nombre, m in modelos.items():
    m.fit(X_train, y_train)
    pred = m.predict(X_test)
    resultados.append({
        "Modelo": nombre,
        "Accuracy": round(accuracy_score(y_test, pred), 4),
        "Precision": round(precision_score(y_test, pred), 4),
        "Recall": round(recall_score(y_test, pred), 4),
        "F1": round(f1_score(y_test, pred), 4),
    })

tabla = pd.DataFrame(resultados).sort_values("F1", ascending=False).reset_index(drop=True)
print("\n=== TABLA COMPARATIVA ===")
print(tabla.to_string(index=False))
mejor = tabla.loc[0, "Modelo"]
os.makedirs("models", exist_ok=True)
joblib.dump(modelos[mejor], "models/mejor_modelo.pkl")
tabla.to_csv("models/comparacion_modelos.csv", index=False)
print(f"\n✅ Mejor modelo seleccionado automáticamente: {mejor}")
print("Modelo guardado en models/mejor_modelo.pkl")