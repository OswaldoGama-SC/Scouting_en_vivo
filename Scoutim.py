import streamlit as st
import pandas as pd
from datetime import datetime

# -----------------------------
# CONFIGURACIÓN
# -----------------------------

st.set_page_config(page_title="SCOUTIM", layout="wide")

st.title("⚽ Scouting Cuantitativo - Registro de Acciones")

jugador = st.text_input("Nombre del jugador", "Ingrese el nombre del jugador")

minuto = st.number_input("Minuto del partido", min_value=0, max_value=130, value=0)

# -----------------------------
# BASE DE DATOS EN MEMORIA
# -----------------------------

if "registro" not in st.session_state:
    st.session_state.registro = []

# -----------------------------
# BOTONES DE ACCIONES
# -----------------------------

st.subheader("Registrar acción")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("Pase correcto"):
        accion = "Pase"
        resultado = "Exitoso"

    if st.button("Pase clave"):
        accion = "Pase"
        resultado = "Exitoso"

    if st.button("Pase progresivo"):
        accion = "Pase"
        resultado = "Exitoso"

    if st.button("Asistencia"):
        accion = "Asistencia"
        resultado = "Exitosa"

    if st.button("Centro completado"):
        accion = "Pase"
        resultado = "Exitoso"    

with col2:
    if st.button("Pase incorrecto"):
        accion = "Pase"
        resultado = "Fallado"

    if st.button("Pérdida de balón"):
        accion = "Regate"
        resultado = "Pérdida"

    if st.button("Tiro al arco"):
        accion = "Tiro"
        resultado = "Al Arco"

    if st.button("Tiro desviado"):
        accion = "Tiro"
        resultado = "Desviado"
    
    if st.button("Gol"):
        accion = "Tiro"
        resultado = "Gol"

with col3:
    if st.button("1vs1 ofensivo ganado"):
        accion = "Regate"
        resultado = "Exitoso"

    if st.button("1vs1 ofensivo perdido"):
        accion = "Regate"
        resultado = "Fallado"

    if st.button("1vs1 defensivo ganado"):
        accion ="Defensa"
        resultado = "Exitosa"

    if st.button("1vs1 defensivo perdido"):
        accion = "Defensa"
        resultado ="Fallada"

    if st.button("Centro fallado"):
        accion = "Pase"
        resultado = "Fallado"

with col4:
    if st.button("Falta cometida"):
        accion = "Falta"
        resultado = "Cometida"

    if st.button("Falta recibida"):
       accion = "Falta"
       resultado = "Recibida"

    if st.button("Duelo aéreo ofensivo ganado"):
        accion = "Duelo"
        resultado = "Exitoso"

    if st.button("Duelo aéreo ofensivo perdido"):
        accion = "Duelo"
        resultado = "Fallado"

    if st.button("Recuperación"):
        accion = "Recuperación"
        resultado = "Exitosa"

with col5:
    if st.button("Tarjeta amarilla"):
        accion = "Tarjeta"
        resultado = "Recibida"

    if st.button("Tarjeta roja"):
        accion = "Tarjeta"
        resultado = "Recibida"

    if st.button("Acarreo de balón"):
        accion = "Acarreo"
        resultado = "Exitoso"

    if st.button("Salida de presión"):
        accion = "Acarreo"
        resultado = "Exitoso"

    if st.button("Intercepción"):
        accion = "Intercepción"
        resultado = "Exitosa"

# -----------------------------
# REGISTRO DEL EVENTO
# -----------------------------

if 'accion' in locals():

    evento = {
        "hora": datetime.now().strftime("%H:%M:%S"),
        "minuto": minuto,
        "jugador": jugador,
        "accion": accion,
        "resultado": resultado
    }

    st.session_state.registro.append(evento)

# -----------------------------
# DATAFRAME
# -----------------------------

df = pd.DataFrame(st.session_state.registro)

st.subheader("Eventos registrados")

st.dataframe(df, use_container_width=True)

# -----------------------------
# ESTADÍSTICAS
# -----------------------------

if not df.empty:

    st.subheader("Estadísticas del jugador")

    goles = len(df[df["accion"] == "Gol"])
    tiros = len(df[df["accion"] == "Tiro"])
    arco = len(df[df["resultado"] == "Al arco"])
    pases_buenos = len(df[(df["accion"] == "Pase") & (df["resultado"] == "Exitoso")])
    pases_malos = len(df[(df["accion"] == "Pase") & (df["resultado"] == "Fallado")])
    Efectividad = pases_buenos/(pases_buenos+pases_malos)*100
    recuperaciones = len(df[df["accion"] == "Recuperación"])
    intercepciones = len(df[df["accion"] == "Intercepción"])
    duelos_of_gan = len(df[(df["accion"] == "Regate") & (df["resultado"] == "Exitoso")])
    duelos_of_per = len(df[(df["accion"] == "Regate") & (df["resultado"] == "Fallado")])
    duelos_def_gan = len(df[(df["accion"] == "Defensa") & (df["resultado"] == "Exitosa")])
    duelos_def_per = len(df[(df["accion"] == "Defensa") & (df["resultado"] == "Fallada")])


    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Goles", goles)
    col1.metric("Tiros totales", tiros)

    col2.metric("Efectividad de pases", Efectividad)
    col2.metric("Pases correctos", pases_buenos)

    col3.metric("Recuperaciones", recuperaciones)
    col3.metric("Intercepciones", intercepciones)

    col4.metric("1vs1 ofensivos ganados", duelos_of_gan)
    col4.metric("1vs1 ofensivos perdidos", duelos_of_per)

    col5.metric("1vs1 defensivos ganados", duelos_of_gan)
    col5.metric("1vs1 defensivos perdidos", duelos_of_per)

# -----------------------------
# GUARDAR ARCHIVO
# -----------------------------

if st.button("Guardar y exportar estadísticas"):

    df.to_csv(f"{jugador}.csv", index=False)

    st.success("Archivo guardado")
