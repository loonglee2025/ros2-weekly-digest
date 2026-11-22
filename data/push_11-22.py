#!/usr/bin/env python3
import os, re, subprocess

repo = os.path.expanduser("~/ros2-weekly-digest")
url = subprocess.run(["git", "-C", repo, "config", "--get", "remote.origin.url"],
                     capture_output=True, text=True).stdout.strip()
m = re.search(r"https://([^@]+)@", url)
cred = m.group(1) if m else ""
tok = cred.split(":")[-1]
print("token len", len(tok), "prefix", tok[:4])

env = dict(os.environ)
env["GIT_TERMINAL_PROMPT"] = "0"
helper = f"!f() {{ echo username=x-access-token; echo password={tok}; }}; f"
r = subprocess.run(["git", "-C", repo, "-c", f"credential.helper={helper}",
                    "push", "origin", "main"],
                   capture_output=True, text=True, env=env, timeout=180)
print("rc", r.returncode)
print("OUT", r.stdout[-2000:])
print("ERR", r.stderr[-2000:])
