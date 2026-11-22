#!/usr/bin/env python3
import re, sys
p = sys.argv[1]
txt = open(p).read()
body = txt.split("## 参考链接")[0]
parts = re.split(r"(?m)^(##+ .+)$", body)
han = re.compile(r"[\u4e00-\u9fff]")
cur = "(head)"
for i, seg in enumerate(parts):
    if seg.startswith("#"):
        cur = seg.strip()
        continue
    n = len(han.findall(seg))
    if n > 20:
        print(f"{n:5d}  {cur}")
print("TOTAL", len(han.findall(body)))
