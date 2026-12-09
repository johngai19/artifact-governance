curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "docker-remote",
    "rclass": "remote",
    "packageType": "docker",
    "url": "https://registry-1.docker.io",
    "description": "Proxy for Docker Hub"
  }' \
  "http://localhost:8082/artifactory/api/repositories/docker-remote"
