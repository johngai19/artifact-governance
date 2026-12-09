#!/usr/bin/env bash
# check-sync.sh：核对 Harbor 与 ECR 里的镜像摘要是否一致
# 用法：./check-sync.sh images.txt
set -euo pipefail
HARBOR="harbor.example.com"
ECR="123456789012.dkr.ecr.ap-east-1.amazonaws.com"
REPORT="sync-report.txt"
: > "$REPORT"
while IFS= read -r line; do
  [ -z "$line" ] && continue
  repo="${line%%:*}"
  tag="${line##*:}"
  src_digest=$(curl -s -u "admin:${HARBOR_PASSWORD}" \
    "https://${HARBOR}/api/v2.0/projects/${repo%%/*}/repositories/${repo#*/}/artifacts/${tag}" \
    | python3 -c "import sys, json; print(json.load(sys.stdin).get('digest', 'MISSING'))")
  dst_digest=$(aws ecr describe-images \
    --repository-name "$repo" --image-ids imageTag="$tag" \
    --region ap-east-1 --query 'imageDetails[0].imageDigest' \
    --output text 2>/dev/null || echo MISSING)
  if [ "$src_digest" = "$dst_digest" ]; then
    status="OK"
  elif [ "$dst_digest" = "MISSING" ]; then
    status="MISSING"
  else
    status="MISMATCH"
  fi
  echo "${repo}:${tag} src=${src_digest} dst=${dst_digest} ${status}" | tee -a "$REPORT"
done < "$1"
echo "报告已写入 ${REPORT}，核对 MISSING 与 MISMATCH 的条目后重新执行复制。"
