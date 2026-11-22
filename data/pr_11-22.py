#!/usr/bin/env python3
import json, os, urllib.request, re

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
PRS = [
    "ros2/rmw_fastrtps/pulls/962",
    "ros2/ros2cli/pulls/1355",
    "ros2/rclcpp/pulls/3415",
    "ros-controls/ros2_control/pulls/3798",
    "ros-controls/ros2_controllers/pulls/2664",
    "ros-navigation/navigation2/pulls/6780",
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "hermes-weekly"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r), r.headers.get("X-RateLimit-Remaining")

out = []
for p in PRS:
    try:
        d, rem = api(f"https://api.github.com/repos/{p}")
        body = (d.get("body") or "")[:2500]
        out.append(f"\n### {p}  rem={rem}\nTITLE: {d.get('title')}\nstate={d.get('state')} merged_at={d.get('merged_at')}\nBODY:\n{body}\n")
        print(out[-1])
    except Exception as e:
        print(p, "ERR", e)
open(os.path.join(OUT, "pr_bodies.md"), "w").write("\n".join(out))
