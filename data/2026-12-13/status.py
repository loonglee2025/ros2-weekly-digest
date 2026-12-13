import re, urllib.request, ssl, collections

def get(url):
    ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
    return urllib.request.urlopen(url, timeout=40, context=ctx).read().decode('utf-8','replace')

for distro in ['rolling','lyrical','jazzy','humble']:
    try:
        h = get(f'https://repo.ros2.org/status_page/ros_{distro}_default.html')
    except Exception as e:
        print(distro, 'ERR', e); continue
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S)
    n=0; st=collections.Counter(); families=collections.Counter(); diff_pkgs=[]
    for r in rows:
        m = re.search(r'<a href="index\.ros\.org/p/([^"#]+)#', r)
        s = re.search(r'class="ht">(\w+)<', r)
        if not (m and s): continue
        n+=1; st[s.group(1)]+=1
        if s.group(1)!='SYNC':
            diff_pkgs.append(m.group(1))
    print(distro, 'packages', n, dict(st), 'DIFF sample', diff_pkgs[:12])
