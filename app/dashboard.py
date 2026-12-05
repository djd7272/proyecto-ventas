import os
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard de Ventas", layout="wide")
st.title("📊 Sistema de Análisis y Predicción de Ventas")

df = pd.read_csv("data/ventas_limpio.csv", parse_dates=["fecha"])

# ---------- 3 FILTROS ----------
st.sidebar.header("Filtros")
regiones = st.sidebar.multiselect("Región", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
categorias = st.sidebar.multiselect("Categoría", sorted(df["categoria"].unique()), default=sorted(df["categoria"].unique()))
meses = st.sidebar.slider("Rango de meses", 1, 12, (1, 12))

f = df[(df["region"].isin(regiones)) &
       (df["categoria"].isin(categorias)) &
       (df["mes"].between(meses[0], meses[1]))]

if f.empty:
    st.warning("No hay datos con los filtros seleccionados.")
    st.stop()