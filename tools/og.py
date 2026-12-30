from playwright.sync_api import sync_playwright as P
import subprocess,sys,time
srv=subprocess.Popen([sys.executable,'-m','http.server','8131','-d','/home/claude/pub'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
three=open('/home/claude/geo/node_modules/three/build/three.min.js').read()
try:
  with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    g=b.new_page(user_agent='bot',viewport={'width':1200,'height':630},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='text/javascript'))
    g.goto('http://localhost:8131/index.html')
    g.add_style_tag(content='#railb,.bar,.dock{display:none!important}.hero{min-height:630px!important;height:630px}.hero .w{padding-top:86px!important}.hero .ask,.hero .row{opacity:0}.hero h1{font-size:118px!important}.hero .sub{font-size:27px!important;max-width:22ch!important}.hero .w::before{content:"אלטרנטיב";display:block;font:400 50px/62px Bellefair;padding-right:74px;background:url(art/mark.webp) right/62px no-repeat;margin-bottom:26px}')
    g.wait_for_timeout(9500);g.screenshot(path='/home/claude/og.png')
    q=b.new_page(viewport={'width':512,'height':512});q.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='text/javascript'));q.goto('http://localhost:8131/index.html')
    q.set_content('<body style="margin:0">'+open('/home/claude/site/icon.svg').read().replace('<svg ','<svg width="512" height="512" style="display:block" '));q.screenshot(path='/home/claude/pub/icon.png')
finally: srv.kill()
from PIL import Image
i=Image.open('/home/claude/og.png').convert('RGB').resize((1200,630),Image.LANCZOS);i.save('/home/claude/pub/og.jpg',quality=86);Image.open('/home/claude/pub/icon.png').resize((256,256),Image.LANCZOS).save('/home/claude/pub/icon.png')
c=Image.new('RGB',(1470,630));c.paste(i,(0,0));c.paste(Image.open('/home/claude/pub/icon.png').convert('RGB'),(1207,0));c.save('/home/claude/ogc.png')
