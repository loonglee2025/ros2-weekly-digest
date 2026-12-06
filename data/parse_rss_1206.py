#!/usr/bin/python3
import re, html, email.utils, datetime
p='/home/hermes/ros2-weekly-digest/data/2026-12-06/latest_rss.xml'
raw=open(p,encoding='utf-8',errors='replace').read()
items=re.findall(r'<item>(.*?)</item>', raw, re.S)
print("items:", len(items))
rows=[]
for it in items:
    def g(tag):
        m=re.search(r'<%s[^>]*>(.*?)</%s>'%(tag,tag), it, re.S)
        return html.unescape(m.group(1).strip()) if m else ''
    title=g('title'); link=g('link'); pub=g('pubDate'); cat=g('category')
    creator=re.search(r'<dc:creator>(.*?)</dc:creator>', it, re.S)
    try:
        dt=email.utils.parsedate_to_datetime(pub).astimezone(datetime.timezone(datetime.timedelta(hours=8)))
    except Exception:
        dt=None
    rows.append((dt,title,link,cat,creator.group(1) if creator else ''))
rows.sort(key=lambda r:(r[0] or datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)))
for dt,title,link,cat,creator in rows:
    ds = dt.strftime('%m-%d %H:%M') if dt else '??'
    print(f"{ds} | {cat:22} | {title} | {link}")
