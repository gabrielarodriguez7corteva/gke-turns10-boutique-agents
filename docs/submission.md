
# Devpost Submission Text (paste-ready)

**Title**: Boutique Agents on GKE — Gemini + ADK + (MCP-style) tools for Online Boutique

**What it does**  
It adds an **agentic AI layer** to **Online Boutique** on **GKE** without modifying core services. A **Gemini** LLM (via **ADK**) plans and calls a **tool service** that wraps Boutique APIs, generating explained recommendations and orchestrating flows.

**How we built it**  
- **GKE Autopilot** hosts Online Boutique + new pods (tool service, ADK orchestrator, optional A2A, optional web UI).  
- **Tool service** exposes Boutique capabilities as HTTP endpoints (MCP-style).  
- **ADK** builds a multi-agent on **Gemini** (Vertex AI) to plan & act.  
- Optional **A2A** stub demonstrates agent-to-agent interop.  
- Used **kubectl-ai** for NL ops and **Gemini CLI** for dev convenience.

**Why it’s innovative**  
Protocol-native architecture (ADK orchestration + tool endpoints today; MCP/A2A-ready), explainable outputs, drop-in design for any microservice app.

**Real-world potential**  
Retail discovery, support copilots, and SRE assistants across microservice estates—deployed and scaled on **GKE**.

**Links**  
- Repo: <your GitHub URL>  
- Live demo: <your LB URL> (if using web-ui)

**Tech**: GKE, Gemini (Vertex AI), ADK, (MCP-style), (A2A), kubectl-ai, Gemini CLI.
