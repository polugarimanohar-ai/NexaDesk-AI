from .llm import get_llm
from .state import HelpdeskState

def troubleshoot(state: HelpdeskState):
    context = state.get("context", "")
    prompt = f"""You are NexaDesk AI, a careful first-line IT support assistant.
Give safe, numbered troubleshooting steps. Do not claim you performed actions.
Use the knowledge-base context when relevant. If context is empty, say so and
give only general, low-risk guidance. Never ask for passwords, OTPs or secret keys.
For destructive, privileged, security-sensitive or uncertain actions, recommend
human IT support rather than instructing the user to bypass controls.

Issue: {state['message']}
Category: {state.get('category', 'General')}
Knowledge base:
{context or 'No matching internal documentation was found.'}

Provide a concise diagnosis, steps, and when to escalate."""
    answer = get_llm().invoke(prompt).content
    return {"answer": str(answer)}
