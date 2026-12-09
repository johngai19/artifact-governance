curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "docker-local",
    "rclass": "local",
    "packageType": "docker",
    "description": "Internal Docker images built by Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/docker-local"
