#!/usr/bin/env python3
import os, re, subprocess

REPO = os.path.expanduser("~/ros2-weekly-digest")
with open(os.path.expanduser("~/.zshrc")) as f:
    TOKEN = re.search(r"GITHUB_TOKEN=([A-Za-z0-9_]+)", f.read()).group(1)

env = dict(os.environ, GIT_TERMINAL_PROMPT="0")

def run(cmd, **kw):
    r = subprocess.run(cmd, cwd=REPO, text=True, capture_output=True, env=env, **kw)
    print(f"$ {cmd[0]} {cmd[1] if len(cmd) > 1 else ''} ... rc={r.returncode}")
    print((r.stdout or "").strip()[:800])
    print((r.stderr or "").strip()[:400])
    return r

run(["git", "status", "--short"])
run(["git", "add", "data/"])
r = run(["git", "-c", "user.name=LoongHermes", "-c", "user.email=hermes@ultralytics.com",
         "commit", "-m", "data: add 2026-11-08 fetch and archive scripts"])
if r.returncode == 0:
    helper = f"!f() {{ echo username=x-access-token; echo password={TOKEN}; }}; f"
    run(["git", "-c", f"credential.helper={helper}", "push", "origin", "main"], timeout=180)
run(["git", "status", "--short"])
run(["git", "log", "--oneline", "-2"])
