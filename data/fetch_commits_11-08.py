#!/usr/bin/env python3
import json, os, subprocess, sys, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

SINCE = "2026-11-02T00:00:00Z"
UNTIL = "2026-11-09T00:00:00Z"
OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")
os.makedirs(OUT, exist_ok=True)

REPOS = [
    "ros2/rcutils", "ros2/rclcpp", "ros2/rclpy", "ros2/rcl", "ros2/rmw",
    "ros2/rosbag2", "ros2/ros2cli", "ros2/launch", "ros2/rosidl",
    "ros2/ros2", "ros2/rviz", "ros2/ros2_documentation",
    "ros2/rmw_fastrtps", "ros2/rmw_zenoh", "ros2/rmw_cyclonedds",
    "ros2/rosidl_buffer_backends", "ros2/geometry2",
    "ros-navigation/navigation2", "moveit/moveit2",
    "ros-controls/ros2_control", "ros-controls/ros2_controllers",
    "ros-controls/gz_ros2_control",
    "micro-ROS/micro_ros_msgs", "micro-ROS/micro_ros_arduino",
    "gazebosim/gz-sim", "gazebosim/gz-physics", "gazebosim/gz-ros2-control",
    "eProsima/Fast-DDS", "Cyberbotics/webots_ros2", "ros/rosdistro",
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)

summary = []
for repo in REPOS:
    safe = repo.replace("/", "_")
    url = (f"https://api.github.com/repos/{repo}/commits"
           f"?since={SINCE}&until={UNTIL}&per_page=100")
    try:
        data = api(url)
    except Exception as e:
        print(f"{repo}: ERR {e}")
        continue
    with open(os.path.join(OUT, f"{safe}_commits.json"), "w") as f:
        json.dump(data, f, indent=1)
    print(f"{repo}: {len(data)}")
    summary.append((repo, len(data)))

print("\n=== SUMMARY ===")
for r, n in summary:
    print(f"{r}: {n}")
