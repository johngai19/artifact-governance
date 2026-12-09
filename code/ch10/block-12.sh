#!/bin/sh
# 把旧属性名 qa.result 迁移到新属性名 qa.status
set -e
REPO="libs-release-local"
OLD_PROP="qa.result"
NEW_PROP="qa.status"
QUERY="items.find({\"repo\": \"$REPO\", \"@qa.result\": {\"\$ne\": \"\"}}).include(\"repo\", \"path\", \"name\")"
RESULTS=$(curl -s -u "$ARTIFACTORY_USER:$ARTIFACTORY_TOKEN" \
  -X POST "https://artifactory.hengxin.example/artifactory/api/search/aql" \
  -H "Content-Type: text/plain" --data "$QUERY")
echo "$RESULTS" | python3 -c "
import json, sys
data = json.load(sys.stdin)
for item in data.get('results', []):
    path = item['repo'] + '/' + item['path'] + '/' + item['name']
    print(path)
" > /tmp/migrate_paths.txt
wc -l /tmp/migrate_paths.txt
