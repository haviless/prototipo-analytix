import streamlit as st


def go_to(screen_name: str):
    st.session_state.pantalla = screen_name


def set_menu(option: str):
    st.session_state.menu = option


def login_user(email: str = "", empresa: str = "", rol: str = "Evaluador"):
    st.session_state.logueado = True
    st.session_state.pantalla = "sistema"
    st.session_state.menu = "Inicio"
    st.session_state.usuario_rol = rol
    if email:
        st.session_state.usuario_nombre = email
    if empresa:
        st.session_state.usuario_empresa = empresa


def logout_user():
    st.session_state.logueado = False
    st.session_state.pantalla = "login"
    st.session_state.menu = "Inicio"
    st.session_state.usuario_rol = "Evaluador"
