import streamlit as st

from components.header import render_app_header
from utils.navigation import go_to


def render_register_screen():
    left, center, right = st.columns([0.8, 1.5, 0.8])

    with center:
        render_app_header("Registro de nueva cuenta")

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="titulo-seccion">Crear cuenta</div>', unsafe_allow_html=True)

        with st.form("form_registro"):
            c1, c2 = st.columns(2)
            with c1:
                nombres = st.text_input("Nombres", placeholder="Ingrese sus nombres")
            with c2:
                apellidos = st.text_input("Apellidos", placeholder="Ingrese sus apellidos")

            empresa = st.text_input("Empresa", placeholder="Ingrese el nombre de la empresa")
            cargo = st.text_input("Cargo", placeholder="Ingrese su cargo")
            correo = st.text_input("Correo electrónico", placeholder="Ingrese su correo")
            celular = st.text_input("Celular", placeholder="Ingrese su número")

            c3, c4 = st.columns(2)
            with c3:
                clave = st.text_input("Contraseña", type="password", placeholder="Cree una contraseña")
            with c4:
                confirmar = st.text_input("Confirmar contraseña", type="password", placeholder="Repita la contraseña")

            acepta = st.checkbox("Acepto los términos y condiciones")
            submitted = st.form_submit_button("Registrar cuenta", use_container_width=True)

        if submitted:
            st.success("Cuenta registrada en modo prototipo. Ya puede ingresar al sistema.")
            go_to("login")

        if st.button("Volver al inicio de sesión", use_container_width=True):
            go_to("login")

        st.markdown('</div>', unsafe_allow_html=True)
