# depth1.src + depth2.src -> site/depth.js : מדריכים לעומק. @id|ציור|שם|name ; i פתיח ; k מילות חיפוש ; # פרק ; p פסקה ; = קבוצת פריטים
# *ציור(@=תצלום) דרגה קישור| שם | טקסט || name | text ; d מתי לרופא ; g קישורים ; s מקורות. עברית || English
import json,re,os
HE=re.compile('[א-ת]')
def build(pair):
    D={};S={};c=None;src=False;err=[]
    V={x[:-5] for x in os.listdir('../site/art/v')}|{x[:-5] for x in os.listdir('../site/art/i')}
    def two(r,n):
        q=[x.strip() for x in r.split(' || ')]
        if len(q)!=2 or not HE.search(q[0]) and not re.match('CBT|L-',q[0]) and q[0]!='B6' and '.' not in q[0] or HE.search(q[1]):err.append((n,'תרגום',r[:60]));return r
        return pair(*q)
    for f in('depth1.src','depth2.src','depth3.src','depth4.src','depth5.src'):
        for n,l in enumerate(open(f,encoding='utf8'),1):
            l=l.rstrip('\n');n=(f,n)
            if not l:continue
            if l=='%SRC':src=True;continue
            if l=='%':src=False;continue
            if src:p=l.split(' | ');assert len(p)==4,n;S[p[0]]=[pair(p[1],p[2]),p[3]];continue
            assert '—' not in l,n
            if l[0]=='@':
                p=l[1:].split('|');c=dict(n=pair(p[2],p[3]),ic=p[1],b=[],d=[]);c.update({'gr':p[4]} if len(p)>4 else {});D[p[0]]=c;continue
            r=l[2:] if l[0]!='*' else l[1:]
            if l[0]=='i':c['i']=two(r,n)
            elif l[0]=='k':c['k']=two(r,n)
            elif l[0]in'#=':
                a,b=r.split(' | ');c['b'].append([pair(a,b),0 if l[0]=='#' else 1,[]])
            elif l[0]=='p':c['b'][-1][2].append(two(r,n))
            elif l[0]=='*':
                h,r=r.split('| ',1);v,lv,lk=h.split();q=r.split(' || ')
                if len(q)!=2:err.append((n,'||'));continue
                a,b=([x.strip() for x in y.split(' | ',1)] for y in q)
                if len(a)!=2 or len(b)!=2:err.append((n,'|'));continue
                if v[0]!='@' and v not in V:err.append((n,'ציור',v))
                if HE.search(b[0]+b[1]):err.append((n,'עברית באנגלית'))
                c['b'][-1][2].append([v,lv if lv in'pnm' else int(lv),'' if lk=='-' else lk,pair(a[0],b[0]) if HE.search(a[0]) else a[0],pair(a[1],b[1])])
            elif l[0]=='d':c['d'].append(two(r,n))
            elif l[0]=='g':c['g']=r.split()
            elif l[0]=='s':c['s']=['dp_'+x for x in r.split()];assert all(x in S for x in r.split()),n
            else:err.append((n,l[:40]))
    if err:print('ERR',*err,sep='\n');raise SystemExit(1)
    J=lambda x:json.dumps(x,ensure_ascii=False)
    open('../site/depth.js','w',encoding='utf8').write("// מדריכים לעומק. נבנה מ־i18n/depth1.src עד depth5.src בעזרת depth.py\nObject.assign(SRC,"+J({'dp_'+k:v for k,v in S.items()})+");\nconst DP={\n"+",\n".join(f'{k}:{J(v)}' for k,v in D.items())+"\n};\n");print(len(D),'guides',sum(len(b[2]) for x in D.values() for b in x['b'] if b[1]),'items')
