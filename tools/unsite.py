# pub/ -> site/ : מחזיר את קבצי המקור מתוך המאגר החי (ההפך מ־publish.py), כדי לעבוד במחשב חדש
import os,re,shutil,json
O='/home/claude/pub/';S='/home/claude/site/'
shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
for f in os.listdir(O):
    if os.path.isfile(O+f) and f.endswith(('.js','.css','.svg')) and f!='sw.js' or f in('art','body','fonts'):
        (shutil.copytree if os.path.isdir(O+f) else shutil.copy)(O+f,S+f)
p=open(O+'tools/publish.py',encoding='utf8').read()
a=open(S+'app.js',encoding='utf8').read()
for m in re.finditer(r"a=a\.replace\(x,(\"(?:[^\"\\]|\\.)*\")\)",p):
    new=eval(m[1]);old=eval(re.findall(r'x=("(?:[^"\\]|\\.)*");',p[:m.start()])[-1]);assert a.count(new)==1,old;a=a.replace(new,old)
open(S+'app.js','w',encoding='utf8').write(a)
l=open(S+'lang.js',encoding='utf8').read();open(S+'lang.js','w',encoding='utf8').write(re.sub(r"en\.js\?v=\w+","en.js",l))
h=open(O+'index.html',encoding='utf8').read()
h=re.sub(r'<title>.*?</script>\n(?=<link rel="stylesheet")','<title>נוה</title>\n<meta name="claude:search" content="">\n<link rel="icon" type="image/svg+xml" href="icon.svg">\n',h,count=1,flags=re.S)
x='<a href="what/">מהי רפואה אלטרנטיבית?</a></p>';i=h.index(x);j=h.index('</p>',i+len(x))+4;h=h[:i]+'<a href="#what">מהי רפואה אלטרנטיבית?</a></p>'+h[j:]
open(S+'index.html','w',encoding='utf8').write(re.sub(r'(\.(?:js|css))\?[vd]=\w+',r'\1',h));print('ok')
