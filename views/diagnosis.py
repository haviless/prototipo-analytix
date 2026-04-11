import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.section_title import render_section_title
from services.pdf_export import build_diagnosis_pdf


def _radar_chart(promedios: dict):
    categorias = list(promedios.keys())
    valores = list(promedios.values())
    objetivo = [5] * len(categorias)

    categorias_cerradas = categorias + [categorias[0]]
    valores_cerrados = valores + [valores[0]]
    objetivo_cerrado = objetivo + [objetivo[0]]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=valores_cerrados,
        theta=categorias_cerradas,
        fill="toself",
        name="Resultado actual"
    ))
    fig.add_trace(go.Scatterpolar(
        r=objetivo_cerrado,
        theta=categorias_cerradas,
        fill="none",
        name="Objetivo esperado"
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 5])),
        showlegend=True,
        margin=dict(l=30, r=30, t=30, b=30),
        height=480,
    )
    return fig


def render():
    render_section_title("Diagnóstico", "🧠")

    resultado = st.session_state.get("resultado_evaluacion")
    if not resultado:
        st.warning("Aún no se ha generado una evaluación. Diríjase al módulo Evaluación.")
        return

    empresa = resultado["empresa"]
    nivel = resultado["nivel_score"]
    global_rec = resultado["recomendacion_global"]

    pdf_bytes = build_diagnosis_pdf(resultado)

    st.download_button(
        "Descargar diagnóstico en PDF",
        data=pdf_bytes,
        file_name=f"diagnostico_{empresa['nombre'].replace(' ', '_')}.pdf",
        mime="application/pdf",
        use_container_width=False,
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Empresa", empresa["nombre"])
    with c2:
        st.metric("Score ponderado", f'{resultado["score"]:.3f}')
    with c3:
        st.metric("Nivel por score", nivel["codigo"])
    with c4:
        st.metric("Nivel predicho por modelo", resultado["nivel_modelo"])

    st.divider()

    left, right = st.columns([1, 1.2])
    with left:
        st.subheader(f'Nivel de madurez: {nivel["nombre_nivel"]}')
        st.write(nivel["descripcion"])
        st.write(f"**Objetivo del nivel actual:** {nivel['objetivo_nivel']}")
        st.info(f"**Hacia dónde debe apuntar:** {global_rec['siguiente_nivel']}")
        st.success(f"**Siguiente paso sugerido por tabla de niveles:** {nivel['siguiente_paso']}")
    with right:
        st.plotly_chart(_radar_chart(resultado["promedios_dimensiones"]), use_container_width=True)

    st.subheader("Lectura ejecutiva del resultado total")
    st.write(global_rec["mensaje"])

    st.subheader("Promedios por dimensión")
    st.dataframe(
        pd.DataFrame({
            "Código": list(resultado["promedios_dimensiones"].keys()),
            "Promedio": list(resultado["promedios_dimensiones"].values()),
        }),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Interpretación y recomendaciones por dimensión")
    recs_df = pd.DataFrame(resultado["recomendaciones_dimensiones"])
    st.dataframe(
        recs_df[["codigo", "dimension", "valor", "estado", "objetivo", "hacia_donde", "prioridad", "recomendacion"]],
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Resumen semántico por dimensión")
    for item in resultado["dimensiones"]:
        st.markdown(f"**{item['codigo']} - {item['dimension']}**")
        st.write(f"- Estado actual: {item['estado']}")
        st.write(f"- Interpretación: {item['interpretacion']}")
        st.write(f"- Objetivo: {item['objetivo']}")
        st.write(f"- Obstáculos frecuentes: {item['obstaculos']}")
        st.write(f"- Sentido semántico: {item['semantica']}")

    b1, b2 = st.columns(2)
    with b1:
        st.subheader("Fortalezas")
        if resultado["fortalezas"]:
            for item in resultado["fortalezas"]:
                st.write(f"- {item['dimension']}: {item['interpretacion']}")
        else:
            st.write("No se identificaron fortalezas altas en esta evaluación.")
    with b2:
        st.subheader("Brechas")
        if resultado["brechas"]:
            for item in resultado["brechas"]:
                st.write(f"- {item['dimension']}: {item['interpretacion']}")
        else:
            st.write("No se identificaron brechas críticas en esta evaluación.")
