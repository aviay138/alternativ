import subprocess,sys,time
from playwright.sync_api import sync_playwright as P
srv=subprocess.Popen([sys.executable,'-m','http.server','8177','-d','/home/claude/pub'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with P() as p:
    b=p.chromium.launch()
    for w,h in((390,844),(1440,900)):
      g=b.new_page(viewport={'width':w,'height':h},user_agent='bot',service_workers='block')
      g.on('pageerror',lambda e:print('ERR',e) if 'THREE' not in str(e) else 0);g.on('response',lambda r:print('404',r.url) if r.status==404 else 0)
      g.route('https://**',lambda r:r.abort());g.goto('http://localhost:8177/index.html');g.wait_for_timeout(2500)
      for lang in('he','en'):
        if lang=='en':g.evaluate("location.hash='home'");g.wait_for_timeout(300);g.click('.bar .lang');g.wait_for_timeout(2500)
        for v in g.evaluate("['home','heal','herbs'].concat(TOPICS.map(x=>'x-'+x[0]),Object.keys(HERBS).map(x=>'h-'+x))"):
          g.evaluate(f"location.hash='{v}'");g.wait_for_timeout(350 if v[0]=='x' else 90)
          o=g.evaluate("({ov:document.documentElement.scrollWidth-innerWidth,he:LANG==='en'?(document.body.innerText.replace(/עברית/g,'').match(/[א-ת][^\\n]{0,30}/g)||[]).slice(0,3):[],h:document.querySelector('#page h1')?.textContent,x:document.querySelectorAll('#page .sub').length,t:document.title,dead:[...document.querySelectorAll('#page a[href^=\"#\"]')].filter(a=>a.hash==='#').length})")
          if o['ov']>1 or o['he'] or (v[0]=='x' and o['x']<7) or (v!='home' and not o['h']) or 'undefined' in o['t']:print(w,lang,v,o)
        for q in(['אקנה','אדהד','טחורים','דלקת בשתן','רוזמרין','קדחת הנילוס','כאב ראש'] if lang=='he' else ['acne','panic attack','rosemary','headache']):
          r=g.evaluate("q=>{document.getElementById('find').showModal();const e=document.getElementById('q');e.value=q;e.dispatchEvent(new Event('input'));const t=[...document.querySelectorAll('#res h3,#res a b')].slice(0,4).map(x=>x.textContent);document.getElementById('find').close();return t}",q)
          if w==390:print(q,r)
      g.evaluate("location.hash='home'");g.wait_for_timeout(300);g.click('.bar .lang');g.wait_for_timeout(1500)
      for i,s in(('heal','heal'),('x-acne','x'),('h-tulsi','t'),('herbs','herbs')):
        g.evaluate(f"location.hash='{i}'");g.wait_for_timeout(1500);g.screenshot(path=f'/tmp/h{w}{s}.png')
        if s=='x':g.screenshot(path=f'/tmp/h{w}xf.png',full_page=True)
      g.goto('http://localhost:8177/en/heal/acne/');g.wait_for_timeout(600);g.screenshot(path=f'/tmp/h{w}s.png');print('static ov',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
      g.goto('http://localhost:8177/heal/');g.wait_for_timeout(600);print('static ov',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
finally:srv.kill()
