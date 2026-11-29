#!/usr/bin/env python3
import json, os, time, urllib.request

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")

def api(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r), r.headers.get("X-RateLimit-Remaining")

# 1. Fast-DDS releases
try:
    d, rem = api("https://api.github.com/repos/eProsima/Fast-DDS/releases?per_page=6")
    print("=== Fast-DDS releases (rem %s)" % rem)
    for x in d:
        print(f"  {x['tag_name']}  {x['published_at']}  prerelease={x['prerelease']}")
    with open(os.path.join(OUT, "fastdds_releases.json"), "w") as f:
        json.dump(d, f, indent=1)
except Exception as e:
    print("rel err", e)

# 2. PR bodies
PRS = [
    ("ros2/ros2cli", 1365),
    ("ros2/rclcpp", 3426),
    ("ros2/ros2_documentation", 7520),
    ("ros2/rclcpp", 3448),
]
for repo, num in PRS:
    time.sleep(1)
    try:
        d, rem = api(f"https://api.github.com/repos/{repo}/pulls/{num}")
        print(f"\n=== {repo}#{num} (rem {rem}): {d['title']}  merged={d.get('merged_at')}")
        print((d.get("body") or "")[:1500])
    except Exception as e:
        print(f"\n{repo}#{num} err {e}")
