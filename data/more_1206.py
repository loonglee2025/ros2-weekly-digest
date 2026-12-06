#!/usr/bin/python3
import json,re,html,subprocess,os,time
D='/home/hermes/ros2-weekly-digest/data/2026-12-06/topics'
def clean(cooked):
    s=cooked
    s=re.sub(r'<pre><code[^>]*>', '\n```\n', s); s=re.sub(r'</code></pre>', '\n```\n', s)
    s=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', s, flags=re.S)
    s=re.sub(r'<br\s*/?>', '\n', s); s=re.sub(r'</p>', '\n', s); s=re.sub(r'</li>', '\n', s)
    s=re.sub(r'<[^>]+>', '', s); s=html.unescape(s)
    return re.sub(r'\n{3,}', '\n\n', s).strip()
for tid in [60441,60475,60473]:
    f=f'{D}/{tid}.json'
    if not os.path.exists(f):
        subprocess.run(['curl','-sS','-m','40','-A','Mozilla/5.0','-H','Accept: application/json','-o',f,
                        f'https://discourse.openrobotics.org/t/{tid}.json'])
        time.sleep(0.4)
    d=json.load(open(f,encoding='utf-8',errors='replace'))
    print(f"\n########## {tid} {d.get('title')} created={d.get('created_at','')[:10]}")
    print(clean(d['post_stream']['posts'][0]['cooked'])[:1800])
