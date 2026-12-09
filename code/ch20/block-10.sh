# 列出 GitHub 组织里的全部包，分页拉取后保存为文件
curl -s -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/orgs/hengxin/packages?package_type=npm&per_page=100" \
  | python3 -c "import sys, json; data=json.load(sys.stdin); print('\n'.join(p['name'] for p in data))"

# 列出 GitLab 项目里的全部包
curl -s --header "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "https://gitlab.example.com/api/v4/projects/42/packages?per_page=100" \
  | python3 -m json.tool | head -80
