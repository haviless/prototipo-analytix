import pandas as pd
import plotly.express as px
import streamlit as st

from components.section_title import render_section_title
from services.model_audit import (
    get_classification_report_df,
    get_code_file_text,
    get_cv_metrics,
    get_feature_importances,
    get_loaded_pipeline_details,
    get_preprocessing_summary,
    get_shap_contributions,
    get_split_summary,
    get_test_metrics,
    get_tree_figure,
    train_audit_model,
)


def render():
    render_section_title("Modelo IA", "🤖")
    st.caption(
        "Vista administrativa para exponer ante el jurado el proceso completo de IA: "
        "pre-procesamiento, parámetros, validación, prueba, lógica de cálculo del nivel final, "
        "árboles de decisión y explicación SHAP."
    )

    audit = train_audit_model()
    loaded = get_loaded_pipeline_details()

    st.subheader("1. Método de IA utilizado")
    st.write(
        "El modelo final persistido es un Pipeline de scikit-learn compuesto por "
        "ColumnTransformer + StandardScaler + OneHotEncoder + RandomForestClassifier. "
        "Random Forest es un ensamble de múltiples árboles de decisión; por eso permite explicar "
        "la lógica general y además mostrar un árbol representativo."
    )

    c1, c2 = st.columns(2)
    with c1:
        st.write("**Pipeline cargado desde el archivo del modelo:**")
        st.code(str(loaded["pipeline"]))
    with c2:
        params_df = pd.DataFrame(
            [{"Parámetro": k, "Valor": str(v)} for k, v in loaded["model_params"].items()]
        )
        st.write("**Parámetros configurados del modelo:**")
        st.dataframe(params_df, use_container_width=True, hide_index=True)

    st.subheader("2. Pre-procesamiento usado")
    st.dataframe(get_preprocessing_summary(), use_container_width=True, hide_index=True)
    st.write("**Variables transformadas que recibe el bosque aleatorio:**")
    st.code("\n".join(loaded["feature_names_out"]))

    st.subheader("3. División de datos, validación y prueba")
    st.dataframe(get_split_summary(audit), use_container_width=True, hide_index=True)

    c3, c4 = st.columns(2)
    with c3:
        st.write("**Resultados de validación cruzada (5 folds)**")
        st.dataframe(get_cv_metrics(audit), use_container_width=True, hide_index=True)
    with c4:
        st.write("**Resultados de prueba final**")
        st.dataframe(get_test_metrics(audit), use_container_width=True, hide_index=True)

    st.subheader("4. Reporte de clasificación y matriz de confusión")
    st.dataframe(get_classification_report_df(audit), use_container_width=True, hide_index=True)
    cm_df = pd.DataFrame(audit["confusion_matrix"], index=audit["labels"], columns=audit["labels"])
    st.dataframe(cm_df, use_container_width=True)

    st.subheader("5. Importancia de variables")
    fi = get_feature_importances(audit).head(15)
    fig_fi = px.bar(fi.sort_values("Importance"), x="Importance", y="Feature", orientation="h", title="Top 15 importancias de variables")
    st.plotly_chart(fig_fi, use_container_width=True)

    st.subheader("6. Visualización de un árbol de decisión del bosque")
    st.pyplot(get_tree_figure(audit))

    st.subheader("7. Cómo se calcula el nivel de madurez final")
    st.markdown(
        '''
        - **Paso 1:** El cuestionario de 40 preguntas produce promedios **D1...D8**.  
        - **Paso 2:** Se aplica la lógica de negocio con pesos por sector y factor por tipo de empresa:  
          **Score = (Σ Di × peso_sector_i) × factor_tipo_empresa**  
        - **Paso 3:** Ese score se compara con la tabla de **umbrales** para obtener el **nivel final de madurez**.  
        - **Paso 4:** En paralelo, el modelo IA (**Random Forest**) predice un nivel usando **D1...D8 + Sector + Tipo_Empresa**.  
        - **Paso 5:** El sistema presenta el nivel por score y el nivel predicho por IA para apoyar la interpretación.  
        '''
    )

    st.subheader("8. Interpretabilidad con SHAP")
    shap_info = get_shap_contributions()
    st.write(f"**Caso explicado:** {shap_info['empresa']}")
    st.write(f"**Clase predicha por IA:** {shap_info['prediccion']}")

    shap_df = shap_info["contribuciones"].head(12).copy()
    fig_shap = px.bar(
        shap_df.sort_values("SHAP"),
        x="SHAP",
        y="Feature",
        orientation="h",
        title="Contribución SHAP de las variables más influyentes"
    )
    st.plotly_chart(fig_shap, use_container_width=True)
    st.info(
        "SHAP permite justificar la predicción del modelo mostrando qué variables empujan "
        "el resultado hacia un nivel de madurez determinado y cuáles lo frenan."
    )

    st.subheader("9. Código explícito de scikit-learn")
    st.caption("Este archivo se entrega dentro del proyecto para que el jurado vea claramente la lógica del entrenamiento y uso del modelo.")
    st.code(get_code_file_text(), language="python")
