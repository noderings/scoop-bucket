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

sums = {}
for line in get(f"https://github.com/{REPO}/releases/download/{tag}/checksums.txt").splitlines():
    h, _, n = line.partition("  ")
    sums[n.strip()] = h

manifest["version"] = version
for arch, suffix in (("64bit", "windows_amd64"), ("arm64", "windows_arm64")):
    name = f"nr_{version}_{suffix}.zip"
    if name not in sums:
        sys.exit(f"no checksum for {name}")
    entry = manifest["architecture"].setdefault(arch, {})
    entry["url"] = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
    entry["hash"] = sums[name]
with open(MANIFEST, "w") as f:
    json.dump(manifest, f, indent=4)
    f.write("\n")
print(f"updated to {version}")
