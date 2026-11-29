#!/usr/bin/env python3
import subprocess, os, re

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
os.makedirs(OUT, exist_ok=True)

for distro in ["rolling", "kilted", "lyrical", "jazzy", "humble"]:
    url = f"https://repo.ros2.org/status_page/ros_{distro}_default.html"
    dst = os.path.join(OUT, f"status_{distro}.html")
    r = subprocess.run(["curl", "-s", "-m", "60", url, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{distro}: {size} bytes rc={r.returncode}")

print("\n=== parsed ===")
for distro in ["rolling", "kilted", "lyrical", "jazzy", "humble"]:
    p = os.path.join(OUT, f"status_{distro}.html")
    if not os.path.exists(p):
        continue
    html = open(p, encoding="utf-8", errors="ignore").read()
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S)
    total = 0
    reg = []
    sync = []
    for row in rows:
        m = re.search(r'class="pkg"[^>]*>(.*?)</a>', row, re.S)
        s = re.search(r'class="ht"[^>]*>(.*?)</span>', row, re.S)
        if not m or not s:
            continue
        total += 1
        name = re.sub("<[^>]+>", "", m.group(1)).strip()
        st = re.sub("<[^>]+>", "", s.group(1)).strip().upper()
        if "REGRESSION" in st:
            reg.append(name)
        elif "SYNC" in st:
            sync.append(name)
    print(f"{distro}: pkgs={total} regression={len(reg)} sync={len(sync)}")
    print("   REG:", ", ".join(reg[:40]))
    print("   SYNC:", ", ".join(sync[:20]))
