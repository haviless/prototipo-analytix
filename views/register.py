import streamlit as st

from components.header import render_app_header
from utils.navigation import go_to


def render_register_screen():
    left, center, right = st.columns([0.8, 1.5, 0.8])

    with center:
        render_app_header("Registro de nueva cuenta")

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="titulo-seccion">Crear cuenta</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Nombres", placeholder="Ingrese sus nombres")
        with c2:
            st.text_input("Apellidos", placeholder="Ingrese sus apellidos")

        st.text_input("Empresa", placeholder="Ingrese el nombre de la empresa")
        st.text_input("Cargo", placeholder="Ingrese su cargo")
        st.text_input("Correo electrónico", placeholder="Ingrese su correo")
        st.text_input("Celular", placeholder="Ingrese su número")

        c3, c4 = st.columns(2)
        with c3:
            st.text_input("Contraseña", type="password", placeholder="Cree una contraseña")
        with c4:
            st.text_input("Confirmar contraseña", type="password", placeholder="Repita la contraseña")

        st.checkbox("Acepto los términos y condiciones")

        if st.button("Registrar cuenta", use_container_width=True, type="primary"):
            st.success("Cuenta registrada en modo prototipo. Aún no se realiza validación real.")
            go_to("login")

        if st.button("Volver al inicio de sesión", use_container_width=True):
            go_to("login")

        st.markdown('</div>', unsafe_allow_html=True)
