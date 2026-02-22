from enum import Enum

class AgentState(Enum):
    IDLE = "IDLE"
    PLANNING = "PLANNING"
    EXECUTING = "EXECUTING"
    WAITING_FOR_CONFIRMATION = "WAITING_FOR_CONFIRMATION"

agent_context = {
    "state": AgentState.IDLE,
    "intent": None,
    "provider": None,
    "plan": None,
    "current_step": 0,
    "bill_details": None,


    # Playwright-related
    "page": None,
    "browser": None,
    "playwright": None,

    # Observability
    "logs": []
}

def reset_agent_context():
    agent_context.update({
        "state": AgentState.IDLE,
        "intent": None,
        "plan": None,
        "current_step": 0,
        "bill_details": None,
        "page": None,
        "browser": None,
        "playwright": None,
        "logs": []
    })
def add_log(message: str):
    agent_context["logs"].append(message)
