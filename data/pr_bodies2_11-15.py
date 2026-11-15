#!/usr/bin/env python3
import json, os, re, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

PRS = [
    ("ros-navigation/navigation2", 6652),
    ("ros-controls/ros2_controllers", 2683),
    ("ros-controls/ros2_controllers", 2731),
    ("gazebosim/gz-sim", 4085),
    ("gazebosim/gz-sim", 4189),
    ("ros2/ros2_documentation", 7391),
    ("ros2/ros2_documentation", 7318),
    ("ros2/ros2_documentation", 7469),
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

for repo, num in PRS:
    try:
        d = api(f"https://api.github.com/repos/{repo}/pulls/{num}")
    except Exception as e:
        print(f"\n### {repo}#{num} ERR {e}")
        continue
    body = re.sub(r'<!--.*?-->', '', (d.get("body") or ""), flags=re.S).strip()
    print(f"\n### {repo}#{num} [{d['merged_at']}] {d['title']}")
    print(f"user={d['user']['login']} files={d.get('changed_files')} +{d.get('additions')}/-{d.get('deletions')}")
    print(body[:1500])

# rosdistro bloom stats
print("\n===== rosdistro bloom stats =====")
data = json.load(open(os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15/ros_rosdistro_commits.json")))
pat = re.compile(r"^([\w\-\.\+]+): ([\d\.\w\-]+) in '(\w+)/distribution\.yaml' \[bloom\]")
bloom = []
other = []
for c in data:
    m = c["commit"]["message"].split("\n")[0]
    g = pat.match(m)
    if g:
        bloom.append(g.groups())
    else:
        other.append(m)
from collections import Counter
print(f"total commits: {len(data)}, bloom: {len(bloom)}, other: {len(other)}")
print("distros:", Counter(b[2] for b in bloom))
print("packages:", len(set(b[0] for b in bloom)))
print("\n--- non-bloom commits ---")
for m in other:
    print(" *", m[:150])
