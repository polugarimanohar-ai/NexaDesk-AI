from langgraph.graph import StateGraph, START, END
from .state import HelpdeskState
from .classifier import classify_issue
from .knowledge import retrieve_knowledge
from .troubleshooter import troubleshoot
from .ticket_agent import create_support_ticket
from .escalation import evaluate_escalation

def build_helpdesk_graph():
    graph = StateGraph(HelpdeskState)
    graph.add_node("classifier", classify_issue)
    graph.add_node("knowledge", retrieve_knowledge)
    graph.add_node("troubleshooter", troubleshoot)
    graph.add_node("ticket", create_support_ticket)
    graph.add_node("escalation", evaluate_escalation)
    graph.add_edge(START, "classifier")
    graph.add_edge("classifier", "knowledge")
    graph.add_edge("knowledge", "troubleshooter")
    graph.add_edge("troubleshooter", "ticket")
    graph.add_edge("ticket", "escalation")
    graph.add_edge("escalation", END)
    return graph.compile()

helpdesk_graph = build_helpdesk_graph()
