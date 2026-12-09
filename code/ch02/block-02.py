#!/usr/bin/env python3
"""检查制品库的代理仓库是否正常工作。

用法：
    python3 check_repositories.py --base-url https://repo.hengxin.example \
        --user <username>

令牌从环境变量 REPO_TOKEN 读取，不从命令行传入。
"""

import argparse
import os
import sys
import urllib.request
import json


def check_proxy_repo(base_url: str, repo: str, token: str) -> dict:
    """向代理仓库请求一个已知存在的包，确认代理链路正常。"""
    url = f"{base_url}/repository/{repo}/org/apache/commons/commons-lang3/maven-metadata.xml"
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return {"repo": repo, "status": resp.status, "ok": resp.status == 200}
    except Exception as exc:
        return {"repo": repo, "status": 0, "ok": False, "error": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser(description="检查代理仓库健康状态")
    parser.add_argument("--base-url", required=True, help="制品库地址")
    parser.add_argument("--repos", default="maven-central,npm-central",
                        help="待检查的代理仓库，逗号分隔")
    args = parser.parse_args()
    token = os.environ.get("REPO_TOKEN", "")
    if not token:
        print("环境变量 REPO_TOKEN 未设置")
        return 2
    failed = []
    for repo in args.repos.split(","):
        result = check_proxy_repo(args.base_url, repo.strip(), token)
        mark = "正常" if result["ok"] else "异常"
        print(f"{result['repo']}: {mark}（HTTP {result['status']}）")
        if not result["ok"]:
            failed.append(repo)
    if failed:
        print(f"异常仓库：{', '.join(failed)}")
        return 1
    print("全部代理仓库正常")
    return 0


if __name__ == "__main__":
    sys.exit(main())
