import json, re, collections, subprocess, urllib.request
d = json.load(open('commits.json'))
rd = d['ros/rosdistro']
pat = re.compile(r"^([\w\-\.]+): (\S+) in '(\w+)/distribution\.yaml' \[bloom\]")
cnt = collections.Counter(); pkg = collections.Counter(); total=0
nonbloom=[]
for c in rd:
    m = pat.match(c['msg'])
    if m:
        total += 1; cnt[m.group(3)] += 1; pkg[m.group(1)] += 1
    else:
        nonbloom.append(c['msg'].split('\n')[0][:100])
print('rosdistro commits', len(rd), 'bloom', total)
print('per distro', cnt.most_common())
print('top pkgs', pkg.most_common(12))
print('non-bloom sample', len(nonbloom))
for x in nonbloom[:25]:
    print('  -', x)

# GHSA public?
TOK = subprocess.run("grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.hermes/.env | head -1 | cut -d= -f2",
                     shell=True, capture_output=True, text=True).stdout.strip()
H = {'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes'}
for g in ['GHSA-pj69-64h2-55wp','GHSA-ppg2-324j-crqq','GHSA-2rqq-x4j6-c3jm','GHSA-f5cw-77h9-cvjj']:
    try:
        j = json.loads(urllib.request.urlopen(urllib.request.Request(f'https://api.github.com/advisories/{g}', headers=H), timeout=30).read().decode())
        print(g, 'PUBLIC', j.get('severity'), j.get('summary','')[:80], j.get('published_at'))
    except Exception as e:
        print(g, 'NOT-PUBLIC', e)
