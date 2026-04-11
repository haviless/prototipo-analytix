import streamlit as st

from components.header import render_app_header
from components.sidebar import render_sidebar
from views import diagnosis, evaluation, home, maintenance, model_ai, profile, reports, roadmap


def render_system_screen(subtitle: str):
    render_sidebar()
    render_app_header(subtitle)

    option = st.session_state.menu

    if option == "Inicio":
        home.render()
    elif option == "Evaluación":
        evaluation.render()
    elif option == "Diagnóstico":
        diagnosis.render()
    elif option == "Hoja de ruta":
        roadmap.render()
    elif option == "Reportes":
        reports.render()
    elif option == "Modelo IA" and st.session_state.usuario_rol == "Administrador":
        model_ai.render()
    elif option == "Mantenimiento" and st.session_state.usuario_rol == "Administrador":
        maintenance.render()
    elif option == "Perfil":
        profile.render()
