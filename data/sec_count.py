#!/usr/bin/python3
import re,sys
p=sys.argv[1]
txt=open(p,encoding='utf-8').read()
body=txt.split('## 参考链接')[0]
parts=re.split(r'(?m)^(#{2,3} .*)$', body)
def cnt(s):
    return len(re.findall(r'[\u4e00-\u9fff]', s))
print(f"TOTAL body hanzi: {cnt(body)}")
print(f"  head+{'':0}")
cur='(head)'
acc={}
acc[cur]=cnt(parts[0])
for i in range(1,len(parts),2):
    title=parts[i].strip()
    acc[title]=cnt(parts[i+1]) if i+1<len(parts) else 0
for k,v in sorted(acc.items(), key=lambda x:-x[1]):
    print(f"{v:5}  {k}")
