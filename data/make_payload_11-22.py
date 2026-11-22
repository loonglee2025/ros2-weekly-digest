#!/usr/bin/env python3
import os

src = os.path.expanduser("~/ros2-weekly-digest/reports/2026-11-22-weekly.md")
dst = os.path.expanduser("~/ros2-weekly-digest/reports/_payload_2026-11-22.md")
lines = open(src, encoding="utf-8").read().split("\n")
assert lines[0].startswith("# "), lines[0]
lines[0] = "# ROS2 Weekly Digest - 2026-11-22"
open(dst, "w", encoding="utf-8").write("\n".join(lines))
print("payload bytes", os.path.getsize(dst))
print("first line:", lines[0])
