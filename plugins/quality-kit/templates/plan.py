"""List project requirements without executing repository commands."""
import json
import sys
from pathlib import Path


def load(name):
    path = Path(".claude") / name
    if not path.exists():
        return {}
    data = json.loads(path.read_text())
    if not isinstance(data, dict):
        sys.exit(f"{path} must contain an object")
    return data


quality = load("quality-kit.json")
if quality.keys() - {"checks", "rules"}:
    sys.exit("Unknown quality-kit setting")
checks = quality.get("checks", [])
rules = quality.get("rules", [])
release = load("release-kit.json")
if "gate" in release:
    gate = release["gate"]
    if not isinstance(gate, dict) or not isinstance(gate.get("mandatory"), str) or not gate["mandatory"].strip():
        sys.exit("Invalid release-kit gate.mandatory")
    mandatory = [gate["mandatory"]]
else:
    mandatory = []
for name, values in (("checks", checks), ("rules", rules)):
    if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
        sys.exit(f"{name} must be a list of nonempty strings")
print(json.dumps({"checks": list(dict.fromkeys(mandatory + checks)), "rules": rules}))
