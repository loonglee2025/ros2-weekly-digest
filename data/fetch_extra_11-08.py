#!/usr/bin/env python3
import json, os, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()
OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")
os.makedirs(OUT, exist_ok=True)

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)

SINCE, UNTIL = "2026-11-02T00:00:00Z", "2026-11-09T00:00:00Z"

# rosdistro page 2 + 3
for p in (2, 3):
    try:
        d = api(f"https://api.github.com/repos/ros/rosdistro/commits?since={SINCE}&until={UNTIL}&per_page=100&page={p}")
        print(f"rosdistro page{p}: {len(d)}")
        with open(os.path.join(OUT, f"rosdistro_commits_p{p}.json"), "w") as f:
            json.dump(d, f, indent=1)
    except Exception as e:
        print(f"page{p} ERR {e}")

# Fast-DDS releases + advisories
try:
    rel = api("https://api.github.com/repos/eProsima/Fast-DDS/releases?per_page=5")
    for r in rel:
        print("FastDDS release:", r["tag_name"], r["published_at"][:10], r["name"])
except Exception as e:
    print("releases ERR", e)

for g in ["GHSA-4r2x-mjm7-r285", "GHSA-vx4x-38rc-27w8", "GHSA-w75r-338m-pc5x"]:
    try:
        a = api(f"https://api.github.com/advisories/{g}")
        print(g, "PUBLIC:", a.get("summary", "")[:200], a.get("published_at"))
    except Exception as e:
        print(g, "NOT PUBLIC /", e)
