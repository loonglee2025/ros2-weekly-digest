#!/usr/bin/env python3
import json, os, glob

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
for p in sorted(glob.glob(os.path.join(OUT, "*_commits.json"))):
    name = os.path.basename(p).replace("_commits.json", "")
    d = json.load(open(p))
    if not d:
        continue
    print(f"\n### {name} ({len(d)})")
    for c in d:
        msg = c["commit"]["message"].split("\n")[0][:110]
        sha = c["sha"][:8]
        cd = c["commit"]["committer"]["date"][:10]
        ad = c["commit"]["author"]["date"][:10]
        print(f"  {cd} (a{ad}) {sha} {msg}")
