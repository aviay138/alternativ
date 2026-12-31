#!/usr/bin/env python3
"""t/*.txt -> /heal/<id>/ , /en/heal/<id>/ , /heal/ , /en/heal/ , topics.js , sitemap.xml , ומספר הגרסה ב־index.html.
מריצים מכל מקום:  python3 tools/heal/build.py      (--check: רק בדיקה, בלי לכתוב)"""
import os,re,sys,json,html,hashlib,datetime
H=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(os.path.dirname(H));BASE='https://alternativ.avihaydigital.com/'
AREAS=dict(head=('ראש ומוח','Head and brain'),face=('עיניים, אוזניים ואף','Eyes, ears and nose'),throat=('פה, שיניים וגרון','Mouth, teeth and throat'),neck=('צוואר, כתפיים וידיים','Neck, shoulders and hands'),chest=('לב, דם וריאות','Heart, blood and lungs'),belly=('בטן ועיכול','Belly and digestion'),back=('גב ועמוד שדרה','Back and spine'),pelvis=('אגן, שתן ופוריות','Pelvis, urine and fertility'),knee=('מפרקים, שרירים ועצמות','Joints, muscles and bones'),legs=('רגליים וכפות רגליים','Legs and feet'),skin=('עור, שיער וציפורניים','Skin, hair and nails'),mind=('נפש','Mind'),whole=('כל הגוף','Whole body'))
CA=dict(headache='head',migraine='head',eyes='face',cold='face',allergy='face',cough='chest',throat='throat',neck='neck',muscles='knee',nausea='belly',bloating='belly',ibs='belly',constipation='belly',heartburn='belly',back='back',period='pelvis',knee='knee',legs='legs',cramps='legs',skin='skin',insomnia='mind',stress='mind',anxiety='mind',lowmood='mind',fatigue='whole',focus='mind')
LV={'3':('מבוסס יחסית','Fairly established'),'2':('מבטיח, לא סגור','Promising, not settled'),'1':('ידע מסורתי','Traditional knowledge'),'p':('מחקר טרם פורסם','Unpublished research'),'0':('עדיף לוותר','Better to skip')}
sys.path.insert(0,os.path.dirname(os.path.dirname(H))+'/tools/world')
from parse import U as WPU
UI=dict(home=('בית','Home'),all=('כל הבעיות','All problems'),now=('מה עושים עכשיו','What to do now'),help=('מה עוזר, וכמה זה בטוח','What helps, and how sure we are'),what=('מה זה','What it is'),trad=('מה עושים בעולם','How the world treats it'),live=('ביום־יום','Day to day'),dr=('מתי לרופא','When to see a doctor'),src=('מקורות','Sources'),near=('עוד באזור הזה','More in this area'),
 china=WPU['china'],india=WPU['india'],world=WPU['world'],
 made=('נכתב בעזרת בינה מלאכותית, מתוך המקורות שלמעלה. לא נבדק על ידי איש מקצוע רפואי. עודכן: ','Written with the help of AI from the sources above. Not reviewed by a medical professional. Updated: '),
 ti=('{}: מה עוזר באמת, טבעי ורפואי, ומתי לרופא','{}: what really helps, natural and medical, and when to see a doctor'),
 lt=('כל הבעיות, לפי אזור בגוף','Every problem, by area of the body'),ld=('בוחרים אזור ומוצאים מה עוזר, מה לא, ומתי הולכים לרופא. נושאים חדשים נוספים כל הזמן.','Choose an area and find what helps, what does not, and when to see a doctor. New topics are added all the time.'))
ICONS={f[:-5] for f in os.listdir(O+'/art/i')}
RT=json.load(open(H+'/routes.json',encoding='utf8'))   # מפתח באתר -> [נתיב, כותרת עברית, כותרת אנגלית]; נכתב ב־publish.py
HEB=re.compile('[א-ת]');err=[]
sys.path.insert(0,O+'/tools/world')
import parse as WP
WM=WP.load()   # הרפואה הסינית ואיורוודה, tools/world/*.src
Q={}
for l in open(H+'/QUEUE.txt',encoding='utf8'):
    m=re.match(r'\[(\w+)\] (.*)',l)
    if m:
        for x in m[2].split(';'):
            if x.strip():Q[x.split('=')[0].strip()]=m[1]
