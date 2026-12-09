import json
import sys
from datetime import datetime, timedelta, timezone

def load_policy(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)

def list_artifacts(api_base, token, repository):
    import urllib.request
    url = api_base + "/repositories/" + repository + "/artifacts"
    request = urllib.request.Request(url, method="GET")
    request.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)

def should_delete(artifact, policy, now):
    if artifact.get("compliance_hold"):
        return False
    if artifact.get("deployed"):
        return False
    if artifact.get("rollback_target"):
        return False
    created = datetime.fromisoformat(artifact["created"])
    age_days = (now - created).days
    if age_days < policy["keep_days"]:
        return False
    if artifact.get("version_index", 0) < policy["keep_count"]:
        return False
    return True

def dry_run(policy_path, api_base, token, repository):
    policy = load_policy(policy_path)
    artifacts = list_artifacts(api_base, token, repository)
    now = datetime.now(timezone.utc)
    candidates = []
    for artifact in artifacts:
        for rule in policy["policies"]:
            if rule["scope"] == artifact.get("scope") and should_delete(artifact, rule, now):
                candidates.append(artifact)
                break
    print("待清理制品数量 " + str(len(candidates)))
    for artifact in candidates:
        print(artifact["path"] + " " + artifact["created"] + " " + str(artifact.get("size", 0)))

if __name__ == "__main__":
    dry_run(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
