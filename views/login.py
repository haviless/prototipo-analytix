import streamlit as st

from components.header import render_app_header
from utils.navigation import go_to, login_user


def render_login_screen():
    left, center, right = st.columns([1, 1.2, 1])

    with center:
        render_app_header("Acceso al sistema")

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="titulo-seccion">Iniciar sesión</div>', unsafe_allow_html=True)

        st.text_input("Correo electrónico", placeholder="Ingrese su correo corporativo")
        st.text_input("Contraseña", type="password", placeholder="Ingrese su contraseña")
        st.checkbox("Recordarme")

        if st.button("Ingresar", use_container_width=True, type="primary"):
            login_user()

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            '<div class="texto-centro">¿No tiene cuenta aún? '
            '<a class="enlace-falso" href="#">Regístrese aquí</a></div>',
            unsafe_allow_html=True
        )

        if st.button("Ir a registro", use_container_width=True):
            go_to("registro")

        st.markdown('</div>', unsafe_allow_html=True)
