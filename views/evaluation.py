import streamlit as st

from components.section_title import render_section_title
from services.evaluator import (
    evaluate_company,
    get_historical_evaluation_by_label,
    get_historical_evaluations,
)
from services.persistence import persist_resultado
from services.questionnaire import QUESTIONNAIRE
from utils.data_loader import (
    load_empresas,
    load_evaluaciones,
    load_respuestas,
    load_maintenance_tables,
)


LIKERT_LABELS = {
    1: "1 = Totalmente en desacuerdo",
    2: "2 = En desacuerdo",
    3: "3 = Ni de acuerdo ni en desacuerdo",
    4: "4 = De acuerdo",
    5: "5 = Totalmente de acuerdo",
}


def _default_item_value(avg):
    rounded = int(round(float(avg)))
    return min(5, max(1, rounded))


def _clear_data_caches():
    for loader in (load_empresas, load_evaluaciones, load_respuestas, load_maintenance_tables):
        try:
            loader.clear()
        except Exception:
            pass


def render():
    empresas = load_empresas()

    render_section_title("Evaluación", "📊")
    st.caption(
        "Cuestionario de 40 preguntas con escala Likert de 1 a 5. "
        "El sistema calcula automáticamente D1 a D8 y mantiene el uso de la data histórica, "
        "umbrales, pesos y modelo Random Forest para el diagnóstico."
    )

    historical = None
    if st.session_state.usuario_rol == "Administrador":
        st.info(
            "Modo administrador: puede cargar una evaluación histórica ya registrada "
            "para revisarla o re-ejecutar el diagnóstico."
        )
        historicas = get_historical_evaluations()
        opciones = ["Nueva evaluación"] + historicas["label"].tolist()
        seleccion_hist = st.selectbox("Carga administrativa de evaluación histórica", opciones)
        if seleccion_hist != "Nueva evaluación":
            historical = get_historical_evaluation_by_label(seleccion_hist)
            st.success(
                f"Evaluación histórica cargada: "
                f"{historical['empresa']['nombre']} | "
                f"{historical['fecha_evaluacion']} | "
                f"{historical['nivel_historico']}"
            )
            st.caption(
                "La base histórica conserva D1...D8. Si además existen respuestas "
                "detalladas en respuestas.csv, se recuperan exactamente. Si no existen, "
                "el cuestionario se precarga usando el promedio de cada dimensión."
            )

    empresa_opciones = ["Nueva empresa"] + empresas["Nombre_Empresa"].sort_values().tolist()
    empresa_sel = st.selectbox("Seleccione empresa", empresa_opciones)

    fila = None
    if historical:
        sector_default = historical["empresa"]["sector"]
        tipo_default = historical["empresa"]["tipo_empresa"]
    elif empresa_sel != "Nueva empresa":
        fila = empresas[empresas["Nombre_Empresa"] == empresa_sel].iloc[0]
        sector_default = fila["Sector"]
        tipo_default = fila["Tipo_Empresa"]
        st.session_state.usuario_empresa = empresa_sel
    else:
        sector_default = None
        tipo_default = None

    with st.form("form_evaluacion"):
        c1, c2 = st.columns(2)
        with c1:
            nombre_empresa = st.text_input(
                "Nombre de empresa",
                value=historical["empresa"]["nombre"] if historical else (
                    "" if empresa_sel == "Nueva empresa" else empresa_sel
                ),
            )
            ruc = st.text_input(
                "RUC",
                value=str(historical["empresa"]["ruc"]) if historical else (
                    "" if empresa_sel == "Nueva empresa" else str(fila["RUC"])
                ),
            )
            sectores = ["Manufactura", "Extractivas", "Construcción", "Energía", "Servicios/Otros"]
            sector = st.selectbox(
                "Sector económico",
                sectores,
                index=sectores.index(sector_default) if sector_default in sectores else 0,
            )
        with c2:
            correo = st.text_input(
                "Correo de contacto",
                value=historical["empresa"]["correo"] if historical else (
                    "" if empresa_sel == "Nueva empresa" else str(fila["Email"])
                ),
            )
            tipos = ["Microempresa", "Pequeña empresa", "Mediana empresa", "Gran empresa"]
            tipo_empresa = st.selectbox(
                "Tipo de empresa",
                tipos,
                index=tipos.index(tipo_default) if tipo_default in tipos else 0,
            )

        st.markdown("#### Instrumento de evaluación")
        st.caption("Seleccione una respuesta del 1 al 5 para cada afirmación.")

        respuestas = {}
        dimensiones_agrupadas = {}

        for code, meta in QUESTIONNAIRE.items():
            avg_default = historical["promedios_dimensiones"].get(code, 3) if historical else 3
            default_item = _default_item_value(avg_default)

            with st.expander(f"{code} - {meta['dimension']}", expanded=(code == "D1")):
                st.write(f"**Objetivo:** {meta['objetivo']}")
                vals = []
                for idx, question in enumerate(meta["items"], start=1):
                    key = f"{code}_{idx}"
                    historical_items = historical.get("respuestas_cuestionario", {}) if historical else {}
                    current_default = historical_items.get(f"{code}.{idx}", default_item)

                    value = st.slider(
                        f"{code}.{idx} {question}",
                        min_value=1,
                        max_value=5,
                        value=current_default,
                        key=key,
                        help=LIKERT_LABELS.get(current_default, LIKERT_LABELS[3]),
                    )
                    respuestas[f"{code}.{idx}"] = value
                    vals.append(value)

                promedio = round(sum(vals) / len(vals), 2)
                dimensiones_agrupadas[code] = promedio
                st.info(f"Puntaje promedio de {code}: {promedio}")

        submitted = st.form_submit_button("Generar diagnóstico", use_container_width=True)

    if submitted:
        resultado = evaluate_company(dimensiones_agrupadas, sector, tipo_empresa)
        resultado["empresa"] = {
            "nombre": nombre_empresa or "Empresa sin nombre",
            "ruc": ruc,
            "sector": sector,
            "tipo_empresa": tipo_empresa,
            "correo": correo,
        }
        resultado["respuestas_cuestionario"] = respuestas
        resultado["promedios_dimensiones"] = dimensiones_agrupadas
        resultado["fuente"] = "Histórica precargada" if historical else "Nueva evaluación"
        resultado["historica_base"] = historical

        if historical:
            resultado["fecha_evaluacion"] = historical["fecha_evaluacion"]

        fecha_guardada = persist_resultado(resultado)
        _clear_data_caches()

        resultado["fecha_evaluacion"] = fecha_guardada
        st.session_state.resultado_evaluacion = resultado
        st.session_state.menu = "Diagnóstico"
        st.success(
            "Diagnóstico generado correctamente y datos actualizados "
            "para mantener la integridad referencial."
        )
