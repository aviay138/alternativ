# נקודות לחיצה נוספות, רצפים ולימוד: pts2.src + pts2.json (מיקומים מהמודל) -> site/points2.js, ותוספת ל־en.js
# להוספת נקודה: גוש ב־pts2.src, ומיקום ב־pts2.json: R[id]=[תמונה,[[x%,y%]..],[[x,y,z]..]], D[תמונה]=כיוון המבט
import json,re,os
H=os.path.dirname(os.path.abspath(__file__));S='/home/claude/site/';J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
Z=json.load(open(H+'/pts2.json'));R,D=Z['R'],Z['D'];EN={}
def pair(h,e):
    h,e=h.strip(),e.strip();assert EN.get(h,e)==e,('שני תרגומים',h);assert re.search('[א-ת]',h) and not re.search('[א-ת]',e),(h,e);EN[h]=e;return h
P={};PTX={};BK={};BE={};HOOK={};SEQ=[];SRC={};ROW=[];ZN=dict(YT='face',TY='face',LI20='face',GB20='neck',GB21='neck',PC6='arm',HT7='arm',LI4='hand',ST36='leg',SP6='leg',BL57='leg',LR3='foot',KI1='foot')
ZF=dict(BL2='face',GB14='face',ST2='face',chest='torso',belly='torso',back='torso',head='ear');c=mode=None
for n,l in enumerate(open(H+'/pts2.src',encoding='utf8'),1):
    l=l.strip()
    if not l:continue
    if l[0]=='%':mode=l[1:];continue
    q=[x.strip() for x in l.rstrip(' |').split(' | ')]
    if mode=='HOOK':HOOK[q[0]]=pair(q[1],q[2])
    elif mode=='SEQ':assert len(q)==7,(n,len(q));SEQ.append({'id':q[0],'n':pair(q[1],q[2]),'c':q[3],'p':q[4].split(),'t':pair(q[5],q[6])})
    elif mode=='SRC':SRC[q[0]]=[pair(q[1],q[2]),q[3]]
    elif l[0]=='@':
        i=q[0][1:].strip();c={'id':i,'f':[],'s':''};mer=(q+[''])[5].strip(' |');ZN[i]=ZF.get(i) or ZF.get(q[4],q[4]);P[i]={'n':pair(q[1],q[2]) if i!='XY' else pair(q[1],'Knee eyes'),'z':q[3],'f':[]};c['m']=mer
    else:
        k,_,r=l.partition(':');r=r.strip();i=c['id']
        if k in 'wumhtkag':
            a,b=re.split(r' \| ',r) if r.count(' | ')==1 else 1/0;c[k]=(a,b)
            if k=='w':P[i]['where']=pair(a,b)
            elif k=='u':P[i]['use']=pair(a,b)
            elif k=='k':HOOK[i]=pair(a,b)
            elif k in 'mht':PTX.setdefault(i,['','','',c['m']])['mht'.index(k)]=pair(a,b)
            else:BK.setdefault(i,[]).append([k,a]);BE.setdefault(i,[]).append([k,b]);assert re.search('[א-ת]',a) and not re.search('[א-ת]',b)
        elif k=='c':c['c']=r.split()
        elif k=='f':P[i]['f']=r.split()
        elif k=='s':P[i]['src']=r
        P[i]['_c']=c.get('c',[])
for i,p in P.items():
    assert all(p.get(k) for k in('where','use')) and all(PTX[i][:3]) and len(BK[i])==2 and i in HOOK and i in R,i
    for x in p.pop('_c'):ROW.append([x,['p',i,PTX[i][1],2 if p.get('src') else 1]+([p['src']] if p.get('src') else [])])
    if not p['f']:p['f']=[]
# תמונת הגוף הקטנה: התאמה לינארית מהנקודות הקיימות
import numpy as np
old=json.loads(re.search(r'const PROJ=(\{.*\});',open(S+'points.js',encoding='utf8').read())[1]);b=open(S+'body3d.js').read();p3=json.loads(b[b.index('{'):b.rindex('}')+1])['pts']
fit={}
for s in('front','back'):
    ks=[k for k in p3 if k in old['loc'][s]];X=np.array([[*p3[k],1] for k in ks]);Y=np.array([old['loc'][s][k] for k in ks]);fit[s]=np.linalg.lstsq(X,Y,rcond=None)[0];print(s,'שגיאה מרבית %',abs(X@fit[s]-Y).max().round(2))
