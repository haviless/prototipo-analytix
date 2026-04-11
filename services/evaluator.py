import pandas as pd

from services.advisor import build_dimension_recommendations, build_global_recommendation
from utils.data_loader import (
    load_dimensiones,
    load_evaluaciones,
    load_respuestas,
    load_model,
    load_niveles,
    load_pesos_sector,
    load_pesos_tipo_empresa,
    load_umbrales,
)

DIM_CODES = [f"D{i}" for i in range(1, 9)]


def build_feature_dataframe(values: dict, sector: str, tipo_empresa: str) -> pd.DataFrame:
    row = {code: values[code] for code in DIM_CODES}
    row["Sector"] = sector
    row["Tipo_Empresa"] = tipo_empresa
    return pd.DataFrame([row])


def calculate_weighted_score(values: dict, sector: str, tipo_empresa: str) -> float:
    pesos_sector = load_pesos_sector()
    pesos_tipo = load_pesos_tipo_empresa()

    sector_row = pesos_sector.loc[pesos_sector["Sector_Economico"] == sector].iloc[0]
    tipo_row = pesos_tipo.loc[pesos_tipo["Tamano_Empresa"] == tipo_empresa].iloc[0]

    score = sum(values[code] * float(sector_row[code]) for code in DIM_CODES)
    score *= float(tipo_row["Factor_Escalamiento"])
    return round(float(score), 3)


def classify_score(score: float) -> dict:
    umbrales = load_umbrales()
    niveles = load_niveles()

    row = umbrales[(umbrales["Score_Min"] <= score) & (umbrales["Score_Max"] >= score)]
    if row.empty:
        row = umbrales.sort_values("Score_Max").tail(1)

    codigo = row.iloc[0]["Codigo_Nivel"]
    nivel_info = niveles[niveles["Codigo_Nivel"] == codigo].iloc[0]

    return {
        "codigo": codigo,
        "nombre_nivel": nivel_info["Nombre_Nivel"],
        "nivel": nivel_info["Nivel"],
        "descripcion": nivel_info["Descripcion_General"],
        "objetivo_nivel": nivel_info["Objetivo_Nivel"],
        "siguiente_paso": nivel_info["Siguiente_Paso"],
        "caracteristicas": nivel_info["Caracteristicas_Clave"],
    }


def predict_level(values: dict, sector: str, tipo_empresa: str) -> str:
    model = load_model()
    features = build_feature_dataframe(values, sector, tipo_empresa)
    prediction = model.predict(features)[0]
    return str(prediction)


def build_dimension_summary(values: dict):
    dimensiones = load_dimensiones()
    summaries = []

    for code, value in values.items():
        row = dimensiones[dimensiones["Codigo_Dimension"] == code].iloc[0]
        if value <= 2:
            interpretacion = row["Interpretacion_Baja"]
            estado = "Baja"
        elif value <= 3:
            interpretacion = row["Interpretacion_Media"]
            estado = "Media"
        else:
            interpretacion = row["Interpretacion_Alta"]
            estado = "Alta"

        summaries.append({
            "codigo": code,
            "dimension": row["Dimension"],
            "valor": value,
            "estado": estado,
            "interpretacion": interpretacion,
            "objetivo": row["Objetivo_Dimension"],
            "obstaculos": row["Principales_Obstaculos"],
            "semantica": row["Descripcion_Semantica"],
        })

    return summaries


def get_historical_evaluations():
    evaluaciones = load_evaluaciones().copy()
    evaluaciones["label"] = (
        evaluaciones["Nombre_Empresa"] + " | " +
        evaluaciones["Fecha_Evaluacion"].astype(str) + " | " +
        evaluaciones["Nivel_Madurez"].astype(str)
    )
    return evaluaciones.sort_values(["Nombre_Empresa", "Fecha_Evaluacion"], ascending=[True, False])


def get_historical_evaluation_by_label(label: str):
    evaluaciones = get_historical_evaluations()
    row = evaluaciones[evaluaciones["label"] == label]
    if row.empty:
        return None
    row = row.iloc[0]

    respuestas_df = load_respuestas()
    mask = (
        respuestas_df["RUC"].astype(str).str.strip() == str(row["RUC"]).strip()
    ) & (
        respuestas_df["Fecha_Evaluacion"].astype(str).str.strip() == str(row["Fecha_Evaluacion"]).strip()
    )
    respuestas_hist = {}
    if mask.any():
        sub = respuestas_df.loc[mask].copy()
        for _, rr in sub.iterrows():
            respuestas_hist[str(rr["Codigo_Item"])] = int(rr["Respuesta"])

    return {
        "empresa": {
            "nombre": row["Nombre_Empresa"],
            "ruc": row["RUC"],
            "sector": row["Sector"],
            "tipo_empresa": row["Tipo_Empresa"],
            "correo": "",
        },
        "promedios_dimensiones": {code: float(row[code]) for code in DIM_CODES},
        "respuestas_cuestionario": respuestas_hist,
        "fecha_evaluacion": row["Fecha_Evaluacion"],
        "nivel_historico": row["Nivel_Madurez"],
    }


def evaluate_company(values: dict, sector: str, tipo_empresa: str) -> dict:
    score = calculate_weighted_score(values, sector, tipo_empresa)
    level_by_score = classify_score(score)
    predicted_code = predict_level(values, sector, tipo_empresa)
    summaries = build_dimension_summary(values)
    dim_recs = build_dimension_recommendations(summaries)
    global_rec = build_global_recommendation(level_by_score["codigo"])

    return {
        "score": score,
        "nivel_score": level_by_score,
        "nivel_modelo": predicted_code,
        "dimensiones": summaries,
        "fortalezas": [s for s in summaries if s["valor"] >= 4],
        "brechas": [s for s in summaries if s["valor"] <= 2],
        "recomendaciones_dimensiones": dim_recs,
        "recomendacion_global": global_rec,
    }
