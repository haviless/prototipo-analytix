import streamlit as st


def render():
    st.markdown("### Inicio")
    st.write("Bienvenido al sistema de evaluación de madurez en Industria 4.0.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Empresas evaluadas", "24")
    with c2:
        st.metric("Diagnósticos generados", "18")
    with c3:
        st.metric("Planes sugeridos", "12")

    st.markdown("---")
    st.info("Este entorno es un prototipo navegable. Aún no se realiza autenticación ni almacenamiento real.")
