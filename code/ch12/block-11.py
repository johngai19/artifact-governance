#!/usr/bin/env python3
"""统计持续复评的结果。

输入：扫描记录文件，每行一条 JSON 记录。
输出：最近一周的复评制品数、新增漏洞数与评分升级数。
"""

import json
import sys
from datetime import datetime, timedelta, timezone


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def main():
    if len(sys.argv) != 2:
        print("用法：python3 rescan_report.py <扫描记录文件>")
        sys.exit(2)
    since = datetime.now(timezone.utc) - timedelta(days=7)
    artifacts = set()
    new_vulns = 0
    upgrades = 0
    with open(sys.argv[1], encoding="utf-8") as f:
        for line in f:
            record = json.loads(line)
            scanned_at = parse_time(record["scanned_at"])
            if scanned_at < since:
                continue
            artifacts.add(record["artifact_sha256"])
            new_vulns += len(record.get("new_vulnerabilities", []))
            upgrades += len(record.get("severity_upgrades", []))
    print(f"复评制品数：{len(artifacts)}")
    print(f"新增漏洞数：{new_vulns}")
    print(f"评分升级数：{upgrades}")


if __name__ == "__main__":
    main()
