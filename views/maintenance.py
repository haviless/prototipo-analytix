import streamlit as st

from components.section_title import render_section_title
from utils.data_loader import load_maintenance_tables


def render():
    render_section_title("Mantenimiento", "🛠️")
    st.caption(
        "Vista administrativa para consultar las tablas base del sistema. "
        "Permite revisar todos los campos de cada tabla cargada en el prototipo, incluyendo respuestas del cuestionario para trazabilidad e integridad referencial."
    )

    tablas = load_maintenance_tables()
    opcion = st.selectbox("Seleccione una tabla", list(tablas.keys()))
    df = tablas[opcion]

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Registros", f"{len(df):,}")
    with c2:
        st.metric("Campos", len(df.columns))
    with c3:
        st.metric("Tabla seleccionada", opcion)

    st.divider()

    with st.expander("Campos disponibles", expanded=True):
        for col in df.columns:
            st.write(f"- {col}")

    st.subheader("Consulta completa")
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("Búsqueda rápida")
    texto = st.text_input("Buscar texto en la tabla", placeholder="Ingrese valor a buscar")
    if texto:
        mask = df.astype(str).apply(lambda s: s.str.contains(texto, case=False, na=False))
        filtrado = df[mask.any(axis=1)]
        st.write(f"Coincidencias encontradas: {len(filtrado)}")
        st.dataframe(filtrado, use_container_width=True, hide_index=True)

    st.subheader("Resumen estructural")
    resumen = {
        "Campo": list(df.columns),
        "Tipo de dato": [str(t) for t in df.dtypes],
        "Valores no nulos": [int(df[c].notna().sum()) for c in df.columns],
    }
    st.dataframe(resumen, use_container_width=True, hide_index=True)
