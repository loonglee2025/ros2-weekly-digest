import json, os, re, subprocess, sys, urllib.request

TOK = subprocess.run("grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' ~/.hermes/.env | head -1 | cut -d= -f2",
                     shell=True, capture_output=True, text=True).stdout.strip()
print('token len', len(TOK))
H = {'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes'}

SINCE = '2026-12-07T00:00:00Z'
UNTIL = '2026-12-14T00:00:00Z'
repos = ['ros2/rclcpp', 'ros2/rclpy', 'ros2/rosbag2', 'ros2/rmw', 'ros2/ros2cli', 'ros2/launch',
         'ros2/rosidl', 'ros2/rcl', 'ros2/ros2', 'ros2/geometry2', 'ros2/ros2_documentation',
         'ros-navigation/navigation2', 'moveit/moveit2', 'ros-controls/ros2_control',
         'gazebosim/gz-sim', 'eProsima/Fast-DDS', 'ros/rosdistro']

def get(url):
    req = urllib.request.Request(url, headers=H)
    r = urllib.request.urlopen(req, timeout=40)
    return json.loads(r.read().decode()), r.headers.get('X-RateLimit-Remaining')

out = {}
for rp in repos:
    allc = []
    page = 1
    while True:
        url = f'https://api.github.com/repos/{rp}/commits?since={SINCE}&until={UNTIL}&per_page=100&page={page}'
        try:
            data, rem = get(url)
        except Exception as e:
            print('ERR', rp, e); break
        if not isinstance(data, list):
            print('BAD', rp, str(data)[:200]); break
        allc += data
        if len(data) < 100:
            break
        page += 1
        if page > 4:
            break
    out[rp] = [{'sha': c['sha'][:8],
                'msg': c['commit']['message'],
                'author_date': c['commit']['author']['date'],
                'committer_date': c['commit']['committer']['date'],
                'author': (c.get('author') or {}).get('login', c['commit']['author']['name'])} for c in allc]
    print(f'{rp}: {len(allc)} commits  remaining={rem}')

json.dump(out, open('commits.json', 'w'), indent=1)
