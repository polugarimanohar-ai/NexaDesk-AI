from ..database import SessionLocal
from ..models import Ticket

def create_ticket(title: str, description: str, category: str, priority: str) -> int:
    db = SessionLocal()
    try:
        ticket = Ticket(title=title, description=description, category=category, priority=priority)
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket.id
    finally:
        db.close()
