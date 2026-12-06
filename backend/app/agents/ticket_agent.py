from .state import HelpdeskState
from ..services.ticket_service import create_ticket

def create_support_ticket(state: HelpdeskState):
    if not state.get("create_ticket", True):
        return {"ticket_id": None}
    ticket_id = create_ticket(
        title=f"{state.get('category', 'General')} support request",
        description=state["message"],
        category=state.get("category", "General"),
        priority=state.get("priority", "Medium"),
    )
    return {"ticket_id": ticket_id}
