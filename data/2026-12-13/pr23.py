import json, subprocess, urllib.request
TOK = subprocess.run("grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.hermes/.env | head -1 | cut -d= -f2",
                     shell=True, capture_output=True, text=True).stdout.strip()
H = {'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes'}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read().decode())
p = get('https://api.github.com/repos/ros2/rosidl_buffer_backends/pulls/23')
print(p['state'], p['created_at'], p['user']['login'])
print(p['body'][:1200])
