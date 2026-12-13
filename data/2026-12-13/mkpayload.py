import re
src = '/home/hermes/ros2-weekly-digest/reports/2026-12-13-weekly.md'
t = open(src, encoding='utf-8').read()
lines = t.split('\n')
assert lines[0].startswith('# ')
lines[0] = '# ROS2 Weekly Digest - 2026-12-13'
out = '/home/hermes/ros2-weekly-digest/reports/.lark_payload_2026-12-13.md'
open(out, 'w', encoding='utf-8').write('\n'.join(lines))
print(out, len('\n'.join(lines)))
