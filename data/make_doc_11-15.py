#!/usr/bin/env python3
import os, re, subprocess, json

REPO = "/home/hermes/ros2-weekly-digest"
SRC = os.path.join(REPO, "reports/2026-11-15-weekly.md")
PAY = "payload-2026-11-15.md"
PAY_PATH = os.path.join(REPO, "reports", PAY)

txt = open(SRC, encoding="utf-8").read()
lines = txt.split("\n")
assert lines[0].startswith("# "), lines[0]
lines[0] = "# ROS2 Weekly Digest - 2026-11-15"
# 在标题后插入时间范围说明
lines.insert(1, "\n> 覆盖时间范围：2026-11-09（周一）至 2026-11-15（周日）｜Mode A 周增量")
open(PAY_PATH, "w", encoding="utf-8").write("\n".join(lines))
print("payload written:", PAY_PATH, os.path.getsize(PAY_PATH), "bytes")

r = subprocess.run(
    ["lark-cli", "docs", "+create", "--api-version", "v2", "--doc-format", "markdown",
     "--content", "@./" + PAY],
    cwd=os.path.join(REPO, "reports"), capture_output=True, text=True, timeout=420)
print("RC:", r.returncode)
print(r.stdout[-4000:])
print("ERR:", r.stderr[-3000:])
