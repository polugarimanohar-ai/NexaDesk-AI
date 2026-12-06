import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./nexadesk.db")
    CHROMA_DIR = os.getenv("CHROMA_DIR", "./data/chroma")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "it_support")
    TICKET_ESCALATION_THRESHOLD = int(os.getenv("TICKET_ESCALATION_THRESHOLD", "3"))

settings = Settings()
