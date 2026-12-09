# 创建复制规则，推送模式，定时触发，只复制正式版本标签
curl -X POST "https://harbor.example.com/api/v2.0/replication/policies" \
  -H "Content-Type: application/json" \
  -u "admin:Harbor12345" \
  -d '{
    "name": "hengxin-backend-to-prod",
    "dest_registry": {"id": 2},
    "dest_namespace": "hengxin-backend",
    "trigger": {"type": "scheduled", "trigger_settings": {"cron": "0 2 * * *"}},
    "filters": [
      {"type": "name", "value": "hengxin-backend/api"},
      {"type": "tag", "value": "v*"}
    ],
    "replicate_deletion": false,
    "enabled": true
  }'
