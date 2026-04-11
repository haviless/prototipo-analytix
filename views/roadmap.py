import streamlit as st

from components.section_title import render_section_title
from services.pdf_export import build_roadmap_pdf


def render():
    render_section_title("Hoja de ruta", "🛣️")

    resultado = st.session_state.get("resultado_evaluacion")
    if not resultado:
        st.warning("Aún no se ha generado una evaluación. Diríjase al módulo Evaluación.")
        return

    brechas = sorted(resultado["recomendaciones_dimensiones"], key=lambda x: x["valor"])
    global_rec = resultado["recomendacion_global"]

    pdf_bytes = build_roadmap_pdf(resultado)

    st.download_button(
        "Descargar hoja de ruta en PDF",
        data=pdf_bytes,
        file_name=f"hoja_ruta_{resultado['empresa']['nombre'].replace(' ', '_')}.pdf",
        mime="application/pdf",
        use_container_width=False,
    )

    st.info(
        f"**Punto de partida:** {global_rec['nivel_actual']} | "
        f"**Objetivo actual:** {global_rec['objetivo_actual']} | "
        f"**Hacia dónde apuntar:** {global_rec['siguiente_nivel']}"
    )

    tab1, tab2, tab3 = st.tabs(["Corto plazo", "Mediano plazo", "Largo plazo"])

    with tab1:
        st.markdown("#### Prioridades inmediatas")
        for item in brechas[:3]:
            st.write(f"- **{item['dimension']}**: {item['recomendacion']}")
            st.write(f"  - Objetivo de la dimensión: {item['objetivo']}")
            st.write(f"  - Dirección sugerida: {item['hacia_donde']}")

    with tab2:
        st.markdown("#### Consolidación")
        for item in brechas[3:6]:
            st.write(f"- **{item['dimension']}**: {item['recomendacion']}")
            st.write(f"  - Objetivo de la dimensión: {item['objetivo']}")
            st.write(f"  - Dirección sugerida: {item['hacia_donde']}")
        st.write(f"- **Meta de etapa:** {global_rec['siguiente_paso']}")

    with tab3:
        st.markdown("#### Escalamiento")
        for item in brechas[6:]:
            st.write(f"- **{item['dimension']}**: mantener mejora continua y llevar el desempeño hacia nivel alto.")
            st.write(f"  - Objetivo de la dimensión: {item['objetivo']}")
        st.write(
            "- Consolidar gobierno digital, medición por indicadores y transferencia de buenas prácticas "
            "entre dimensiones fuertes y débiles."
        )
