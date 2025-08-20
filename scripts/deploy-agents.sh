
#!/usr/bin/env bash
set -euo pipefail
PROJECT_ID=${PROJECT_ID:?set PROJECT_ID}

kubectl apply -f k8s/base/

for APP in boutique-mcp adk-orchestrator; do
  gcloud builds submit --tag gcr.io/$PROJECT_ID/$APP ./apps/$APP
  sed -i "s|gcr.io/PROJECT_ID|gcr.io/$PROJECT_ID|" k8s/$APP/deployment.yaml
  kubectl apply -f k8s/$APP/
done
# optional
#APP=a2a-gateway; gcloud builds submit --tag gcr.io/$PROJECT_ID/$APP ./apps/$APP; sed -i "s|gcr.io/PROJECT_ID|gcr.io/$PROJECT_ID|" k8s/$APP/deployment.yaml; kubectl apply -f k8s/$APP/
#APP=web-ui; gcloud builds submit --tag gcr.io/$PROJECT_ID/$APP ./apps/$APP; sed -i "s|gcr.io/PROJECT_ID|gcr.io/$PROJECT_ID|" k8s/$APP/deployment.yaml; kubectl apply -f k8s/$APP/
