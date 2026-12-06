from pathlib import Path
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from ..config import settings

def get_vector_store():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return Chroma(
        collection_name=settings.COLLECTION_NAME,
        persist_directory=settings.CHROMA_DIR,
        embedding_function=embeddings,
    )

def retrieve_context(question: str, k: int = 4) -> str:
    try:
        docs = get_vector_store().similarity_search(question, k=k)
        return "\n\n".join(doc.page_content for doc in docs) if docs else ""
    except Exception:
        return ""
