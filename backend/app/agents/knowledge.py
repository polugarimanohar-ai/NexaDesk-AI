from .state import HelpdeskState
from ..rag.retriever import retrieve_context

def retrieve_knowledge(state: HelpdeskState):
    return {"context": retrieve_context(state["message"])}
