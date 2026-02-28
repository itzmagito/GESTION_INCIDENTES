from pydantic import BaseModel, Field
from typing import Literal

class TicketRequest(BaseModel):
    description: str = Field(..., example="El servidor de correo no responde desde esta mañana, usuarios sin acceso")

class TicketResponse(BaseModel):
    categoria: str
    subcategoria: str
    impacto: Literal["Bajo", "Medio", "Alto", "Crítico"]
    urgencia: Literal["Baja", "Media", "Alta"]
    prioridad: Literal["P1", "P2", "P3", "P4"]
    respuesta_sugerida: str
    justificacion: str
