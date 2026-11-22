#!/usr/bin/env python3
import re, os, collections

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
for d in ["rolling", "lyrical", "kilted", "jazzy", "humble"]:
    h = open(os.path.join(OUT, f"status_{d}.html")).read()
    rows = re.findall(r"<tr>(.*?)</tr>", h, re.S)
    tot = 0
    reg, sync, diff = [], [], []
    for r in rows:
        m = re.search(r'index\.ros\.org/p/([^#"]+)', r)
        if not m:
            continue
        pkg = m.group(1)
        tot += 1
        sts = re.findall(r'<span class="ht">([^<]*)</span>', r)
        s = " ".join(sts)
        if "REGRESSION" in s:
            reg.append(pkg)
        elif "SYNC" in s:
            sync.append(pkg)
        elif "DIFF" in s:
            diff.append(pkg)
    print(f"{d}: rows={tot} regression={len(reg)} sync={len(sync)} diff={len(diff)}")
    print("   REG:", ", ".join(reg[:40]))
    print("   htmisc:", collections.Counter(
        "".join(re.findall(r'<span class="ht">([^<]*)</span>', r)) for r in rows).most_common(8))
