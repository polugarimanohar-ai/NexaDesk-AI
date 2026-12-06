from .llm import get_llm
from .state import HelpdeskState

def classify_issue(state: HelpdeskState):
    prompt = f"""Classify this IT support issue.
Return exactly two lines:
Category: one of Network, Hardware, Software, Account, Email, Server, General
Priority: one of Low, Medium, High, Critical

Use Critical only when a major business service is unavailable or there is a credible security incident.
Issue: {state['message']}"""
    result = get_llm().invoke(prompt).content
    category, priority = "General", "Medium"
    for line in str(result).splitlines():
        if line.lower().startswith("category:"):
            category = line.split(":", 1)[1].strip()
        if line.lower().startswith("priority:"):
            priority = line.split(":", 1)[1].strip().title()
    allowed_categories = {"Network", "Hardware", "Software", "Account", "Email", "Server", "General"}
    allowed_priorities = {"Low", "Medium", "High", "Critical"}
    if category not in allowed_categories: category = "General"
    if priority not in allowed_priorities: priority = "Medium"
    return {"category": category, "priority": priority}
