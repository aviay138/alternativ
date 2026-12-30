import re,json,numpy as np,io
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from playwright.sync_api import sync_playwright as P
W=json.loads(re.search(r'const WORLD=(\{.*?\});?\s*$',open('/home/claude/site/world.js').read(),re.S)[1])
for k,v in W.items():
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',v)] if not re.search('[a-z]',v.replace('Z','').replace('L','')) else []
    print(k,len(v),(min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2])) if n else 'rel')
import os
B={'land':(0,17,1000,405,2700),'il':(586.2,153,608.2,172,1100),'cr':(257.9,215.4,277.7,229.9,1200),'pt':(473.7,129.3,491.6,151.3,900),'ca':(200.2,175.2,294.3,236,1300),'eu':(471.3,72.4,577.6,158.2,1400)}
hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
O='/home/claude/site/art/w/';os.makedirs(O,exist_ok=True)
with P() as p:
    b=p.chromium.launch()
    for k,(x0,y0,x1,y1,w) in B.items():
        h=round(w*(y1-y0)/(x1-x0));g=b.new_page(viewport={'width':w,'height':h})
        g.set_content(f'<body style="margin:0;background:#fff"><svg width="{w}" height="{h}" viewBox="{x0} {y0} {x1-x0} {y1-y0}" preserveAspectRatio="none" style="display:block"><path d="{W[k]}" fill="#000"/></svg>')
        a=1-np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('L'),float)/255;g.close()
        r=np.random.default_rng(4);yy,xx=np.mgrid[0:h,0:w].astype(float);n=lambda s:(lambda q:(q-q.mean())/q.std())(gaussian_filter(r.standard_normal((h,w)),s))
        t=map_coordinates(n((1.4,34)),[(yy+xx*-.12)%(h-1),xx],order=1,mode='wrap');lo=n((50,90));m=np.clip(.35+.3*lo,0,1)[...,None]
        rgb=np.clip((hx('#7fa58d')*(1-m)+hx('#a9c6b0')*m)*(1+.07*t[...,None]),0,1)
        Image.fromarray((np.dstack([rgb,a*np.clip(1.6-.5*np.maximum(t,0)**1.5,.35,1)])*255).astype('uint8'),'RGBA').save(O+k+'.webp',quality=62,method=6);print(k,w,h,os.path.getsize(O+k+'.webp'))
