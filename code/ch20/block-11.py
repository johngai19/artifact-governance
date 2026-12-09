# inventory.py：汇总两个平台的包清单，输出包名、版本与发布时间
import json
import urllib.request

GITHUB_API = "https://api.github.com/orgs/hengxin/packages?package_type=npm&per_page=100"
GITLAB_API = "https://gitlab.example.com/api/v4/projects/42/packages?per_page=100"


def fetch_json(url, headers):
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def github_packages(token):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }
    rows = []
    for package in fetch_json(GITHUB_API, headers):
        rows.append(
            {
                "platform": "github",
                "name": package["name"],
                "package_type": package["package_type"],
                "created_at": package["created_at"],
                "updated_at": package["updated_at"],
            }
        )
    return rows


def gitlab_packages(token):
    headers = {"PRIVATE-TOKEN": token}
    rows = []
    for package in fetch_json(GITLAB_API, headers):
        rows.append(
            {
                "platform": "gitlab",
                "name": package["name"],
                "package_type": package["package_type"],
                "version": package["version"],
                "created_at": package["created_at"],
            }
        )
    return rows


def main():
    import os

    rows = github_packages(os.environ["GITHUB_TOKEN"])
    rows.extend(gitlab_packages(os.environ["GITLAB_TOKEN"]))
    rows.sort(key=lambda r: (r["platform"], r["name"]))
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
