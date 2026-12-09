# 创建域与仓库，仓库关联公共 npm 注册表作为上游
aws codeartifact create-domain --domain hengxin
aws codeartifact create-repository \
  --domain hengxin --repository hengxin-npm \
  --description "恒信科技 npm 仓库"
aws codeartifact associate-external-connection \
  --domain hengxin --repository hengxin-npm \
  --external-connection public:npmjs

# 登录 npm 客户端，登录后发布与拉取走 CodeArtifact
aws codeartifact login \
  --tool npm \
  --domain hengxin --repository hengxin-npm

# 发布 npm 包，发布前确认包的版本号没有重复
npm publish
