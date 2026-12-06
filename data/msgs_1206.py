#!/usr/bin/python3
import json
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
d=json.load(open(f'{D}/commits_all.json'))
want=['Use Qt6 packages on Ubuntu Resolute','Revert rolling releases bloomed with Qt5','Revert lyrical releases bloomed with Qt5',
      'Add test to catch Lyrical/Rolling blooms','Mark Kilted Kaiju as End-of-Life','Revert "jsk_3rdparty',
      'Fix lookup/insert race','prune expired callback groups','Re-sort the TimersManager','halt safety',
      'Load storage plugins','Always end the zstd frame','Use-count the accelerated','Increase default size of shared-memory',
      'Add string_view','accumulate errors','Align AGENTS.md','Fix deadlock updating attributes','add doctest','Keep null rosdep rules']
seen=set()
for repo, items in d.items():
    for it in items:
        m=it['commit']['message']
        head=m.split('\n')[0]
        for w in want:
            if w in head and (repo,w) not in seen:
                seen.add((repo,w))
                print(f"\n=== {repo} {it['sha'][:7]} ===\n{m[:1100]}")
