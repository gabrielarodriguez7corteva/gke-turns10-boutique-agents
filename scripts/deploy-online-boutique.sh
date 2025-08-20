
#!/usr/bin/env bash
set -euo pipefail
if [ ! -d microservices-demo ]; then
  git clone https://github.com/GoogleCloudPlatform/microservices-demo.git
fi
cd microservices-demo
kubectl apply -f ./release/kubernetes-manifests.yaml
