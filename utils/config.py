import streamlit as st

APP_TITLE = "Plataforma de Madurez en Industria 4.0"
APP_SUBTITLE = "Prototipo funcional de navegación"
MENU_OPTIONS = ["Inicio", "Evaluación", "Diagnóstico", "Hoja de ruta", "Reportes", "Perfil"]


def configure_page():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
