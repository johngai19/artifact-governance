curl -u admin:ADMIN_PASSWORD \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "npm-hosted",
    "online": true,
    "storage": {
      "blobStoreName": "default",
      "strictContentTypeValidation": true,
      "writePolicy": "ALLOW_ONCE"
    }
  }' \
  "http://localhost:8081/service/rest/v1/repositories/npm/hosted"
