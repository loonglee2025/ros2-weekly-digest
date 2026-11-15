#!/usr/bin/env python3
import json, os, re, subprocess, time
from html import unescape

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-15")

IDS = [
    (59691, "mcap_write_perf"),
    (59709, "jazzy_sync_1113"),
    (59720, "humble_sync_1116"),
    (59694, "livekit_portal"),
    (59801, "mocap4ros2"),
]

def html2text(h):
    h = re.sub(r'<pre[^>]*><code[^>]*>(.*?)</code></pre>', lambda m: "\n```\n" + unescape(re.sub('<[^>]+>', '', m.group(1))) + "\n```\n", h, flags=re.S)
    h = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r'[\1] ', h)
    h = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', r'\2 (\1)', h, flags=re.S)
    h = re.sub(r'<li>', '\n- ', h)
    h = re.sub(r'</p>|<br\s*/?>', '\n', h)
    h = re.sub(r'<h[1-6][^>]*>', '\n## ', h)
    h = re.sub(r'<[^>]+>', '', h)
    h = unescape(h)
    h = re.sub(r'\n{3,}', '\n\n', h)
    return h.strip()

for tid, name in IDS:
    dst = os.path.join(OUT, name + ".json.txt")
    if not (os.path.exists(dst) and os.path.getsize(dst) > 2000):
        subprocess.run(["curl", "-s", "-m", "120", f"https://r.jina.ai/https://discourse.openrobotics.org/t/{tid}.json", "-o", dst])
        time.sleep(3)
    raw = open(dst, errors="ignore").read()
    i = raw.find('{"post_stream"')
    if i < 0:
        print(f"{name}: NO JSON ({len(raw)} bytes)")
        continue
    try:
        d = json.loads(raw[i:])
    except Exception as e:
        # try trimming trailing junk
        j = raw.rfind('},"details"')
        try:
            d = json.loads(raw[i:raw.rfind('}')+1])
        except Exception as e2:
            print(f"{name}: parse fail {e} / {e2}")
            continue
    title = d.get("title")
    print(f"\n===== {name} | {title} | posts={len(d['post_stream']['posts'])} =====")
    for p in d["post_stream"]["posts"][:6]:
        print(f"--- {p['username']} {p['created_at'][:10]} ---")
        print(html2text(p["cooked"])[:4000])
