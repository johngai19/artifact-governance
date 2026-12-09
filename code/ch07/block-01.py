import json
import sys
import urllib.request

TRANSITIONS = {
    "dev": ["test"],
    "test": ["staging"],
    "staging": ["prod-ready"],
    "prod-ready": [],
}

def load_config(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)

def get_properties(config, digest):
    url = config["api_base"] + "/artifacts/" + digest + "/properties"
    request = urllib.request.Request(url, method="GET")
    request.add_header("Authorization", "Bearer " + config["token"])
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)

def set_stage(config, digest, stage, actor):
    url = config["api_base"] + "/artifacts/" + digest + "/properties"
    payload = json.dumps({
        "promotion.stage": stage,
        "promotion.actor": actor,
    }).encode("utf-8")
    request = urllib.request.Request(url, data=payload, method="PATCH")
    request.add_header("Authorization", "Bearer " + config["token"])
    request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, data=payload, timeout=30) as response:
        return response.status

def promote(config_path, digest, target, actor):
    config = load_config(config_path)
    current = get_properties(config, digest).get("promotion.stage", "dev")
    if target not in TRANSITIONS.get(current, []):
        raise SystemExit("阶段跃迁不被允许，当前阶段为 " + current + "，目标阶段为 " + target)
    status = set_stage(config, digest, target, actor)
    print("制品 " + digest + " 已从 " + current + " 晋升到 " + target + "，响应状态 " + str(status))

if __name__ == "__main__":
    promote(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
