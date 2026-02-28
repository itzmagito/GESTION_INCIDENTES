from fastapi import APIRouter, Depends
from models.schemas import TicketRequest, TicketResponse
from services.ai_service import simulate_ai_classification

ticket_router = APIRouter()

@ticket_router.post("/analyze-ticket", response_model=TicketResponse)
def analyze_ticket(payload: TicketRequest):
    """Recibe una descripción en lenguaje natural y devuelve la clasificación simulada por AI."""
    result = simulate_ai_classification(payload.description)
    return TicketResponse(**result)
