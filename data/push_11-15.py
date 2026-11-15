#!/usr/bin/env python3
import subprocess

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()
assert TOKEN.startswith(("ghp_", "github_pat_")) or len(TOKEN) > 20, "token missing"

REPO = "/home/hermes/ros2-weekly-digest"

def run(args, **kw):
    r = subprocess.run(args, cwd=REPO, capture_output=True, text=True, **kw)
    print("$", " ".join(a for a in args if "password" not in a))
    print(r.stdout[-2000:])
    if r.returncode != 0:
        print("STDERR:", r.stderr[-2000:])
    return r.returncode

run(["git", "add", "reports/", "data/"])
run(["git", "-c", "user.name=LoongHermes", "-c", "user.email=hermes@ultralytics.com",
     "commit", "-m", "weekly: add ROS2 digest for 2026-11-15"])
helper = '!f() { echo username=x-access-token; echo password=%s; }; f' % TOKEN
env = {"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": "/home/hermes"}
rc = run(["git", "-c", "credential.helper=" + helper, "push", "origin", "main"], env=env)
print("PUSH RC:", rc)
run(["git", "log", "--oneline", "-2"])
run(["git", "status", "-sb"])
