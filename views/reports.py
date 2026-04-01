import streamlit as st


def render():
    st.markdown("### Reportes")
    st.write("Módulo referencial para exportación y consulta de resultados.")

    st.dataframe(
        {
            "Empresa": ["Empresa A", "Empresa B", "Empresa C"],
            "Nivel": ["Bajo", "Intermedio", "Alto"],
            "Fecha": ["2026-03-20", "2026-03-22", "2026-03-25"],
        },
        use_container_width=True,
    )
