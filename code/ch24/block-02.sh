#!/usr/bin/env bash
# 灾备切换前的健康检查脚本
set -euo pipefail
PRIMARY="https://repo.hengxin.example/artifactory/api/system/ping"
STANDBY="https://repo-dr.hengxin.example/artifactory/api/system/ping"
FAILURES=0
for i in $(seq 1 5); do
  if ! curl -sf --max-time 10 "${PRIMARY}" > /dev/null; then
    FAILURES=$((FAILURES + 1))
  fi
  sleep 10
done
if [[ "${FAILURES}" -ge 5 ]]; then
  echo "primary unreachable, standby status:"
  curl -sf --max-time 10 "${STANDBY}" || echo "standby also unreachable"
else
  echo "primary reachable (${FAILURES}/5 failures), no switch"
fi
