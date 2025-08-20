
import os
from fastapi import FastAPI
from pydantic import BaseModel
import requests

# ADK
from google.adk import Agent
from google.adk.llms import VertexGemini
from google.adk.tools import tool

MCP_URL = os.getenv("MCP_URL", "http://boutique-mcp.agents.svc.cluster.local")
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-pro")

# Define tools that call the boutique-mcp service
@tool(name="search_products", description="Search products by text query")
def search_products(query: str, limit: int = 8):
    r = requests.post(f"{MCP_URL}/mcp/tools/search_products", json={"query": query, "limit": limit}, timeout=10)
    r.raise_for_status()
    return r.json()

llm = VertexGemini(model=MODEL, project=PROJECT_ID)

shopper = Agent(
    name="ShopperAgent",
    llm=llm,
    system_prompt=(
        "You are a shopping concierge for Online Boutique. "
        "Use tools to search; provide short, factual rationales; no PII."
    ),
    tools=[search_products],
)

app = FastAPI(title="ADK Orchestrator")

class ChatReq(BaseModel):
    query: str

@app.get("/")
def root():
    return {"service": "adk-orchestrator", "status": "ok", "model": MODEL}

@app.post("/chat")
def chat(req: ChatReq):
    prompt = (
        f"User goal: {req.query}.\n"
        f"Steps: 1) search_products(query) 2) summarize why picks fit"
    )
    resp = shopper.run(prompt)
    return {"output": resp}