def parse(f):
    i=f[:-4];d={'id':i,'src':[],'he':{},'en':{}};cur=None
    def bad(s):err.append(f'{f}: {s}')
    for n,l in enumerate(open(H+'/t/'+f,encoding='utf8'),1):
        l=l.strip()
        if not l:continue
        if l in('== he','== en'):cur=l[3:];continue
        k,_,v=l.partition(':');v=v.strip()
        if not v:bad(f'שורה {n} בלי תוכן');continue
        if cur is None:
            if k=='src':
                p=[x.strip() for x in v.split(' | ')]
                if len(p)!=3 or not re.match(r'https://[^\s"<>]+$',p[1]) or HEB.search(p[2]):bad(f'מקור לא תקין בשורה {n}')
                else:d['src'].append(p)
            elif k in('date','icon','kind','area'):d[k]=v
            else:bad(f'מפתח לא מוכר בראש הקובץ: {k}')
            continue
        S=d[cur]
        if k in('n','s','i','live'):
            if k in S:bad(f'{cur} {k} פעמיים')
            S[k]=v
        elif k in('what','now','dr'):S.setdefault(k,[]).append(v)
        elif k=='trad':
            p=v.split(' | ')
            if len(p)!=2:bad(f'trad בשורה {n}: צריך מקום | טקסט')
            else:S.setdefault(k,[]).append(p)
        elif k=='help':
            p=[x.strip() for x in v.split(' | ')]
            if len(p) not in(3,4) or p[2] not in LV:bad(f'help בשורה {n}: שם | טקסט | 3/2/1/p/0 | קישור לא חובה')
            else:
                if len(p)==4 and p[3] not in RT and not re.match(r'x-',p[3]):bad(f'קישור לא קיים: {p[3]}')
                S.setdefault(k,[]).append(p)
        else:bad(f'מפתח לא מוכר: {k} (שורה {n})')
    if not re.match(r'[a-z0-9-]+$',i):bad('שם הקובץ: אותיות קטנות באנגלית, ספרות ומקף')
    if not re.match(r'\d{4}-\d\d-\d\d$',d.get('date','')):bad('date חסר')
    if d.get('icon') not in ICONS:bad(f'icon לא קיים: {d.get("icon")}')
    d['area']=d.get('area') or Q.get(i)
    if d['area'] not in AREAS:bad('אין אזור: להוסיף לתור או area:')
    if i not in WM:bad('חסר גוש ברפואה הסינית: tools/world/*.src, @'+i)
    if len(d['src'])<2:bad('צריך לפחות שני מקורות https')
    for L in('he','en'):
        S=d[L]
        for k in('n','s','i','live','what','now','dr','help','trad'):
            if k not in S:bad(f'{L}: חסר {k}')
        t=json.dumps(S,ensure_ascii=False)
        if len(t.split())<150:bad(f'{L}: קצר מדי ({len(t.split())} מילים)')
        if L=='en' and HEB.search(t):bad('עברית בתוך האנגלית: '+HEB.search(t)[0])
        if re.search(r'[<>]|https?:',t):bad(f'{L}: בלי תגיות ובלי כתובות בטקסט')
        if '—' in t:bad(f'{L}: בלי קו מפריד ארוך')
        if len(S.get('dr',[]))<2:bad(f'{L}: צריך לפחות שתי שורות dr')
        if not 2<=len(S.get('now',[]))<=6:bad(f'{L}: now בין 2 ל־6')
    if all(d[L].get('help') for L in('he','en')):
        a,b=([(x[2],x[3] if len(x)>3 else '') for x in d[L]['help']] for L in('he','en'))
        if a!=b:bad('help: הדרגות והקישורים בעברית ובאנגלית לא תואמים')
        if not any(x[0]!='0' for x in a):bad('אין שום דבר שעוזר')
    return d
T=[parse(f) for f in sorted(os.listdir(H+'/t')) if f.endswith('.txt')]
IDS={d['id'] for d in T}
for d in T:
    for p in d['he'].get('help',[]):
        if len(p)>3 and p[3][:2]=='x-' and p[3][2:] not in IDS:err.append(f"{d['id']}: קישור לנושא שלא קיים {p[3]}")
if err:print('שגיאות, לא נכתב כלום:');print('\n'.join(err));sys.exit(1)
if '--check' in sys.argv:print(len(T),'תקינים');sys.exit()
e=lambda s:html.escape(s,quote=True)
def href(k,L):
    if k[:2]=='x-':return f"{'/en' if L else ''}/heal/{k[2:]}/"
    return ('/en/' if L else '/')+RT[k][0]+'/'
