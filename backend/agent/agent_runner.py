import uuid
import time
from typing import Dict

# -------------------------
# IN-MEMORY AGENT SESSIONS
# -------------------------
AGENT_SESSIONS: Dict[str, Dict] = {}

# Agent states
STATE_RUNNING = "RUNNING"
STATE_WAITING = "WAITING_FOR_CONFIRMATION"
STATE_COMPLETED = "COMPLETED"
STATE_FAILED = "FAILED"

# Import frozen browser actions
from agenticai.browser_actions.open_site import open_site
from agenticai.browser_actions.login import login
from agenticai.browser_actions.fetch_bill import fetch_due_bill
from agenticai.browser_actions.pay_bill import pay_bill
from agenticai.browser_actions.verify import verify_payment_success



def run_agent_once(command: str, confirm: bool = False, token: str | None = None) -> Dict:
    """
    Executes a single agent run based on the user command.
    Currently supports: Electricity bill payment.
    """

    logs = []

    # -------------------------
    # CREATE AGENT SESSION
    # -------------------------
    token = str(uuid.uuid4())

    AGENT_SESSIONS[token] = {
        "state": STATE_RUNNING,
        "logs": logs,
        "created_at": time.time()
    }

    print("AGENT TOKEN:", token)

    logs.append("🧠 Agent started")
    logs.append(f"📥 Received command: {command}")

    command_lower = command.lower()

    playwright = None
    browser = None
    page = None

    try:
        # -------------------------
        # INTENT ROUTING
        # -------------------------
        if "electricity" not in command_lower:
            logs.append("❌ Unsupported command (only electricity supported for now)")
            AGENT_SESSIONS[token]["state"] = STATE_FAILED
            return {
                "status": "failed",
                "token": token,
                "logs": logs
            }

        logs.append("🔀 Routing to Electricity Agent")

        # -------------------------
        # OPEN BROWSER
        # -------------------------
        playwright, browser, page = open_site(token)
        logs.append("🌐 Browser opened")

        # -------------------------
        # LOGIN
        # -------------------------
        login(page)
        logs.append("🔐 Logged in")

        # -------------------------
        # FETCH BILL
        # -------------------------
        bill = fetch_due_bill(page)
        logs.append(f"📄 Bill fetched: {bill}")

        if bill.get("status") != "DUE":
            logs.append("ℹ️ Bill already paid — no action required")
            AGENT_SESSIONS[token]["state"] = STATE_COMPLETED
            return {
                "status": "no_action",
                "token": token,
                "logs": logs,
                "bill": bill
            }

        # -------------------------
        # PAY BILL (HUMAN-IN-THE-LOOP)
        # -------------------------
        pay_bill(page)
        logs.append("🛑 Waiting for human confirmation in browser")

        # -------------------------
        # PAUSE AGENT (SAFETY GATE)
        # -------------------------
        AGENT_SESSIONS[token]["state"] = STATE_WAITING

        return {
            "status": "waiting_for_confirmation",
            "token": token,
            "logs": logs,
            "bill": bill
        }

    except Exception as e:
        logs.append(f"❌ Agent error: {str(e)}")
        AGENT_SESSIONS[token]["state"] = STATE_FAILED
        return {
            "status": "error",
            "token": token,
            "logs": logs
        }

    # NOTE:
    # Cleanup is intentionally disabled for now (as discussed)
    # so the browser stays open during WAITING state.
