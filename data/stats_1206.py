#!/usr/bin/python3
import json, re, collections, urllib.request, ssl, os
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
d=json.load(open(f'{D}/commits_all.json'))
ros=d['ros/rosdistro']
pat=re.compile(r"^([\w\-\.]+): ([\w\.\+~\-]+) in '(\w+)/distribution\.yaml' \[bloom\]")
bl=collections.Counter(); pkg=set(); nondist=collections.Counter(); fam=collections.Counter()
for it in ros:
    msg=it['commit']['message'].split('\n')[0]
    m=pat.match(msg)
    if m:
        bl[m.group(3)]+=1; pkg.add(m.group(1)); fam[m.group(1).split('_')[0]]+=1
    else:
        nondist[msg[:80]]+=1
print("total commits", len(ros), "blooms", sum(bl.values()), "pkgs", len(pkg))
print("by distro:", dict(bl))
print("\ntop pkg families:", fam.most_common(12))
print("\nnon-bloom commits:", sum(nondist.values()))
for k,v in nondist.most_common(40): print(f"  {v}x {k}")

# status pages
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
for distro in ['rolling','lyrical','jazzy','humble','kilted']:
    url=f'https://repo.ros2.org/status_page/ros_{distro}_default.html'
    try:
        req=urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        html=urllib.request.urlopen(req, timeout=45).read().decode('utf-8','replace')
    except Exception as e:
        print(f"\n## {distro}: FAIL {e}"); continue
    open(f'{D}/status_{distro}.html','w').write(html)
    rows=re.findall(r'<tr[^>]*>(.*?)</tr>', html, re.S)
    cnt=collections.Counter(); regress=[]
    for r in rows:
        mm=re.search(r'index\.ros\.org/p/([\w\-]+)', r)
        st=re.search(r'class="ht">(\w+)<', r)
        if not mm or not st: continue
        cnt[st.group(1)]+=1
        if st.group(1).lower().startswith('regress'):
            regress.append(mm.group(1))
    print(f"\n## {distro}: rows={sum(cnt.values())} {dict(cnt)}")
    if regress:
        f=collections.Counter(x.split('_')[0] for x in regress)
        print("   regress families:", f.most_common(8))
        print("   sample:", regress[:30])
