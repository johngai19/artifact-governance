curl -u admin:ADMIN_PASSWORD \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "npm-public",
    "online": true,
    "storage": {
      "blobStoreName": "default",
      "strictContentTypeValidation": true
    },
    "group": {
      "memberNames": ["npm-hosted", "npm-registry"]
    }
  }' \
  "http://localhost:8081/service/rest/v1/repositories/npm/group"

curl -u admin:ADMIN_PASSWORD \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "docker-group",
    "online": true,
    "storage": {
      "blobStoreName": "default",
      "strictContentTypeValidation": true
    },
    "group": {
      "memberNames": ["docker-hosted", "docker-hub"]
    },
    "docker": {
      "v1Enabled": false,
      "forceBasicAuth": true,
      "httpPort": 8084
    }
  }' \
  "http://localhost:8081/service/rest/v1/repositories/docker/group"
