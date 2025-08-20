
from fastapi import FastAPI

app = FastAPI(title="A2A Gateway (Demo)")

@app.get("/agent-card.json")
def card():
    return {
        "name": "financing-agent",
        "version": "0.1.0",
        "endpoint": "/task",
        "capabilities": ["eligibility_check", "offer_terms"],
        "auth": {"scheme": "none"},
    }

@app.post("/task")
def task(payload: dict):
    # Echo back a fake eligibility decision
    return {
        "status": "completed",
        "artifact": {"eligible": True, "apr": 0.0, "installments": 4}
    }
