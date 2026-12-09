#!/usr/bin/env bash
# 备份 Nexus Repository 的制品文件与数据库。
# 用法：BACKUP_DIR=/backup/nexus ./backup_nexus.sh
# 备份文件保留 30 天，过期备份自动删除。
set -euo pipefail

BACKUP_DIR="${BACKUP_DIR:-/backup/nexus}"
DATE="$(date +%Y%m%d_%H%M%S)"
BACKUP_PATH="${BACKUP_DIR}/${DATE}"
NEXUS_DATA="/opt/nexus/nexus-data"

mkdir -p "${BACKUP_PATH}"

echo "备份制品文件到 ${BACKUP_PATH}/nexus-data.tar.gz"
tar -czf "${BACKUP_PATH}/nexus-data.tar.gz" -C "$(dirname "${NEXUS_DATA}")" "$(basename "${NEXUS_DATA}")"

echo "备份数据库到 ${BACKUP_PATH}/nexus-db.sql.gz"
pg_dump -h localhost -U nexus -d nexus | gzip > "${BACKUP_PATH}/nexus-db.sql.gz"

echo "校验备份文件"
sha256sum "${BACKUP_PATH}/nexus-data.tar.gz" > "${BACKUP_PATH}/SHA256SUMS"
sha256sum "${BACKUP_PATH}/nexus-db.sql.gz" >> "${BACKUP_PATH}/SHA256SUMS"
sha256sum -c "${BACKUP_PATH}/SHA256SUMS"

echo "删除 30 天前的备份"
find "${BACKUP_DIR}" -maxdepth 1 -type d -mtime +30 -exec rm -rf {} +

echo "备份完成：${BACKUP_PATH}"
