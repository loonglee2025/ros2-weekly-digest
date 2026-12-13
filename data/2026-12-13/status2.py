import urllib.request, ssl, re, collections
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
def get(u):
    return urllib.request.urlopen(u, timeout=60, context=ctx).read().decode('utf-8','replace')
for d in ['rolling','lyrical','jazzy','humble']:
    h = get(f'https://repo.ros2.org/status_page/ros_{d}_default.html')
    rows = h.split('<tr>')[2:]
    n=0; cls=collections.Counter(); odd=[]
    for r in rows:
        m = re.search(r'index\.ros\.org/p/([^"#]+)#', r)
        if not m: continue
        n+=1
        c = re.findall(r'<td><span class="([a-z_]+)"', r)
        cls[c[0] if c else 'none']+=1
        if c and c[0]!='maintained':
            odd.append((m.group(1), c[0]))
    print(d, 'pkgs', n, dict(cls), 'non-maintained sample', odd[:10])
