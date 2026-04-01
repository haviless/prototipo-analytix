import streamlit as st

from utils.config import APP_TITLE


def render_app_header(subtitle: str):
    st.markdown(f'<div class="titulo-app">{APP_TITLE}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="subtitulo-app">{subtitle}</div>', unsafe_allow_html=True)
