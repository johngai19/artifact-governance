# 锁定已发布的镜像标签，锁定后该标签不能被删除与覆盖
az acr repository update \
  --name hengxinregistry \
  --image hengxin-backend/api:1.4.2 \
  --delete-enabled false \
  --write-enabled false

# 删除旧镜像标签，删除前确认没有部署在使用该标签
az acr repository delete \
  --name hengxinregistry \
  --image hengxin-backend/api:1.4.1 --yes