V={};L={'front':{},'back':{}};T3={};B=['BL57','GB20','GB21']
MID={'GV20','GV14','CV17','CV12','CV6'}
for i in P:
    v,m,q=R[i];d=D.get(v) or {'YT':[0,.05,1],'TY':[.85,.1,.75],'GB20':[.15,.05,-1]}[v];V[i]={'i':v,'m':[[round(a,2) for a in x] for x in m],'g':[]}
    s='back' if d[2]<-.35 and v not in('palm','ulna','ear') else 'front'
    if s=='back':B.append(i)
    L[s][i]=[round(float(a),2) for a in np.array([*q[0],1])@fit[s]]
    q=[x for x in q if x[0]>=0] or q
    T3[i]={'p':q,'d':d,'o':int(i in MID)}
order='face ear neck arm hand torso knee leg foot'.split()
ZNM={'face':('פנים','Face'),'ear':('לסת, אוזן וקודקוד','Jaw, ear and crown'),'neck':('עורף וכתפיים','Nape and shoulders'),'arm':('אמה ומרפק','Forearm and elbow'),'hand':('כף היד','Hand'),'torso':('חזה, בטן וגב','Chest, belly and back'),'knee':('ברך','Knee'),'leg':('שוק','Lower leg'),'foot':('קרסול וכף רגל','Ankle and foot')}
ZONES=[[z,pair(*ZNM[z]),[k for k in [*ZN] if ZN[k]==z]] for z in order];allp={k for z in ZONES for k in z[2]};assert allp==set(HOOK),(allp^set(HOOK));assert len(allp)==13+len(P)
for s in SEQ:assert set(s['p'])<=allp,s
o=f'''// נוצר ב־tools/pts2.py מתוך pts2.src. נקודות נוספות, משפטי זיכרון, רצפים ואזורי לימוד
Object.assign(SRC,{J(SRC)});
Object.assign(POINTS,{J(P)});
Object.assign(PTX,{J(PTX)});
Object.assign(PROJ.v,{J(V)});Object.assign(PROJ.loc.front,{J(L['front'])});Object.assign(PROJ.loc.back,{J(L['back'])});PROJ.back={J(B)};
const PTS3={J(T3)};
const HOOK={J(HOOK)};
const PZONE={J(ZONES)};
const SEQ={J(SEQ)};
for(const [c,r] of {J(ROW)})C.find(x=>x.id===c).r.push(r);
Object.assign(BOOK,{J({'p-'+k:v for k,v in BK.items()})});
'''
open(S+'points2.js','w',encoding='utf8').write(o)
for l in open(H+'/pts2-ui.src',encoding='utf8'):
    if l.strip():pair(*l.rstrip('\n').split(' | '))
def app(f,t):
    s=open(S+f,encoding='utf8').read().split('\n// pts2\n')[0].rstrip('\n');open(S+f,'w',encoding='utf8').write(s+'\n// pts2\n'+t+'\n')
en=open(S+'en.js',encoding='utf8').read().split('\n// pts2\n')[0]
for h,e in list(EN.items()):
    m=re.search(re.escape(J(h))+r':("(?:[^"\\]|\\.)*")',en)
    if m:
        if json.loads(m[1])!=e:print('כבר מתורגם אחרת:',h,'|',json.loads(m[1]),'|',e)
        del EN[h]
app('en.js','Object.assign(TR_EN,'+J(EN)+');');app('book-en.js','Object.assign(BOOK_EN,'+J({'p-'+k:v for k,v in BE.items()})+');')
a=open(S+'app.js',encoding='utf8').read();alle=open(S+'en.js',encoding='utf8').read()
print('חסר תרגום:',[m for m in {json.loads(x) for x in re.findall(r'\bT\(("(?:[^"\\]|\\.)*")\)',a)} if J(m)+':' not in alle and re.search('[א-ת]',m)])
print(len(P),'נקודות חדשות,',len(allp),'בסך הכול,',len(SEQ),'רצפים')
