import streamlit as st


def go_to(screen_name: str):
    st.session_state.pantalla = screen_name


def set_menu(option: str):
    st.session_state.menu = option


def login_user():
    st.session_state.logueado = True
    st.session_state.pantalla = "sistema"
    st.session_state.menu = "Inicio"


def logout_user():
    st.session_state.logueado = False
    st.session_state.pantalla = "login"
    st.session_state.menu = "Inicio"
