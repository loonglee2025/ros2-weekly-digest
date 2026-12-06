#!/usr/bin/python3
import os, json, subprocess, sys, time
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
os.makedirs(D, exist_ok=True)
SINCE='2026-11-30T00:00:00Z'; UNTIL='2026-12-07T00:00:00Z'

# token
tok=''
try:
    z=open(os.path.expanduser('~/.zshrc'),encoding='utf-8',errors='replace').read()
    import re
    m=re.search(r'GITHUB_TOKEN=([A-Za-z0-9_]+)', z)
    if m: tok=m.group(1)
except Exception: pass
if not tok:
    tok=os.environ.get('GITHUB_TOKEN','')
print("token present:", bool(tok), "len", len(tok))

repos=["ros2/rclcpp","ros2/rclpy","ros2/rosbag2","ros2/rmw","ros2/ros2cli","ros2/launch",
"ros2/rosidl","ros2/rcl","ros2/ros2","ros2/rviz","ros2/geometry2","ros2/rcutils",
"ros2/ros2_documentation","ros2/rmw_zenoh","ros2/rmw_cyclonedds","ros2/rmw_fastrtps",
"ros-navigation/navigation2","moveit/moveit2","ros-controls/ros2_control",
"ros-controls/ros2_controllers","ros-controls/gz_ros2_control","gazebosim/gz-sim",
"gazebosim/gz-physics","eProsima/Fast-DDS","ros/rosdistro",
"micro-ROS/micro_ros_arduino","micro-ROS/micro_ros_msgs","Cyberbotics/webots_ros2"]

hdr=['-H','Accept: application/vnd.github+json','-H','User-Agent: hermes-cron']
if tok: hdr += ['-H','Authorization: Bearer '+tok]

summary={}
for r in repos:
    allitems=[]
    page=1
    while page<=3:
        url=f"https://api.github.com/repos/{r}/commits?since={SINCE}&until={UNTIL}&per_page=100&page={page}"
        p=subprocess.run(['curl','-sS','-m','45','-w','\n@@%{http_code}',*hdr,url],capture_output=True,text=True)
        body,_,code=p.stdout.rpartition('\n@@')
        code=int(code or 0)
        try: data=json.loads(body)
        except Exception as e:
            print(f"!! {r} page{page} http={code} parse-fail {p.stderr[:100]}"); break
        if isinstance(data,dict):
            print(f"!! {r} http={code} {str(data)[:120]}"); break
        allitems+=data
        if len(data)<100: break
        page+=1
    summary[r]=allitems
    print(f"{r:38} {len(allitems):3} http={code}")

json.dump(summary, open(f'{D}/commits_all.json','w'), indent=1)
print("saved", f'{D}/commits_all.json')

# print per-repo titles
for r,items in summary.items():
    if not items: continue
    print(f"\n===== {r} ({len(items)}) =====")
    for it in items:
        c=it['commit']
        msg=c['message'].split('\n')[0]
        aid=c.get('author',{}).get('date','')[:10]
        cid=c.get('committer',{}).get('date','')[:10]
        sha=it['sha'][:7]
        print(f"{cid}|a{aid} {sha} {msg[:110]}")
