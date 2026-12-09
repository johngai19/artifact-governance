# 创建远程仓库，代理 Docker Hub 的公共镜像
gcloud artifacts repositories create hengxin-remote \
  --repository-format=docker \
  --location=asia-east2 \
  --mode=remote-repository \
  --remote-repo-config-desc="代理 Docker Hub"

# 创建虚拟仓库，聚合标准仓库与远程仓库
gcloud artifacts repositories create hengxin-virtual \
  --repository-format=docker \
  --location=asia-east2 \
  --mode=virtual-repository \
  --upstream-policy=hengxin-docker,hengxin-remote
