#!/usr/bin/env python3
import json, os, re

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")

# Fast-DDS full messages, GHSA scan
d = json.load(open(os.path.join(OUT, "eProsima_Fast-DDS_commits.json")))
print("=== Fast-DDS commits full msgs ===")
for c in d:
    msg = c["commit"]["message"]
    g = set(re.findall(r"GHSA-[\w-]+", msg))
    print(f"- {c['sha'][:8]} {c['commit']['author']['date'][:10]} GHSA={g or '-'} | {msg.splitlines()[0][:110]}")

# new packages counts
for name, f in [("kilted_1119", "kilted_newpkgs_1119.json.md")]:
    raw = open(os.path.join(OUT, f), encoding="utf-8", errors="ignore").read()
    i = raw.find('{"post_stream"')
    try:
        j = json.loads(raw[i:])
        c = j["post_stream"]["posts"][0]["cooked"]
        print(f"\n=== {name} title={j.get('title')} ===")
        txt = re.sub(r"<[^>]+>", " ", c)
        print(re.sub(r"\s+", " ", txt)[:2500])
    except Exception as e:
        print(name, "parse", e)
