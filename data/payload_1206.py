#!/usr/bin/python3
src='/home/hermes/ros2-weekly-digest/reports/2026-12-06-weekly.md'
dst='/home/hermes/ros2-weekly-digest/reports/_payload_1206.md'
txt=open(src,encoding='utf-8').read()
lines=txt.split('\n')
assert lines[0].startswith('# ')
lines[0]='# ROS2 Weekly Digest - 2026-12-06'
lines.insert(1,'')
lines.insert(2,'*覆盖 2026-11-30 至 2026-12-06*')
open(dst,'w',encoding='utf-8').write('\n'.join(lines))
print("payload written:", dst, len('\n'.join(lines)))
print('\n'.join(lines[:5]))
