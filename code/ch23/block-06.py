#!/usr/bin/env python3
"""按项目分摊制品库成本。输入访问日志聚合数据，输出项目成本明细。"""
import json
import sys


def allocate(usage_path: str, totals_path: str) -> dict:
    usage = json.load(open(usage_path, encoding="utf-8"))
    totals = json.load(open(totals_path, encoding="utf-8"))
    total_bytes = sum(p["download_bytes"] for p in usage["projects"])
    total_storage = sum(p["storage_bytes"] for p in usage["projects"])
    result = {}
    for project in usage["projects"]:
        storage_share = project["storage_bytes"] / total_storage
        traffic_share = project["download_bytes"] / total_bytes
        result[project["name"]] = {
            "storage_cost": round(storage_share * totals["storage_cost"], 2),
            "traffic_cost": round(traffic_share * totals["traffic_cost"], 2),
            "backup_cost": round(storage_share * totals["backup_cost"], 2),
            "log_cost": round(traffic_share * totals["log_cost"], 2),
        }
    return result


if __name__ == "__main__":
    print(json.dumps(allocate(sys.argv[1], sys.argv[2]), indent=2, ensure_ascii=False))
