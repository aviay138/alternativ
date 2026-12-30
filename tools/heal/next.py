#!/usr/bin/env python3
"""הנושאים הבאים לכתיבה: מהאזורים שבהם יש הכי מעט.  python3 tools/heal/next.py 3"""
import os,re,sys
H=os.path.dirname(os.path.abspath(__file__));n=int(sys.argv[1]) if len(sys.argv)>1 else 3
have={f[:-4] for f in os.listdir(H+'/t')};L={}
for l in open(H+'/QUEUE.txt',encoding='utf8'):
    m=re.match(r'\[(\w+)\] (.*)',l)
    if m:L[m[1]]=[x.strip().split('=') for x in m[2].split(';') if x.strip()]
cnt={a:sum(x[0] in have for x in v) for a,v in L.items()}
for _ in range(n):
    c=[a for a in L if any(x[0] not in have for x in L[a])]
    if not c:print('התור נגמר');break
    a=min(c,key=lambda a:cnt[a]);x=next(x for x in L[a] if x[0] not in have);have.add(x[0]);cnt[a]+=1;print(x[0],'|',x[1],'|',a)
