from typing import TypedDict, Optional

class HelpdeskState(TypedDict, total=False):
    message: str
    category: str
    priority: str
    context: str
    answer: str
    create_ticket: bool
    ticket_id: Optional[int]
    escalated: bool
