#!/usr/bin/env bash
# 恢复演练的完整性抽查脚本
set -euo pipefail
BACKUP_MANIFEST="$1"
SAMPLE_SIZE=100
FAILURES=0
shuf -n "${SAMPLE_SIZE}" "${BACKUP_MANIFEST}" | while read -r path sha256; do
  ACTUAL=$(sha256sum "/restore/${path}" | awk '{print $1}')
  if [[ "${ACTUAL}" != "${sha256}" ]]; then
    echo "MISMATCH: ${path}" >&2
    FAILURES=$((FAILURES + 1))
  fi
done
echo "checked ${SAMPLE_SIZE} artifacts, failures: ${FAILURES}"
