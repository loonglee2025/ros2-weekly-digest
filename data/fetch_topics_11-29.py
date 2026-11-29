#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
os.makedirs(OUT, exist_ok=True)

TOPICS = [
    ("pmc_1124", "https://discourse.openrobotics.org/t/60237.json"),
    ("gazebo_pmc_1123", "https://discourse.openrobotics.org/t/60190.json"),
    ("kilted_final", "https://discourse.openrobotics.org/t/60246.json"),
    ("rosbag2_cuda_buffer", "https://discourse.openrobotics.org/t/60157.json"),
    ("plotjuggler42", "https://discourse.openrobotics.org/t/60263.json"),
    ("deploy_survey", "https://discourse.openrobotics.org/t/60320.json"),
    ("humble_sync_1123", "https://discourse.openrobotics.org/t/60183.json"),
]

for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".json.md")
    if os.path.exists(dst) and os.path.getsize(dst) > 1500:
        print(f"skip {name} {os.path.getsize(dst)}", flush=True)
        continue
    proxied = "https://r.jina.ai/" + url
    r = subprocess.run(["curl", "-s", "-m", "120", proxied, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{name}: {size} bytes rc={r.returncode}", flush=True)
    time.sleep(4)
