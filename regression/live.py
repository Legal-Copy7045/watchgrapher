#!/usr/bin/env python3
"""Live check (read-only): the published web installer offers the newest released firmware.
Exit 0 when it does, 1 when it doesn't, 77 (skip) when the site or GitHub isn't reachable from here."""
import json
import subprocess
import sys
import urllib.error
import urllib.request

SITE = "https://legal-copy7045.github.io/watchgrapher/manifest.json"

try:
    with urllib.request.urlopen(SITE, timeout=15) as r:
        offered = json.loads(r.read())["version"]
except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
    print(f"installer not reachable: {e}")
    sys.exit(77)
tags = subprocess.run(["git", "ls-remote", "--tags", "--sort=-v:refname", "origin", "refs/tags/v*"],
                      capture_output=True, text=True).stdout.split()
latest = next((t.rsplit("/", 1)[1][1:] for t in tags if t.startswith("refs/tags/v") and not t.endswith("^{}")), None)
if latest is None:
    print("no release tag reachable")
    sys.exit(77)
print(f"installer offers {offered}; newest release {latest}")
sys.exit(0 if offered == latest else 1)
