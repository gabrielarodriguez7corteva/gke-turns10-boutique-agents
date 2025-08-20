
# 3-minute Demo Script

**0:00–0:20** — *Intro*: “We added an agentic layer to Online Boutique on **GKE** with **Gemini** using **ADK**—no changes to the core services.”

**0:20–1:20** — *User flow*:
- Open the web UI or use `curl` to call `/chat` on `adk-orchestrator`.
- Prompt: “I like minimalist Scandinavian style—find sunglasses under $200 and explain why.”
- Show the JSON response: items + reasons. Mention the tool call to `search_products` via `boutique-mcp`.

**1:20–1:45** — *Cart step (optional)*: Describe how additional endpoints (add_to_cart/checkout) could be wired similarly.

**1:45–2:15** — *A2A cameo (optional)*: POST to `/task` on `a2a-gateway` and show a returned financing offer.

**2:15–2:40** — *Ops*: In terminal, run `kubectl ai "show pods in agents namespace"` to demonstrate NL-driven ops.

**2:40–3:00** — *Close*: “Protocol-native agents on **GKE**—scalable, explainable, and drop-in.”
