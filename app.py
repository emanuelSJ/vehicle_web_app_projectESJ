import streamlit as st
import pandas as pd
import plotly.express as px

# Leer el archivo CSV
car_data = pd.read_csv('vehicles_us.csv')
# Crear encabezado
st.header('Análisis de Datos de Vehículos')
hist_button = st.button('Construir histograma') # crear un botón
if hist_button: # al hacer clic en el botón
    # escribir un mensaje
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
    # crear un histograma
    fig = px.histogram(car_data, x="odometer")
    # mostrar un gráfico Plotly interactivo
    st.plotly_chart(fig, use_container_width=True)
disp_button = st.button('Construir gráfico de dispersión') # crear un botón
if disp_button: # al hacer clic en el botón
    # escribir un mensaje
    st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')
    # crear un gráfico de dispersión
    fig_2 = px.scatter(car_data, x="odometer", y="price")
    # mostrar un gráfico Plotly interactivo
    st.plotly_chart(fig_2, use_container_width=True)
# Crear una casilla de verificación
build_histogram = st.checkbox('Construir un histograma')
if build_histogram: # si la casilla de verificación está seleccionada
    # escribir un mensaje
    st.write('Construir un histograma para la columna odómetro')
    fig_3 = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig_3, use_container_width=True)
    