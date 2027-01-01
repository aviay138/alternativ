# site/ -> pub/ : גרסת GitHub, עם עמוד אמיתי לכל נושא בעברית ובאנגלית
import subprocess,sys,time,shutil,os,re,json,html,datetime
from playwright.sync_api import sync_playwright as P
BASE='https://alternativ.avihaydigital.com/'
VERIFY=open('/home/claude/verify.txt').read().strip() if os.path.exists('/home/claude/verify.txt') else ''
S='/home/claude/site/';O='/home/claude/pub/';today=datetime.date.today().isoformat();e=lambda s:html.escape(s,quote=True)
GCJS="/* GoatCounter: anonymous visit counts, no cookies. Dashboard: https://alternativ.goatcounter.com */\n(function(){if(!/(github\\.io|avihaydigital\\.com)$/.test(location.hostname)||window.__gcAlt)return;window.__gcAlt=1;var g=document.createElement('script');g.async=true;g.src='//gc.zgo.at/count.js';g.setAttribute('data-goatcounter','https://alternativ.goatcounter.com/count');document.head.appendChild(g)})();"
GCSN='<script>'+GCJS+'</script>'
PWA='<link rel="manifest" href="/app.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="נוה"><script>addEventListener("beforeinstallprompt",e=>{e.preventDefault();window.altIns=e;window.altInsUp?.()});if("serviceWorker"in navigator)addEventListener("load",()=>navigator.serviceWorker.register("/sw.js").then(()=>navigator.serviceWorker.ready).then(r=>{if(matchMedia("(display-mode:standalone)").matches||navigator.standalone)r.active.postMessage("all")}).catch(()=>{}))</script>\n'
keep={'app','.git','CNAME','tools','og.jpg','icon.png','.nojekyll','README.md'}
for f in os.listdir(O):
    if f not in keep|{'heal'}: (shutil.rmtree if os.path.isdir(O+f) else os.remove)(O+f)
shutil.copytree(S,O,dirs_exist_ok=True)
# app.js: הורדת קובץ יומן בלי claude.ai
a=open(O+'app.js').read();x="dl=await use('downloads');";assert a.count(x)==1
a=a.replace(x,"dl=await use('downloads')??{save:async({filename,data})=>{const u=URL.createObjectURL(new Blob([data],{type:'text/calendar'})),l=document.createElement('a');l.href=u;l.download=filename;document.body.append(l);l.click();l.remove();setTimeout(()=>URL.revokeObjectURL(u),9e3)}};")
x="let l='he';try{";assert a.count(x)==1
a=a.replace(x,"let l='he';try{if(/[?&]lang=en/.test(location.search))localStorage.setItem('alt-lang','en');");open(O+'app.js','w').write(a)
def meta(t,d,url,alt,lang,typ='article',img=True):
    return f'''<title>{e(t)}</title>
<meta name="description" content="{e(d)}">
<link rel="canonical" href="{url}">
'''+''.join(f'<link rel="alternate" hreflang="{l}" href="{u}">\n' for l,u in alt)+f'''<meta property="og:type" content="{typ}"><meta property="og:site_name" content="{'נוה' if lang=='he' else 'Naveh'}"><meta property="og:locale" content="{'he_IL' if lang=='he' else 'en_US'}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og.jpg?v=naveh"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f4efe3">
{PWA}'''
TX={'he':dict(f='{}: כל השיטות והנושאים',probs='כל הבעיות',site='נוה',home='בית',feel='תחושות',herbs='צמחי מרפא',points='נקודות לחיצה',life='מעגל החיים',make='מכינים בבית',meals='מתכונים',lab='מעבדה טבעית',all='כל העמודים',open='לפתוח באתר האינטראקטיבי',other='English',used='למה משתמשים בו, ואיך',usedp='למה לוחצים עליה, ואיך',more='עוד בנושא',care='זהירות',
 foot='מידע כללי למבוגרים, לא אבחון ולא תחליף לרופא. התוכן נכתב בעזרת בינה מלאכותית ולא נבדק על ידי איש מקצוע רפואי. לא מפסיקים תרופה בגלל משהו שנכתב כאן.',em='מד"א 101. ער"ן 1201, בכל שעה. חשד להרעלה: 04-7771900.',emh='במצב חירום',about='מה האתר הזה',upd='עודכן',
 gt='כל המדריכים של נוה: רפואה אלטרנטיבית מא׳ ועד ת׳',gd='כל עמודי האתר במקום אחד: תחושות, צמחי מרפא, נקודות לחיצה, מתכונים, שלבי החיים ומסורות מהעולם.',places='מקומות וקהילות',
 k='{}: ערכים, שימוש ואחסון',o='{}: מה יש בו, איך אוכלים, איך בוחרים וזהירות',c='{}: טיפול טבעי ואלטרנטיבי, ומתי לרופא',g='{}: מה זה, איך זה עובד ומה המחקר אומר',ways='שיטות טיפול',whereami='איפה אני',h='{}: למה זה טוב, איך משתמשים ואזהרות',p='{}: איפה הנקודה, ואיך לוחצים',s='{}: מה עוזר, מה לא, ומתי לרופא',r='{}: איך מכינים בבית',z='{}: מתכון צמחי פשוט',x='{}: מה זה, מה מיוחד בו ומה אפשר ללמוד',j='{}: מדריך לעומק, מה עוזר ומה מיותר',guides='מדריכים לעומק',q='רצף לחיצות: {}',deep='עוד הסברים לעומק',worlds='נושאים'),
 'en':dict(f='{}: all the methods and topics',probs='All problems',site='Naveh',home='Home',feel='Feelings',herbs='Healing herbs',points='Pressure points',life='Circle of life',make='Make at home',meals='Recipes',lab='Natural lab',all='All pages',open='Open in the interactive site',other='עברית',used='What it is used for, and how',usedp='What it is pressed for, and how',more='More on this',care='Caution',
 foot='General information for adults, not a diagnosis and not a replacement for a doctor. Written with the help of AI and not reviewed by a medical professional. Do not stop a medicine because of something written here.',em='In an emergency call your local emergency number. In Israel: ambulance 101, emotional first aid 1201.',emh='In an emergency',about='About this site',upd='Updated',
 gt='All Naveh guides: alternative medicine from A to Z',gd='Every page in one place: feelings, healing herbs, pressure points, recipes, stages of life and traditions of the world.',places='Places and communities',
 k='{} in the healing kitchen',o='{}: benefits, how to eat it, how to choose it, and cautions',c='{}: natural and alternative remedies, and when to see a doctor',g='{}: what it is, how it works and what research says',ways='Healing methods',whereami='Where am I',h='{}: benefits, how to use it, and cautions',p='{}: where the point is and how to press it',s='{}: what helps, what does not, and when to see a doctor',r='{}: how to make it at home',z='{}: a simple plant-based recipe',x='{}: what it is, what is special about it and what it teaches',j='{}: an in-depth guide, what helps and what does not',guides='In-depth guides',q='Pressing sequence: {}',deep='More in depth',worlds='Topics')}
