# book/*.src -> site/book.js + book-en.js . כל בלוק: @מזהה, ואז שורות "אות> פסקה". האותיות מוסברות ב־BH שב־app.js
import re,json,glob,sys
D='/home/claude/book/'
def rd(fs):
    o={}
    for f in sorted(fs):
        k=None
        for n,l in enumerate(open(f,encoding='utf8'),1):
            l=l.strip()
            if not l:continue
            if l[0]=='@':k=l[1:];assert k not in o,k;o[k]=[];continue
            m=re.match(r'([a-km])> (.+)$',l);assert m,(f,n,l[:60]);o[k].append([m[1],m[2]])
    return o
h=rd(glob.glob(D+'he*.src'));e=rd(glob.glob(D+'en*.src'))
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('],"','],\n"')
open('/home/claude/site/book.js','w',encoding='utf8').write('// הסבר מלא לכל פריט. נוצר מ־book/*.src\nconst BOOK='+j(h)+';\n')
for k in h:
    if k not in e:e[k]=[]
open('/home/claude/site/book-en.js','w',encoding='utf8').write('const BOOK_EN='+j(e)+';\n')
print(len(h),'he',sum(len(p[1].split()) for v in h.values() for p in v),'words; missing en',[k for k in h if not e[k]][:400] if '-v' in sys.argv else sum(not e[k] for k in h),'extra',set(e)-set(h))
print('hebrew in en',[k for k,v in e.items() for p in v if re.search('[א-ת]',p[1])][:9])
