#!/usr/bin/env python3
"""按制品摘要查询受影响的部署清单。

输入：受影响的制品摘要清单，每行一个 SHA-256 值。
输出：部署了这些制品的服务、环境与部署时间。
"""

import json
import sys

DEPLOYMENT_INVENTORY = "deployments.json"


def load_inventory(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_affected_shas(path):
    with open(path, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def find_affected_deployments(inventory, affected_shas):
    return [
        {
            "service": item["service"],
            "environment": item["environment"],
            "artifact": item["artifact"],
            "sha256": item["sha256"],
            "deployed_at": item["deployed_at"],
        }
        for item in inventory
        if item["sha256"] in affected_shas
    ]


def main():
    if len(sys.argv) != 3:
        print("用法：python3 impact_query.py deployments.json affected_shas.txt")
        sys.exit(2)
    inventory = load_inventory(sys.argv[1])
    affected_shas = load_affected_shas(sys.argv[2])
    affected = find_affected_deployments(inventory, affected_shas)
    print(json.dumps(affected, indent=2, ensure_ascii=False))
    print(f"受影响部署：{len(affected)} 处", file=sys.stderr)


if __name__ == "__main__":
    main()
