from .state import HelpdeskState

def evaluate_escalation(state: HelpdeskState):
    priority = state.get("priority", "Medium")
    message = state.get("message", "").lower()
    security_terms = ("hacked", "ransomware", "data breach", "phishing", "malware")
    escalated = priority in {"High", "Critical"} or any(term in message for term in security_terms)
    if escalated:
        note = "\n\nThis issue has been flagged for human IT review. Do not share passwords, OTPs or secret keys."
        return {"escalated": True, "answer": state.get("answer", "") + note}
    return {"escalated": False}
