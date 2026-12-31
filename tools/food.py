# food/*.src -> site/food.js (שם, קטגוריה, עונה, במה הוא טוב) + site/data/f/<מזון>.json (העומק) + photos.js (מפתחות o-)
# שורה ראשונה: @מזון|קטגוריה|עברית|English|עונה|ערך בוויקיפדיה ; g טוב ל=דרגה ; i פתיח c מה יש בו p הכנה k לבחור ולשמור w זהירות
import re,json,glob,os,hashlib,shutil
def build(pair):
    J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'));F={};D={};cur=None
    for l in open('food/0.src',encoding='utf8').read().split():
        k,c,e,s,*_=l[1:].split('|') if l[0]=='@' else (0,)*4
        if k:F[k]={'c':c,'e':int(e),'s':s}
    for f in sorted(glob.glob('food/[1-9].src')):
        for l in open(f,encoding='utf8').read().split('\n'):
            if not l:continue
            if l[0]=='@':
                cur,c,he,en,s,_=l[1:].split('|');assert cur not in F,cur;F[cur]={'c':c,'n':pair(he,en),'s':s,'g':[]};D[cur]={};continue
            a,b=[x.strip() for x in l[2:].split(' || ')];assert re.search('[א-ת]',a) and not re.search('[א-ת]',b),l
            if l[0]=='g':F[cur]['g']=[[pair(x.rsplit('=',1)[0].strip(),y.rsplit('=',1)[0].strip()),int(x[-1])] for x,y in zip(a.split('; '),b.split('; '))]
            else:D[cur][l[0]]=(a,b)
    O='../site/data/f/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O);hh=hashlib.md5()
    P=lambda s:[(lambda q:[q[0].strip(),q[1].strip()] if len(q)>1 else ['',q[0].strip()])(x.strip().split(':',1)) for x in s.split(';')]
    for k,x in sorted(D.items()):
        assert set(x)==set('icpkw'),k
        s=J({g:{q:(P(v[j]) if q=='p' else v[j]) for q,v in x.items()} for j,g in enumerate(('he','en'))});hh.update(s.encode());open(O+k+'.json','w',encoding='utf8').write(s)
    open('../site/food.js','w',encoding='utf8').write('// מזונות וכלים למטבח המרפא. נבנה מ־i18n/food, הטקסט הארוך ב־data/f\nconst FD='+J(F)+',FDV="'+hh.hexdigest()[:8]+'";\n')
    p='../site/photos.js';t=open(p,encoding='utf8').read();t=re.sub(r'\n?Object\.assign\(PH,\{/\*food\*/.*?\}\);\n','\n',t,flags=re.S).rstrip()+'\n';E={}
    for l in open('food/ph.txt',encoding='utf8').read().strip().split('\n'):
        k,f,a,c,*s=l.split('|');m=hashlib.md5(f.replace(' ','_').encode()).hexdigest();E['fd-'+k[2:]]=[f,a,c,m[0]+'/'+m[:2]]+([1] if s else [])
    open(p,'w',encoding='utf8').write(t+'Object.assign(PH,{/*food*/'+J(E)[1:]+');\n');print(len(F),'foods',len(E),'food photos')
