import streamlit as st
import os

from utils.config import MENU_OPTIONS
from utils.config import LOGO_IMAGE
from utils.navigation import logout_user, set_menu


def render_sidebar():
    st.sidebar.image(LOGO_IMAGE if os.path.exists(LOGO_IMAGE) else None, use_container_width=True)
    with st.sidebar:
        st.markdown('<div class="menu-title">Navegación del sistema</div>', unsafe_allow_html=True)
        st.caption(f"Usuario: {st.session_state.usuario_nombre}")
        st.caption(f"Empresa: {st.session_state.usuario_empresa}")
        st.caption(f"Rol: {st.session_state.usuario_rol}")
        st.divider()

        allowed_options = [
            opt for opt in MENU_OPTIONS
            if opt not in ("Mantenimiento", "Modelo IA") or st.session_state.usuario_rol == "Administrador"
        ]

        if st.session_state.menu not in allowed_options:
            st.session_state.menu = "Inicio"

        selected = st.radio(
            "Seleccione una opción",
            allowed_options,
            index=allowed_options.index(st.session_state.menu)
        )
        set_menu(selected)

        st.divider()
        if st.button("Cerrar sesión", use_container_width=True):
            logout_user()
