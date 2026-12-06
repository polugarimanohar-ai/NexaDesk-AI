from fastapi import APIRouter, HTTPException
from ..schemas import ChatRequest, ChatResponse
from ..agents.supervisor import helpdesk_graph

router = APIRouter(prefix="/api", tags=["Chat"])

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        result = helpdesk_graph.invoke({
            "message": request.message,
            "create_ticket": request.create_ticket,
        })
        return ChatResponse(
            answer=result.get("answer", "I could not generate a response."),
            category=result.get("category", "General"),
            priority=result.get("priority", "Medium"),
            ticket_id=result.get("ticket_id"),
            escalated=result.get("escalated", False),
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"AI workflow failed: {exc}")

