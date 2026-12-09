curl -u admin:ADMIN_PASSWORD \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "maven-hosted",
    "online": true,
    "storage": {
      "blobStoreName": "default",
      "strictContentTypeValidation": true,
      "writePolicy": "ALLOW_ONCE"
    },
    "maven": {
      "versionPolicy": "RELEASE",
      "layoutPolicy": "STRICT"
    }
  }' \
  "http://localhost:8081/service/rest/v1/repositories/maven/hosted"
