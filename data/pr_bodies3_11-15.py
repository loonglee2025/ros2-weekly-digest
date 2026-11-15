#!/usr/bin/env python3
import json, re, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

TARGETS = [
    ("ros2/ros2_documentation", 7391, "pulls"),
    ("ros2/ros2_documentation", 7318, "pulls"),
    ("ros2/ros2_documentation", 7469, "pulls"),
    ("ros/rosdistro", 55288, "pulls"),
    ("ros/rosdistro", 55316, "pulls"),
    ("ros/rosdistro", 55348, "pulls"),
]

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

for repo, num, kind in TARGETS:
    try:
        d = api(f"https://api.github.com/repos/{repo}/pulls/{num}")
    except Exception as e:
        print(f"\n### {repo}#{num} ERR {e}")
        continue
    body = re.sub(r'<!--.*?-->', '', (d.get("body") or ""), flags=re.S).strip()
    print(f"\n### {repo}#{num} [{d['merged_at']}] {d['title']}")
    print(f"user={d['user']['login']} files={d.get('changed_files')} +{d.get('additions')}/-{d.get('deletions')}")
    print(body[:1200])
