import io,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,map_coordinates
from playwright.sync_api import sync_playwright as P
G,M,S,C,H,K,W,R,B='#28614f','#7fa58d','#b9cfb8','#c4975c','#e0b45c','#17352b','#fbf6e8','#b5452f','#8f4d2c'
PK,PD='#d98f84','#b9604f'
def pet(a,l,w,f,cx=100,cy=120,tip=.0,sw=''):  # עלה כותרת מהמרכז, בזווית a (0 למעלה)
    d=f'M0 0C{-w} {-l*.28} {-w*.92} {-l*.72} 0 {-l}C{w*.92} {-l*.72} {w} {-l*.28} 0 0Z'
    return f'<path d="{d}" fill="{f}" {sw} transform="translate({cx} {cy}) rotate({a})"/>'
def vein(a,l,f=W,cx=100,cy=120,o=.55,sw=1.6):return f'<path d="M0 {-l*.22}L0 {-l*.8}" stroke="{f}" stroke-width="{sw}" stroke-linecap="round" opacity="{o}" transform="translate({cx} {cy}) rotate({a})"/>'
O=lambda x,y,r,f,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def eye(x,y,w,h,iris=G,r=None):
    r=r or h*.86;return f'<path d="M{x-w} {y}Q{x} {y-h*2.05} {x+w} {y}Q{x} {y+h*2.05} {x-w} {y}Z" fill="{W}"/>'+O(x,y,r,iris)+O(x,y,r*.5,K)+O(x+r*.32,y-r*.34,r*.2,W)+f'<path d="M{x-w-3} {y}Q{x} {y-h*2.2} {x+w+3} {y}" fill="none" stroke="{K}" stroke-width="3.4" stroke-linecap="round"/>'
def lotus(cy=132,k=1,cols=(M,G,C,PK),z=1):
    q='';A=[(-84,78,17),(84,78,17),(-62,88,21),(62,88,21),(-40,94,24),(40,94,24),(-19,98,25),(19,98,25)]
    f=[cols[0],cols[0],cols[1],cols[1],cols[2],cols[2],cols[3],cols[3]]
    for (a,l,w),c in zip(A,f):q+=pet(a,l*z,w*z,c,100,cy)+vein(a,l*z,cy=cy)
    return q
mk={}
# 1 הלוטוס הער: לוטוס שבלבו עין פקוחה
mk['awake']=lotus(cols=(S,G,M,C))+pet(0,102,30,H,100,132)+f'<path d="M34 142C60 158 140 158 166 142" stroke="{G}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M62 157C84 165 116 165 138 157" stroke="{M}" stroke-width="4" fill="none" stroke-linecap="round"/>'+eye(100,96,33,13.5)
mk['awake0']=lotus(cols=(S,G,M,C))+pet(0,102,30,H,100,132)+f'<path d="M34 142C60 158 140 158 166 142" stroke="{G}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M62 157C84 165 116 165 138 157" stroke="{M}" stroke-width="4" fill="none" stroke-linecap="round"/>'
# 2 לוטוס השעות: 12 עלים, עלה לכל שעה
q=''
for i in range(12):q+=pet(i*30+15,84,15,S if i%2 else M,100,100)
for i in range(12):q+=pet(i*30,72,14,[G,C,G,M][i%4] if i!=2 else R,100,100)+vein(i*30,72,cy=100)
for i in range(8):q+=pet(i*45,38,9,H,100,100)
mk['hours']=q+O(100,100,13,K)+O(100,100,5.5,W)
# 3 האדם־לוטוס: מישהו יושב, והרגליים הן עלים
q=O(100,62,60,H,'opacity=".9"')+pet(-78,86,18,S,100,150)+pet(78,86,18,S,100,150)+pet(-58,74,19,M,100,150)+pet(58,74,19,M,100,150)
q+=O(100,46,15,K)+f'<path d="M100 64C122 64 128 84 126 104C124 122 114 132 114 142H86C86 132 76 122 74 104C72 84 78 64 100 64Z" fill="{G}"/><path d="M76 82C56 98 50 118 62 138M124 82C144 98 150 118 138 138" stroke="{G}" stroke-width="10" fill="none" stroke-linecap="round"/>'
q+=f'<path d="M22 150C46 122 86 132 100 148C114 132 154 122 178 150C150 176 116 170 100 160C84 170 50 176 22 150Z" fill="{C}"/>'+pet(0,34,10,H,100,122)+pet(-32,28,8,W,100,122)+pet(32,28,8,W,100,122)
mk['person']=q
# 4 היד הפורחת
q=''
for a,l,w,c in((-46,84,14,M),(-20,104,14,G),(0,112,14,G),(20,106,14,G),(42,92,14,M)):q+=pet(a*.62,l,w,c,100+a*.42,112)
q+=f'<path d="M66 104C60 132 74 156 82 176H122C132 156 142 128 134 104C122 90 78 90 66 104Z" fill="{G}"/><path d="M134 122C146 116 158 104 166 92C174 98 166 128 138 148Z" fill="{G}"/>'
for i in range(8):q+=pet(i*45,25,7,H if i%2 else C,100,130)
mk['hand']=q+O(100,130,6,W)
# 5 נחש ולוטוס
q=f'<path d="M100 190V88" stroke="{G}" stroke-width="7" stroke-linecap="round"/>'+''.join(pet(a,l*.72,w*.8,c,100,92) for a,l,w,c in((-80,80,18,S),(80,80,18,S),(-54,90,22,M),(54,90,22,M),(-28,96,24,G),(28,96,24,G),(0,100,24,C)))
q+=f'<path d="M100 186C62 180 66 158 100 152S138 128 104 120S70 104 84 96" stroke="{H}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M84 97C70 100 64 88 74 82C84 78 94 86 92 94Z" fill="{H}"/>'+O(78,88,2.4,K)+f'<path d="M69 86L60 82M69 86L61 90" stroke="{R}" stroke-width="2.4" stroke-linecap="round"/>'
mk['snake']=q
# 6 לב־מים: לוטוס והשתקפות שהם לב אחד
q=''.join(pet(a,l,w,c,100,104) for a,l,w,c in((-66,76,20,M),(66,76,20,M),(-36,84,24,G),(36,84,24,G),(0,90,24,C)))
q+=f'<path d="M20 112H180" stroke="{K}" stroke-width="3.4" stroke-linecap="round"/>'+''.join(pet(180+a,l*.78,w*.9,c,100,120) for a,l,w,c in((-60,70,18,S),(60,70,18,S),(-32,78,20,S),(32,78,20,S)))+f'<path d="M100 178C66 154 60 132 78 126C90 123 98 130 100 138C102 130 110 123 122 126C140 132 134 154 100 178Z" fill="{R}"/>'
mk['heart']=q
def texture(im,seed,N,amt=1.0):
    a=np.asarray(im,float)/255;r=np.random.default_rng(seed);yy,xx=np.mgrid[0:N,0:N].astype(float);k=N/280
    n=lambda s:(lambda q:(q-q.mean())/q.std())(gaussian_filter(r.standard_normal((N,N)),s))
    dx=(n(9*k)*1.1+n(2.2*k)*.35)*k*amt;dy=(n(9*k)*1.1+n(2.2*k)*.35)*k*amt
    al=map_coordinates(a[...,3],[yy+dy,xx+dx],order=1);rgb=np.stack([map_coordinates(a[...,c]*a[...,3],[yy+dy,xx+dx],order=1) for c in range(3)],-1)/np.maximum(al,1e-3)[...,None]
    t=map_coordinates(n((1.1*k,26*k)),[(yy+xx*-.22+6*k*np.sin(xx/60/k))%(N-1),xx],order=1,mode='wrap')
    rgb=np.clip(rgb*(1+.075*t[...,None])+.018*t[...,None],0,1);al=al*np.clip(1.9-.5*np.maximum(t,0)**1.5,.3,1)
    return Image.fromarray((np.dstack([rgb,np.clip(al,0,1)])*255).astype('uint8'),'RGBA')
