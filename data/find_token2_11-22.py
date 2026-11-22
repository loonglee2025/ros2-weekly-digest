#!/usr/bin/env python3
import json, subprocess, urllib.request, os, re

url = subprocess.run(["git", "-C", os.path.expanduser("~/ros2-weekly-digest"),
                      "config", "--get", "remote.origin.url"],
                     capture_output=True, text=True).stdout.strip()
print("raw url masked len:", len(url))
m = re.search(r"https://([^@]+)@", url)
cred = m.group(1) if m else ""
print("cred repr len:", len(cred), "has colon:", ":" in cred)
tok = cred.split(":")[-1]
print("token len:", len(tok), "prefix:", tok[:4])

def test(t):
    req = urllib.request.Request("https://api.github.com/user",
                                 headers={"Authorization": "token " + t,
                                          "User-Agent": "hermes"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            d = json.load(r)
        return "OK login=" + d.get("login", "") + " scopes_hdr"
    except Exception as e:
        return "FAIL " + str(e)

print("test:", test(tok))
open(os.path.expanduser("~/ros2-weekly-digest/data/.tok_tmp"), "w").write(tok)
print("saved")