VT={'guides':('מדריכים לעומק: נטורופתיה, שילובי מזון, שילובי צמחים ועוד','In-depth guides: naturopathy, food combining, herb blends and more'),'what':('מהי רפואה אלטרנטיבית? מה עובד, מה לא ומה ההבדל ממשלימה','What is alternative medicine? What works and what does not'),'herbs':('צמחי מרפא: 208 צמחים, שימושים ואזהרות','Healing herbs: 208 plants, uses and cautions'),'points':('נקודות לחיצה בגוף: 56 נקודות, איפה הן ואיך לוחצים','Acupressure points: 56 points, where they are and how to press them'),'learn':('ללמוד נקודות לחיצה: שיעורים קצרים ומשפט זיכרון לכל נקודה','Learn acupressure points: short lessons and a memory line for each'),
'kitchen':('מטבח מרפא: מזון, מיצים וחליטות','Healing kitchen: foods, juices and infusions'),'lab':('רוקחות טבעית בבית: סבון, דאודורנט ומשחות','Natural apothecary at home: soap, deodorant and balms'),'practice':('תרגול בבית: נשימה, יוגה וצ׳י קונג','Home practice: breathing, yoga and qigong'),
'soul':('נפש ורוח: סוגי טיפול, רייקי ותרגול עצמי','Mind and spirit: therapies, reiki and self-practice'),'rambam':('בריאות לפי הרמב"ם: הנהגת היום והאוכל','Health according to Maimonides: the day and the table'),'know':('16 דברים שכדאי לדעת על בריאות טבעית','16 things worth knowing about natural health'),
'healers':('איך בוחרים מטפל אלטרנטיבי: שאלות וסימני אזהרה','How to choose an alternative practitioner: questions and red flags'),'map':('קהילות אלטרנטיביות בעולם ובישראל: המפה המלאה','Alternative communities around the world: the full list'),'life':('מעגל החיים: בריאות טבעית מהיריון ועד זקנה','Circle of life: natural health from pregnancy to old age'),
'meals':('מתכונים צמחיים בריאים לכל היום','Healthy plant-based recipes for the whole day'),'make':('אוכל טבעי שמכינים בבית: יוגורט, נבטים והחמצה','Natural food made at home: yoghurt, sprouts and ferments'),'cacao':('קקאו טקסי: איך מכינים ואיך עורכים טקס','Ceremonial cacao: how to prepare it and hold a ceremony'),
'dance':('אקסטטיק דאנס: איפה רוקדים בישראל ובעולם','Ecstatic dance: where to dance around the world'),'roots':('רפואת עמי אמריקה: פרו, האמזונס ומרכז אמריקה','Indigenous medicine: Peru, the Amazon and Central America'),'ways':('שיטות טיפול טבעיות ומשלימות: 30 שיטות, מוסברות לעומק','Natural and complementary methods: 30 of them, explained in depth'),'tongue':('אבחון לשון: מה אומרים צבע הלשון, הציפוי והסדקים','Tongue reading: what the color, coating and cracks mean'),'dosha':('איזו דושה אני? שאלון ואטה, פיטה וקאפה','Which dosha am I? Vata, Pitta and Kapha quiz'),'app':('נוה בטלפון: אפליקציה חינם למסך הבית','Naveh on your phone: a free home-screen app'),'method':('איך אנחנו עובדים: מקורות ודרגות ראיות','How we work: sources and evidence levels')}
VT={k:v for k,v in VT.items()}
PRF=dict(h='herbs',p='points',e='kitchen',d='kitchen',m='kitchen',f='kitchen',l='lab',a='lab',y='practice',t='soul',w='soul',r='soul',k='know',b='rambam',c='map',n='roots',q='roots',v='roots',u='make',z='meals')
JS=r'''([k,id,lang,X])=>{const q=document.createElement('div'),L=l=>`<span class="soft small">${LEVELS[l].n}</span>`,esc=s=>String(s).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';');
 const pg=document.getElementById('page');let t='',d='',b='';
 const take=i=>{const n=document.getElementById(i).cloneNode(true);n.querySelector('h3,.big')?.remove();return n.outerHTML};
 const used=(K,w)=>C.flatMap(c=>c.r.filter(r=>r[0]===K&&r[1]===w).map(r=>`<article><h3><a href="#${c.id}">${c.n}</a></h3><p>${r[2]}</p><p>${L(r[3])}</p>${r[4]?`<p class="small"><a href="${esc(SRC[r[4]][1])}">${SRC[r[4]][0]}</a></p>`:''}</article>`)).join('');
 const H=(n,l,up,un,x)=>`<div class="ph w"><p class="crumb"><a href="#home">${X.home}</a> / <a href="#${up}">${un}</a></p>${ART(up,"big")}<h1>${n}</h1><p class="lead">${l}</p></div><div class="w" style="padding-bottom:80px">${x}</div>`;
 const more=a=>`<section class="sub"><h2>${X.more}</h2><p class="tag" style="margin-top:16px">${a}</p></section>`;
 if(k==='v'){q.innerHTML=pg.innerHTML;q.querySelector('#b3')?.parentElement.remove();t=q.querySelector('h1').textContent;d=(/^i-/.test(id)?q.querySelector('.book p'):q.querySelector('.lead')).textContent;if(id==='map'){d=lang==='he'?'כפרים אקולוגיים, עיירות, חוות, מרכזי יוגה ורחבות ריקוד, לפי מדינה.':'Ecovillages, towns, farms, yoga centres and dance floors, by country.'}if(id==='points'){d=lang==='he'?'56 נקודות של הדיקור, בלחיצת אצבע: איפה כל אחת, למה היא משמשת ומתי לא לוחצים.':'56 acupuncture points, pressed with a finger: where each one is, what it is used for and when not to press.';q.querySelector('.lead').textContent=d}
  if(id==='map'){const g={};for(const p of PLACES)(g[p.c]??=[]).push(p);q.innerHTML=`<div class="ph w"><p class="crumb"><a href="#home">${X.home}</a></p><h1>${t}</h1><p class="lead">${d}</p></div><div class="w" style="padding-bottom:80px">${Object.entries(g).sort((a,b)=>b[1].length-a[1].length).map(([c,l])=>`<section class="sub"><h2>${c}</h2><div class="gr" style="margin-top:20px">${l.map(p=>`<article id="c-${p.id}"><h3>${p.u?`<a href="${esc(p.u)}">${p.n}</a>`:p.n}</h3><p>${p.d}</p></article>`).join('')}</div></section>`).join('')}</div>`}}
 if(k==='h'){const h=HERBS[id];t=h.n;d=`${h.t}. ${h.w}`;q.innerHTML=H(h.n,h.t,'herbs',X.herbs,`<div class="gr">${take('h-'+id)}</div>`+(used('h',id)?`<section class="sub"><h2>${X.used}</h2><div class="gr" style="margin-top:20px">${used('h',id)}</div></section>`:'')+more(Object.entries(HERBS).filter(x=>x[0]!==id).map(([i,x])=>`<a href="#h-${i}">${x.n}</a>`).join('')))}
 if(k==='p'){const h=POINTS[id],n=(/\d/.test(id)?id+' ':'')+h.n;t=n;d=`${h.use}. ${h.where}`;q.innerHTML=H(n,h.use,'points',X.points,`<div class="gr">${take('p-'+id)}</div>`+(used('p',id)?`<section class="sub"><h2>${X.usedp}</h2><div class="gr" style="margin-top:20px">${used('p',id)}</div></section>`:'')+more(Object.entries(POINTS).filter(x=>x[0]!==id).map(([i,x])=>`<a href="#p-${i}">${(/\d/.test(i)?i+' ':'')+x.n}</a>`).join('')))}
 if(k==='u'||k==='z'||k==='l'){const A=k==='u'?MAKE:k==='z'?MEALS:LAB,g=x=>k==='l'?[x.id,x.n]:x,o=A.find(x=>g(x)[0]===id),up={u:'make',z:'meals',l:'lab'}[k];t=g(o)[1];d=(k==='z'?o[7]:k==='u'?o[3]:o.t)+'. '+(k==='l'?o.i:o[k==='z'?5:4]).join(', ');d=d.replace('..','.');q.innerHTML=H(t,k==='z'?o[7]:k==='u'?o[3]:o.t,up,X[up],take(k+'-'+id)+more(A.map(g).filter(x=>x[0]!==id).map(x=>`<a href="#${k}-${x[0]}">${x[1]}</a>`).join('')))}
 if(id==='tongue'){const x=q.querySelector('#tq');x.innerHTML=TONGUE.g.map(([k,n,l])=>`<section class="sub"><h2>${n}</h2>${l.map(y=>`<article class="tres"><h3>${y[1]}</h3><p>${y[2]}</p><p>${y[3]}</p><p>${y[4]}</p><p><b>${y[5]}</b></p></article>`).join('')}</section>`).join('')+`<section class="sub">${TONGUE.flag.map(y=>`<p style="margin-top:10px"><b>${y[1]}.</b> ${y[2]}</p>`).join('')}</section>`;for(const y of q.querySelectorAll('.tn section,#tr'))y.remove();const c=q.querySelector('.chk');c?.closest('.sub').remove()}
 if(id==='dosha'){q.querySelector('.dq').innerHTML=DOSHA.map(y=>`<article><h3>${y[0]}</h3><p>${['vata','pitta','kapha'].map((z,i)=>`<a href="#g-${z}">${WAYS[z].n}</a>: ${y[i+1]}`).join('<br>')}</p></article>`).join('');q.querySelector('#dr')?.remove()}
 if(k==='v'&&/^[hg]-/.test(id))for(const n of q.querySelectorAll('details.ex'))n.open=true;
 for(const n of q.querySelectorAll('.cut,.off'))n.classList.remove('cut','off');
 for(const n of q.querySelectorAll('button,form,input,select,textarea,label,canvas,script,.seg,.who,.hold,.breath,.calc,[hidden],dialog,iframe'))n.remove();
 for(const n of q.querySelectorAll('a[href="#safety"],a[href="#remind"],a[href="#track"],a[href="#sheet"],a[href^="#ls-"]'))n.setAttribute('href','APP'+n.getAttribute('href'));
 for(let i=0;i<3;i++)for(const n of q.querySelectorAll('div,p,section,ul'))if(!n.textContent.trim()&&!n.querySelector('img,svg'))n.remove();
 for(const n of q.querySelectorAll('.sub'))if(n.children.length===1)n.remove();
 {const R=document.getElementById('rail'),S=[];for(const n of q.querySelectorAll('h2,details.ex>summary')){const e=n.matches('summary')?n.parentElement:n;e.id=e.id||'s'+(S.length+1);S.push([e.id,n.textContent.trim()])}
  q.dataset.r=`<div class="rin"><div class="rh"><b>${X.whereami}</b><button class="btn" id="rx">✕</button></div>${R.querySelector('.ru')?.outerHTML||''}<p class="rt">${t}</p><ol>${S.map(x=>`<li><a href="@${x[0]}">${x[1]}</a></li>`).join('')}</ol>${R.querySelector('.rk')?.outerHTML||''}${R.querySelector('.rn')?.outerHTML||''}</div>`}
 return {t,d,r:q.dataset.r,art:/^i-/.test(id)?(q.querySelector('.itv img.vi')?.outerHTML||ART({y:'practice',n:'roots',a:'aroma'}[id[2]])||ART('life')):ART(id.replace(/^[gp]-/,''))||(id.startsWith('sq-')&&ART('points'))||(id.startsWith('j-')&&ART(DP[id.slice(2)].ic))||(id==='guides'&&ART('know'))||ART({h:'herbs',p:'points',u:'make',z:'meals',l:'lab'}[k==='v'?id[0]:k]||(id.startsWith('g-')?'ways':'life')),u:(k==='h'||k==='p')?used(k,id):'x',b:q.innerHTML,n:q.textContent.trim().split(/\s+/).length}}'''
