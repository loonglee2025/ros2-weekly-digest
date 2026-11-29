#!/usr/bin/env python3
import json, os, re, sys, html

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-29")

def to_text(cooked):
    s = cooked
    s = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", lambda m: "\n```\n" + re.sub("<[^>]+>", "", m.group(1)) + "\n```\n", s, flags=re.S)
    s = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r"\2 (\1)", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</p>|</li>|</h\d>", "\n", s)
    s = re.sub(r"<li>", "- ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()

name = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
raw = open(os.path.join(OUT, name + ".json.md"), encoding="utf-8", errors="ignore").read()
i = raw.find('{"post_stream"')
if i < 0:
    i = raw.find('{')
try:
    d = json.loads(raw[i:])
except Exception as e:
    print("PARSE FAIL", e)
    print(raw[:1500])
    sys.exit(1)
print("TITLE:", d.get("title"))
print("POSTS:", len(d.get("post_stream", {}).get("posts", [])))
print("CREATED:", d.get("created_at"), "URL:", "https://discourse.openrobotics.org/t/" + str(d.get("id")))
out = []
for p in d["post_stream"]["posts"]:
    out.append(f"--- #{p['post_number']} {p['username']} {p['created_at']} ---\n" + to_text(p["cooked"]))
text = "\n\n".join(out)
print(text[:limit])
