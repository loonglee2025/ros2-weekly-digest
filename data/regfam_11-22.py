#!/usr/bin/env python3
import re, os, collections

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
fam = ("mola", "mrpt", "mp2p", "tobas", "mvsim", "gtsam")
for d in ["lyrical", "humble", "jazzy"]:
    h = open(os.path.join(OUT, f"status_{d}.html")).read()
    rows = re.findall(r"<tr>(.*?)</tr>", h, re.S)
    reg = []
    for r in rows:
        m = re.search(r'index\.ros\.org/p/([^#"]+)', r)
        if not m:
            continue
        sts = " ".join(re.findall(r'<span class="ht">([^<]*)</span>', r))
        if "REGRESSION" in sts:
            reg.append(m.group(1))
    famr = [p for p in reg if p.startswith(fam)]
    print(f"{d}: regression={len(reg)} family={len(famr)} other={len(reg)-len(famr)}")
    print("   others:", ", ".join([p for p in reg if p not in famr]))
