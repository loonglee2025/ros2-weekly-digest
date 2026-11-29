#!/usr/bin/env python3
import os

src = os.path.expanduser("~/ros2-weekly-digest/reports/2026-11-29-weekly.md")
dst = os.path.expanduser("~/ros2-weekly-digest/reports/_payload_2026-11-29.md")
t = open(src, encoding="utf-8").read()
lines = t.split("\n")
assert lines[0].startswith("# "), lines[0]
lines[0] = "# ROS2 Weekly Digest - 2026-11-29"
open(dst, "w", encoding="utf-8").write("\n".join(lines))
print("wrote", dst, os.path.getsize(dst))
print("first line:", lines[0])
