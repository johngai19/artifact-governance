curl -u admin:ADMIN_PASSWORD \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "maven-public",
    "online": true,
    "storage": {
      "blobStoreName": "default",
      "strictContentTypeValidation": true
    },
    "group": {
      "memberNames": ["maven-hosted", "maven-central"]
    },
    "maven": {
      "versionPolicy": "RELEASE",
      "layoutPolicy": "STRICT"
    }
  }' \
  "http://localhost:8081/service/rest/v1/repositories/maven/group"
