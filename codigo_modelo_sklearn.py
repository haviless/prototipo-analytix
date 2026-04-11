import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, balanced_accuracy_score, classification_report, f1_score
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


evaluaciones = pd.read_csv("data/evaluaciones.csv")

feature_columns = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "Sector", "Tipo_Empresa"]
target_column = "Nivel_Madurez"

X = evaluaciones[feature_columns]
y = evaluaciones[target_column]

numeric_features = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
categorical_features = ["Sector", "Tipo_Empresa"]

preprocesamiento = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ]
)

modelo = RandomForestClassifier(
    n_estimators=300,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1,
)

pipeline = Pipeline(
    steps=[
        ("preprocesamiento", preprocesamiento),
        ("modelo", modelo),
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

metricas_cv = cross_validate(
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

resultados_test = {
    "accuracy": accuracy_score(y_test, y_pred),
    "balanced_accuracy": balanced_accuracy_score(y_test, y_pred),
    "f1_weighted": f1_score(y_test, y_pred, average="weighted"),
}

reporte = classification_report(y_test, y_pred)

nuevo_caso = pd.DataFrame([
    {
        "D1": 3.8,
        "D2": 3.0,
        "D3": 2.6,
        "D4": 3.4,
        "D5": 2.8,
        "D6": 3.2,
        "D7": 2.5,
        "D8": 3.0,
        "Sector": "Servicios/Otros",
        "Tipo_Empresa": "Pequeña empresa",
    }
])

prediccion = pipeline.predict(nuevo_caso)[0]
probabilidades = pipeline.predict_proba(nuevo_caso)[0]

print("Resultados de validación:", metricas_cv)
print("Resultados de prueba:", resultados_test)
print("Predicción del nuevo caso:", prediccion)
print("Probabilidades:", probabilidades)
print(reporte)
