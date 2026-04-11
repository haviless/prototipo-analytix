import streamlit as st

from components.header import render_app_header
from utils.navigation import go_to, login_user


def render_login_screen():
    left, center, right = st.columns([1, 1.2, 1])

    with center:
        render_app_header("Acceso al sistema")

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="titulo-seccion">Iniciar sesión</div>', unsafe_allow_html=True)

        with st.form("form_login"):
            correo = st.text_input("Correo electrónico", placeholder="Ingrese su correo corporativo")
            clave = st.text_input("Contraseña", type="password", placeholder="Ingrese su contraseña")
            rol = st.selectbox("Tipo de acceso (prototipo)", ["Evaluador", "Administrador"])
            recordar = st.checkbox("Recordarme")
            submitted = st.form_submit_button("Ingresar", use_container_width=True)

        if submitted:
            login_user(
                email=correo or "usuario.demo@empresa.com",
                empresa="Empresa Demo",
                rol=rol
            )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            '<div class="texto-centro">¿No tiene cuenta aún? '
            '<a class="enlace-falso" href="#">Regístrese aquí</a></div>',
            unsafe_allow_html=True
        )

        if st.button("Ir a registro", use_container_width=True):
            go_to("registro")

        st.markdown('</div>', unsafe_allow_html=True)
