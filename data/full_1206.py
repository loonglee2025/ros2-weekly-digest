#!/usr/bin/python3
import json,re,html
D='/home/hermes/ros2-weekly-digest/data/2026-12-06/topics'
def clean(cooked):
    s=cooked
    s=re.sub(r'<pre><code[^>]*>', '\n```\n', s); s=re.sub(r'</code></pre>', '\n```\n', s)
    s=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', s, flags=re.S)
    s=re.sub(r'<br\s*/?>', '\n', s); s=re.sub(r'</p>', '\n', s); s=re.sub(r'</li>', '\n', s)
    s=re.sub(r'<[^>]+>', '', s); s=html.unescape(s)
    s=re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()
for tid in [60504,60604,60484]:
    d=json.load(open(f'{D}/{tid}.json',encoding='utf-8',errors='replace'))
    print(f"\n\n############### {tid} {d.get('title')}")
    for p in d['post_stream']['posts']:
        t=clean(p.get('cooked',''))
        print(f"--- @{p.get('username')} ---")
        print(t[:6000])
