#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15")
os.makedirs(OUT, exist_ok=True)

TOPICS = [
    ("pmc_cat_rss", "https://discourse.ros.org/c/ros/ros-pmc/113.rss"),
    ("rosnews_1109", "https://discourse.ros.org/t/ros-news-for-the-week-of-november-9th-2026/59767"),
    ("rep0157_followup", "https://discourse.ros.org/t/follow-up-meeting-on-rep-0157-monday-16-november-2026/59725"),
    ("gazebo_pmc_1109", "https://discourse.ros.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702"),
    ("osrf_genai_policy", "https://discourse.ros.org/t/osrf-adopts-an-updated-policy-on-use-of-genai-llm-tools-in-contributions/59685"),
    ("mcap_write_perf", "https://discourse.ros.org/t/improved-write-performance-for-mcap-rosbag2/59691"),
    ("ros2ebpf", "https://discourse.ros.org/t/ros2ebpf-topic-service-rates-and-drop-indicators-for-every-ros-2-process-on-a-host-via-ebpf-no-rebuild-or-restart/59744"),
    ("jazzy_sync_1113", "https://discourse.ros.org/t/preparing-for-jazzy-sync-2026-11-13/59709"),
    ("humble_sync_1116", "https://discourse.ros.org/t/preparing-for-humble-sync-2026-11-16/59720"),
]

for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".md")
    if os.path.exists(dst) and os.path.getsize(dst) > 3000:
        print(f"skip {name}")
        continue
    proxied = "https://r.jina.ai/" + url
    r = subprocess.run(["curl", "-s", "-m", "90", proxied, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{name}: {size} bytes rc={r.returncode}")
    time.sleep(3)
