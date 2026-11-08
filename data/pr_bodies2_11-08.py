#!/usr/bin/env python3
import json, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly",
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)

for repo, n in [("ros2/rclcpp", 3398), ("ros2/ros2_documentation", 7187), ("ros2/ros2_documentation", 7410)]:
    try:
        d = api(f"https://api.github.com/repos/{repo}/pulls/{n}")
        print(f"\n===== {repo}#{n}: {d['title']} =====\n{(d.get('body') or '')[:900]}")
    except Exception as e:
        print(f"!! {repo}#{n}: {e}")

# rclcpp PR 3349 / 3348
for n in (3349, 3348):
    try:
        d = api(f"https://api.github.com/repos/ros2/rclcpp/pulls/{n}")
        print(f"\n===== rclcpp#{n}: {d['title']} =====\n{(d.get('body') or '')[:700]}")
    except Exception as e:
        print(f"!! rclcpp#{n}: {e}")
