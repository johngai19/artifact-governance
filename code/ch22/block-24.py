#!/usr/bin/env python3
"""制品晋升门禁脚本。输入制品坐标，输出检查结果与退出码。"""
import json
import subprocess
import sys
import urllib.request

from pathlib import Path


def load_policy(path: str) -> dict:
    import yaml
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def query_xray(artifact: str, base_url: str, token: str) -> dict:
    req = urllib.request.Request(
        f"{base_url}/api/xray/scan/artifact/{artifact}",
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def check_vulnerabilities(report: dict, policy: dict) -> list[str]:
    failures = []
    for vuln in report.get("vulnerabilities", []):
        severity = vuln.get("severity", "")
        has_fix = bool(vuln.get("fixed_versions"))
        for rule in policy["vulnerability_gate"]["block_on"]:
            if rule["severity"] != severity:
                continue
            if rule.get("has_fix") is True and not has_fix:
                continue
            if rule["action"] == "block":
                failures.append(f'{vuln["cve"]}: {severity}, fix={has_fix}')
    return failures


def check_signature(image: str, policy: dict) -> bool:
    cmd = ["cosign", "verify",
           "--certificate-identity-regexp",
           policy["signature"]["identity_regexp"],
           "--certificate-oidc-issuer",
           policy["signature"]["oidc_issuer"], image]
    return subprocess.run(cmd, capture_output=True, text=True).returncode == 0


def check_licenses(sbom_path: str, policy: dict) -> list[str]:
    sbom = json.loads(Path(sbom_path).read_text(encoding="utf-8"))
    denied = set(policy["license_policy"]["deny"])
    failures = []
    for component in sbom.get("components", []):
        for lic in component.get("licenses", []):
            lic_id = lic.get("license", {}).get("id", "")
            if lic_id in denied:
                failures.append(f'{component["name"]}: {lic_id}')
    return failures


def main() -> int:
    artifact = sys.argv[1]
    policy = load_policy("ci/gate-policy.yaml")
    failures = check_vulnerabilities(
        query_xray(artifact, sys.argv[2], sys.argv[3]), policy)
    if not check_signature(artifact, policy):
        failures.append("signature verification failed")
    failures += check_licenses(sys.argv[4], policy)
    if failures:
        print("gate blocked:")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
