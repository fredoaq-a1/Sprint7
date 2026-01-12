import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Ruta base del proyecto
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "notebooks" / "vehicles_us.csv"

# Leer datos
df = pd.read_csv(DATA_PATH)

# Encabezado
st.header("Análisis de Vehículos en EE.UU.")

st.write(
    "Esta aplicación permite explorar un conjunto de datos de vehículos "
    "mediante visualizaciones interactivas."
)

# 🔘 Botón 1: Histograma
if st.button("Mostrar histograma de precios"):
    st.write("Histograma de precios de los vehículos")

    fig_hist = px.histogram(
        df,
        x="price",
        nbins=50,
        title="Distribución de precios"
    )

    st.plotly_chart(fig_hist)

# 🔘 Botón 2: Gráfico de dispersión
if st.button("Mostrar dispersión: precio vs año"):
    st.write("Gráfico de dispersión: Precio vs Año del modelo")

    fig_scatter = px.scatter(
        df,
        x="model_year",
        y="price",
        title="Precio vs Año del modelo",
        labels={
            "model_year": "Año del modelo",
            "price": "Precio"
        }
    )

    st.plotly_chart(fig_scatter)
