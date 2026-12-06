#!/usr/bin/python3
import os, re, json, subprocess, html, sys, time
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
OUT=os.path.join(D,'topics'); os.makedirs(OUT, exist_ok=True)
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'

ids=[60604,60504,60484,60557,60556,60607,60535,60592,60530,60481,60542,60639,60583,60503,60518,60496,60564,60618,60596,60600,60544,60540]

def clean(cooked):
    s=cooked
    s=re.sub(r'<pre><code[^>]*>', '\n```\n', s); s=re.sub(r'</code></pre>', '\n```\n', s)
    s=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', s, flags=re.S)
    s=re.sub(r'<br\s*/?>', '\n', s); s=re.sub(r'</p>', '\n', s); s=re.sub(r'</li>', '\n', s)
    s=re.sub(r'<[^>]+>', '', s)
    s=html.unescape(s)
    s=re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()

for tid in ids:
    f=os.path.join(OUT, f'{tid}.json')
    if not os.path.exists(f):
        url=f'https://discourse.openrobotics.org/t/{tid}.json'
        p=subprocess.run(['curl','-sS','-m','40','-A',UA,'-H','Accept: application/json',
                          '-o',f,'-w','%{http_code}',url],capture_output=True,text=True)
        code=p.stdout.strip()
        if code!='200':
            print(f"[{tid}] http={code}")
            if os.path.exists(f) and os.path.getsize(f)<200: os.remove(f)
            continue
        time.sleep(0.5)
    try:
        d=json.load(open(f,encoding='utf-8',errors='replace'))
    except Exception as e:
        print(f"[{tid}] parse fail {e}"); continue
    title=d.get('title','')
    posts=d.get('post_stream',{}).get('posts',[])
    print(f"\n########## [{tid}] {title}  posts={len(posts)}  created={d.get('created_at','')[:10]}")
    for p0 in posts[:1]:
        t=clean(p0.get('cooked',''))
        print(f"@{p0.get('username')}:\n{t[:2600]}")
