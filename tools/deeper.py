# צמחים, שיטות, נקודות, לשון ודושות -> site/deeper.js. נקרא מ־build2.py
import re,json
J=lambda x:json.dumps(x,ensure_ascii=False)
def build(pair,known):
    L=lambda f:[l.rstrip('\n') for l in open(f,encoding='utf8') if l.strip()]
    S=lambda s:[x.strip() for x in s.split(' | ')]
    SRC={k:[pair(h,e),u] for k,h,e,u in map(S,L('srcs.src'))}
    H={};c=None
    for l in L('herbs.src'):
        if l[0]=='@':c=H[l[1:].strip()]={'g':[],'alt':[],'src':[]};continue
        k,_,r=l.partition(':');q=S(r.strip())
        if k=='g':c['g'].append([pair(q[0],q[1]),int(q[2])])
        elif k=='alt':c['alt'].append(pair(*q))
        elif k=='src':c['src']=r.split()
        else:c[k]=pair(*q)
    W={};c=None
    for l in L('ways.src'):
        if l[0]=='@':c=W[l[1:].strip()]={'s':[],'go':[],'src':[]};continue
        if l[:2]=='# ':c['s'].append([pair(*S(l[2:])),[],[]]);continue
        if l[:2]=='- ':c['s'][-1][1].append(pair(*S(l[2:])));continue
        if l[:2]=='* ':q=S(l[2:]);c['s'][-1][2].append([pair(q[0],q[1]) if len(q)==3 else q[0],q[-1]]);continue
        k,_,r=l.partition(':');q=S(r.strip())
        if k in('go','src'):c[k]=r.split()
        elif k=='l':c['l']='m' if r.strip()=='m' else int(r)
        else:c[k]=pair(*q) if len(q)==2 else q[0]
    P={}
    for l in L('pts.src'):
        q=S(l);P[q[0]]=[pair(q[1],q[2]),pair(q[3],q[4]),pair(q[5],q[6]),q[7]]
    T={'g':[],'flag':[]};m=None
    for l in L('tongue.src'):
        if l[0]=='%':
            q=S(l[1:]);m=q[0]
            if m!='flag':T['g'].append([m,pair(q[1],q[2]),[]])
            continue
        q=S(l)
        if m=='flag':T['flag'].append([q[0],pair(q[1],q[2]),pair(q[3],q[4]),int(q[5])])
        else:
            assert len(q)==12,(len(q),l[:50]);T['g'][-1][2].append([q[0]]+[pair(q[i],q[i+1]) for i in(1,3,5,7,9)]+[q[11].split()])
    D=[[pair(q[i],q[i+1]) for i in(0,2,4,6)] for q in map(S,L('dosha.src'))]
    for x in [*H.values(),*W.values()]:
        for k in x['src']:assert k in SRC or k in known,k
    o="// הרחבות: עמוד לכל צמח, שיטות טיפול, נקודות, לשון ודושות. נבנה מ־i18n/*.src, כל משפט צריך שורה גם ב־en.js\nObject.assign(SRC,"+J(SRC)+");\nconst HX={\n"+",\n".join(f'{k}:{J(v)}' for k,v in H.items())+"\n};\nconst WAYS={\n"+",\n".join(f'{k}:{J(v)}' for k,v in W.items())+"\n};\nconst PTX="+J(P)+";\nconst TONGUE="+J(T)+";\nconst DOSHA="+J(D)+";\n"
    open('../site/deeper.js','w',encoding='utf8').write(o);print(len(H),'herbs',len(W),'ways',len(o))
