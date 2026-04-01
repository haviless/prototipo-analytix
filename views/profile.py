import streamlit as st


def render():
    st.markdown("### Perfil")
    st.write("Información referencial del usuario autenticado en el prototipo.")

    c1, c2 = st.columns(2)
    with c1:
        st.text_input("Nombres", value="Harold")
        st.text_input("Apellidos", value="Aviles")
        st.text_input("Correo", value="usuario@empresa.com")
    with c2:
        st.text_input("Empresa", value="Empresa Demo")
        st.text_input("Cargo", value="Analista de Transformación Digital")
        st.text_input("Celular", value="999999999")

    st.button("Guardar cambios", type="primary")
