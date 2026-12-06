from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Ticket
from ..schemas import TicketUpdate

router = APIRouter(prefix="/api/tickets", tags=["Tickets"])

@router.get("/")
def list_tickets(db: Session = Depends(get_db)):
    return db.query(Ticket).order_by(Ticket.created_at.desc()).all()

@router.patch("/{ticket_id}")
def update_ticket(ticket_id: int, payload: TicketUpdate, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if payload.status not in {"Open", "In Progress", "Resolved", "Escalated"}:
        raise HTTPException(status_code=400, detail="Invalid ticket status")
    ticket.status = payload.status
    ticket.resolution = payload.resolution
    db.commit()
    db.refresh(ticket)
    return ticket
