import streamlit as st

from utils.config import MENU_OPTIONS
from utils.navigation import logout_user, set_menu


def render_sidebar():
    with st.sidebar:
        st.markdown('<div class="menu-title">Navegación del sistema</div>', unsafe_allow_html=True)
        selected = st.radio(
            "Seleccione una opción",
            MENU_OPTIONS,
            index=MENU_OPTIONS.index(st.session_state.menu)
        )
        set_menu(selected)
        st.markdown("---")
        if st.button("Cerrar sesión", use_container_width=True):
            logout_user()
