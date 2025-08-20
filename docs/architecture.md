
# Architecture

```mermaid
flowchart LR
  subgraph GKE[Google Kubernetes Engine Autopilot Cluster]
    OB[Online Boutique\n(11 microservices)\nunchanged]
    MCP[boutique-mcp\n(REST tools)]
    ADK[adk-orchestrator\n(ADK multi-agent; Gemini)]
    A2A[a2a-gateway\n(optional)]
    UI[web-ui (optional)]
  end

  User((User)) -->|chat| UI
  User -->|terminal| GemCLI[Gemini CLI]
  Dev((SRE/Dev)) -->|NL commands| KAI[kubectl-ai]

  UI -->|HTTP| ADK
  GemCLI -->|HTTP| ADK
  ADK -->|HTTP tools| MCP
  MCP -->|HTTP/gRPC| OB
  ADK <-->|A2A| A2A
```

- **GKE**: managed Kubernetes for scalable agentic workloads.  
- **Online Boutique**: reference microservices app by Google; unchanged.  
- **boutique-mcp**: exposes tool-style endpoints that the orchestrator can call.  
- **adk-orchestrator**: Google **ADK** multi-agent service using **Gemini** via Vertex AI.  
- **a2a-gateway**: optional **A2A** interop demo.  
- **web-ui**: optional Next.js chat.

## References
- GKE: https://cloud.google.com/kubernetes-engine  
- Online Boutique: https://github.com/GoogleCloudPlatform/microservices-demo  
- ADK: https://google.github.io/adk-docs/  
- MCP spec: https://modelcontextprotocol.io/specification/2025-03-26  
- A2A: https://github.com/a2aproject/A2A  
- kubectl-ai: https://github.com/GoogleCloudPlatform/kubectl-ai  
- Gemini CLI: https://github.com/google-gemini/gemini-cli
