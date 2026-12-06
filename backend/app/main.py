from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from . import models
from .api.chat import router as chat_router
from .api.tickets import router as tickets_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="NexaDesk AI", version="1.0.0", description="Agentic IT Helpdesk Automation Platform")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(chat_router)
app.include_router(tickets_router)

@app.get("/")
def root():
    return {"message": "NexaDesk AI API is running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy"}
