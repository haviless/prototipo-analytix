import streamlit as st

from components.header import render_app_header
from components.sidebar import render_sidebar
from views import diagnosis, evaluation, home, profile, reports, roadmap


def render_system_screen(subtitle: str):
    render_sidebar()
    render_app_header(subtitle)

    st.markdown('<div class="card">', unsafe_allow_html=True)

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
    elif option == "Perfil":
        profile.render()

    st.markdown('</div>', unsafe_allow_html=True)
