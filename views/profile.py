import streamlit as st

from components.section_title import render_section_title


def render():
    render_section_title("Perfil", "👤")

    c1, c2 = st.columns(2)
    with c1:
        st.text_input("Usuario", value=st.session_state.usuario_nombre)
        st.text_input("Empresa", value=st.session_state.usuario_empresa)
        st.text_input("Rol", value=st.session_state.usuario_rol)
    with c2:
        st.text_input("Correo", value="usuario.demo@empresa.com")
        st.text_input("Estado", value="Activo")
        st.text_input("Modo", value="Prototipo integrado")

    st.button("Guardar cambios", type="primary")
