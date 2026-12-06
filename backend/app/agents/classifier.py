
from .llm import get_llm
from .state import HelpdeskState


SECURITY_KEYWORDS = [
    "ransomware",
    "malware",
    "hacked",
    "data breach",
    "phishing",
    "unauthorized access",
    "cyber attack",
    "virus infection",
    "security breach",
    "suspicious login",
    "account compromised",
    "data stolen",
]


def classify_issue(state: HelpdeskState):
    message = state["message"].lower()

    # 1. Security override: prioritize credible security incidents
    if any(keyword in message for keyword in SECURITY_KEYWORDS):
        return {
            "category": "Security",
            "priority": "Critical"
        }

    # 2. Normal LLM classification
    prompt = f"""Classify this IT support issue.

Return exactly two lines:
Category: one of Network, Hardware, Software, Account, Email, Server, General
Priority: one of Low, Medium, High, Critical

Use Critical only when a major business service is unavailable
or there is a credible security incident.

Issue: {state['message']}"""

    result = get_llm().invoke(prompt).content

    category = "General"
    priority = "Medium"

    for line in str(result).splitlines():
        if line.lower().startswith("category:"):
            category = line.split(":", 1)[1].strip().title()

        elif line.lower().startswith("priority:"):
            priority = line.split(":", 1)[1].strip().title()

    allowed_categories = {
        "Network",
        "Hardware",
        "Software",
        "Account",
        "Email",
        "Server",
        "General",
    }

    allowed_priorities = {
        "Low",
        "Medium",
        "High",
        "Critical",
    }

    if category not in allowed_categories:
        category = "General"

    if priority not in allowed_priorities:
        priority = "Medium"

    return {
        "category": category,
        "priority": priority
    }
