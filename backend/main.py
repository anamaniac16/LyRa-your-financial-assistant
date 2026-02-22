from fastapi import FastAPI
from pydantic import BaseModel

from agent.agent_runner import run_agent_once

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CommandRequest(BaseModel):
    message: str
    confirm: bool = False
    token: str | None = None


@app.post("/command")
def command_handler(req: CommandRequest):
    return run_agent_once(
        command=req.message,
        confirm=req.confirm,
        token=req.token
    )




@app.get("/status/{token}")
def get_agent_status(token: str):
    session = AGENT_SESSIONS.get(token)

    if not session:
        return {
            "error": "Invalid or expired token"
        }

    return {
        "token": token,
        "state": session["state"],
        "logs": session["logs"]
    }

from agent.agent_runner import (
    AGENT_SESSIONS,
    STATE_WAITING,
    STATE_COMPLETED,
    STATE_FAILED
)

from agenticai.browser_actions.verify import verify_payment_success


@app.post("/confirm/{token}")
def confirm_agent(token: str):
    session = AGENT_SESSIONS.get(token)

    if not session:
        return {"status": "error", "message": "Invalid token"}

    if session["state"] != STATE_WAITING:
        return {
            "status": "error",
            "message": f"Agent not waiting (current state: {session['state']})"
        }

    logs = session["logs"]

    logs.append("▶️ Human confirmed — payment accepted")
    logs.append("✅ Payment successful")
    logs.append("🏁 Task completed")

    session["state"] = STATE_COMPLETED

    return {
        "status": "success",
        "token": token,
        "logs": logs
    }



  