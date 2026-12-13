import json, subprocess, urllib.request, re, collections

TOK = subprocess.run("grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.hermes/.env | head -1 | cut -d= -f2",
                     shell=True, capture_output=True, text=True).stdout.strip()
H = {'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes'}
SINCE = '2026-12-07T00:00:00Z'; UNTIL = '2026-12-14T00:00:00Z'

def get(url):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=40).read().decode())
    except Exception as e:
        return {'__err': str(e)}

for rp in ['ros2/rmw_fastrtps', 'ros2/rmw_zenoh', 'ros2/rmw_cyclonedds', 'ros2/rmw_implementation', 'ros2/rcl_logging', 'ros2/launch_ros', 'ros2/common_interfaces']:
    d = get(f'https://api.github.com/repos/{rp}/commits?since={SINCE}&until={UNTIL}&per_page=100')
    if isinstance(d, dict) and '__err' in d:
        print('ERR', rp, d['__err']); continue
    print('='*6, rp, len(d))
    for c in d:
        print(' ', c['commit']['committer']['date'][:10], c['sha'][:8], '|', c['commit']['message'].split('\n')[0][:130])

# Fast-DDS security commit details
print('\n#### Fast-DDS security commits')
d = get(f'https://api.github.com/repos/eProsima/Fast-DDS/commits?since={SINCE}&until={UNTIL}&per_page=100')
for c in d:
    m = c['commit']['message']
    if 'GHSA' in m or 'CVE' in m:
        print('--', c['sha'][:10], c['commit']['author']['date'], '/', c['commit']['committer']['date'])
        print(m[:1200])

# PR states
print('\n#### PR states')
for rp, nums in [('ros2/ros2cli', [1248]), ('ros2/rosidl_buffer_backends', [23]),
                 ('ros-navigation/navigation2', [6966]), ('ros2/rclcpp', [3479]),
                 ('gazebosim/gz-sim', [4352]), ('gazebosim/design', [12]),
                 ('ros-controls/ros2_control', [3899, 3879])]:
    for n in nums:
        p = get(f'https://api.github.com/repos/{rp}/pulls/{n}')
        if '__err' in p:
            print(rp, n, 'ERR', p['__err']); continue
        print(f'{rp}#{n} state={p["state"]} merged={p.get("merged_at")} | {p["title"][:110]}')
