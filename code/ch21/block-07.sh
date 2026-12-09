# 添加异地复制区域
az acr replication create \
  --registry hengxinregistry \
  --location southeastasia

# 从另一个注册表导入镜像
az acr import \
  --name hengxinregistry \
  --source harbor.example.com/hengxin-backend/api:1.4.2 \
  --image hengxin-backend/api:1.4.2
