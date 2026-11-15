#!/usr/bin/env python3
import json, os, re, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

PRS = [
    ("ros-controls/ros2_control", 3699),
    ("ros-controls/ros2_control", 3754),
    ("ros-controls/ros2_control", 3772),
    ("ros2/rclcpp", 3395),
    ("ros2/rclcpp", 3344),
    ("ros2/rcl", 1352),
    ("ros2/rmw_zenoh", 1079),
    ("ros2/rmw_cyclonedds", 626),
    ("ros2/rosidl", 1023),
    ("ros-navigation/navigation2", 6228),
    ("ros-navigation/navigation2", 6768),
    ("ros-navigation/navigation2", 6769),
    ("ros-navigation/navigation2", 6695),
    ("ros-navigation/navigation2", 6772),
    ("ros-navigation/navigation2", 6775),
    ("ros-navigation/navigation2", 6652),
    ("ros-controls/ros2_controllers", 2683),
    ("ros-controls/ros2_controllers", 2731),
    ("gazebosim/gz-sim", 4085),
    ("gazebosim/gz-sim", 4189),
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

for repo, num in PRS:
    try:
        d = api(f"https://api.github.com/repos/{repo}/pulls/{num}")
    except Exception as e:
        print(f"\n### {repo}#{num} ERR {e}")
        continue
    body = (d.get("body") or "")
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S).strip()
    print(f"\n### {repo}#{num} [{d['merged_at']}] {d['title']}")
    print(f"user={d['user']['login']} files={d.get('changed_files')} +{d.get('additions')}/-{d.get('deletions')}")
    print(body[:1800])