srv=subprocess.Popen([sys.executable,'-m','http.server','8141'],cwd=S,stdout=-3,stderr=-3);time.sleep(1)
R={'he':{},'en':{}}
try:
  with P() as p:
    b=p.chromium.launch()
    for lang in('he','en'):
        g=b.new_page(viewport={'width':1280,'height':860});g.route('**/three.min.js',lambda r:r.abort());g.route('https://upload.wikimedia.org/**',lambda r:r.fulfill(body='<svg xmlns="http://www.w3.org/2000/svg" width="4" height="3"/>',content_type='image/svg+xml'));g.on('pageerror',lambda x:print('ERR',x) if 'THREE' not in str(x) else 0)
        g.add_init_script("Object.defineProperty(document,'startViewTransition',{value:undefined})");g.add_init_script(f"localStorage.setItem('alt-depth','true');localStorage.setItem('alt-lang','{lang}')")
        g.goto('http://localhost:8141/index.html');g.wait_for_timeout(2500)
        J=g.evaluate("({c:C.map(x=>x.id),h:Object.keys(HERBS),w:Object.keys(WAYS),p:Object.keys(POINTS),q:SEQ.map(x=>x.id),j:Object.keys(DP),s:STAGES.map(x=>'life-'+x.id),u:MAKE.map(x=>x[0]),z:MEALS.map(x=>x[0]),l:LAB.map(x=>x.id),o:Object.keys(FD).filter(k=>FD[k].e===undefined),kit:[...new Set(Object.values(FD).map(x=>x.c)),'spice'],i:Object.keys(BOOK).filter(x=>!/^[hpg]-/.test(x))})")
        jobs=[('v',i,i,i,None) for i in VT]+[('v',i,i,i,'c') for i in J['c']]+[('v',i,i.replace('life-','life/'),i,'s') for i in J['s']]+[('v','h-'+i,'herbs/'+i,'h-'+i,'h') for i in J['h']]+[('v','p-'+i,'points/'+i.lower(),'p-'+i,'p') for i in J['p']]+[('v','g-'+i,'ways/'+i,'g-'+i,'g') for i in J['w']]+[('v','sq-'+i,'points/for-'+i,'sq-'+i,'q') for i in J['q']]+[('v','j-'+i,'guides/'+i,'j-'+i,'j') for i in J['j']]+[('v','kit-'+i,'kitchen/all-'+i,'kit-'+i,'k') for i in J['kit']]+[('v','o-'+i,'kitchen/'+i,'o-'+i,'o') for i in J['o']]
        jobs+=[('v','i-'+i,PRF[i[0]]+'/'+(i[2:] if i[0] in 'uzl' else i),'i-'+i,{'z':'z','u':'r','l':'r'}.get(i[0],'x')) for i in J['i']]
        g.evaluate("location.hash='ways'");g.wait_for_timeout(200);jobs+=[('v',i,'ways/'+i.replace('fam-','world-'),i,'f') for i in g.evaluate("[...document.querySelectorAll('#wg a')].map(a=>a.getAttribute('href').slice(1)).filter(h=>h.startsWith('fam-'))")]
        for k,i,path,route,tk in jobs:
            g.evaluate(f"location.hash='{route}'");g.wait_for_timeout(60)
            if tk in('h','o'):g.wait_for_function("!document.querySelector('#hd[data-w]')")
            o=g.evaluate(JS,[k,i,lang,TX[lang]]);o['tt']=VT[i][lang=='en'] if tk is None else TX[lang][tk].format(o['t']);o['key']=i if k=='v' else f'{k}-{i}';o['g']=tk or 'v';
            if k in 'hp' and not o['u']:continue  # עמוד דל: נשאר רק ברשימה
            R[lang][path]=o
