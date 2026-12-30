exec(open('/home/claude/t5.py').read().split('try:')[0].replace('8126','8160'))
import io,re
from PIL import Image,ImageDraw
im=Image.new('RGB',(960,720),'#7a9d5a');d=ImageDraw.Draw(im)
for i in range(14):d.ellipse((i*70,(i*137)%600,i*70+140,(i*137)%600+140),fill=['#d9b24a','#b8cf8a','#5a7d3a','#e8e0c0'][i%4])
bf=io.BytesIO();im.save(bf,'JPEG');ph=bf.getvalue()
# לשון לדוגמה
t=Image.new('RGB',(800,1000),'#e6c3ad');q=ImageDraw.Draw(t);q.ellipse((180,200,620,880),fill='#cf7f80');q.ellipse((290,260,510,640),fill='#e6dcd2');q.rectangle((330,120,470,190),fill='#f4f1ea');t.save('/tmp/tg.png')
try:
  with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    last=None
    for w,h in((1440,900),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text) if m.type=='error' else None)
        g.on('response',lambda q:print('404',q.url) if q.status==404 else None);g.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='text/javascript'));g.route('https://upload.wikimedia.org/**',lambda r:r.fulfill(body=ph,content_type='image/jpeg'))
        g.add_init_script("Object.defineProperty(document,'startViewTransition',{value:undefined})");g.goto('http://localhost:8160/index.html#herbs');g.wait_for_timeout(2500)
        for lang in('he','en'):
            if lang=='en':g.evaluate("location.hash='home'");g.wait_for_timeout(300);g.click('.bar .lang');g.wait_for_timeout(2500)
            for i in g.evaluate('Object.keys(HERBS).map(x=>"h-"+x).concat(Object.keys(POINTS).map(x=>"p-"+x),Object.keys(WAYS).map(x=>"g-"+x),Object.keys(BOOK).filter(x=>!/^[hpg]-/.test(x)).map(x=>"i-"+x),["ways","tongue","dosha"],C.map(c=>c.id),STAGES.map(x=>"life-"+x.id),["home","life","map","meals","make","cacao","dance","points","roots","track","sheet","method","herbs","kitchen","lab","practice","soul","rambam","know","healers","remind","safety","what","body"])'):
                g.evaluate(f'location.hash="{i}"');g.wait_for_timeout(60)
                if g.locator('[data-exa]').count():g.evaluate("document.querySelector('[data-exa]').click()")
                o=g.evaluate(CH)
                h1=g.evaluate("document.querySelector('#page h1')?.textContent");
                if i!='home' and (h1==last or not h1):print('same page?',i,h1)
                last=h1
                if o[:2]!=[0,False] or(lang=='en' and o[2:]!=[[],[]]):print(w,lang,i,o)
                nv=g.evaluate("[...document.querySelectorAll('#page .gr>article,#page .rec,#page .tb,#page .it,#page .steps>li,#page details.ex>summary,#page .chk label')].filter(e=>!e.querySelector('img,svg,.mini,.pho')).map(e=>e.textContent.trim().slice(0,30))")
                if nv and lang=='he' and w>1000:print('no visual',i,len(nv),nv[:6])
                if i!='home' and not g.locator('#rail .rn a').count():print('no next',i)
                t=g.evaluate("[...document.querySelectorAll('#page a[href^=\"#\"],#rail a')].map(a=>a.hash.slice(1)).filter(h=>!document.getElementById(h)&&!C.some(c=>c.id===h)&&!/^(home|feelings|app|i-.*|[cedmflayktwrbnqvuz]-.*|life.*|ways|tongue|dosha|herbs|points|kitchen|meals|make|lab|practice|soul|map|cacao|dance|roots|rambam|know|healers|remind|body|what|track|sheet|method|safety)$/.test(h)&&!(/^h-/.test(h)&&HERBS[h.slice(2)])&&!(/^p-/.test(h)&&POINTS[h.slice(2)])&&!(/^g-/.test(h)&&WAYS[h.slice(2)]))")
                if t:print('dead',i,t)
        g.evaluate("location.hash='home'");g.wait_for_timeout(300);g.click('.bar .lang');g.wait_for_timeout(1500)
        def shot(i,n=None,full=False):
            g.evaluate(f'location.hash="{i}"');g.wait_for_timeout(900);g.evaluate("(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)})()");g.wait_for_timeout(700);g.screenshot(path=f'/tmp/q{w}{n or i}.png',full_page=full)
        for i in('kitchen','meals','map','dance','roots','insomnia','soul','know','lab','g-cbt','life-baby','rambam','safety'):shot(i,full=True)
finally: srv.kill()
