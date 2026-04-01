import streamlit as st


def render():
    st.markdown("### Evaluación")
    st.write("Complete el formulario base para la evaluación de madurez.")

    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("Tipo de empresa", ["Micro", "Pequeña", "Mediana", "Grande"])
        st.selectbox("Sector económico", ["Manufactura", "Servicios", "Construcción", "Energía", "Extractiva", "Otros"])
        st.slider("Estrategia y liderazgo digital", 0, 100, 50)
        st.slider("Cultura y talento digital", 0, 100, 50)

    with col2:
        st.slider("Procesos y operaciones", 0, 100, 50)
        st.slider("Tecnología e infraestructura", 0, 100, 50)
        st.slider("Datos y analítica", 0, 100, 50)
        st.slider("Innovación y productos", 0, 100, 50)

    st.button("Generar diagnóstico", type="primary")
    st.markdown('<div class="section-note">En esta etapa solo se muestra la navegación del prototipo.</div>', unsafe_allow_html=True)
