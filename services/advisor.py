from utils.data_loader import load_niveles


def _estado_from_value(value: float) -> str:
    if value <= 2:
        return "Baja"
    if value <= 3:
        return "Media"
    return "Alta"


def build_dimension_recommendations(dimension_summaries: list[dict]) -> list[dict]:
    recomendaciones = []

    for item in dimension_summaries:
        valor = item["valor"]
        estado = _estado_from_value(valor)

        if estado == "Baja":
            prioridad = "Alta"
            hacia_donde = "mover la dimensión desde un nivel incipiente hacia un estado medio estable"
            recomendacion = (
                f"Priorizar un plan inmediato para {item['dimension'].lower()}. "
                f"Actualmente la empresa se encuentra en un estado bajo; el objetivo es {item['objetivo'].lower()}. "
                f"Se recomienda empezar con acciones básicas, responsables definidos y seguimiento mensual."
            )
        elif estado == "Media":
            prioridad = "Media"
            hacia_donde = "consolidar la dimensión y llevarla hacia un desempeño alto y sostenido"
            recomendacion = (
                f"Consolidar {item['dimension'].lower()} con iniciativas formales, indicadores y mejora continua. "
                f"Hoy se observa un estado intermedio; el objetivo es {item['objetivo'].lower()}. "
                f"Se recomienda cerrar brechas de integración, estandarización y adopción transversal."
            )
        else:
            prioridad = "Sostenimiento"
            hacia_donde = "mantener el nivel alto y convertirlo en referencia para las demás dimensiones"
            recomendacion = (
                f"Escalar y sostener la fortaleza en {item['dimension'].lower()}. "
                f"La dimensión ya presenta un desempeño alto; el objetivo es preservar esta ventaja y replicarla en otras áreas. "
                f"Se recomienda institucionalizar buenas prácticas, medir impacto y transferir capacidades."
            )

        recomendaciones.append({
            "codigo": item["codigo"],
            "dimension": item["dimension"],
            "valor": valor,
            "estado": estado,
            "objetivo": item["objetivo"],
            "hacia_donde": hacia_donde,
            "prioridad": prioridad,
            "recomendacion": recomendacion,
        })

    return recomendaciones


def build_global_recommendation(nivel_codigo: str) -> dict:
    niveles = load_niveles().sort_values("Nivel")
    actual = niveles[niveles["Codigo_Nivel"] == nivel_codigo].iloc[0]
    idx = niveles.index.get_loc(actual.name)
    siguiente = niveles.iloc[min(idx + 1, len(niveles) - 1)]

    return {
        "nivel_actual": actual["Nombre_Nivel"],
        "objetivo_actual": actual["Objetivo_Nivel"],
        "siguiente_nivel": siguiente["Nombre_Nivel"],
        "siguiente_paso": actual["Siguiente_Paso"],
        "mensaje": (
            f"La empresa se encuentra actualmente en el nivel {actual['Nombre_Nivel']}. "
            f"El objetivo en esta etapa es {actual['Objetivo_Nivel'].lower()}. "
            f"Hacia adelante, debe apuntar a evolucionar hacia {siguiente['Nombre_Nivel']}, "
            f"para lo cual el siguiente paso clave es: {actual['Siguiente_Paso']}"
        )
    }
