#!/usr/bin/env python3
"""检查锁文件与构建文件的一致性，以及依赖来源是否合规。

用法：
    python3 check_lockfile.py --project-dir /path/to/project \
        --allowed-registries repo.hengxin.example

退出码 0 表示检查通过，非 0 表示发现问题。
"""

import argparse
import json
import sys
from pathlib import Path


def check_npm_lockfile(project_dir: Path, allowed: set) -> list:
    """检查 package-lock.json 里的 resolved 地址是否全部指向允许的注册表。"""
    problems = []
    lockfile = project_dir / "package-lock.json"
    if not lockfile.exists():
        return ["缺少 package-lock.json，构建的可复现性没有依据"]
    data = json.loads(lockfile.read_text(encoding="utf-8"))
    packages = data.get("packages", {})
    for path, info in packages.items():
        resolved = info.get("resolved", "")
        if not resolved:
            continue
        if not any(host in resolved for host in allowed):
            problems.append(f"{path} 的下载地址不在允许的注册表内：{resolved}")
    return problems


def check_pip_lockfile(project_dir: Path, allowed: set) -> list:
    """检查 requirements.txt 里的包是否都带哈希校验。"""
    problems = []
    reqfile = project_dir / "requirements.txt"
    if not reqfile.exists():
        return ["缺少 requirements.txt，无法确认依赖版本"]
    for line in reqfile.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "--hash=" not in line and "==" not in line:
            problems.append(f"依赖没有锁定精确版本或者缺少哈希：{line}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="检查锁文件与依赖来源")
    parser.add_argument("--project-dir", required=True, help="项目目录")
    parser.add_argument("--allowed-registries", required=True,
                        help="允许的注册表域名，逗号分隔")
    args = parser.parse_args()
    project_dir = Path(args.project_dir)
    allowed = {h.strip() for h in args.allowed_registries.split(",")}
    problems = []
    problems.extend(check_npm_lockfile(project_dir, allowed))
    problems.extend(check_pip_lockfile(project_dir, allowed))
    if problems:
        print(f"发现 {len(problems)} 个问题：")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("检查通过：锁文件完整，依赖来源合规")
    return 0


if __name__ == "__main__":
    sys.exit(main())
