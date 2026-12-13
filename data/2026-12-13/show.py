import json
d = json.load(open('commits.json'))
for rp, cs in d.items():
    if rp == 'ros/rosdistro':
        continue
    print('='*8, rp, len(cs))
    for c in cs:
        m = c['msg'].split('\n')[0]
        print(' ', c['committer_date'][:10], c['sha'], '|', m[:140])
