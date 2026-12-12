docker volume create artifactory-data
docker run -d --name artifactory \
  -p 8081:8081 -p 8082:8082 \
  -v artifactory-data:/var/opt/jfrog/artifactory \
  releases-docker.jfrog.io/jfrog/artifactory-jcr:7.173.27
