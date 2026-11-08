#!/usr/bin/env python3
import json, os, glob

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")
for path in sorted(glob.glob(os.path.join(OUT, "*_commits.json"))):
    name = os.path.basename(path).replace("_commits.json", "")
    try:
        with open(path) as f:
            data = json.load(f)
    except Exception as e:
        print(f"## {name}: parse error {e}")
        continue
    if not data:
        continue
    print(f"\n## {name} ({len(data)} commits)")
    for c in data:
        msg = c["commit"]["message"]
        head = msg.split("\n")[0][:150]
        ad = c["commit"]["author"]["date"][:10]
        cd = c["commit"]["committer"]["date"][:10]
        flag = "" if ad == cd else f" [author {ad}]"
        print(f"  {c['sha'][:8]} {cd} {head}{flag}")
