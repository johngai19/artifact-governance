#!/usr/bin/env python3
"""按基础镜像层摘要查询引用它的业务镜像。

输入：基础镜像的层摘要清单，每行一个 sha256 值。
输出：引用了这些层的镜像仓库名与标签。
"""

import json
import os
import sys
import urllib.request

HARBOR_BASE = "https://harbor.hengxin.example"
HARBOR_USER = "admin"
HARBOR_PASSWORD = os.environ["HARBOR_PASSWORD"]


def api_get(path):
    req = urllib.request.Request(HARBOR_BASE + path)
    import base64
    token = base64.b64encode(
        f"{HARBOR_USER}:{HARBOR_PASSWORD}".encode()
    ).decode()
    req.add_header("Authorization", f"Basic {token}")
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)


def list_repositories(project):
    repos = api_get(
        f"/api/v2.0/projects/{project}/repositories?page=1&page_size=100"
    )
    return [r["name"] for r in repos]


def artifact_layers(project, repository, reference):
    artifact = api_get(
        f"/api/v2.0/projects/{project}/repositories/"
        f"{repository.split('/', 1)[1]}/artifacts/{reference}"
    )
    return [
        layer["digest"]
        for layer in artifact.get("extra_attrs", {}).get("layers", [])
    ]


def main():
    if len(sys.argv) != 3:
        print("用法：python3 base_image_query.py <项目名> <层摘要文件>")
        sys.exit(2)
    project = sys.argv[1]
    with open(sys.argv[2], encoding="utf-8") as f:
        base_layers = {line.strip() for line in f if line.strip()}
    for repo in list_repositories(project):
        for tag in api_get(
            f"/api/v2.0/projects/{project}/repositories/"
            f"{repo.split('/', 1)[1]}/artifacts?page=1&page_size=100"
        ):
            reference = tag["digest"]
            layers = artifact_layers(project, repo, reference)
            if base_layers & set(layers):
                print(f"{repo}@{reference}")


if __name__ == "__main__":
    main()
