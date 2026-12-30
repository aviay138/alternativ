from PIL import Image,ImageDraw
import subprocess,sys,time
from playwright.sync_api import sync_playwright as P
O='/home/claude/pub/app/';m=Image.open('/home/claude/site/art/mark.webp').convert('RGBA');bb=m.getbbox();m=m.crop(bb)
pp=Image.open('/home/claude/site/art/paper-day.webp').convert('RGBA')
def ic(n,k):
    b=Image.new('RGBA',(n,n),'#f4efe3')
    for x in range(0,n,pp.width):
        for y in range(0,n,pp.height):b.alpha_composite(pp,(x,y))
    s=k*n/max(m.size);q=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS);b.alpha_composite(q,((n-q.width)//2,(n-q.height)//2));return b.convert('RGB')
ic(512,.7).save(O+'512.png');ic(512,.7).resize((192,192),Image.LANCZOS).save(O+'192.png');ic(512,.52).save(O+'mask.png');ic(512,.7).resize((256,256),Image.LANCZOS).save('/home/claude/pub/icon.png')
for i in('feelings','herbs','practice','map'):
    b=Image.new('RGBA',(96,96),'#f4efe3');a=Image.open(f'/home/claude/site/art/i/{i}.webp').convert('RGBA').resize((92,92),Image.LANCZOS);b.alpha_composite(a,(2,2));b.convert('RGB').save(O+i+'.png')
three=open('/home/claude/geo/node_modules/three/build/three.min.js').read()
s=subprocess.Popen([sys.executable,'-m','http.server','8171','-d','/home/claude/site'],stdout=-3,stderr=-3);time.sleep(1)
try:
    with P() as p:
        g=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']).new_page(user_agent='bot',viewport={'width':390,'height':844},device_scale_factor=2)
        g.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='text/javascript'));g.route('https://upload.wikimedia.org/**',lambda r:r.abort())
        g.goto('http://localhost:8171/index.html');g.wait_for_timeout(9000);g.screenshot(path=O+'s1.png')
        g.evaluate("location.hash='kitchen'");g.wait_for_timeout(1200);g.evaluate("document.getElementById('e-0').scrollIntoView()");g.wait_for_timeout(1200);g.screenshot(path=O+'s2.png')
        g.evaluate("location.hash='g-merid'");g.wait_for_timeout(1500);g.evaluate("document.querySelector('.clk svg').scrollIntoView({block:'center'})");g.wait_for_timeout(1200);g.screenshot(path=O+'s3.png')
        g.evaluate("location.hash='app'");g.wait_for_timeout(1500);g.screenshot(path='/tmp/appv.png',full_page=True)
finally:s.kill()
for i in(1,2,3):Image.open(O+f's{i}.png').convert('P',palette=Image.ADAPTIVE,colors=200).save(O+f's{i}.png',optimize=True)
w=Image.new('RGB',(1700,1700),'white')
for i in(1,2,3):w.paste(Image.open(O+f's{i}.png').convert('RGB').resize((390,844)),((i-1)*400,0))
a=Image.open('/tmp/appv.png').convert('RGB');a=a.resize((390,a.height//2));w.paste(a.crop((0,0,390,1700)),(1210,0))
for i,n in enumerate(('512','mask','192')):w.paste(Image.open(O+n+'.png').resize((190,190)),(i*210,900))
w.save('/tmp/app.png')
