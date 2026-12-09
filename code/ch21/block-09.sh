# 创建 Docker 格式的仓库，区域需要与部署环境对齐
gcloud artifacts repositories create hengxin-docker \
  --repository-format=docker \
  --location=asia-east2 \
  --description="恒信科技容器镜像仓库"

# 配置 Docker 凭据助手，配置后 docker 命令自动获取凭据
gcloud auth configure-docker asia-east2-docker.pkg.dev

# 推送镜像到 Artifact Registry
docker tag hengxin-backend:1.4.2 \
  asia-east2-docker.pkg.dev/hengxin-project/hengxin-docker/api:1.4.2
docker push asia-east2-docker.pkg.dev/hengxin-project/hengxin-docker/api:1.4.2

# 查看仓库里的镜像标签
gcloud artifacts docker images list \
  asia-east2-docker.pkg.dev/hengxin-project/hengxin-docker/api
