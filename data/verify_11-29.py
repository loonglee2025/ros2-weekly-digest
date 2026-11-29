#!/usr/bin/env python3
import re, os

xml = open("/tmp/fetch_1129.txt", encoding="utf-8").read()
src = open(os.path.expanduser("~/ros2-weekly-digest/reports/_payload_2026-11-29.md"), encoding="utf-8").read()

print("tables:", xml.count("<table"), "src tables:", len(re.findall(r"^\|.*\|$", src, re.M)))
print("h2:", xml.count("<h2"), "src h2:", len(re.findall(r"^## ", src, re.M)))
print("h3:", xml.count("<h3"), "src h3:", len(re.findall(r"^### ", src, re.M)))
print("ol:", xml.count("<ol"), "src ol:", len(re.findall(r"^\d\. ", src, re.M)))

def norm(s):
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", "", s)

body = norm(xml)
heads = re.findall(r"^## (.+)$", src, re.M)
missing = [h for h in heads if norm(h) not in body]
print("missing h2:", missing)

# spot probes copied from source (structural)
probes = ["本周主线是「清偿」。", "0.14 ms", "1800 余个包", "ros-rolling-desktop", "23 个 GHSA", "EventsCBGExecutor"]
for p in probes:
    print("probe", p, "->", norm(p) in body)
print("body chars (nows):", len(body), "src chars (nows):", len(norm(src)))
