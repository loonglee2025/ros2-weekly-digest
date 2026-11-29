#!/usr/bin/env python3
import json, os, time, urllib.request

SINCE = "2026-11-23T00:00:00Z"
UNTIL = "2026-11-30T00:00:00Z"
OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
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
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        hdr = r.headers.get("X-RateLimit-Remaining")
        d = json.load(r)
        return d, hdr

summary = []
for i, repo in enumerate(REPOS):
    safe = repo.replace("/", "_")
    p1 = (f"https://api.github.com/repos/{repo}/commits"
          f"?since={SINCE}&until={UNTIL}&per_page=100&page=1")
    try:
        d1, rem = api(p1)
    except Exception as e:
        print(f"{repo}: ERR {e}", flush=True)
        continue
    data = d1
    if repo == "ros/rosdistro":
        page = 2
        while len(d1) >= 100 and page <= 5:
            try:
                d2, rem = api(p1.replace("page=1", f"page={page}"))
            except Exception as e:
                print(f"  page{page} err {e}", flush=True)
                break
            data += d2
            if len(d2) < 100:
                break
            page += 1
    with open(os.path.join(OUT, f"{safe}_commits.json"), "w") as f:
        json.dump(data, f, indent=1)
    print(f"{repo}: {len(data)} (remaining {rem})", flush=True)
    summary.append((repo, len(data)))
    time.sleep(0.6)

print("\n=== SUMMARY ===")
print("TOTAL", sum(n for _, n in summary))
