import streamlit as st

from components.section_title import render_section_title
from utils.data_loader import load_evaluaciones, load_empresas


def render():
    empresas = load_empresas()
    evaluaciones = load_evaluaciones()

    render_section_title("Reportes", "📄")

    st.subheader("Resumen histórico")
    c1, c2 = st.columns(2)
    with c1:
        st.bar_chart(evaluaciones["Nivel_Madurez"].value_counts().sort_index())
    with c2:
        sector_avg = evaluaciones.groupby("Sector")["Score"].mean().sort_values(ascending=False)
        st.bar_chart(sector_avg)

    st.subheader("Últimas evaluaciones")
    columnas = [
        "Nombre_Empresa", "Sector", "Tipo_Empresa", "Fecha_Evaluacion", "Score", "Nivel_Madurez"
    ]
    st.dataframe(
        evaluaciones[columnas].sort_values("Fecha_Evaluacion", ascending=False).head(20),
        use_container_width=True,
        hide_index=True,
    )