def lk(k,t,L,c=''):return f'<a href="{href(k,L)}" data-h="{k}"{c}>{t}</a>'
mark=lambda l,L:f'<span class="mark bad"><i></i>{LV[l][L]}</span>' if l=='0' else f'<span class="mark {"pre" if l=="p" else ""}"><span>'+''.join(f'<i class="{"on" if l!="p" and i<=int(l) else ""}"></i>' for i in(1,2,3))+f'</span>{LV[l][L]}</span>'
def wsec(i,L):
    c=WM[i];U=lambda k:e(WP.U[k][L]);t=lambda k:e(c[k][L]);pt=lambda x:re.sub(r'\b([A-Z]{2}\d+|YTD|ANM|XY|YT|TY)\b',lambda m:lk('p-'+m[1],m[1],L) if 'p-'+m[1] in RT else m[1],e(x))
    src=lambda l:'<p class="tag">'+''.join(f'<a href="{e(x[2])}" target="_blank" rel="noopener">{e(x[L])}</a>' for x in l)+'</p>'
    china=f'<div class="wm"><p class="why">{t("zs")}</p><h3>{U("zw")}</h3><p>{t("zw")}</p><h3>{U("zp")}</h3><p class="soft small">{U("zp1")}</p>'+''.join(f'<div class="pat"><b>{e(a)}</b><span>{e(b)}</span><span class="soft">{pt(g)}</span></div>' for a,b,g in c['zp'][L])+f'<h3>{U("zt")}</h3><p>{pt(c["zt"][L])}</p><p class="warn">{U("sf")}</p><h3>{U("zf")}</h3><p>{pt(c["zf"][L])}</p><h3>{U("zr")}</h3><p>{t("zr")}</p>{src([WP.S[x] for x in c["src"]]+[WP.NT])}</div>'
    india=f'<div class="wm"><p>{t("iw")}</p><p class="soft small">{U("si")}</p>{src([WP.NA])}</div>'
    return china,india,[(q[L],q[2+L]) for q in c['ow']]
OLD=re.compile('סין|הודו|China|India')
SH=[open(H+f'/shell-{x}.html',encoding='utf8').read() for x in('he','en')]
def write(path,L,t,d,body,rail,crumb):
    s=SH[L].replace('heal/__shell',path)
    for a,b in(('%%T%%',e(t)),('%%D%%',e(d)),('%%C%%',e(crumb)),('%%B%%',body),('%%R%%',rail),('%%TODAY%%',datetime.date.today().isoformat())):s=s.replace(a,b)
    f=O+('/en/' if L else '/')+path;os.makedirs(f,exist_ok=True)
    if not os.path.exists(f+'/index.html') or open(f+'/index.html',encoding='utf8').read()!=s:open(f+'/index.html','w',encoding='utf8').write(s)
