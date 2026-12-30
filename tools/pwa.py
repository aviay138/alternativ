import subprocess,sys,time
from playwright.sync_api import sync_playwright as P
s=subprocess.Popen([sys.executable,'-m','http.server','8181','-d','/home/claude/pub'],stdout=-3,stderr=-3);time.sleep(1)
try:
    with P() as p:
        c=p.chromium.launch().new_context(user_agent='bot',viewport={'width':390,'height':844});g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://localhost:8181/');g.wait_for_timeout(5000)
        print('sw',g.evaluate("navigator.serviceWorker.controller?.state"));d=c.new_cdp_session(g);print('install errors',d.send('Page.getInstallabilityErrors'));m=d.send('Page.getAppManifest');print('manifest errors',m.get('errors'))
        g.evaluate("navigator.serviceWorker.controller.postMessage('all')");g.wait_for_timeout(9000)
        print(g.evaluate("(async()=>{const k=await caches.keys();return [k,(await (await caches.open(k[0])).keys()).length]})()"))
        s.kill();time.sleep(1);c.set_offline(True)
        g.reload();g.wait_for_timeout(2500);print('offline title',g.title(),g.inner_text('h1'));g.screenshot(path='/tmp/off0.png')
        for i in('kitchen','map','g-merid','h-ginger','insomnia'):
            g.evaluate(f"location.hash='{i}'");g.wait_for_timeout(1200);print(i,g.inner_text('#page h1'),g.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.src.includes('localhost')).length"))
        g.evaluate("location.hash='home'");g.wait_for_timeout(500);g.click('.bar .lang');g.wait_for_timeout(1500);print('en offline',g.inner_text('h1'))
finally:s.kill()
