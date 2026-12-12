# 添加 Harbor Chart 仓库并安装 Harbor 2.x
helm repo add harbor https://helm.goharbor.io
helm repo update
helm install harbor harbor/harbor \
  --namespace harbor --create-namespace \
  --version 1.20.0 \
  -f harbor-values.yaml
kubectl -n harbor get pods
