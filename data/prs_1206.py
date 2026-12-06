#!/usr/bin/python3
import json, subprocess, re, html, email.utils, datetime, os
D='/home/hermes/ros2-weekly-digest/data/2026-12-06'
# 1) rss page 1
f=f'{D}/latest_rss_p1.xml'
if not os.path.exists(f):
    subprocess.run(['curl','-sS','-m','45','-A','Mozilla/5.0','-o',f,
                    'https://discourse.openrobotics.org/latest.rss?page=1'])
raw=open(f,encoding='utf-8',errors='replace').read()
print("page1 size", len(raw))
for it in re.findall(r'<item>(.*?)</item>', raw, re.S):
    def g(t):
        m=re.search(r'<%s[^>]*>(.*?)</%s>'%(t,t), it, re.S); return html.unescape(m.group(1).strip()) if m else ''
    try:
        dt=email.utils.parsedate_to_datetime(g('pubDate')).astimezone(datetime.timezone(datetime.timedelta(hours=8)))
        ds=dt.strftime('%m-%d %H:%M')
    except Exception: ds='?'
    print(f"{ds} | {g('category')[:20]:20} | {g('title')[:90]} | {g('link')}")

# 2) PR bodies
tok=os.environ.get('GITHUB_TOKEN','')
hdr=['-H','Accept: application/vnd.github+json','-H','User-Agent: hermes-cron']
if tok: hdr+=['-H','Authorization: Bearer '+tok]
def gh(url):
    p=subprocess.run(['curl','-sS','-m','40',*hdr,url],capture_output=True,text=True)
    try: return json.loads(p.stdout)
    except Exception: return {'err':p.stdout[:200]}
for repo,num in [('ros2/rclcpp',3437),('ros-controls/ros2_control',3799),('ros-controls/ros2_controllers',2468)]:
    d=gh(f'https://api.github.com/repos/{repo}/pulls/{num}')
    body=(d.get('body') or '')[:1300]
    print(f"\n=== {repo}#{num} [{d.get('state')}] merged={d.get('merged_at')}\nTITLE: {d.get('title')}\n{body}")
