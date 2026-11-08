#!/usr/bin/env python3
import os

src = os.path.expanduser("~/ros2-weekly-digest/reports/2026-11-08-weekly.md")
dst = os.path.expanduser("~/ros2-weekly-digest/reports/_payload_2026-11-08.md")
with open(src) as f:
    lines = f.read().split("\n")
assert lines[0].startswith("# "), lines[0]
lines[0] = "# ROS2 Weekly Digest - 2026-11-08"
with open(dst, "w") as f:
    f.write("\n".join(lines))
print("wrote", dst, os.path.getsize(dst))
print(lines[0])
