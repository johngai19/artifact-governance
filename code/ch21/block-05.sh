# 配置跨区域复制，推送时同步到另一个区域
aws ecr create-replication-configuration \
  --region ap-east-1 \
  --replication-configuration '{
    "rules": [{
      "destinations": [{"region": "ap-southeast-1", "registryId": "123456789012"}],
      "repositoryFilters": [{"filter": "hengxin-backend", "filterType": "PREFIX_MATCH"}]
    }]
  }'

# 手动触发镜像扫描
aws ecr start-image-scan \
  --repository-name hengxin-backend/api \
  --image-id imageTag=1.4.2 \
  --region ap-east-1
