import json,re,sys
J=lambda x:json.dumps(x,ensure_ascii=False)
seg=json.load(open('seg.json'));T={}
for f in 'abc':
    for l in open(f+'.tsv',encoding='utf8'):
        i,_,t=l.rstrip('\n').partition('\t');T[seg[int(i)][0]]=t.strip()
def pair(h,e):
    h,e=h.strip(),e.strip();assert h not in T or T[h]==e or True
    if h in T and T[h]!=e and re.search('[א-ת]',h):print('dup',h,'|',T[h],'|',e)
    if re.search('[א-ת]',h):T.setdefault(h,e)
    return h
for l in open('extra.src',encoding='utf8'):
    if l.strip():p=l.rstrip('\n').split(' | ');pair(*(p if len(p)==2 else (' | '.join(p[:2]),' | '.join(p[2:]))))
S=[];mode=None;SR={};WHO={};N={'BABY':{},'CHILD':{}};cur=None
for n,l in enumerate(open('ages.src',encoding='utf8'),1):
    l=l.rstrip('\n')
    if not l.strip():continue
    try:
        if l[0]=='%':mode=l[1:];continue
        p=[x.strip() for x in re.split(r' \| ?',l)]
        if mode=='SRC':SR[p[0]]=[pair(p[1],p[2]),p[3]];continue
        if mode=='WHO':
            WHO[p[0]]={'n':pair(p[1],p[2]),'t':pair(p[3],p[4]) if p[3]!='-' else ''};continue
        if mode:N[mode][p[0]]=pair(p[1],p[2]);continue
        if l[0]=='@':cur={'id':p[0][1:],'n':pair(p[1],p[2]),'age':pair(p[3],p[4]),'now':[],'help':[],'no':[],'dr':[]};S.append(cur);continue
        k,_,r=l.partition(':');q=[x.strip() for x in r.split(' | ')]
        if k in('i','food','move','soul','trad'):cur[k]=pair(*q)
        elif k in('now','no','dr'):cur[k].append(pair(*q))
        elif k=='help':
            cur['help'].append([pair(q[0],q[1]),int(q[2]),pair(q[3],q[4])]+q[5:6])
        elif k in('src','links'):cur[k]=r.split()
        elif k=='who':cur['who']=r.strip()
        else:raise 0
    except Exception as e:sys.exit(f'line {n}: {l[:80]} {e!r}')
o="// מעגל החיים: שלבים, התאמה לגיל, והערות לתינוקות ולילדים. כל משפט כאן צריך שורה גם ב־en.js\nObject.assign(SRC,"+J(SR)+");\nconst STAGES=[\n"+",\n".join(J(x) for x in S)+"\n];\nconst WHO="+J(WHO)+";\nconst BABYN="+J(N['BABY'])+";\nconst CHILDN="+J(N['CHILD'])+";\n"
open('../site/ages.js','w',encoding='utf8').write(o)
R={'PEOPLE':[],'PLANT':[],'WAYS':[],'RESPECT':[],'TR':{}};RS={}
for n,l in enumerate(open('roots.src',encoding='utf8'),1):
    l=l.rstrip('\n')
    if not l:continue
    if l[0]=='%':m=l[1:];continue
    p=[x.strip() for x in l.split(' | ')]
    try:
        if m=='PEOPLE':assert len(p)==6;R[m].append([pair(p[0],p[1]),pair(p[2],p[3]),pair(p[4],p[5])])
        elif m=='PLANT':assert len(p)in(10,11);R[m].append([pair(p[0],p[1]),p[2],pair(p[3],p[4]),pair(p[5],p[6]),int(p[7]),pair(p[8],p[9])]+p[10:])
        elif m=='WAYS':assert len(p)==8;R[m].append([pair(p[i],p[i+1]) for i in(0,2,4,6)])
        elif m=='RESPECT':assert len(p)==2;R[m].append(pair(*p))
        elif m=='TR':assert len(p)==5;R[m][p[0]]=[pair(p[1],p[2]),pair(p[3],p[4])]
        elif m=='SRC':RS[p[0]]=[pair(p[1],p[2]),p[3]]
    except Exception as e:sys.exit(f'roots {n}: {len(p)} {l[:70]} {e!r}')
