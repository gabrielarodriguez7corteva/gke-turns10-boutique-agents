# Boutique Agents on GKE — Gemini + ADK + (MCP-style) for Online Boutique

> **GKE Turns 10 Hackathon** submission scaffold — build agentic AI on **GKE** without touching core Online Boutique microservices. New components run as separate pods and call existing APIs/tools.

## What this is
- **Starter app**: [Online Boutique](https://github.com/GoogleCloudPlatform/microservices-demo) (11 microservices). You deploy it as-is on **GKE**.
- **New components (this repo)**:
  - **apps/boutique-mcp**: a lightweight REST service exposing Online Boutique capabilities as tool-like endpoints (MCP-style paths). (For the hackathon, MCP is *optional*; these endpoints are ADK-friendly. You can later swap to a full MCP JSON-RPC server.)
  - **apps/adk-orchestrator**: a **Google ADK** multi-agent service using **Gemini** (Vertex AI) to plan and call the tools.
  - **apps/a2a-gateway** *(optional)*: a tiny **Agent2Agent (A2A)** demo endpoint + Agent Card to illustrate agent-to-agent interop.
  - **apps/web-ui** *(optional)*: a minimal Next.js chat UI to call the orchestrator.

Everything is packaged for **GKE Autopilot** (or Standard).

## Why this maps to the rules
- Required tech: **GKE** deployment + **Google AI models (Gemini)** ✔️  
- No edits to core app: new containers call existing APIs ✔️  
- Optional tech showcased: **ADK**, **MCP-style tools**, **A2A**, **kubectl-ai**, **Gemini CLI** ✔️

## High-level architecture
See `docs/architecture.md` for a Mermaid diagram and details.

## Quickstart

### 0) Prereqs
- gcloud SDK, kubectl, Docker/Cloud Build
- A Google Cloud project with billing
- (For local dev) Python 3.11+ and Node 18+ (if using web-ui)

### 1) Create a GKE Autopilot cluster & deploy Online Boutique
```bash
export PROJECT_ID=<YOUR_PROJECT>
export REGION=us-central1

gcloud config set project $PROJECT_ID
gcloud services enable container.googleapis.com

gcloud container clusters create-auto boutique --region $REGION

gcloud container clusters get-credentials boutique --region $REGION

# Deploy Online Boutique
git clone https://github.com/GoogleCloudPlatform/microservices-demo.git
cd microservices-demo
kubectl apply -f ./release/kubernetes-manifests.yaml
```

### 2) Deploy agent components
```bash
# Back to repo root
cd .. && cd gke-turns10-boutique-agents

# Namespaces/RBAC/netpol
kubectl apply -f k8s/base/

# Build & push images (choose one)
# Option A: Cloud Build (requires Artifact Registry or GCR access)
gcloud builds submit --tag gcr.io/$PROJECT_ID/boutique-mcp ./apps/boutique-mcp
gcloud builds submit --tag gcr.io/$PROJECT_ID/adk-orchestrator ./apps/adk-orchestrator
# optional
#gcloud builds submit --tag gcr.io/$PROJECT_ID/a2a-gateway ./apps/a2a-gateway
#gcloud builds submit --tag gcr.io/$PROJECT_ID/web-ui ./apps/web-ui

# Update image names in k8s manifests or use kustomize overlays
sed -i "s|gcr.io/PROJECT_ID|gcr.io/$PROJECT_ID|g" k8s/**/deployment.yaml

# Apply manifests
kubectl apply -f k8s/boutique-mcp/
kubectl apply -f k8s/adk-orchestrator/
# optional
#kubectl apply -f k8s/a2a-gateway/
#kubectl apply -f k8s/web-ui/
```

### 3) Try it
- **Terminal**: Port-forward the orchestrator and ask for recommendations:
```bash
kubectl -n agents port-forward svc/adk-orchestrator 8081:80
curl -s -X POST http://localhost:8081/chat \
  -H 'Content-Type: application/json' \
  -d '{"query": "I like minimalist style; find sunglasses under $200 and explain why."}' | jq
```
- **kubectl-ai (optional)**: natural-language K8s help:
```bash
curl -sSL https://raw.githubusercontent.com/GoogleCloudPlatform/kubectl-ai/main/install.sh | bash
export GEMINI_API_KEY=<YOUR_GEMINI_KEY>
kubectl ai --model gemini-2.5-flash-preview-04-17 "list services in agents namespace"
```
- **Gemini CLI (optional)** with MCP client features: `npx @google/gemini-cli`

## Configuration notes
- **Gemini / Vertex AI auth**: On GKE, use **Workload Identity** with IAM roles (e.g. Vertex AI User). Locally, you can `gcloud auth application-default login`.
- **Networking**: NetworkPolicies limit cross-namespace traffic. Adjust as needed.
- **Scaling**: HPA manifests included for `boutique-mcp` and `adk-orchestrator`.

## Folder guide
- `apps/boutique-mcp`: FastAPI service exposing tool-like endpoints; during image build it fetches Online Boutique protos and generates gRPC stubs.
- `apps/adk-orchestrator`: ADK multi-agent with Gemini (Vertex AI); HTTP `/chat` endpoint.
- `apps/a2a-gateway`: minimal A2A demo endpoint + Agent Card (JSON).
- `apps/web-ui`: simple Next.js chat.
- `k8s/*`: namespaces, RBAC, NetworkPolicies, Deployments, Services, HPA.
- `docs/*`: architecture, demo script, submission text.
- `scripts/*`: helper scripts for cluster creation & deployment.

## License
- This repo’s code: MIT (see LICENSE).  
- Online Boutique is Apache-2.0; we **do not** redistribute its code. We fetch protos at container build time.

---

### References
- GKE product & docs: https://cloud.google.com/kubernetes-engine  
- Online Boutique repo: https://github.com/GoogleCloudPlatform/microservices-demo  
- Agent Development Kit (ADK): https://google.github.io/adk-docs/  
- MCP specification: https://modelcontextprotocol.io/specification/2025-03-26  
- A2A protocol: https://github.com/a2aproject/A2A  
- kubectl-ai: https://github.com/GoogleCloudPlatform/kubectl-ai  
- Gemini CLI: https://github.com/google-gemini/gemini-cli
