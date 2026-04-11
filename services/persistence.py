from pathlib import Path
from datetime import datetime
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DIM_CODES = [f"D{i}" for i in range(1, 9)]

def _read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

def _write_csv(df: pd.DataFrame, path: Path):
    df.to_csv(path, index=False)

def _today_str():
    return datetime.now().strftime("%Y-%m-%d")

def _build_eval_row(resultado: dict) -> dict:
    empresa = resultado["empresa"]
    row = {
        "RUC": empresa["ruc"],
        "Nombre_Empresa": empresa["nombre"],
        "Sector": empresa["sector"],
        "Tipo_Empresa": empresa["tipo_empresa"],
        "Fecha_Evaluacion": resultado.get("fecha_evaluacion") or _today_str(),
        "Score": resultado["score"],
        "Nivel_Madurez": resultado["nivel_score"]["codigo"],
    }
    for d in DIM_CODES:
        row[d] = resultado["promedios_dimensiones"][d]
    return row

def upsert_empresa(resultado: dict):
    path = DATA_DIR / "empresas.csv"
    df = _read_csv(path)
    empresa = resultado["empresa"]

    new_row = {
        "RUC": empresa["ruc"],
        "Nombre_Empresa": empresa["nombre"],
        "Sector": empresa["sector"],
        "Tipo_Empresa": empresa["tipo_empresa"],
        "Email": empresa.get("correo", ""),
    }

    if "RUC" in df.columns and str(empresa["ruc"]).strip():
        mask = df["RUC"].astype(str).str.strip() == str(empresa["ruc"]).strip()
    else:
        mask = df["Nombre_Empresa"].astype(str).str.strip() == empresa["nombre"].strip()

    if mask.any():
        for col, val in new_row.items():
            if col in df.columns:
                df.loc[mask, col] = val
    else:
        for col in new_row:
            if col not in df.columns:
                df[col] = ""
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    _write_csv(df, path)

def upsert_evaluacion(resultado: dict):
    path = DATA_DIR / "evaluaciones.csv"
    df = _read_csv(path)
    new_row = _build_eval_row(resultado)

    for k in ["RUC", "Fecha_Evaluacion"]:
        if k not in df.columns:
            df[k] = ""

    mask = (
        df["RUC"].astype(str).str.strip() == str(new_row["RUC"]).strip()
    ) & (
        df["Fecha_Evaluacion"].astype(str).str.strip() == str(new_row["Fecha_Evaluacion"]).strip()
    )

    for col in new_row:
        if col not in df.columns:
            df[col] = ""

    if mask.any():
        for col, val in new_row.items():
            df.loc[mask, col] = val
    else:
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    _write_csv(df, path)

def upsert_respuestas(resultado: dict):
    path = DATA_DIR / "respuestas.csv"
    df = _read_csv(path)
    empresa = resultado["empresa"]
    fecha = resultado.get("fecha_evaluacion") or _today_str()

    for col in ["RUC", "Nombre_Empresa", "Fecha_Evaluacion", "Codigo_Dimension", "Codigo_Item", "Respuesta", "Fuente"]:
        if col not in df.columns:
            df[col] = ""

    mask_same_eval = (
        df["RUC"].astype(str).str.strip() == str(empresa["ruc"]).strip()
    ) & (
        df["Fecha_Evaluacion"].astype(str).str.strip() == str(fecha).strip()
    )

    if mask_same_eval.any():
        df = df.loc[~mask_same_eval].copy()

    rows = []
    for item_code, respuesta in resultado["respuestas_cuestionario"].items():
        dim = item_code.split(".")[0]
        rows.append({
            "RUC": empresa["ruc"],
            "Nombre_Empresa": empresa["nombre"],
            "Fecha_Evaluacion": fecha,
            "Codigo_Dimension": dim,
            "Codigo_Item": item_code,
            "Respuesta": respuesta,
            "Fuente": resultado.get("fuente", "Nueva evaluación"),
        })

    df = pd.concat([df, pd.DataFrame(rows)], ignore_index=True)
    _write_csv(df, path)

def persist_resultado(resultado: dict):
    if "fecha_evaluacion" not in resultado or not resultado["fecha_evaluacion"]:
        resultado["fecha_evaluacion"] = _today_str()
    upsert_empresa(resultado)
    upsert_evaluacion(resultado)
    upsert_respuestas(resultado)
    return resultado["fecha_evaluacion"]
