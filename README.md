# 📊 Sistema de Análisis y Predicción de Ventas

Proyecto final integrador. Importa, limpia, transforma y visualiza datos de ventas,
y predice si una venta será de ingreso alto con un modelo de Machine Learning
seleccionado automáticamente. Todo se ejecuta en contenedores Docker.

## Integrantes
- Hector Duran Lopez (@djd7272)
- Francisco Ortiz Alarcon (@tinoor22-netizen)

## Tecnologías
Python 3.11 · Pandas · NumPy · Plotly · Streamlit · scikit-learn · joblib · Docker · Docker Compose · Git/GitHub

## Estructura

app/        generar_datos.py, limpieza.py, modelo.py, dashboard.py
data/       ventas_original.csv, ventas_limpio.csv
models/     mejor_modelo.pkl, comparacion_modelos.csv
docs/       diagramas, manifiestos K8s, propuesta de nube
Dockerfile · docker-compose.yml · requirements.txt


## Procedencia de los datos
Datos *sintéticos* generados con Python (NumPy, semilla 42) en app/generar_datos.py.

## Ejecución con Docker (recomendada)
bash
docker compose up --build -d

Abrir http://localhost:8501

Escalar a 2 instancias: docker compose up -d --scale dashboard=2

## Ejecución local
bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app/generar_datos.py
python app/limpieza.py
python app/modelo.py
streamlit run app/dashboard.py


## Flujo de Git
main (estable) ← develop ← feature/*. Todos los cambios entran por Pull Request con revisión cruzada.
