#!/usr/bin/env python3
import json, os, subprocess, urllib.request

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()
OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15")

def api(url):
    req = urllib.request.Request(url, headers={
        "Authorization": "token " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "hermes-weekly"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

print("=== Fast-DDS releases ===")
try:
    rel = api("https://api.github.com/repos/eProsima/Fast-DDS/releases?per_page=3")
    for r in rel:
        print(r["tag_name"], r["published_at"], r["name"])
except Exception as e:
    print("ERR", e)

print("\n=== GHSA advisories (404 = not public) ===")
for g in ["GHSA-6prg-7f44-f36j", "GHSA-m6f5-9h75-494p", "GHSA-p8f8-79c6-vgvg",
          "GHSA-3m58-hxq8-985j", "GHSA-4r2x-mjm7-r285", "GHSA-w75r-338m-pc5x"]:
    try:
        d = api(f"https://api.github.com/advisories/{g}")
        print(g, "PUBLIC", d.get("severity"), d.get("summary"))
    except Exception as e:
        print(g, "->", e)

print("\n=== releases for core repos ===")
for repo in ["ros2/rcl", "ros2/rclcpp", "ros2/rclpy", "ros2/rosbag2", "ros2/rmw",
             "ros2/rosidl", "ros2/rmw_zenoh", "ros2/rmw_fastrtps"]:
    try:
        d = api(f"https://api.github.com/repos/{repo}/releases?per_page=2")
        print(repo, [(x["tag_name"], x["published_at"][:10]) for x in d])
    except Exception as e:
        print(repo, "ERR", e)
