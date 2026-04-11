import streamlit as st

APP_TITLE = "Plataforma de Madurez en Industria 4.0"
APP_SUBTITLE = "Prototipo funcional integrado con datos y modelo"
MENU_OPTIONS = ["Inicio", "Evaluación", "Diagnóstico", "Hoja de ruta", "Reportes", "Modelo IA", "Mantenimiento", "Perfil"]
LOGO_IMAGE = "./images/logo_AI4.png"
INTRO_VIDEO = "https://www.youtube.com/watch?v=8WIHGu6uP_0"

def configure_page():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
