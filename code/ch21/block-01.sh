# 登录 ECR，区域需要与仓库所在的区域一致
aws ecr get-login-password --region ap-east-1 \
  | docker login --username AWS --password-stdin \
    123456789012.dkr.ecr.ap-east-1.amazonaws.com

# 创建私有仓库，开启不可变标签
aws ecr create-repository \
  --repository-name hengxin-backend/api \
  --region ap-east-1 \
  --image-tag-mutability IMMUTABLE \
  --image-scanning-configuration scanOnPush=true
