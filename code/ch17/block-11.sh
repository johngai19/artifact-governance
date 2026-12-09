curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "maven-remote",
    "rclass": "remote",
    "packageType": "maven",
    "url": "https://repo.maven.apache.org/maven2",
    "description": "Proxy for Maven Central"
  }' \
  "http://localhost:8082/artifactory/api/repositories/maven-remote"

curl -u admin:ADMIN_PASSWORD \
  -X PUT \
  -H "Content-Type: application/json" \
  -d '{
    "key": "npm-remote",
    "rclass": "remote",
    "packageType": "npm",
    "url": "https://registry.npmjs.org",
    "description": "Proxy for npm registry"
  }' \
  "http://localhost:8082/artifactory/api/repositories/npm-remote"