if __name__=='__main__':
    N=640
    with P() as p:
        g=p.chromium.launch().new_page(viewport={'width':N,'height':N})
        for i,(k,v) in enumerate(mk.items()):
            g.set_content(f'<body style="margin:0"><svg width="{N}" height="{N}" viewBox="0 0 200 200" style="display:block">{v}</svg>')
            texture(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA'),i+3,N).save(f'{k}.png')
        # לוח להצגה
        nm=[('awake','1. הלוטוס הער','בלב הפרח עין שנפקחת, ממצמצת ומסתכלת עליכם'),('hours','2. לוטוס השעות','12 עלים, אחד לכל שעה בשעון המרידיאנים'),('person','3. האדם־לוטוס','מי שיושב בשקט הוא עצמו הפרח'),('hand','4. היד הפורחת','יד מרפאת, והאצבעות הן עלים'),('snake','5. נחש ולוטוס','סמל הרפואה העתיק, שצמח ממנו פרח'),('heart','6. לב מתחת למים','מה שרואים למעלה, ומה שמחזיק מלמטה')]
        import base64
        b=lambda k:'data:image/png;base64,'+base64.b64encode(open(k+'.png','rb').read()).decode()
        f='file:///home/claude/site/fonts/bellefair-hebrew-400-normal.woff2'
        fd='data:font/woff2;base64,'+base64.b64encode(open('/home/claude/site/fonts/bellefair-hebrew-400-normal.woff2','rb').read()).decode()
        fh='data:font/woff2;base64,'+base64.b64encode(open('/home/claude/site/fonts/heebo-hebrew-400-normal.woff2','rb').read()).decode()
        g.set_viewport_size({'width':1080,'height':1720});g.set_content(f'<style>@font-face{{font-family:B;src:url({fd})}}@font-face{{font-family:H;src:url({fh})}}body{{margin:0;background:#f4efe3;color:#1d2e28;direction:rtl;display:grid;grid-template-columns:1fr 1fr;gap:26px 30px;padding:40px;font:23px/1.4 H,Arial}}div{{position:relative;padding:20px 24px 24px;background:#fbf8f0;border:1px solid #cfc6b0}}b{{font:400 46px/1.1 B;display:block}}img.l{{width:320px;height:320px;display:block;margin:auto}}img.s{{position:absolute;left:18px;top:18px;width:58px;height:58px}}</style>'+''.join(f'<div><img class="l" src="{b(k)}"><img class="s" src="{b(k)}"><b>{t}</b>{d}</div>' for k,t,d in nm));g.wait_for_timeout(500);g.screenshot(path='logos.png',full_page=True)
