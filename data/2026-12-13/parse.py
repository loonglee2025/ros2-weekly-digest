import re, html, sys
from email.utils import parsedate_to_datetime

def parse(fn):
    s = open(fn, encoding='utf-8', errors='replace').read()
    items = re.findall(r'<item>(.*?)</item>', s, re.S)
    out = []
    for it in items:
        t = re.search(r'<title>(.*?)</title>', it, re.S)
        l = re.search(r'<link>(.*?)</link>', it, re.S)
        d = re.search(r'<pubDate>(.*?)</pubDate>', it, re.S)
        c = re.search(r'<dc:creator>(.*?)</dc:creator>', it, re.S)
        if not (t and l and d):
            continue
        try:
            dt = parsedate_to_datetime(d.group(1).strip())
        except Exception:
            continue
        out.append(dict(title=html.unescape(t.group(1).strip()),
                        link=l.group(1).strip(),
                        dt=dt,
                        creator=html.unescape(c.group(1).strip()) if c else ''))
    return out

a = parse('latest.rss') + parse('latest_p1.rss')
seen=set(); res=[]
for x in a:
    if x['link'] in seen: continue
    seen.add(x['link']); res.append(x)
res.sort(key=lambda x: x['dt'], reverse=True)
print('total', len(res), 'range', res[-1]['dt'], '->', res[0]['dt'])
for x in res:
    d = x['dt'].strftime('%Y-%m-%d %H:%M')
    if '2026-12-06' <= d[:10] <= '2026-12-14':
        print(d, '|', x['link'].split('/')[-1][:60], '|', x['title'][:100], '|', x['creator'])
