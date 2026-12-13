import json, re, html, sys, urllib.request, os, time

ids = sys.argv[1:]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'

def strip(h):
    h = re.sub(r'<pre><code[^>]*>', '\n```\n', h)
    h = h.replace('</code></pre>', '\n```\n')
    h = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', h, flags=re.S)
    h = re.sub(r'<br\s*/?>', '\n', h)
    h = re.sub(r'</p>', '\n\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    h = html.unescape(h)
    h = re.sub(r'\n{3,}', '\n\n', h)
    return h.strip()

for tid in ids:
    fn = f'post_{tid}.txt'
    if os.path.exists(fn) and os.path.getsize(fn) > 500:
        print('skip', tid); continue
    url = f'https://discourse.openrobotics.org/t/{tid}.json'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
        raw = urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'replace')
        j = json.loads(raw)
        title = j.get('title')
        posts = j['post_stream']['posts']
        out = [f'# {title}  (id {tid}, posts {len(posts)})', '']
        for p in posts[:12]:
            out.append(f"--- #{p['post_number']} {p['username']} {p.get('created_at','')[:16]}")
            out.append(strip(p['cooked']))
            out.append('')
        open(fn, 'w', encoding='utf-8').write('\n'.join(out))
        print('ok', tid, os.path.getsize(fn), title[:70])
    except Exception as e:
        print('ERR', tid, repr(e))
    time.sleep(1.5)
