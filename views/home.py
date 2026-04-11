import streamlit as st
from utils.config import INTRO_VIDEO

from components.section_title import render_section_title
from utils.data_loader import load_empresas, load_evaluaciones


def render():
    empresas = load_empresas()
    evaluaciones = load_evaluaciones()

    st.video(INTRO_VIDEO)

    render_section_title("Inicio", "🏠")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Empresas registradas", f"{len(empresas):,}")
    with c2:
        st.metric("Evaluaciones históricas", f"{len(evaluaciones):,}")
    with c3:
        st.metric("Sectores cubiertos", evaluaciones["Sector"].nunique())
    with c4:
        st.metric("Promedio score", f"{evaluaciones['Score'].mean():.2f}")

    st.divider()

    left, right = st.columns([1.2, 1])
    with left:
        st.subheader("Resumen del sistema")
        st.write(
            "Este prototipo integra datos reales de empresas, evaluaciones históricas, "
            "umbrales de madurez, pesos por sector y tipo de empresa, además de un modelo "
            "Random Forest para clasificar el nivel de madurez digital."
        )

    with right:
        st.info(
            "Primero ingrese a Evaluación para generar un diagnóstico nuevo. "
            "Luego revise las pantallas de Diagnóstico y Hoja de ruta. "
            "Si ingresó como Administrador, también tendrá acceso a Mantenimiento y a la carga de evaluaciones históricas."
        )

    st.subheader("Distribución histórica por nivel")
    conteo = evaluaciones["Nivel_Madurez"].value_counts().sort_index()
    st.bar_chart(conteo)
