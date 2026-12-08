
import streamlit as st

# CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="RAMA - SISIT Internet",
    page_icon="🌐",
    layout="centered"
)

# TÍTULO PRINCIPAL
st.title("🌐 SISIT Internet")

# PRESENTACIÓN DE RAMA
st.subheader("¡Hola! Soy RAMA 👋")
st.write("Tu asistente virtual. Estoy aquí para ayudarte.")

st.divider()

# MENÚ PRINCIPAL
st.write("### ¿En qué puedo ayudarte hoy?")

st.button("👤 Mi cuenta")
st.button("🧾 Facturación y pagos")
st.button("📡 Problemas con mi internet")
st.button("📋 Gestiones y solicitudes")
st.button("🎧 Hablar con un asesor")
