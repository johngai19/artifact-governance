curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "maven-local",
    "rclass": "local",
    "packageType": "maven",
    "description": "Internal Maven artifacts built by Hengxin"
  }' \
  "http://localhost:8082/artifactory/api/repositories/maven-local"
