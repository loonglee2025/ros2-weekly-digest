#!/usr/bin/env python3
import json, os, re, time, urllib.request

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
PRS = [("ros2/rclcpp", 3444), ("ros2/rclpy", 1788), ("ros2/launch", 1081),
       ("ros2/rosbag2", 2572), ("ros2/geometry2", 1022), ("ros2/rcl", 1365)]

for repo, num in PRS:
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}/pulls/{num}", headers={
            "Accept": "application/vnd.github+json", "User-Agent": "hermes-weekly"})
        with urllib.request.urlopen(req, timeout=40) as r:
            d = json.load(r)
            rem = r.headers.get("X-RateLimit-Remaining")
        body = d.get("body") or ""
        ai = "UNKNOWN"
        m = re.search(r"Did you use Generative AI\?(.{0,300})", body, re.S)
        if m:
            seg = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S).strip()
            ai = seg[:200].replace("\n", " ")
        print(f"{repo}#{num} (rem {rem}) merged={d.get('merged_at')} :: {d['title']}")
        print(f"   AI: {ai}")
    except Exception as e:
        print(f"{repo}#{num} ERR {e}")
    time.sleep(1)
