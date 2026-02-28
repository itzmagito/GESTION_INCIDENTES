from typing import Dict
import random

# Servicio que simula la clasificación AI. En producción reemplazar por llamada a modelo real.

CATEGORIAS = [
    ("Infraestructura", ["Red", "Servidor", "Almacenamiento"]),
    ("Aplicación", ["Correo", "ERP", "Portal"]),
    ("Seguridad", ["Acceso", "Malware", "Vulnerabilidad"]),
]

IMPACTO_CHOICES = ["Bajo", "Medio", "Alto", "Crítico"]
URGENCIA_CHOICES = ["Baja", "Media", "Alta"]
PRIORIDAD_MAP = {
    ("Crítico", "Alta"): "P1",
    ("Alto", "Alta"): "P1",
    ("Medio", "Alta"): "P2",
    ("Bajo", "Alta"): "P2",
    ("Crítico", "Media"): "P1",
    ("Alto", "Media"): "P2",
    ("Medio", "Media"): "P3",
    ("Bajo", "Media"): "P3",
    ("Crítico", "Baja"): "P2",
    ("Alto", "Baja"): "P3",
    ("Medio", "Baja"): "P4",
    ("Bajo", "Baja"): "P4",
}


def simulate_ai_classification(description: str) -> Dict[str, str]:
    """Simula el comportamiento de un modelo AI que interpreta el texto y devuelve
    categoria, subcategoria, impacto, urgencia, prioridad, respuesta_sugerida y justificacion.

    Lógica simple heurística para demo:
    - Busca palabras clave para determinar categoría/subcategoría.
    - Genera impacto/urgencia aleatoriamente pero controlado.
    - Calcula prioridad según impacto+urgencia usando PRIORIDAD_MAP.
    - Genera una respuesta sugerida y justificación básica.
    """
    texto = description.lower()

    # heurística simple
    categoria = "Aplicación"
    subcategoria = "General"
    for cat, subs in CATEGORIAS:
        for s in subs:
            if s.lower() in texto:
                categoria = cat
                subcategoria = s
                break

    # impacto heurístico
    if any(w in texto for w in ["cae", "caída", "no responde", "errores masivos", "crítico"]):
        impacto = "Crítico"
    elif any(w in texto for w in ["intermitente", "lentitud", "errores"]):
        impacto = "Alto"
    elif any(w in texto for w in ["problema", "fallo"]):
        impacto = "Medio"
    else:
        impacto = random.choice(IMPACTO_CHOICES)

    # urgencia heurística
    if any(w in texto for w in ["ahora", "urgente", "inmediato", "ya"]):
        urgencia = "Alta"
    elif any(w in texto for w in ["mañana", "cuando se pueda", "no urgente"]):
        urgencia = "Baja"
    else:
        urgencia = random.choice(URGENCIA_CHOICES)

    prioridad = PRIORIDAD_MAP.get((impacto, urgencia), "P3")

    respuesta_sugerida = (
        f"Investigar logs de {subcategoria.lower()}, reiniciar servicio si procede y escalar a nivel 2 si persiste."
    )

    justificacion = (
        f"Se detectó '{impacto}' impacto y '{urgencia}' urgencia en base al texto proporcionado; se asigna prioridad {prioridad}."
    )

    return {
        "categoria": categoria,
        "subcategoria": subcategoria,
        "impacto": impacto,
        "urgencia": urgencia,
        "prioridad": prioridad,
        "respuesta_sugerida": respuesta_sugerida,
        "justificacion": justificacion,
    }
