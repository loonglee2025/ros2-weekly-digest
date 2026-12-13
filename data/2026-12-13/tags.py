import json, subprocess, urllib.request
TOK = subprocess.run("grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.hermes/.env | head -1 | cut -d= -f2",
                     shell=True, capture_output=True, text=True).stdout.strip()
H = {'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes'}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read().decode())
tags = get('https://api.github.com/repos/ros2/geometry2/tags?per_page=10')
print([t['name'] for t in tags])
for t in tags[:4]:
    print(t['name'], t['commit']['sha'][:10])
# compare
if len(tags) >= 2:
    d = get(f"https://api.github.com/repos/ros2/geometry2/compare/{tags[2]['name']}...{tags[0]['name']}")
    print('status', d['status'], 'ahead', d['ahead_by'])
    for c in d['commits']:
        print(' ', c['commit']['committer']['date'][:10], c['commit']['message'].split('\n')[0][:120])