finally: srv.kill()
ids={o['key']:p for p,o in R['he'].items()}
json.dump({k:[p,R['he'][p]['t'],R['en'][p]['t']] for k,p in ids.items()},open(O+'tools/heal/routes.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
ids['heal']='heal'
NAV=['feelings','heal','herbs','ways','kitchen','practice','life','map']
def page(lang,path,t,d,body,crumb,rail=''):
    up='../'*(path.count('/')+1+(lang=='en')) if path else ('../' if lang=='en' else '')
    pre=up+('en/' if lang=='en' else '');X=TX[lang];app=up+('?lang=en' if lang=='en' else '')
    def lk(m):
        h=m[1]
        if h=='home':return f'href="{pre or "./"}"'
        if h=='feelings':return f'href="{pre}guide/#c"'
        if h in ids:return f'href="{pre}{ids[h]}/"'
        if '/' in h and h.split('/')[0] in ids:return f'href="{pre}{ids[h.split("/")[0]]}/#{h}"'
        if h[:2]=='x-':return f'href="{pre}heal/{h[2:]}/"'
        if h[1:2]=='-' and h[0] in PRF:return f'href="{pre}{PRF[h[0]]}/#{h}"'
        return f'href="{app}#{h}"'
    rail=re.sub(r'href="#([^"]*)"',lk,rail).replace('href="@','href="#');rail=re.sub(r'(src|href)="(body|art|fonts)/',lambda m:f'{m[1]}="{up}{m[2]}/',rail).replace('href="APP#','href="'+app+'#')
    if rail:rail=f'<aside id="rail" aria-label="{X["whereami"]}">{rail}</aside><button id="railb" aria-controls="rail" aria-expanded="false"><i></i><span>{X["whereami"]}</span></button>'
    body=re.sub(r'href="#([^"]*)"',lk,body);body=body.replace('href="APP#','href="'+app+'#')
    body=re.sub(r'(src|href)="(body|art|fonts)/',lambda m:f'{m[1]}="{up}{m[2]}/',body);body=re.sub(r'url\((["\']?)(art|body)/',lambda m:f'url({m[1]}{up}{m[2]}/',body)
    U=BASE+('en/' if lang=='en' else '')+(path+'/' if path else '');q=path+'/' if path else ''
    alt=[('he',BASE+q),('en',BASE+'en/'+q),('x-default',BASE+q)]
    oth=up+('' if lang=='en' else 'en/')+q
    nav=''.join(f'<a href="{pre}{"guide/#c" if n=="feelings" else n+"/"}">{X["feel"] if n=="feelings" else {"heal":X["probs"]}.get(n) or X.get(n) or R[lang][n]["t"]}</a>' for n in NAV)
    ld=[{'@context':'https://schema.org','@type':'WebPage','name':t,'description':d,'url':U,'inLanguage':lang,'dateModified':today,'isPartOf':{'@type':'WebSite','name':X['site'],'url':BASE}}]
    if crumb:ld.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':u} for i,(n,u) in enumerate(crumb)]})
    h=f'''<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang=='he' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{meta(t+' | '+X['site'],d,U,alt,lang)}<link rel="icon" type="image/svg+xml" href="{up}icon.svg"><link rel="apple-touch-icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
<script>try{{if(localStorage.getItem('alt-theme')==='dark')document.documentElement.dataset.theme='dark'}}catch{{}}</script>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')}</script>
</head>
<body>
<a class="skip" href="#main">{'דילוג לתוכן' if lang=='he' else 'Skip to content'}</a>
<header class="bar"><div class="w"><a class="logo" href="{app or './'}" ><img src="{up}art/mark.webp" width="200" height="200" alt=""><span class="nv">{X['site']}</span></a><nav aria-label="{X['all']}">{nav}</nav><a class="lang" lang="{'en' if lang=='he' else 'he'}" href="{oth or './'}">{X['other']}</a></div></header>
{rail}
<main id="main"><div id="page">{body}</div>
<div class="w" style="padding-bottom:60px"><p><a class="btn full" href="{app or './'}{'#'+R[lang][path]['key'] if path in R[lang] else ''}">{X['open']}</a> <a class="btn" href="{pre}guide/">{X['all']}</a></p></div></main>
<footer><div class="w sec in" style="padding-block:52px"><div><h3>{X['about']}</h3><p class="small">{X['foot']}</p></div><div><h3>{X['emh']}</h3><p class="small">{X['em']}</p></div><div><h3>{X['all']}</h3><p class="small"><a href="{pre}guide/">{X['all']}</a>, <a href="{pre}legal/">{"נגישות, פרטיות ותנאים" if lang=="he" else "Accessibility, privacy and terms"}</a>, <a href="{pre}what/">{R[lang]['what']['t']}</a>, <a href="{pre}method/">{R[lang]['method']['t']}</a></p><p class="small">{X['upd']} {today}</p></div></div></footer>
{f'<script src="{up}rail.js"></script>' if rail else GCSN}
</body></html>'''
    f=O+('en/' if lang=='en' else '')+(path+'/' if path else '');os.makedirs(f,exist_ok=True);open(f+'index.html','w').write(h);return U
def cut(s,n=155):
    s=re.sub(r'<[^>]+>','',s).strip()
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0].rstrip(',.:')+'…'
urls=[BASE]
for lang in('he','en'):
    X=TX[lang];pb=BASE+('en/' if lang=='en' else '')
    for path,o in R[lang].items():
        par={'f':'ways','g':'ways','j':'guides','h':'herbs','o':'kitchen','k':'kitchen','p':'points','z':'meals','s':'life'}.get(o['g']) or (path.split('/')[0] if '/' in path else None)
        cr=[(X['home'],pb)]+([(R[lang][par]['t'],pb+par+'/')] if par else [])+[(o['t'],pb+path+'/')]
        urls.append(page(lang,path,o['tt'],cut(o['d']),o['b'],cr,o['r']))
    G=[('c',X['feel']),('j',X['guides']),('v',X['worlds']),('h',X['herbs']),('g',X['ways']),('o',R[lang]['kitchen']['t']),('p',X['points']),('q',X['q'].split(':')[0]),('s',X['life']),('r',X['make']),('z',X['meals']),('x',X['deep'])]
    lst=''.join(f'<section class="sub" id="{g}"><h2>{n}</h2><div class="tops" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr))">'+''.join(f'<a href="#{o["key"]}" style="align-items:center">{o["art"]}<b style="align-self:center;grid-row:1/3">{o["t"]}</b></a>' for o in R[lang].values() if o['g']==g)+'</div></section>' for g,n in G)
    def hub(h1,ld):return f'<div class="ph w"><h1>{h1}</h1><p class="lead">{ld}</p></div><div class="w" style="padding-bottom:60px">{lst}</div>'
    urls.append(page(lang,'guide',X['gt'],X['gd'],hub(X['all'],X['gd']),[(X['home'],pb),(X['all'],pb+'guide/')]))
    if lang=='en':urls.append(page('en','','Alternative medicine: herbs, acupressure, food and traditions','Alternative, natural and traditional medicine from around the world: herbs, pressure points, food and movement for 25 common complaints, with evidence levels and cautions.',hub('Alternative medicine, with its evidence','What is your body asking for? Herbs, pressure points, food, movement and traditions from around the world, with what research knows and what it does not know yet.'),None))
# שלד לעמודי הבעיות (tools/heal/build.py ממלא אותו)
for lang in('he','en'):page(lang,'heal/__shell','%%T%%','%%D%%','%%B%%',[(TX[lang]['home'],BASE+('en/' if lang=='en' else '')),(TX[lang]['probs'],BASE+('en/' if lang=='en' else '')+'heal/'),('%%C%%',BASE+('en/' if lang=='en' else '')+'heal/__shell/')],'%%R%%')
# דף הבית
h=open(O+'index.html').read();T='נוה | אלטרנטיב: רפואה אלטרנטיבית, טבעית ומסורתית';D='נוה: מדריך לטיפול אלטרנטיבי וטבעי. כותבים מה מרגישים ומקבלים צמחי מרפא, נקודות לחיצה, תנועה ואוכל, עם דרגת ראיות ואזהרות.'
h=re.sub(r'<title>.*?</title>\n<meta name="claude:search"[^>]*>\n<link rel="icon"[^>]*>\n',lambda m:meta(T,D,BASE,[('he',BASE),('en',BASE+'en/'),('x-default',BASE)],'he','website')+(f'<meta name="google-site-verification" content="{e(VERIFY)}">\n' if VERIFY else '')+'<link rel="icon" type="image/svg+xml" href="icon.svg"><link rel="apple-touch-icon" href="icon.png">\n<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'WebSite','name':'נוה','alternateName':['נָוֶה','Naveh','אלטרנטיב','Alternativ'],'url':BASE,'inLanguage':['he','en'],'description':D},ensure_ascii=False)+'</script>\n',h,count=1);assert 'canonical' in h
x='<a href="#what">מהי רפואה אלטרנטיבית?</a></p>';assert h.count(x)==1
h=h.replace(x,'<a href="what/">מהי רפואה אלטרנטיבית?</a></p><p class="small"><a href="heal/">כל הבעיות</a>, <a href="guide/">כל העמודים</a>, <a href="legal/">נגישות, פרטיות ותנאים</a>, <a href="herbs/">צמחי מרפא</a>, <a href="points/">נקודות לחיצה</a>, <a href="life/">מעגל החיים</a>, <a href="en/">English</a></p>');open(O+'index.html','w').write(h)
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(O+'404.html','w').write(f'<!DOCTYPE html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>העמוד לא נמצא | נוה</title><link rel="stylesheet" href="{BASE}style.css"><main class="w sec"><h1>העמוד לא נמצא</h1><p class="lead">אפשר להתחיל מדף הבית, או מרשימת כל העמודים.</p><p><a class="btn full" href="{BASE}">בית</a> <a class="btn" href="{BASE}guide/">כל העמודים</a></p></main></html>')
open(O+'googlec6db567c90957260.html','w').write('google-site-verification: googlec6db567c90957260.html')  # בעלות ב-Search Console, לא למחוק
print(len(urls),'urls');
for l in R:
    n=sorted((o['n'],p) for p,o in R[l].items());print(l,'thinnest',n[:8],'total',sum(x[0] for x in n))
# גרסה בכתובת הקבצים, כדי שהדפדפן לא יערבב קבצים ישנים וחדשים
import hashlib
ver=hashlib.sha1(b''.join(open(O+f,'rb').read() for f in sorted(os.listdir(O)) if f.endswith(('.js','.css')))).hexdigest()[:8]
q=open(O+'lang.js').read();assert q.count("'en.js'")==1;open(O+'lang.js','w').write(q.replace("'en.js'",f"'en.js?v={ver}'"))
for r,_,fs in os.walk(O):
    if '.git' not in r:
        for f in fs:
            if f.endswith('.html'):
                t=open(os.path.join(r,f)).read();n=re.sub(r'(href|src)="((?:\.\./)*[a-z0-9]+\.(?:css|js))"',lambda m:f'{m[1]}="{m[2]}?v={ver}"',t)
                if n!=t:open(os.path.join(r,f),'w').write(n)
for lang in('he','en'):
    d=O+('en/' if lang=='en' else '')+'heal/__shell';t=open(d+'/index.html').read().replace('../','/');t=re.sub(r'/(?:/)+(?=[a-z])',lambda m:'/',t) if 0 else re.sub(r'(href|src)="/+',r'\1="/',t)
    t=re.sub(r'<p><a class="btn full" href="[^"]*">([^<]*)</a>',lambda m:f'<p><a class="btn full" href="/{"?lang=en" if lang=="en" else ""}">{m[1]}</a>',t)
    open(O+f'tools/heal/shell-{lang}.html','w').write(t.replace(f'{TX[lang]["upd"]} {today}',f'{TX[lang]["upd"]} %%TODAY%%').replace(f'"dateModified": "{today}"','"dateModified": "%%TODAY%%"'));shutil.rmtree(d)
subprocess.run([sys.executable,O+'tools/heal/build.py'],check=True)
# אפליקציה: מניפסט ושירות שעובד בלי רשת
SC=[('לפי תחושה','/#feelings','feelings'),('צמחי מרפא','/#herbs','herbs'),('תרגול','/#practice','practice'),('מפת הקהילות','/#map','map')]
json.dump({'id':'/','name':'נוה','short_name':'נוה','description':D,'lang':'he','dir':'rtl','start_url':'/','scope':'/','display':'standalone','background_color':'#f4efe3','theme_color':'#f4efe3','categories':['health','lifestyle'],'icons':[{'src':'/app/192.png','sizes':'192x192','type':'image/png'},{'src':'/app/512.png','sizes':'512x512','type':'image/png'},{'src':'/app/mask.png','sizes':'512x512','type':'image/png','purpose':'maskable'}],'screenshots':[{'src':f'/app/s{i}.png','sizes':'780x1688','type':'image/png','form_factor':'narrow'} for i in(1,2,3)],'shortcuts':[{'name':n,'url':u,'icons':[{'src':f'/app/{i}.png','sizes':'96x96','type':'image/png'}]} for n,u,i in SC]},open(O+'app.webmanifest','w'),ensure_ascii=False)
al=[os.path.relpath(os.path.join(r,f),O) for r,_,fs in os.walk(O) if '.git' not in r and os.path.relpath(r,O).split('/')[0] in('.','art','body','fonts') for f in fs]
v=lambda f:'/'+f+(f'?v={ver}' if f.endswith(('.js','.css')) and '/' not in f else '')
core=['/']+[v(f) for f in al if (f.endswith(('.js','.css')) and '/' not in f and f not in('rail.js','sw.js','topics.js')) or f.startswith('fonts/') or re.match(r'art/(mark|mark0|markp|p/.|edge|figure|figure-on|paper-day|enso-day|hills-wide-day|line-day)\.webp',f) or f=='icon.svg']
rest=[v(f) for f in al if f.startswith(('art/','body/')) and v(f) not in core]+['https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js']
open(O+'sw.js','w').write('''// נוצר ב־publish.py. ליבה נשמרת מיד; כל הציורים נשמרים כשהאתר מותקן כאפליקציה.
const N='alt-'''+ver+"',CORE="+json.dumps(core)+",REST="+json.dumps(rest)+''';
addEventListener('install',e=>e.waitUntil(caches.open(N).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:"reload"})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==N&&x.startsWith('alt-')).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('message',e=>{if(e.data==='all')e.waitUntil(caches.open(N).then(async c=>{for(const u of REST)if(!await c.match(u))try{const r=await fetch(u,{cache:"reload"});if(r.ok)await c.put(u,r)}catch{}}))});
addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url),me=u.origin===location.origin;if(!me&&!REST.includes(q.url))return;
 if(q.mode==='navigate'){e.respondWith(fetch(q).then(r=>{if(r.ok){const k=r.clone();caches.open(N).then(c=>c.put(u.pathname==='/'?'/':q.url.split('#')[0],k)).catch(()=>{})}return r}).catch(async()=>await caches.match(q.url.split('#')[0])||await caches.match('/')));return}
 e.respondWith(caches.match(q).then(h=>h||fetch(q).then(r=>{if(me&&r.ok&&/^\\/(art|body|fonts)\\/|\\?[vd]=/.test(u.pathname+u.search)){const k=r.clone();caches.open(N).then(async c=>{if(u.pathname==='/topics.js')await c.delete(q,{ignoreSearch:true});await c.put(q,k)})}return r})))});
''')
print('app core',len(core),'rest',len(rest))
# בדיקת קישורים
bad=set();heb=set()
for r,_,fs in os.walk(O):
    if '.git' in r:continue
    for f in fs:
        if f!='index.html':continue
        t=open(os.path.join(r,f)).read()
        for m in re.findall(r'(?:href|src)="([^"#?][^"]*)"',t):
            if re.match(r'https?:|mailto|data:|/',m):continue
            q=os.path.normpath(os.path.join(r,m.split('#')[0].split('?')[0]))
            if os.path.isdir(q):q+='/index.html'
            if not os.path.exists(q):bad.add(m)
            elif '#' in m and m.split('#')[1] and q!=O+'index.html' and f'id="{m.split("#")[1]}"' not in open(q).read():bad.add('anchor '+m)
        if (r+'/').startswith(O+'en/'):
            z=re.sub(r'<script.*?</script>|<[^>]+>',' ',t,flags=re.S).replace('עברית','')
            for m in re.findall(r'[א-ת][^<>\n]{0,30}',z):heb.add((r[-20:],m))
print('bad links',list(bad)[:20],len(bad),'hebrew in en',list(heb)[:8])
