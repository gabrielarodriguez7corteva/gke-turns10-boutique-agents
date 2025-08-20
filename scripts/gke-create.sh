
#!/usr/bin/env bash
set -euo pipefail
PROJECT_ID=${PROJECT_ID:?set PROJECT_ID}
REGION=${REGION:-us-central1}

gcloud config set project $PROJECT_ID
gcloud services enable container.googleapis.com

gcloud container clusters create-auto boutique --region $REGION

gcloud container clusters get-credentials boutique --region $REGION