o2="// מסורות של עמי אמריקה. כל משפט כאן צריך שורה גם ב־en.js\nObject.assign(SRC,"+J(RS)+");\nconst ROOTS="+J(R).replace('], [','],\n[')+";\nfor(const c of C)if(ROOTS.TR[c.id])c.tr.push(ROOTS.TR[c.id]);\n"
open('../site/roots.js','w',encoding='utf8').write(o2)
import more as M
def W(x):
    if isinstance(x,tuple) and len(x)==2 and all(isinstance(y,str) for y in x) and re.search('[א-ת]',x[0]) :return pair(*x)
    if isinstance(x,(tuple,list)):return [W(y) for y in x]
    if isinstance(x,dict):return {k:W(v) for k,v in x.items()}
    return x
D=[[d[0],pair(d[1],d[2]),pair(d[3],d[4]),d[5],d[6],'d',pair(d[7],d[8]),d[9]] for d in M.DANCE]
o3="// מכינים בבית, קקאו, ריקוד, ומה קורה אם לא עושים כלום. כל משפט כאן צריך שורה גם ב־en.js\nObject.assign(SRC,"+J({k:[pair(*v[0]),v[1]] for k,v in M.SRC2.items()})+");\nconst MAKE="+J(W(M.MAKE)).replace('], ["','],\n["')+";\nconst MRULES="+J(W(M.RULES5))+";\nconst CACAO="+J(W(M.CACAO))+";\nconst DTIPS="+J(W(M.DTIPS))+";\nconst NAT="+J(W(M.NAT))+";\nconst MEALS="+J([[W(y) if isinstance(y,(tuple,list)) and i!=8 else y for i,y in enumerate(m)] for m in M.MEALS]).replace('], ["','],\n["')+";\nconst GUIDE="+J({k:{a:[[pair(*t),pair(*x)] for t,x in l] for a,l in v.items()} for k,v in M.GUIDE.items()})+";\nconst WHATIS="+J(W(M.WHAT))+";\nconst GAPS="+J(W(M.GAPS))+";\nKINDS.d='אקסטטיק דאנס, מרחבי ריקוד';\nPLACES.push(..."+J(D)+".map(([id,n,c,y,x,k,d,u])=>({id,n,c,y,x,k,d,u})));\n"
open('../site/more.js','w',encoding='utf8').write(o3)
import deeper;KN=set(re.findall(r'["\'\s{,](\w+)"?: *\[',open('../site/data.js',encoding='utf8').read()+open('../site/deep.js',encoding='utf8').read()+o+o2+o3));deeper.build(pair,KN)
import herbs2;herbs2.build(pair)
import hd;hd.build(pair)
import food;food.build(pair)
import depth;depth.build(pair)
app=open('../site/app.js',encoding='utf8').read();miss=set()
for m in re.finditer(r'T\(("(?:[^"\\]|\\.)*")\)',app):
    s=json.loads(m[1]);
    if s not in T:miss.add(s)
life=open('../site/life.js',encoding='utf8').read();life=life[life.index('const NEWS'):]
for a in re.findall(r"\['[\d.]+', '((?:[^'\\]|\\.)*)'\]",life):
    if a not in T:miss.add(a)
for a in re.findall(r'>([^<>]*[א-ת][^<>]*)<',open('../site/index.html',encoding='utf8').read().split('<body>')[1]):
    if a.strip() not in T:miss.add('html '+a.strip())
print('MISSING',miss)
en="// תרגום לאנגלית: המשפט בעברית בדיוק כמו באתר, ואחריו האנגלית. מה שחסר כאן מוצג בעברית.\nconst TR_EN={\n"+",\n".join(J(h)+':'+J(e) for h,e in T.items())+"\n};\n"
open('../site/en.js','w',encoding='utf8').write(en);print(len(S),'stages',len(T),'strings',len(en),len(o))
