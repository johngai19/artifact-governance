curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "helm-local",
    "rclass": "local",
    "packageType": "helm",
    "description": "Internal Helm charts built by Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/helm-local"

helm repo add hengxin-helm http://localhost:8082/artifactory/helm-local/ --username ci-deployer --password ACCESS_TOKEN
helm repo update
helm search repo hengxin-helm
