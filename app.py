import streamlit as st
from pathlib import Path

# --- Configuración de la página ---
st.set_page_config(
    page_title="Multiplicación de Vectores - Álgebra Lineal",
    page_icon="💥",
    layout="centered",
)

# --- Encabezado ---
st.title("💥 Multiplicación de Vectores")
st.subheader("Aplicación educativa de Álgebra Lineal")

st.write("""
Esta aplicación te permite calcular el **producto punto entre dos vectores** paso a paso, 
mostrando la **fórmula matemática** y el **resultado final**.

Creada para ayudar a estudiantes de Álgebra Lineal a comprender visualmente la operación.
""")

# --- Sección de descarga ---
st.markdown("---")
st.header("📥 Descargar la aplicación")

exe_path = Path("matrices.exe")
if exe_path.exists():
    with open(exe_path, "rb") as file:
        st.download_button(
            label="Descargar versión para Windows (.exe)",
            data=file,
            file_name="matrices.exe",
            mime="application/octet-stream"
        )
else:
    st.warning("⚠️ El archivo .exe aún no está en el directorio actual. Colócalo junto a este script.")

# --- Créditos ---
st.markdown("---")
st.write("Desarrollado por **Grupo Python URP 2025** 💻 | Hecho con [Streamlit](https://streamlit.io)")