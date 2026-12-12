# 《企业软件制品库与依赖治理实战》配套代码

本书配套仓库：https://github.com/johngai19/artifact-governance

## 目录结构

`code/` 目录按章节组织，文件名为书中代码块的原始位置：

- `code/ch01/` 至 `code/ch24/`：各章正文中的代码与配置示例
- `code/appendix-a/`：附录 A 安装与快速起步的命令
- 文件命名：`block-NN.<ext>`，`NN` 为该章内代码块的序号

## 使用说明

- 书中出现的服务地址一律使用示例域名（如 `harbor.hengxin.example`），请替换为自己的实际地址后再运行。
- 凭据一律从环境变量读取，不写进代码与配置文件；示例中的 `change-me` 占位密码请在部署时替换为强密码。
- Python 脚本需要 Python 3.12 以上版本；Shell 脚本在 Linux/macOS 的 Bash 环境运行。
- 每个脚本的用途见所在章节正文；脚本开头的注释说明输入与输出。

## 版本口径

本书版本口径以 2026 年 12 月 12 日官方文档为准：Artifactory 7.x、Nexus Repository 3.x（Java 21 及以上，3.99 起要求 Java 25）、Harbor 2.x、SLSA 1.2、CycloneDX 1.7、SPDX 3.0.x、OCI Image 与 Distribution 规范 v1.1。读者操作时以所用版本的官方文档为准。
