#!/usr/bin/env python3
import json, re, os, collections

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")
rd = json.load(open(os.path.join(OUT, "ros_rosdistro_commits.json")))
pat = re.compile(r"^([\w\-\.]+): ([\w\.\-\+~:]+) in '(\w+)/distribution\.yaml' \[bloom\]")
watch = ("mola", "mrpt", "mp2p", "tobas", "mvsim", "gtsam")
rows = []
for c in rd:
    m = pat.match(c["commit"]["message"].split("\n")[0])
    if m and any(m.group(1).startswith(w) for w in watch):
        rows.append((m.group(1), m.group(2), m.group(3), c["commit"]["committer"]["date"][:16]))
print("mola/mrpt-family blooms:", len(rows))
for r in rows[:50]:
    print("  ", r)

# versions per distro from distribution.yaml
print("\n--- versions in distribution.yaml ---")
import urllib.request
for d in ["humble", "jazzy", "kilted", "lyrical", "rolling"]:
    url = f"https://raw.githubusercontent.com/ros/rosdistro/master/{d}/distribution.yaml"
    try:
        txt = urllib.request.urlopen(url, timeout=45).read().decode()
    except Exception as e:
        print(d, "ERR", e)
        continue
    cur = None
    sub = None
    ver = {}
    for line in txt.split("\n"):
        if re.match(r"^  [\w\-]+:$", line):
            cur = line.strip().rstrip(":")
        elif re.match(r"^    release:$", line):
            sub = "release"
        elif re.match(r"^    [a-z_]+:$", line) and not line.strip().startswith("version"):
            sub = None
        elif re.match(r"^      version: ", line) and sub == "release" and cur:
            ver[cur] = line.split("version:")[1].strip()
    keys = [k for k in ver if k in ("mola", "mrpt_navigation", "mrpt", "tobas", "mvsim")]
    print(d, {k: ver[k] for k in keys})
