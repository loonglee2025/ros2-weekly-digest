#!/usr/bin/env python3
import json, os, re, sys, html as htmllib

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-22")

def cooked_to_text(s):
    s = s.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    s = re.sub(r"<pre><code[^>]*>", "\n```\n", s)
    s = s.replace("</code></pre>", "\n```\n")
    s = re.sub(r"<li>", "\n- ", s)
    s = re.sub(r"</p>", "\n\n", s)
    s = re.sub(r"</h(\d)>", "\n\n", s)
    s = re.sub(r"<h(\d)>", "\n## ", s)
    s = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>([^<]*)</a>', lambda m: f"{m.group(2)} ({m.group(1)})" if m.group(2) and m.group(2) not in m.group(1) else m.group(1), s)
    s = re.sub(r"<[^>]+>", "", s)
    s = htmllib.unescape(s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()

def load(name):
    p = os.path.join(OUT, name + ".json.md")
    raw = open(p, encoding="utf-8", errors="ignore").read()
    i = raw.find('{"post_stream"')
    if i < 0:
        i = raw.find("{")
    try:
        d = json.loads(raw[i:])
    except Exception as e:
        # try to trim trailing junk
        d = None
        for cut in range(len(raw), i, -200):
            try:
                d = json.loads(raw[i:cut])
                break
            except Exception:
                continue
        if d is None:
            print(name, "PARSE FAIL", e)
            return None
    if name == "kilted_newpkgs_1119":
        return d
    return d

for n in sys.argv[1:]:
    d = load(n)
    if not d:
        continue
    posts = d.get("post_stream", {}).get("posts", [])
    print(f"\n########## {n}  title={d.get('title')}  posts={len(posts)} ##########")
    for p in posts[:12]:
        print(f"\n--- #{p.get('post_number')} {p.get('username')} {p.get('created_at','')[:10]} ---")
        print(cooked_to_text(p.get("cooked", ""))[:4000])
