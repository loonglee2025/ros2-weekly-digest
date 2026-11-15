#!/usr/bin/env python3
import json, os, glob

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15")

for path in sorted(glob.glob(os.path.join(OUT, "*_commits.json"))):
    repo = os.path.basename(path).replace("_commits.json", "")
    data = json.load(open(path))
    if not data:
        continue
    print(f"\n#### {repo} ({len(data)})")
    for c in data:
        msg = c["commit"]["message"].split("\n")[0][:110]
        auth = c["commit"]["author"]["date"][:10]
        comm = c["commit"]["committer"]["date"][:10]
        sha = c["sha"][:7]
        print(f"  {auth}|{comm} {sha} {msg}")
