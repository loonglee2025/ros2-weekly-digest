#!/usr/bin/env python3
import json, os, re, collections

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")
files = ["rosdistro_commits.json", "rosdistro_commits_p2.json", "rosdistro_commits_p3.json"]
allc = []
for fn in files:
    p = os.path.join(OUT, fn)
    if os.path.exists(p):
        with open(p) as f:
            allc.extend(json.load(f))
print("total rosdistro commits:", len(allc))

bloom = re.compile(r"^([\w\-\.]+): (\S+) in '(\w+)/distribution\.yaml' \[bloom\]")
pkgs = collections.Counter()
dists = collections.Counter()
by_dist = collections.defaultdict(set)
nonbloom = []
for c in allc:
    msg = c["commit"]["message"].split("\n")[0]
    m = bloom.match(msg)
    if m:
        pkg, ver, dist = m.groups()
        pkgs[pkg] += 1
        dists[dist] += 1
        by_dist[dist].add(pkg)
    else:
        nonbloom.append(msg[:120])

print("bloom commits:", sum(pkgs.values()), "unique pkgs:", len(pkgs))
for d, n in dists.most_common():
    print(f"  {d}: {n} commits / {len(by_dist[d])} pkgs")
print("\nnon-bloom commits:")
for m in nonbloom:
    print("  -", m)
print("\ntop pkgs:")
for p, n in pkgs.most_common(12):
    print(f"  {p}: {n}")

# Fast-DDS full messages
print("\n=== Fast-DDS full messages ===")
with open(os.path.join(OUT, "eProsima_Fast-DDS_commits.json")) as f:
    fd = json.load(f)
for c in fd:
    print("---", c["sha"], c["commit"]["author"]["date"], "committer", c["commit"]["committer"]["date"])
    print(c["commit"]["message"][:1200])
