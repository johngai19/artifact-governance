# 配置 npm 客户端使用 Azure Artifacts 源，令牌通过环境变量传入
npm config set registry https://pkgs.dev.azure.com/hengxin/_packaging/hengxin-npm/npm/registry/
echo "//pkgs.dev.azure.com/hengxin/_packaging/hengxin-npm/npm/registry/:_authToken=${AZURE_DEVOPS_TOKEN}" > .npmrc
echo "//pkgs.dev.azure.com/hengxin/_packaging/hengxin-npm/npm/:_authToken=${AZURE_DEVOPS_TOKEN}" >> .npmrc
npm publish

# 发布 NuGet 包到 Azure Artifacts 源
dotnet nuget push Hengxin.Utils.1.4.2.nupkg \
  --source https://pkgs.dev.azure.com/hengxin/_packaging/hengxin-nuget/nuget/v3/index.json \
  --api-key az
