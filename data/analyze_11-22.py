#!/usr/bin/env python3
import json, os, re, collections

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")

# ---------- rosdistro ----------
rd = json.load(open(os.path.join(OUT, "ros_rosdistro_commits.json")))
print("rosdistro commits:", len(rd))
pat = re.compile(r"^([\w\-\.]+): ([\w\.\-\+~:]+) in '(\w+)/distribution\.yaml' \[bloom\]")
blooms = [pat.match(c["commit"]["message"].split("\n")[0]) for c in rd]
blooms = [m for m in blooms if m]
print("bloom count:", len(blooms))
dist = collections.Counter(m.group(3) for m in blooms)
print("by distro:", dict(dist))
pkgs = sorted({m.group(1) for m in blooms})
print("unique packages:", len(pkgs))
print("sample pkgs:", pkgs[:40])
# non-bloom commits
nb = [c["commit"]["message"].split("\n")[0] for c in rd if not pat.match(c["commit"]["message"].split("\n")[0])]
print("\nnon-bloom:", len(nb))
for s in nb[:60]:
    print("  -", s[:150])

# ---------- per repo commit subjects ----------
print("\n\n===== REPO COMMITS =====")
for fn in sorted(os.listdir(OUT)):
    if not fn.endswith("_commits.json") or fn.startswith("ros_rosdistro"):
        continue
    d = json.load(open(os.path.join(OUT, fn)))
    if not d:
        continue
    print(f"\n--- {fn[:-12]} ({len(d)}) ---")
    for c in d:
        msg = c["commit"]["message"]
        first = msg.split("\n")[0]
        ad = c["commit"]["author"]["date"][:10]
        cd = c["commit"]["committer"]["date"][:10]
        print(f"  {c['sha'][:8]} a={ad} c={cd} | {first[:130]}")
