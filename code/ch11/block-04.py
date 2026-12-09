#!/usr/bin/env python3
"""计算 Harbor 复制延迟的分布。

输入：Harbor 接口地址、凭据与复制规则编号。
输出：最近一天复制任务的延迟中位数、95 分位与 99 分位。
"""

import base64
import json
import statistics
import sys
import urllib.request
from datetime import datetime, timedelta, timezone


def api_get(base, user, password, path):
    req = urllib.request.Request(base + path)
    token = base64.b64encode(f"{user}:{password}".encode()).decode()
    req.add_header("Authorization", f"Basic {token}")
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def main():
    if len(sys.argv) != 5:
        print("用法：python3 replication_lag.py <地址> <账号> <口令> <规则编号>")
        sys.exit(2)
    base, user, password, policy_id = sys.argv[1:5]
    executions = api_get(
        base, user, password,
        f"/api/v2.0/replication/executions?policy_id={policy_id}"
        "&page=1&page_size=100",
    )
    since = datetime.now(timezone.utc) - timedelta(days=1)
    lags = []
    for item in executions:
        start = parse_time(item["start_time"])
        end = parse_time(item["end_time"])
        if start >= since and item["status"] == "Succeed":
            lags.append((end - start).total_seconds())
    if not lags:
        print("最近一天没有成功的复制任务")
        return
    lags.sort()
    n = len(lags)
    print(f"任务数：{n}")
    print(f"中位数：{statistics.median(lags):.1f} 秒")
    print(f"95 分位：{lags[int(n * 0.95) - 1]:.1f} 秒")
    print(f"99 分位：{lags[int(n * 0.99) - 1]:.1f} 秒")


if __name__ == "__main__":
    main()
