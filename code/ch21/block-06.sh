# 登录 ACR
az acr login --name hengxinregistry

# 创建仓库并推送镜像，仓库在首次推送时自动创建
docker tag hengxin-backend:1.4.2 hengxinregistry.azurecr.io/hengxin-backend/api:1.4.2
docker push hengxinregistry.azurecr.io/hengxin-backend/api:1.4.2

# 查看仓库里的镜像标签
az acr repository show-tags \
  --name hengxinregistry \
  --repository hengxin-backend/api \
  --output table
