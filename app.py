import streamlit as st

from utils.config import configure_page, APP_SUBTITLE
from utils.state import init_session_state
from utils.styles import load_styles
from views.login import render_login_screen
from views.register import render_register_screen
from views.system import render_system_screen


def main():
    configure_page()
    init_session_state()
    load_styles()

    if st.session_state.pantalla == "login":
        render_login_screen()
    elif st.session_state.pantalla == "registro":
        render_register_screen()
    elif st.session_state.pantalla == "sistema":
        render_system_screen(APP_SUBTITLE)


if __name__ == "__main__":
    main()
