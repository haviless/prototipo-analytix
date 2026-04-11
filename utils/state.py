import streamlit as st


def init_session_state():
    defaults = {
        "pantalla": "login",
        "logueado": False,
        "menu": "Inicio",
        "usuario_nombre": "Usuario Demo",
        "usuario_empresa": "Empresa Demo",
        "usuario_rol": "Evaluador",
        "resultado_evaluacion": None,
        "empresa_seleccionada": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
