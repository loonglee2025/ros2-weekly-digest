#!/usr/bin/env python3
import json, os, re
from collections import Counter, defaultdict

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
d = json.load(open(os.path.join(OUT, "ros_rosdistro_commits.json")))
pat = re.compile(r"^([\w\-\.]+): ([\w\.\-\+]+) in '(\w+)/distribution\.yaml' \[bloom\]")
by_pkg = defaultdict(set)
dist = Counter()
for x in d:
    msg = x["commit"]["message"].split("\n")[0]
    m = pat.match(msg)
    if m:
        by_pkg[m.group(1)].add((m.group(3), m.group(2)))
        dist[m.group(3)] += 1

print("pkgs", len(by_pkg), "bloom", sum(dist.values()), dict(dist))
for pkg in sorted(by_pkg):
    print(f"{pkg}: " + ", ".join(f"{dz}={v}" for dz, v in sorted(by_pkg[pkg])))
