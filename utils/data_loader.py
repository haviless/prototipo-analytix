from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


@st.cache_data
def load_empresas():
    return pd.read_csv(DATA_DIR / "empresas.csv")


@st.cache_data
def load_evaluaciones():
    return pd.read_csv(DATA_DIR / "evaluaciones.csv")


@st.cache_data
def load_dimensiones():
    return pd.read_csv(DATA_DIR / "dimensiones.csv")


@st.cache_data
def load_niveles():
    return pd.read_csv(DATA_DIR / "niveles_madurez.csv")


@st.cache_data
def load_pesos_sector():
    return pd.read_csv(DATA_DIR / "pesos_sector.csv")


@st.cache_data
def load_pesos_tipo_empresa():
    return pd.read_csv(DATA_DIR / "pesos_tipo_empresa.csv")


@st.cache_data
def load_umbrales():
    return pd.read_csv(DATA_DIR / "umbrales.csv")


@st.cache_resource
def load_model():
    import joblib
    return joblib.load(DATA_DIR / "modelo_random_forest.pkl")


@st.cache_data
def load_maintenance_tables():
    return {
        "Dimensiones": pd.read_csv(DATA_DIR / "dimensiones.csv"),
        "Niveles de madurez": pd.read_csv(DATA_DIR / "niveles_madurez.csv"),
        "Pesos por sector": pd.read_csv(DATA_DIR / "pesos_sector.csv"),
        "Pesos por tipo de empresa": pd.read_csv(DATA_DIR / "pesos_tipo_empresa.csv"),
        "Umbrales": pd.read_csv(DATA_DIR / "umbrales.csv"),
        "Empresas": pd.read_csv(DATA_DIR / "empresas.csv"),
        "Evaluaciones": pd.read_csv(DATA_DIR / "evaluaciones.csv"),
        "Respuestas": pd.read_csv(DATA_DIR / "respuestas.csv"),
    }


@st.cache_data
def load_respuestas():
    return pd.read_csv(DATA_DIR / "respuestas.csv")
