import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
# cut reference section and footer
body = t.split('## 参考链接')[0]
parts = re.split(r'(^#{2,3} .*$)', body, flags=re.M)
cur = None
res = []
for seg in parts:
    if seg.startswith('##'):
        cur = seg.strip()
        res.append([cur, ''])
    elif res:
        res[-1][1] += seg
def cnt(s):
    return len(re.findall(r'[\u4e00-\u9fff]', s))
tot = 0
for name, txt in res:
    c = cnt(txt); tot += c
    print(f'{c:5d}  {name[:50]}')
print('TOTAL', tot)
