import json
import sys
from pathlib import Path


ALLOWED = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC"}
REVIEW = {"LGPL-2.1-only", "LGPL-3.0-only", "MPL-2.0", "EPL-2.0"}
DENIED = {"AGPL-3.0-only", "GPL-2.0-only", "GPL-3.0-only"}


def load_license_list(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("packages", [])


def check_package(package: dict) -> tuple[str, str]:
    name = f"{package.get('name', '')}@{package.get('versionInfo', '')}"
    concluded = package.get("licenseConcluded", "")
    tokens = {token.strip() for token in concluded.replace(" OR ", " ").replace(" AND ", " ").split()}
    if tokens & DENIED:
        return "denied", f"{name} uses denied license {concluded}"
    if tokens & REVIEW:
        return "review", f"{name} uses review license {concluded}"
    unknown = tokens - ALLOWED - REVIEW - DENIED
    if unknown:
        return "review", f"{name} uses unknown license {concluded}"
    return "allowed", f"{name} uses allowed license {concluded}"


def main(argv: list[str]) -> int:
    license_path = Path(argv[1])
    findings = [check_package(pkg) for pkg in load_license_list(license_path)]
    denied = [message for status, message in findings if status == "denied"]
    review = [message for status, message in findings if status == "review"]
    for message in denied + review:
        print(message)
    print(f"checked={len(findings)} denied={len(denied)} review={len(review)}")
    return 1 if denied else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
