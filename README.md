# PROTO_ANALYTIXI4 - Versión final integrada

Prototipo funcional en Streamlit para diagnóstico de madurez en Industria 4.0.

## Incluye
- Login y registro en modo prototipo
- Navegación modular por vistas
- Uso real de la data entregada
- Integración del modelo `modelo_random_forest.pkl`
- Cálculo de score ponderado con pesos por sector y tipo de empresa
- Diagnóstico y hoja de ruta basada en resultados

## Ejecución
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Nota
La autenticación y el registro son referenciales. La predicción y el cálculo del diagnóstico sí usan la data y el modelo incluidos en la carpeta `data/`.


## Actualización del cuestionario
La vista de evaluación usa ahora el cuestionario completo de 40 preguntas:
- 8 dimensiones
- 5 ítems por dimensión
- escala Likert de 1 a 5

El sistema calcula los promedios D1...D8 a partir del cuestionario y luego mantiene intacta la lógica de evaluación con:
- data histórica (`empresas.csv`, `evaluaciones.csv`)
- pesos por sector
- factor por tipo de empresa
- umbrales de madurez
- modelo `modelo_random_forest.pkl`


## Vista administrativa de mantenimiento
Se agregó la opción **Mantenimiento** para el administrador. Desde ahí puede:
- seleccionar una tabla base
- revisar todos sus campos
- visualizar todos los registros
- buscar valores dentro de la tabla
- revisar tipos de datos y cantidad de valores no nulos

Tablas disponibles:
- dimensiones
- niveles de madurez
- pesos por sector
- pesos por tipo de empresa
- umbrales
- empresas
- evaluaciones


## Mejoras administrativas y analíticas
- El módulo **Mantenimiento** queda visible solo para el rol **Administrador**.
- En **Evaluación**, el administrador puede cargar una evaluación histórica ya registrada y precargar toda la información disponible.
- En **Diagnóstico**, se agregó un **gráfico radar** para visualizar D1...D8 frente al objetivo esperado.
- El sistema ahora muestra recomendaciones más precisas:
  - por dimensión según resultado bajo, medio o alto
  - por nivel total usando la tabla `niveles_madurez.csv`
  - resaltando el objetivo actual, el punto de partida y hacia dónde debe apuntar la empresa
- En **Hoja de ruta**, las recomendaciones se priorizan semánticamente según las brechas más relevantes.


## Vista administrativa de Modelo IA
Se agregó la opción **Modelo IA** solo para el administrador. Desde ahí se puede revisar:
- pipeline real cargado desde el modelo persistido
- parámetros configurados del RandomForestClassifier
- pre-procesamiento con StandardScaler y OneHotEncoder
- división train/test y validación cruzada
- métricas de validación y prueba
- reporte de clasificación y matriz de confusión
- importancia de variables
- visualización gráfica de un árbol del bosque
- interpretación con SHAP
- archivo `codigo_modelo_sklearn.py` con la lógica explícita en scikit-learn


## Exportación a PDF
Se agregaron botones para descargar:
- el diagnóstico en PDF desde la vista **Diagnóstico**
- la hoja de ruta en PDF desde la vista **Hoja de ruta**

Los PDFs se generan dinámicamente a partir del resultado actual de la evaluación.


## Integridad de respuestas y persistencia
Se agregó la tabla base `respuestas.csv` para almacenar las 40 respuestas del cuestionario.

Reglas implementadas:
- Para las evaluaciones históricas, si solo existe D1...D8, el sistema crea `respuestas.csv` precargando las 5 respuestas de cada dimensión con el mismo valor redondeado del promedio histórico.
- Cuando el administrador carga una evaluación histórica, si existen respuestas detalladas en `respuestas.csv`, se recuperan exactamente.
- Cuando se modifica una evaluación y se pulsa **Generar diagnóstico**, el sistema actualiza de forma integrada:
  - `empresas.csv`
  - `evaluaciones.csv`
  - `respuestas.csv`
- Esto preserva la integridad referencial entre empresa, evaluación agregada y respuestas individuales.


## Corrección aplicada
Se corrigió la vista `evaluation.py` para evitar el error:
`UnboundLocalError: local variable 'load_empresas' referenced before assignment`.

La carga y limpieza de caché ahora se realiza con imports explícitos a nivel de módulo y
una función interna dedicada a refrescar las tablas después de persistir resultados.
