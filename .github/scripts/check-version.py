"""Fail unless every file that carries the version agrees.

Usage: check-version.py [expected]   (default: the version in Cargo.toml)
"""

import json
import re
import sys

cargo = re.search(r'^version = "(.+)"', open("Cargo.toml").read(), re.M)[1]
lock = re.search(r'name = "ajiro-api"\nversion = "(.+)"', open("Cargo.lock").read())[1]
npm = json.load(open("npm/ajiro-api/package.json"))
server = json.load(open("server.json"))
market = json.load(open(".claude-plugin/marketplace.json"))

found = {
    "Cargo.toml": [cargo],
    "Cargo.lock": [lock],
    "npm/ajiro-api/package.json": [npm["version"], *npm["optionalDependencies"].values()],
    "server.json": [server["version"], *(p["version"] for p in server["packages"])],
    ".claude-plugin/marketplace.json": [p["version"] for p in market["plugins"]],
}
for path in (".claude-plugin/plugin.json", "plugins/ajiro-api/.claude-plugin/plugin.json"):
    found[path] = [json.load(open(path))["version"]]

expected = sys.argv[1] if len(sys.argv) > 1 else cargo
wrong = {path: versions for path, versions in found.items() if set(versions) != {expected}}
for path, versions in wrong.items():
    print(f"{path}: {', '.join(versions)} (expected {expected})")
sys.exit(1 if wrong else 0)
