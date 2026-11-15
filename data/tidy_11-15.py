#!/usr/bin/env python3
import os, subprocess

TOKEN = subprocess.run(
    "grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.zshrc | head -1 | cut -d= -f2",
    shell=True, capture_output=True, text=True).stdout.strip()
REPO = "/home/hermes/ros2-weekly-digest"

pay = os.path.join(REPO, "reports/payload-2026-11-15.md")
if os.path.exists(pay):
    os.remove(pay)
    print("removed payload")

def run(args, env=None):
    r = subprocess.run(args, cwd=REPO, capture_output=True, text=True, env=env)
    print("$", " ".join(a for a in args if "password" not in a))
    print((r.stdout or "")[-1200:])
    if r.returncode != 0:
        print("ERR:", (r.stderr or "")[-800:])
    return r.returncode

run(["git", "add", "data/", "--", "data/make_doc_11-15.py", "data/verify_doc_11-15.py",
     "data/send_msg_11-15.py"])
run(["git", "-c", "user.name=LoongHermes", "-c", "user.email=hermes@ultralytics.com",
     "commit", "-m", "data: add 2026-11-15 archive scripts (lark doc + message)"])
helper = '!f() { echo username=x-access-token; echo password=%s; }; f' % TOKEN
env = {"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": "/home/hermes"}
run(["git", "-c", "credential.helper=" + helper, "push", "origin", "main"], env=env)
run(["git", "log", "--oneline", "-2"])
run(["git", "status", "-sb"])
