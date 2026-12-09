#!/usr/bin/env bash
# 检查制品库的健康状态：服务可用性、磁盘使用率、数据库连通性。
# 用法：REPO_URL=https://repo.hengxin.example ./health_check.sh
# 退出码 0 表示健康，非 0 表示存在问题。
set -euo pipefail

REPO_URL="${REPO_URL:-https://repo.hengxin.example}"
FAILED=0

echo "检查服务可用性"
if curl -sf --max-time 10 "${REPO_URL}/service/rest/v1/status" > /dev/null; then
    echo "  服务可用"
else
    echo "  服务不可用"
    FAILED=1
fi

echo "检查磁盘使用率"
DISK_USAGE="$(df --output=pcent /opt/nexus/nexus-data | tail -n 1 | tr -dc '0-9')"
echo "  磁盘使用率：${DISK_USAGE}%"
if [ "${DISK_USAGE}" -ge 90 ]; then
    echo "  磁盘使用率超过 90%，需要立即处理"
    FAILED=1
elif [ "${DISK_USAGE}" -ge 80 ]; then
    echo "  磁盘使用率超过 80%，需要关注"
fi

echo "检查数据库连通性"
if pg_isready -h localhost -U nexus > /dev/null 2>&1; then
    echo "  数据库连通"
else
    echo "  数据库不连通"
    FAILED=1
fi

if [ "${FAILED}" -eq 0 ]; then
    echo "健康检查通过"
else
    echo "健康检查发现问题"
fi
exit "${FAILED}"
