from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    message: str = Field(min_length=3, max_length=5000)
    create_ticket: bool = True

class ChatResponse(BaseModel):
    answer: str
    category: str
    priority: str
    ticket_id: Optional[int] = None
    escalated: bool = False

class TicketUpdate(BaseModel):
    status: str
    resolution: Optional[str] = None
