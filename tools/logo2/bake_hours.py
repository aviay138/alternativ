# סמל "לוטוס השעות": mark.webp (קבוע), mark0+markp (חי, העלה האדום מסתובב לפי השעה), art/p (עלים למופע הכניסה), icon.svg
import io,sys;from marks import *
OUT='/home/claude/site/art/';import os;os.makedirs(OUT+'p',exist_ok=True)
def star():return ''.join(pet(i*30+15,40,7.6,H,100,100) for i in range(12))+O(100,100,13,K)+O(100,100,5.5,W)
def rings(red=None):
    q=''.join(pet(i*30+15,88,15,S if i%2 else M,100,100) for i in range(12))
    return q+''.join(pet(i*30,76,14.5,R if i==red else [G,C,G,M][i%4],100,100)+vein(i*30,74,cy=100,sw=2) for i in range(12))
N=640
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':N,'height':N})
    def shot(svg,vb,w,h):
        g.set_viewport_size({'width':w,'height':h});g.set_content(f'<body style="margin:0"><svg width="{w}" height="{h}" viewBox="{vb}" style="display:block">{svg}</svg>');return Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
    vb='8 8 184 184'
    for n,s,seed in(('mark',rings(2)+star(),4),('mark0',rings()+star(),4)):
        im=texture(shot(s,vb,N,N),seed,N,.7);im.resize((260,260),Image.LANCZOS).save(OUT+n+'.webp',quality=88)
        im.save(f'{n}.png')
    a=texture(shot(pet(0,78,15.5,R,100,100)+vein(0,76,cy=100,sw=2.2),vb,N,N),9,N,.7);c=np.asarray(shot(star(),vb,N,N))[...,3];q=np.asarray(a).copy();q[...,3]=(q[...,3]*(1-c/255.)).astype('uint8')
    Image.fromarray(q).resize((260,260),Image.LANCZOS).save(OUT+'markp.webp',quality=88)
    for i,(n,f) in enumerate(dict(s=S,m=M,g=G,c=C,h=H,r=R).items()):
        im=shot(pet(0,100,18,f,0,0)+vein(0,100,cx=0,cy=0,sw=1.8,o=.6),'-27 -104 54 108',480,480) # רוחב/גובה נשמרים בתוך ריבוע
        im=texture(im,20+i,480,1.0);bb=(120,0,360,480);im.crop(bb).resize((180,360),Image.LANCZOS).save(OUT+f'p/{n}.webp',quality=86)
open('/home/claude/site/icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#f4efe3"/><g transform="translate(-2 -2) scale(.52)">{rings(2)}{star()}</g></svg>')
w=Image.new('RGB',(1000,420),'#f4efe3')
for i,n in enumerate(('mark','mark0','markp')):
    a=Image.open(OUT+n+'.webp').convert('RGBA');w.paste(a,(i*270,10),a);b=a.resize((36,36),Image.LANCZOS);w.paste(b,(i*50,300),b)
for i,n in enumerate('smgchr'):a=Image.open(OUT+f'p/{n}.webp').convert('RGBA').resize((90,180));w.paste(a,(300+i*100,240),a)
w.save('/tmp/m.png')
