#!/usr/bin/env bash
# 迁移前的缓存预热脚本
set -euo pipefail
LOCKFILE="$1"
REGISTRY="https://repo.hengxin.example/artifactory/api/npm/npm-virtual"
while read -r name version; do
  curl -sf -o /dev/null "${REGISTRY}/${name}/-/${name}-${version}.tgz" \
    || echo "prefetch failed: ${name}@${version}" >&2
done < <(python3 -c "
import json, sys
lock = json.load(open(sys.argv[1], encoding='utf-8'))
for name, info in lock.get('packages', {}).items():
    if info.get('resolved'):
        print(name.split('node_modules/')[-1], info['version'])
" "${LOCKFILE}")
echo "prefetch complete"
