#!/usr/bin/env python3
import json, os, re, urllib.request, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")
d = json.load(open(os.path.join(OUT, "fastdds_releases.json")))
for x in d[:4]:
    b = x.get("body") or ""
    g = sorted(set(re.findall(r"GHSA-[\w-]+", b)))
    c = sorted(set(re.findall(r"CVE-[\w-]+", b)))
    print(f"{x['tag_name']} {x['published_at'][:10]} GHSA={len(g)} CVE={len(c)}")
    print("   ", ", ".join(g))

allg = set()
for x in d[:4]:
    allg |= set(re.findall(r"GHSA-[\w-]+", x.get("body") or ""))
print("\nUNION GHSA:", len(allg))

print("\n=== advisory severity ===")
for gid in ["GHSA-f5r5-m785-f5wg", "GHSA-33xc-m88x-3cp8", "GHSA-w92j-25c7-68qx", "GHSA-f6cw-h682-xw3p", "GHSA-4r2x-mjm7-r285"]:
    try:
        req = urllib.request.Request(f"https://api.github.com/advisories/{gid}", headers={
            "Accept": "application/vnd.github+json", "User-Agent": "hermes-weekly"})
        with urllib.request.urlopen(req, timeout=30) as r:
            a = json.load(r)
        print(f"{gid}: sev={a.get('severity')} cvss={a.get('cvss',{}).get('score')} published={a.get('published_at','')[:10]} summary={a.get('summary','')[:100]}")
    except Exception as e:
        print(f"{gid}: ERR {e}")
    time.sleep(1)
