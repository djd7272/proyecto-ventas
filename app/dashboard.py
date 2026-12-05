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
    
# ---------- 6 KPIs ----------
st.subheader("Indicadores clave")
c1, c2, c3 = st.columns(3)
c4, c5, c6 = st.columns(3)
c1.metric("Ventas totales", f"${f['total'].sum():,.0f}")
c2.metric("Venta promedio", f"${f['total'].mean():,.0f}")
c3.metric("Unidades vendidas", f"{int(f['cantidad'].sum()):,}")
c4.metric("Número de ventas", f"{len(f):,}")
c5.metric("Descuento promedio", f"{f['descuento'].mean():.1f}%")
c6.metric("Producto más vendido ($)", f.groupby("producto")["total"].sum().idxmax())

# ---------- 6 GRAFICAS ----------
st.subheader("Visualizaciones")
g1, g2 = st.columns(2)
g1.plotly_chart(px.bar(f.groupby("producto")["total"].sum().reset_index(),
                       x="producto", y="total", title="Ventas por producto"), use_container_width=True)
g2.plotly_chart(px.line(f.groupby("mes")["total"].sum().reset_index(),
                        x="mes", y="total", markers=True, title="Tendencia mensual de ventas"), use_container_width=True)

g3, g4 = st.columns(2)
g3.plotly_chart(px.pie(f, names="region", values="total", title="Ventas por región"), use_container_width=True)
g4.plotly_chart(px.histogram(f, x="total", nbins=30, title="Distribución del total de ventas"), use_container_width=True)

g5, g6 = st.columns(2)
g5.plotly_chart(px.box(f, x="categoria", y="total", title="Ventas por categoría"), use_container_width=True)
g6.plotly_chart(px.scatter(f, x="precio_unitario", y="total", color="categoria",
                           title="Precio unitario vs total"), use_container_width=True)

# ---------- DESCARGA ----------
st.subheader("Reporte")
st.download_button("⬇️ Descargar reporte CSV (datos filtrados)",
                   f.to_csv(index=False).encode("utf-8"),
                   file_name="reporte_ventas.csv", mime="text/csv")