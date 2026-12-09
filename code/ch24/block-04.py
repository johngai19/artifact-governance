#!/usr/bin/env python3
"""从 Verdaccio 迁移 npm 包到通用库。输入制品清单，逐个复制并校验。"""
import hashlib
import json
import sys
import urllib.request


def sha256_of(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def migrate(manifest_path: str, source_base: str, target_base: str, token: str) -> dict:
    manifest = json.load(open(manifest_path, encoding="utf-8"))
    result = {"copied": 0, "skipped": 0, "failed": []}
    for item in manifest["packages"]:
        url = f"{source_base}/{item['name']}/-/{item['file']}"
        with urllib.request.urlopen(url, timeout=60) as resp:
            data = resp.read()
        if sha256_of(data) != item["sha256"]:
            result["failed"].append(item["name"])
            continue
        req = urllib.request.Request(
            f"{target_base}/{item['name']}/-/{item['file']}",
            data=data, method="PUT",
            headers={"Authorization": f"Bearer {token}"},
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            if resp.status in (200, 201):
                result["copied"] += 1
            else:
                result["skipped"] += 1
    return result


if __name__ == "__main__":
    print(json.dumps(migrate(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]), indent=2))
