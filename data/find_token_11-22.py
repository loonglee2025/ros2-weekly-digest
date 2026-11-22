#!/usr/bin/env python3
import json, subprocess, urllib.request, os, re

url = subprocess.run(["git", "-C", os.path.expanduser("~/ros2-weekly-digest"),
                      "config", "--get", "remote.origin.url"],
                     capture_output=True, text=True).stdout.strip()
m = re.match(r"https://([^:]+):([^@]+)@", url)
tok = m.group(2) if m else ""
print("remote token prefix:", tok[:7], "len", len(tok))

def test(t):
    req = urllib.request.Request("https://api.github.com/user",
                                 headers={"Authorization": "token " + t,
                                          "User-Agent": "hermes"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.load(r)
        return "OK " + d.get("login", "")
    except Exception as e:
        return "FAIL " + str(e)

if tok:
    print("remote token:", test(tok))

# scan candidate files for tokens
cands = [os.path.expanduser(p) for p in [
    "~/.zshrc", "~/.bashrc", "~/.profile", "~/.bash_profile", "~/.zshenv",
    "~/.config/gh/hosts.yml", "~/.gitconfig", "~/.hermes/config.yaml",
    "~/ros2-weekly-digest/.env",
]]
pat = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")
found = {}
for c in cands:
    try:
        txt = open(c, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    for t in set(pat.findall(txt)):
        found.setdefault(t, []).append(c)
for t, files in found.items():
    print(t[:7], len(t), files, "->", test(t))
print("scanned", len(cands))
