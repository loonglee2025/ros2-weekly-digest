#!/usr/bin/python3
import json,re
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
d=json.load(open(f'{D}/commits_all.json'))
for it in d['ros/rosdistro']:
    m=it['commit']['message']
    if re.search(r'Qt5|Qt6|Kilted|kilted', m, re.I):
        print(f"\n=== {it['sha'][:7]} {it['commit']['comitter']['date'][:10] if False else it['commit']['committer']['date'][:10]} ===\n{m[:900]}")
