curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "docker-virtual",
    "rclass": "virtual",
    "packageType": "docker",
    "repositories": ["docker-local", "docker-remote"],
    "description": "Aggregated Docker repository for Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/docker-virtual"
