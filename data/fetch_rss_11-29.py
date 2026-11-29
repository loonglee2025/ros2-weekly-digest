#!/usr/bin/env python3
import json, os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
os.makedirs(OUT, exist_ok=True)

URLS = [
    ("latest_rss", "https://discourse.openrobotics.org/latest.rss"),
]

for name, url in URLS:
    dst = os.path.join(OUT, name + ".md")
    if os.path.exists(dst) and os.path.getsize(dst) > 1500:
        print(f"skip {name}")
        continue
    proxied = "https://r.jina.ai/" + url
    r = subprocess.run(["curl", "-s", "-m", "90", proxied, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{name}: {size} bytes rc={r.returncode}")
    time.sleep(3)
