#!/usr/bin/env python3
"""Point bucket/nr.json at the latest noderings/cli release."""
import json
import sys
import urllib.request

REPO = "noderings/cli"
MANIFEST = "bucket/nr.json"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "noderings-scoop-bucket"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


tag = json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))["tag_name"]
version = tag.lstrip("v")
manifest = json.load(open(MANIFEST))
if manifest["version"] == version:
    print(f"already at {version}")
    sys.exit(0)

name = f"nr_{version}_windows_amd64.zip"
digest = None
for line in get(f"https://github.com/{REPO}/releases/download/{tag}/checksums.txt").splitlines():
    h, _, n = line.partition("  ")
    if n.strip() == name:
        digest = h
if not digest:
    sys.exit(f"no checksum for {name}")

manifest["version"] = version
manifest["architecture"]["64bit"]["url"] = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
manifest["architecture"]["64bit"]["hash"] = digest
with open(MANIFEST, "w") as f:
    json.dump(manifest, f, indent=4)
    f.write("\n")
print(f"updated to {version}")
