# הטקסטים של tools/world לתחושות -> site/wm.js
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/world')
import parse as P
W=P.load();J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
d=open('/home/claude/site/data.js',encoding='utf8').read();ids=re.findall(r"\{ id: '(\w+)', a: '",d);o={}
for i in ids:
    if i not in W:print('חסר',i);continue
    c=W[i];o[i]=[{**{k:c[k][L] for k in('zs','zw','zt','zf','zr','iw')},'zp':c['zp'][L],'ow':[[q[L],q[2+L]] for q in c['ow']],'src':[[P.S[s][L],P.S[s][2]] for s in c['src']]} for L in(0,1)]
pts=set(re.findall(r'"?(\w+)"?: ?\{',d))|set(re.findall(r'"(\w+)":\{"n"',open('/home/claude/site/points2.js',encoding='utf8').read()))
bad={p for c in W.values() for L in(0,1) for x in c['zp'][L] for p in re.findall(r'\b[A-Z]{2}\d+\b',x[2]) if p not in pts};assert not bad,bad
open('/home/claude/site/wm.js','w',encoding='utf8').write('// נוצר ב־tools/wm.py מתוך tools/world/*.src: הרפואה הסינית, איורוודה ועוד, לכל תחושה, [עברית, אנגלית]\nconst WMU='+J({k:v for k,v in P.U.items()})+',WMN='+J([P.NT,P.NA])+';\nconst WORLDMED='+J(o)+';\n')
print(len(o),'תחושות,',len(W),'בסך הכול,',sum(len(json.dumps(c,ensure_ascii=False)) for c in W.values()))
