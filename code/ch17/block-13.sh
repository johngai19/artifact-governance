curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "maven-virtual",
    "rclass": "virtual",
    "packageType": "maven",
    "repositories": ["maven-local", "maven-remote"],
    "description": "Aggregated Maven repository for Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/maven-virtual"

curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "npm-virtual",
    "rclass": "virtual",
    "packageType": "npm",
    "repositories": ["npm-local", "npm-remote"],
    "description": "Aggregated npm repository for Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/npm-virtual"
