#!/usr/bin/env python3
import json, subprocess

DOC_ID = "VFoQderzFoWNZOxCxmsjsreXphh"
URL = "https://wjpdq899i0ok.jp.larksuite.com/docx/VFoQderzFoWNZOxCxmsjsreXphh"

r = subprocess.run(
    ["lark-cli", "drive", "permission.public", "patch",
     "--params", json.dumps({"token": DOC_ID, "type": "docx"}),
     "--data", json.dumps({"link_share_entity": "tenant_readable"}),
     "--yes"],
    capture_output=True, text=True, timeout=180)
print("PERM RC:", r.returncode)
print(r.stdout[-1500:])
print("ERR:", r.stderr[-800:])

r2 = subprocess.run(
    ["lark-cli", "docs", "+fetch", "--api-version", "v2", "--doc", URL,
     "--keyword", "ROS2 Weekly Digest - 2026-11-15"],
    capture_output=True, text=True, timeout=300)
print("\nFETCH RC:", r2.returncode)
out = r2.stdout
print("fetch bytes:", len(out))
import re
m = re.search(r"<title>(.*?)</title>", out, re.S)
print("TITLE:", m.group(1) if m else "NOT FOUND")
for kw in ["总判断", "本周关键信号", "ros2ebpf", "参考链接", "[62]"]:
    print(f"contains {kw}:", kw in out)
print(out[:600])
