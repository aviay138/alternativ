# herbs2.src -> site/herbs2.js + book/he7.src,en7.src . שורה ראשונה: @id|עברית|לטינית|אנגלית|דגלים|צורה ; g שימוש=דרגה ; i פתיח b איך לקחת s סיפור r מחקר w זהירות, הכול "עברית || English"
import json,re
N=dict(aloe='aloe-vera',astragalus='astragalus',bilberry='bilberry',blackcohosh='black-cohosh',boswellia='boswellia',vitex='chasteberry',cinnamon='cinnamon',cranberry='cranberry',dandelion='dandelion',echinacea='echinacea',elder='elderberry',fenugreek='fenugreek',garlic='garlic',greentea='green-tea',hawthorn='hawthorn',licorice='licorice-root',milkthistle='milk-thistle',redclover='red-clover',sawpalmetto='saw-palmetto',primrose='evening-primrose-oil',flax='flaxseed-and-flaxseed-oil',goldenseal='goldenseal',mistletoe='european-mistletoe',pineapple='bromelain',teatree='tea-tree-oil',bitterorange='bitter-orange',pomegranate='pomegranate',mulberry='white-mulberry-leaf',grape='grape-seed-extract')
COL=dict(daisy='#fff',leaf='#7f9c6b',root='#b98b4e',spike='#8d7fb8',umbel='#e9dfa8')
def build(pair):
    H={};X={};S={};bh=[];be=[];cur=None
    for n,l in enumerate(open('herbs2.src',encoding='utf8').read().split('\n')+open('herbs3.src',encoding='utf8').read().split('\n'),1):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='@':
            i,he,la,en,fl,k=l[1:].split('|');cur=i;assert i not in H
            H[i]={'n':pair(he,en),'l':la,'t':'','w':'','f':[f for f in fl.split(',') if f],'q':la.replace('× ',''),'c':COL[k],'k':k};X[i]={'g':[],'alt':[],'src':[]}
            if i in N:S['nc_'+i]=[pair('NCCIH: '+he,'NCCIH: '+en),'https://www.nccih.nih.gov/health/'+N[i]];X[i]['src']=['nc_'+i]
            continue
        c,r=l[0],l[2:];a,b=[x.strip() for x in r.split(' || ')];assert not re.search('[א-ת]',b) and re.search('[א-ת]',a),(n,l)
        if c=='g':
            A,B=[[y.strip().rsplit('=',1) for y in x.split('; ')] for x in(a,b)];assert len(A)==len(B) and all(p[1]==q[1] for p,q in zip(A,B)),n
            X[cur]['g']=[[pair(p[0],q[0]),int(p[1])] for p,q in zip(A,B)]
            f=lambda L,s:', '.join(re.split('[,:]',p[0])[0] for p in L)
            H[cur]['t']=pair(f(A,0),f(B,0))
        elif c=='i':X[cur]['i']=pair(a,b)
        elif c=='b':X[cur]['best']=pair(a,b)
        elif c=='r':X[cur]['re']=pair(a,b)
        elif c=='w':H[cur]['w']=pair(a,b)
        elif c=='s':bh.append(f'@h-{cur}\nf> {a}\n');be.append(f'@h-{cur}\nf> {b}\n')
    for i in H:assert H[i]['w'] and H[i]['t'] and all(k in X[i] for k in('i','best','re')),i
    J=lambda x:json.dumps(x,ensure_ascii=False)
    P=lambda D:",\n".join(f'{k}:{J(v)}' for k,v in D.items())
    open('../site/herbs2.js','w',encoding='utf8').write("// עוד צמחי מרפא. נבנה מ־i18n/herbs2.src\nObject.assign(SRC,"+J(S)+");\nObject.assign(HERBS,{\n"+P(H)+"\n});\nObject.assign(HX,{\n"+P(X)+"\n});\n")
    open('../book/he7.src','w',encoding='utf8').write('\n'.join(bh));open('../book/en7.src','w',encoding='utf8').write('\n'.join(be));print(len(H),'new herbs')
