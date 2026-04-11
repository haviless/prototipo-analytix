from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import streamlit as st

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, balanced_accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import plot_tree

from utils.data_loader import load_evaluaciones, load_model

FEATURE_COLUMNS = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "Sector", "Tipo_Empresa"]
NUMERIC_FEATURES = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
CATEGORICAL_FEATURES = ["Sector", "Tipo_Empresa"]
TARGET_COLUMN = "Nivel_Madurez"


def build_repro_pipeline():
    preprocesamiento = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )
    modelo = RandomForestClassifier(
        n_estimators=300,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    return Pipeline(
        steps=[
            ("preprocesamiento", preprocesamiento),
            ("modelo", modelo),
        ]
    )


@st.cache_resource
def train_audit_model():
    evaluaciones = load_evaluaciones()
    X = evaluaciones[FEATURE_COLUMNS]
    y = evaluaciones[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    pipeline = build_repro_pipeline()
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    cv_results = cross_validate(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring={
            "accuracy": "accuracy",
            "balanced_accuracy": "balanced_accuracy",
            "f1_weighted": "f1_weighted",
        },
        n_jobs=-1,
    )

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    test_metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_test, y_pred),
        "f1_weighted": f1_score(y_test, y_pred, average="weighted"),
    }

    test_report = classification_report(y_test, y_pred, output_dict=True)
    cm = confusion_matrix(y_test, y_pred, labels=sorted(y.unique()))

    return {
        "pipeline": pipeline,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "labels": sorted(y.unique()),
        "cv_results": cv_results,
        "test_metrics": test_metrics,
        "classification_report": test_report,
        "confusion_matrix": cm,
    }


def get_loaded_pipeline_details():
    pipeline = load_model()
    pre = pipeline.named_steps["preprocesamiento"]
    model = pipeline.named_steps["modelo"]

    return {
        "pipeline": pipeline,
        "preprocessor": pre,
        "model": model,
        "model_params": model.get_params(),
        "feature_names_out": list(pre.get_feature_names_out()),
        "classes": list(model.classes_),
    }


def get_preprocessing_summary():
    return pd.DataFrame(
        [
            {"Bloque": "Numérico", "Método": "StandardScaler", "Variables": ", ".join(NUMERIC_FEATURES)},
            {"Bloque": "Categórico", "Método": "OneHotEncoder(handle_unknown='ignore')", "Variables": ", ".join(CATEGORICAL_FEATURES)},
            {"Bloque": "Salida", "Método": "ColumnTransformer + Pipeline", "Variables": "Variables transformadas para RandomForest"},
        ]
    )


def get_split_summary(audit):
    total = len(audit["X_train"]) + len(audit["X_test"])
    return pd.DataFrame(
        [
            {"Conjunto": "Train", "Registros": len(audit["X_train"]), "Porcentaje": round(len(audit["X_train"]) / total * 100, 2)},
            {"Conjunto": "Test", "Registros": len(audit["X_test"]), "Porcentaje": round(len(audit["X_test"]) / total * 100, 2)},
            {"Conjunto": "Validación", "Registros": len(audit["X_train"]), "Porcentaje": "CV 5 folds sobre train"},
        ]
    )


def get_cv_metrics(audit):
    cv = audit["cv_results"]
    return pd.DataFrame(
        [
            {"Métrica": "Accuracy", "Promedio": float(np.mean(cv["test_accuracy"])), "Desviación": float(np.std(cv["test_accuracy"]))},
            {"Métrica": "Balanced Accuracy", "Promedio": float(np.mean(cv["test_balanced_accuracy"])), "Desviación": float(np.std(cv["test_balanced_accuracy"]))},
            {"Métrica": "F1 Weighted", "Promedio": float(np.mean(cv["test_f1_weighted"])), "Desviación": float(np.std(cv["test_f1_weighted"]))},
        ]
    )


def get_test_metrics(audit):
    tm = audit["test_metrics"]
    return pd.DataFrame(
        [
            {"Métrica": "Accuracy", "Valor": tm["accuracy"]},
            {"Métrica": "Balanced Accuracy", "Valor": tm["balanced_accuracy"]},
            {"Métrica": "F1 Weighted", "Valor": tm["f1_weighted"]},
        ]
    )


def get_feature_importances(audit):
    pipeline = audit["pipeline"]
    pre = pipeline.named_steps["preprocesamiento"]
    model = pipeline.named_steps["modelo"]
    features = pre.get_feature_names_out()
    return pd.DataFrame({"Feature": features, "Importance": model.feature_importances_}).sort_values("Importance", ascending=False)


def get_tree_figure(audit):
    pipeline = audit["pipeline"]
    pre = pipeline.named_steps["preprocesamiento"]
    model = pipeline.named_steps["modelo"]
    feature_names = list(pre.get_feature_names_out())
    class_names = [str(c) for c in model.classes_]

    fig, ax = plt.subplots(figsize=(22, 10))
    plot_tree(
        model.estimators_[0],
        feature_names=feature_names,
        class_names=class_names,
        filled=True,
        rounded=True,
        max_depth=3,
        fontsize=8,
        ax=ax,
    )
    fig.tight_layout()
    return fig


def get_current_sample_for_explanation():
    if "resultado_evaluacion" in st.session_state and st.session_state.resultado_evaluacion:
        r = st.session_state.resultado_evaluacion
        row = {**r["promedios_dimensiones"], "Sector": r["empresa"]["sector"], "Tipo_Empresa": r["empresa"]["tipo_empresa"]}
        return pd.DataFrame([row]), r["empresa"]["nombre"]

    evaluaciones = load_evaluaciones()
    return evaluaciones.iloc[[0]][FEATURE_COLUMNS], str(evaluaciones.iloc[0]["Nombre_Empresa"])


def get_shap_contributions():
    details = get_loaded_pipeline_details()
    pipeline = details["pipeline"]
    pre = details["preprocessor"]
    model = details["model"]

    sample_df, nombre = get_current_sample_for_explanation()
    transformed = pre.transform(sample_df)
    pred = model.predict(transformed)[0]
    pred_idx = list(model.classes_).index(pred)

    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(transformed)
    if isinstance(shap_values, list):
        contrib = np.array(shap_values[pred_idx])[0]
    else:
        arr = np.array(shap_values)
        if arr.ndim == 3:
            contrib = arr[0, :, pred_idx]
        else:
            contrib = arr[0]

    feature_names = list(pre.get_feature_names_out())
    contrib_df = pd.DataFrame({"Feature": feature_names, "SHAP": contrib})
    contrib_df["Impacto_abs"] = contrib_df["SHAP"].abs()
    contrib_df = contrib_df.sort_values("Impacto_abs", ascending=False)

    return {"empresa": nombre, "prediccion": str(pred), "contribuciones": contrib_df}


def get_classification_report_df(audit):
    report = pd.DataFrame(audit["classification_report"]).transpose().reset_index()
    return report.rename(columns={"index": "Clase"})


def get_code_file_text():
    code_path = Path(__file__).resolve().parent.parent / "codigo_modelo_sklearn.py"
    return code_path.read_text(encoding="utf-8")
