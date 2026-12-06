#!/usr/bin/python3
import subprocess
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
urls={
 'agents_md':'https://raw.githubusercontent.com/ros-controls/ros2_control/master/AGENTS.md',
 'ctrl_chg':'https://raw.githubusercontent.com/ros-controls/ros2_controllers/master/ros2_controllers/doc/..%2FCHANGELOG.rst',
}
def get(name,url,out):
    p=subprocess.run(['curl','-sSL','-m','40','-A','Mozilla/5.0','-w','\n@@%{http_code}',url],capture_output=True,text=True)
    body,_,code=p.stdout.rpartition('\n@@')
    print(f"\n===== {name} http={code} len={len(body)}")
    print(body[:2500])

get('AGENTS.md','https://raw.githubusercontent.com/ros-controls/ros2_control/master/AGENTS.md','')
get('ros2_controllers CHANGELOG','https://raw.githubusercontent.com/ros-controls/ros2_controllers/master/ros2_controllers/CHANGELOG.rst','')
get('rclcpp CHANGELOG','https://raw.githubusercontent.com/ros2/rclcpp/rolling/rclcpp/CHANGELOG.rst','')
