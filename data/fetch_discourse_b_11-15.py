#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15")

TOPICS = [
    ("mcap_write_perf", "https://discourse.openrobotics.org/t/improved-write-performance-for-mcap-rosbag2/59691"),
    ("jazzy_sync_1113", "https://discourse.openrobotics.org/t/preparing-for-jazzy-sync-2026-11-13/59709"),
    ("humble_sync_1116", "https://discourse.openrobotics.org/t/preparing-for-humble-sync-2026-11-16/59720"),
    ("osrf_hq_2026_11_02", "https://discourse.openrobotics.org/t/this-week-at-open-robotics-headquarters-2026-11-02/59716"),
    ("plem_ethercat", "https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740"),
    ("livekit_portal", "https://discourse.openrobotics.org/t/access-your-ros-2-graph-anywhere-in-the-world-with-livekit-portal-for-ros-2/59694"),
]

def has_post(path):
    if not os.path.exists(path):
        return False
    t = open(path, errors="ignore").read()
    return ("post by" in t or "Markdown Content:" in t) and len(t) > 5000 and "Who should fill in the survey" not in t[-1200:]

for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".md")
    if has_post(dst):
        print(f"skip {name}")
        continue
    for attempt in range(2):
        r = subprocess.run(["curl", "-s", "-m", "120", "https://r.jina.ai/" + url, "-o", dst],
                           capture_output=True, text=True)
        size = os.path.getsize(dst) if os.path.exists(dst) else 0
        ok = has_post(dst)
        print(f"{name} try{attempt}: {size} bytes ok={ok} rc={r.returncode}")
        if ok:
            break
        time.sleep(4)
    time.sleep(3)
