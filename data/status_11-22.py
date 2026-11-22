#!/usr/bin/env python3
import re, subprocess, os

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
DISTROS = ["rolling", "lyrical", "kilted", "jazzy", "humble"]

for d in DISTROS:
    url = f"https://repo.ros2.org/status_page/ros_{d}_default.html"
    try:
        html = subprocess.run(["curl", "-s", "-m", "40", url],
                              capture_output=True, text=True).stdout
    except Exception as e:
        print(d, "ERR", e)
        continue
    open(os.path.join(OUT, f"status_{d}.html"), "w").write(html)
    spans = re.findall(r'<span class="ht">([^<]*)</span>', html)
    reg = [s.strip() for s in spans if "REGRESSION" in s]
    sync = [s.strip() for s in spans if "SYNC" in s]
    print(f"{d}: spans={len(spans)} regression={len(reg)} sync_pending={len(sync)}")
    # extract package names with regression
    rows = re.findall(r'<td class="pkg">([^<]*)</td>', html)
    print("   pkg rows:", len(rows))
