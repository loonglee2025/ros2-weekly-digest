#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
TOPICS = [
    ("executor_starvation", "https://discourse.openrobotics.org/t/42190.json"),
    ("macos_rmw_rates", "https://discourse.openrobotics.org/t/59951.json"),
    ("kilted_sync_1118", "https://discourse.openrobotics.org/t/59865.json"),
    ("msg_reset_noalloc", "https://discourse.openrobotics.org/t/60031.json"),
    ("frozen_sensor_ts", "https://discourse.openrobotics.org/t/60039.json"),
    ("fault_correlation", "https://discourse.openrobotics.org/t/59959.json"),
]
for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".json.md")
    if os.path.exists(dst) and os.path.getsize(dst) > 2000:
        print("skip", name)
        continue
    r = subprocess.run(["curl", "-s", "-m", "120", "https://r.jina.ai/" + url, "-o", dst],
                       capture_output=True, text=True)
    print(name, os.path.getsize(dst) if os.path.exists(dst) else 0, r.returncode)
    time.sleep(3)
