#!/usr/bin/env python3
import json, os, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()
OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")

TARGETS = [
    ("ros2/rclcpp", "4038c03e"), ("ros2/rclcpp", "9e81fb55"),
    ("ros2/rmw_zenoh", "99e7a05c"), ("ros2/rmw_fastrtps", "06b05496"),
    ("ros2/rmw_fastrtps", "6b8d7646"), ("ros2/rmw_fastrtps", "5e77f10e"),
    ("ros-controls/ros2_control", "051536a5"), ("ros-controls/ros2_control", "97687a7e"),
    ("ros-controls/ros2_control", "73b91c98"), ("ros-controls/ros2_controllers", "d679c7b8"),
    ("ros-navigation/navigation2", "09d2544f"), ("ros-navigation/navigation2", "28439d0c"),
    ("ros-navigation/navigation2", "f91ae937"), ("ros-navigation/navigation2", "b3970490"),
    ("ros2/rosbag2", "68a02dd7"), ("gazebosim/gz-sim", "10ce31be"),
    ("ros2/rcl", "1e0e0ce5"), ("ros2/rmw_zenoh", "4ce65216"),
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)

for repo, sha in TARGETS:
    # find full sha from saved commits file
    fn = os.path.join(OUT, repo.replace("/", "_") + "_commits.json")
    full = None
    if os.path.exists(fn):
        with open(fn) as f:
            for c in json.load(f):
                if c["sha"].startswith(sha):
                    full = c["sha"]
                    break
    if not full:
        print(f"!! {repo} {sha} not in window")
        continue
    try:
        d = api(f"https://api.github.com/repos/{repo}/commits/{full}")
    except Exception as e:
        print(f"!! {repo} {sha} {e}")
        continue
    msg = d["commit"]["message"]
    print(f"\n===== {repo} {sha} =====\n{msg[:1400]}")
