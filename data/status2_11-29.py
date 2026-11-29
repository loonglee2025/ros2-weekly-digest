#!/usr/bin/env python3
import os, re

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")

for distro in ["rolling", "kilted", "lyrical", "jazzy", "humble"]:
    p = os.path.join(OUT, f"status_{distro}.html")
    if not os.path.exists(p):
        continue
    html = open(p, encoding="utf-8", errors="ignore").read()
    rows = re.findall(r"<tr>(.*?)</tr>", html, re.S)
    total = 0
    reg, sync = [], []
    for row in rows:
        m = re.search(r'index\.ros\.org/p/([^#"<]+)#', row)
        if not m:
            continue
        total += 1
        name = m.group(1)
        s = re.search(r'class="ht">([^<]*)<', row)
        st = (s.group(1) if s else "").upper()
        if "REGRESSION" in st:
            reg.append(name)
        elif "SYNC" in st:
            sync.append(name)
    print(f"{distro}: pkgs={total} regression={len(reg)} sync={len(sync)}")
    print("   REG:", ", ".join(reg))
    print("   SYNC:", ", ".join(sync[:30]))