def rail(t,S,near,L):return f'<div class="rin"><div class="rh"><b>{("איפה אני","Where am I")[L]}</b><button class="btn" id="rx">✕</button></div><a class="ru" href="{("/","/en/")[L]}heal/" data-h="heal">{UI["all"][L]}</a><p class="rt">{t}</p><ol>'+''.join(f'<li><a href="#{i}">{n}</a></li>' for i,n in S)+'</ol>'+(f'<p class="rk">{("להמשיך מכאן","Continue from here")[L]}</p><div class="rn">{near}</div>' if near else '')+'</div>'
def cut(s,n=155):return s if len(s)<=n else s[:n].rsplit(' ',1)[0].rstrip(',.:')+'…'
art=lambda i,c='':f'<img class="art {c}" src="/art/i/{i}.webp" width="220" height="220" alt="" loading="lazy">'
IT={a:[('x-'+d['id'],d['icon'],d['he']['n'],d['en']['n']) for d in T if d['area']==a]+[(c,c,RT[c][1],RT[c][2]) for c,x in CA.items() if x==a and c in RT] for a in AREAS}
for L in(0,1):
    for d in T:
        S=d[('he','en')[L]];u=lambda k:UI[k][L];n=S['n'];ps=lambda a:''.join(f'<p>{e(x)}</p>' for x in a)
        ner=[x for x in IT[d['area']] if x[0]!='x-'+d['id']];k=next((j for j,x in enumerate(IT[d['area']]) if x[0]=='x-'+d['id']),0);ner=(ner[k:]+ner[:k])[:6]
        nx=''.join(lk(x[0],f'{art(x[1])}<b>{e(x[2+L])}</b>',L) for x in ner)
        WC,WI,WO=wsec(d['id'],L)
        secs=[('now',f'<ol class="hnow">'+''.join(f'<li>{e(x)}</li>' for x in S['now'])+'</ol>'),
         ('help','<ul class="gd1">'+''.join(f'<li><div><b>{lk(x[3],e(x[0]),L) if len(x)>3 else e(x[0])}</b><p>{e(x[1])}</p></div>{mark(x[2],L)}</li>' for x in S['help'])+'</ul>'),
         ('dr','<ul class="ul">'+''.join(f'<li>{e(x)}</li>' for x in S['dr'])+'</ul>'),('what',ps(S['what'])),('china',WC),('india',WI),('live',ps([S['live']])),
         ('world','<dl class="htr">'+''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a,b in WO+[x for x in S['trad'] if not OLD.search(x[0])])+'</dl>'),
         ('src','<p class="tag">'+''.join(f'<a href="{e(x[1])}" target="_blank" rel="noopener">{e(x[0] if not L else x[2])}</a>' for x in d['src'])+f'</p><p class="small soft">{u("made")}{d["date"]}</p>')]
        body=f'<div class="ph w"><div><p class="crumb"><a href="{("/","/en/")[L]}" data-h="home">{u("home")}</a> / <a href="{("/","/en/")[L]}heal/" data-h="heal">{u("all")}</a> / {AREAS[d["area"]][L]}</p>{art(d["icon"],"big")}<h1>{e(n)}</h1><p class="lead">{e(S["i"])}</p></div></div><div class="w heal" style="padding-bottom:clamp(60px,8vw,110px)">'+''.join(f'<section class="sub{" care" if k=="dr" else ""}" id="{k}"><h2>{u(k)}</h2>{b}</section>' for k,b in secs)+(f'<section class="sub"><h2>{u("near")}</h2><div class="nx">{nx}</div></section>' if nx else '')+'</div>'
        write('heal/'+d['id'],L,u('ti').format(n),cut(S['i']+' '+S['now'][0]),body,rail(e(n),[(k,u(k)) for k,_ in secs],''.join(lk(x[0],f'{art(x[1])}<span>{e(x[2+L])}</span>',L) for x in ner[:4]),L),n)
    tot=sum(map(len,IT.values()))
    body=f'<div class="ph w"><div><p class="crumb"><a href="{("/","/en/")[L]}" data-h="home">{UI["home"][L]}</a></p>{art("feelings","big")}<h1>{UI["lt"][L]}</h1><p class="lead">{UI["ld"][L]}</p></div></div><div class="w" style="padding-bottom:80px">'+''.join(f'<section class="sub" id="{a}"><h2>{AREAS[a][L]}</h2><div class="fl">'+''.join(lk(x[0],f'{art(x[1])}<b>{e(x[2+L])}</b>',L) for x in IT[a])+'</div></section>' for a in AREAS if IT[a])+'</div>'
    write('heal',L,UI['lt'][L],UI['ld'][L],body,rail(UI['all'][L],[(a,AREAS[a][L]) for a in AREAS if IT[a]],'',L),UI['all'][L])
js='// נבנה ב־tools/heal/build.py. לא עורכים ביד\nconst TAREAS='+json.dumps(AREAS,ensure_ascii=False,separators=(',',':'))+',TCA='+json.dumps(CA,separators=(',',':'))+',TOPICS=[\n'+',\n'.join(json.dumps([d['id'],d['icon'],d['area'],d['date']]+[[d[l]['n'],d[l]['s'],d[l]['i']] for l in('he','en')],ensure_ascii=False,separators=(',',':')) for d in sorted(T,key=lambda d:(d['date'],os.path.getmtime(H+'/t/'+d['id']+'.txt'))))+'];\n'
open(O+'/topics.js','w',encoding='utf8').write(js);st=hashlib.sha1(js.encode()).hexdigest()[:8]
p=O+'/index.html';s=open(p,encoding='utf8').read();s,c=re.subn(r'topics\.js(\?[a-z]=\w+)?"',f'topics.js?d={st}"',s);assert c==1,c;open(p,'w',encoding='utf8').write(s)
p=O+'/sitemap.xml';s=open(p,encoding='utf8').read();s=re.sub(r'<url><loc>[^<]*/heal/[^<]*</loc>.*?</url>\n','',s)
today=max(d['date'] for d in T);add=''.join(f'<url><loc>{BASE}{l}heal/{i}</loc><lastmod>{dt}</lastmod></url>\n' for l in('','en/') for i,dt in [('',today)]+[(d['id']+'/',d['date']) for d in T])
open(p,'w',encoding='utf8').write(s.replace('</urlset>',add+'</urlset>'))
print(len(T),'נושאים,',tot,'בעיות עם העמודים הקיימים. לפי אזור:',{a:len(v) for a,v in IT.items()})
