#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
os.makedirs(OUT, exist_ok=True)

TOPICS = [
    ("pmc_1117", "https://discourse.openrobotics.org/t/60036.json"),
    ("rosnews_1116", "https://discourse.openrobotics.org/t/60053.json"),
    ("gazebo_pmc_1116", "https://discourse.openrobotics.org/t/59961.json"),
    ("wiki_migration", "https://discourse.openrobotics.org/t/59926.json"),
    ("safety_assertions", "https://discourse.openrobotics.org/t/59910.json"),
    ("kilted_newpkgs_1119", "https://discourse.openrobotics.org/t/60019.json"),
]

for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".json.md")
    if os.path.exists(dst) and os.path.getsize(dst) > 3000:
        print(f"skip {name}")
        continue
    proxied = "https://r.jina.ai/" + url
    r = subprocess.run(["curl", "-s", "-m", "120", proxied, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{name}: {size} bytes rc={r.returncode}")
    time.sleep(3)
