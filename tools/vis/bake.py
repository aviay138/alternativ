# icons.js -> גיליונות art/v/N.webp (8 על 8 ציורים, 200 פיקסל) + vis.json עם המיקום של כל שם
import json,io,os,sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from playwright.sync_api import sync_playwright as P
js=open('icons.js').read();Z=280;S=232;M=(Z-S)//2
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':S*8,'height':S*8})
    g.set_content(f'<body style="margin:0"><div id="g" style="display:grid;grid-template-columns:repeat(8,{S}px)"></div><style>svg{{width:{S}px;height:{S}px;display:block}}</style><script>(()=>{{{js};window.Q=Q}})()</script>')
    ids=g.evaluate('Object.keys(Q)');dab=g.evaluate('Object.values(Q).map(x=>x[0])');sh=[]
    for n in range(0,len(ids),64):
        g.evaluate(f'document.getElementById("g").innerHTML=Object.values(Q).slice({n},{n+64}).map(x=>`<svg viewBox="0 0 100 100">${{x[1]}}</svg>`).join("")');sh.append(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA'))
O='/home/claude/site/art/v/';os.makedirs(O,exist_ok=True);[os.remove(O+f) for f in os.listdir(O)];yy,xx=np.mgrid[0:Z,0:Z].astype(float)
nz=lambda r,s:(lambda q:(q-q.mean())/q.std())(gaussian_filter(r.standard_normal((Z,Z)),s))
D={k:Image.open(f'/home/claude/site_v2/art/dab-{v}.webp').convert('RGBA').resize((int(Z*.96),int(Z*.78)),Image.LANCZOS) for k,v in dict(c='camel',m='mint',s='sage').items()}
out=[Image.new('RGBA',(1600,1600),(0,0,0,0)) for _ in sh]
for n,i in enumerate(ids):
    r=np.random.default_rng(n+900);a=np.zeros((Z,Z,4));q=n%64;x,y=(q%8)*S,(q//8)*S
    a[M:M+S,M:M+S]=np.asarray(sh[n//64].crop((x,y,x+S,y+S)),float)/255
    dx=nz(r,9)*1.4+nz(r,2.2)*.5;dy=nz(r,9)*1.4+nz(r,2.2)*.5
    al=map_coordinates(a[...,3],[yy+dy,xx+dx],order=1);rgb=np.stack([map_coordinates(a[...,c]*a[...,3],[yy+dy,xx+dx],order=1) for c in range(3)],-1)/np.maximum(al,1e-3)[...,None]
    t=nz(r,(1.1,26));t=map_coordinates(t,[(yy+xx*(-.22)+6*np.sin(xx/60))%(Z-1),xx],order=1,mode='wrap')
    rgb=np.clip(rgb*(1+.075*t[...,None])+.018*t[...,None],0,1);al=al*np.clip(1.85-.55*np.maximum(t,0)**1.5,.2,1)
    d=D[dab[n]].rotate([-14,6,-5,11,-9][n%5],resample=Image.BICUBIC)
    if n%2:d=d.transpose(Image.FLIP_LEFT_RIGHT)
    d=d.copy();d.putalpha(d.getchannel('A').point(lambda v:int(v*.55)));base=Image.new('RGBA',(Z,Z),(0,0,0,0));base.alpha_composite(d,((Z-d.width)//2,(Z-d.height)//2+8))
    base.alpha_composite(Image.fromarray((np.dstack([rgb,np.clip(al,0,1)])*255).astype('uint8'),'RGBA'))
    base.resize((180,180),Image.LANCZOS).save(O+i+'.webp',quality=66,method=6);out[n//64].paste(base.resize((200,200),Image.LANCZOS),((q%8)*200,(q//8)*200))
for n,o in enumerate(out):
    pv=Image.new('RGB',(1600,1600),'#f4efe3');pv.paste(o,(0,0),o);pv.save(f'/tmp/v{n}.png')
json.dump({i:n for n,i in enumerate(ids)},open('vis.json','w'))
