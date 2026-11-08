#!/usr/bin/env python3
import json, subprocess, urllib.request, re

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)

PRS = [("ros2/rclcpp", 3362), ("ros2/rclcpp", 3360),
       ("ros-controls/ros2_control", 3753), ("ros-navigation/navigation2", 6739),
       ("ros2/rmw_zenoh", 1095)]
for repo, n in PRS:
    try:
        d = api(f"https://api.github.com/repos/{repo}/pulls/{n}")
        body = (d.get("body") or "").replace("\r", "")
        print(f"\n===== {repo}#{n}: {d['title']} =====")
        print(body[:1600])
    except Exception as e:
        print(f"!! {repo}#{n}: {e}")

print("\n\n===== distribution versions (lyrical / rolling) =====")
WANT = ["rclcpp", "rclpy", "rcl", "rmw", "ros2_control", "ros2_controllers",
        "nav2_bringup", "rosbag2", "rosidl_default_generators", "rmw_fastrtps_cpp",
        "rmw_zenoh_cpp", "rviz2", "moveit_core", "gz_ros2_control"]
for distro in ("rolling", "lyrical"):
    url = f"https://raw.githubusercontent.com/ros/rosdistro/master/{distro}/distribution.yaml"
    txt = urllib.request.urlopen(url, timeout=45).read().decode()
    print(f"\n--- {distro} ---")
    cur = None
    sect = None
    vers = {}
    for line in txt.split("\n"):
        m = re.match(r"^  ([\w\-]+):\s*$", line)
        if m:
            cur = m.group(1)
            sect = None
            continue
        m2 = re.match(r"^    (\w+):\s*$", line)
        if m2:
            sect = m2.group(1)
            continue
        m3 = re.match(r"^      version:\s*(\S+)", line)
        if m3 and sect == "release" and cur:
            vers[cur] = m3.group(1)
    for w in WANT:
        if w in vers:
            print(f"  {w}: {vers[w]}")
