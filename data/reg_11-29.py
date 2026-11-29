#!/usr/bin/env python3
import os, re
from collections import Counter

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
for distro in ["humble", "lyrical", "jazzy"]:
    html = open(os.path.join(OUT, f"status_{distro}.html"), encoding="utf-8", errors="ignore").read()
    rows = re.findall(r"<tr>(.*?)</tr>", html, re.S)
    print(f"\n### {distro}")
    for row in rows:
        m = re.search(r'index\.ros\.org/p/([^#"<]+)#', row)
        if not m:
            continue
        s = re.search(r'class="ht">([^<]*)<', row)
        if not s or "REGRESSION" not in s.group(1).upper():
            continue
        v = re.search(r'<td><span>([^<]+)</span></td>', row)
        repo = re.search(r'class="repo"><a href="([^"]+)"', row)
        print(f"  {m.group(1)}  v={v.group(1) if v else '?'}  {repo.group(1) if repo else ''}")
