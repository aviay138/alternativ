// מופע הכניסה: לוטוס השעות נפתח, ומתוך הלב שלו יוצא כל מה שיש באתר. כל ציור הוא דלת.
// חדש כאן? פריט = [קובץ ציור, עמוד]. ציור של נושא נכתב 'i/שם'. להריץ שוב: Intro.play()
const Intro=(()=>{
const SCENE=[
 [()=>T("הצמחים זוכרים איך"),[['mint','h-peppermint'],['ginger','h-ginger'],['turmeric','h-turmeric'],['cactus','i-q-12'],['lemon','i-e-4'],['fennelb','h-fennel'],['leafy','i-e-7'],['flax','i-e-12'],['dryherb','i-u-dry'],['cocoab','cacao'],['mate','i-q-7'],['i/herbs','herbs']]],
 [()=>T("אוכל הוא אהבה"),[['pomegranate','i-e-3'],['kiwi','i-e-0'],['beet','i-e-6'],['soup','i-z-red'],['bread','i-u-sour'],['carrot','i-e-8'],['kraut','i-u-kraut'],['shak','i-z-shak'],['goldmilk','i-d-4'],['banana','i-e-5'],['walnut','i-e-13'],['shiitake','i-e-15']]],
 [()=>T("הגוף מדבר, ואפשר להקשיב"),[['needles','g-acup'],['massageh','g-massage'],['footbath','i-r-0'],['feet','i-w-0'],['breathe','practice'],['mat','g-yoga'],['i/taichi','g-taichi'],['i/tongue','tongue'],['i/muscles','g-muscle'],['i/merid','g-merid'],['i/points','points'],['i/insomnia','insomnia']]],
 [()=>T("בכל העולם יש אנשים שחיים ככה"),[['people3','map'],['temazcal','i-v-4'],['drum','i-v-6'],['earthg','i-v-0'],['house','map'],['rebozo','i-v-5'],['circle','i-r-2'],['bonds','i-k-bonds'],['i/roots','roots'],['herbbrush','i-v-3'],['i/map','map'],['i/life','life']]],
 [()=>T("לרקוד, לשיר, לישון טוב, לצחוק"),[['i/dance','dance'],['i/music','g-music'],['bedsleep','i-k-sleep'],['sunrise','i-r-6'],['dream','i-v-1'],['candle','i-l-candle'],['bath','i-l-bath'],['soap','i-l-melt'],['notes','i-t-8'],['newmoon','i-r-5'],['walk','i-k-move'],['i/soul','soul']]]];
const HRS=[()=>T("כיס המרה"),()=>T("הכבד"),()=>T("הריאות"),()=>T("המעי הגס"),()=>T("הקיבה"),()=>T("הטחול"),()=>T("הלב"),()=>T("המעי הדק"),()=>T("שלפוחית השתן"),()=>T("הכליות"),()=>T("מעטפת הלב"),()=>T("שלושת המחממים")];
const slot=()=>Math.floor((new Date().getHours()+1)%24/2);
const root=document.documentElement,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),
 out=x=>1-(1-clamp(x))**3,io=x=>{x=clamp(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2},back=x=>{x=clamp(x);return 1+2.2*(x-1)**3+1.2*(x-1)**2};
const cache={};const img=(u)=>cache[u]??=(()=>{const i=new Image;i.decoding='async';const v=u.startsWith('art/v/')&&window.VPACK?.[u.slice(6,-5)];i.src=v||u;return i})();
const ok=i=>i.complete&&i.naturalWidth;
let live=null;
// צליל: קערות שירה פשוטות, רק אם ביקשו
const Snd=()=>{let c=null,m;return{on(){c??=new(window.AudioContext||webkitAudioContext)();m=c.createGain();m.gain.value=.5;m.connect(c.destination);c.resume()},off(){m?.gain.setTargetAtTime(0,c.currentTime,.2);m=null},hit(f,v=.2){if(!c||!m)return;const t=c.currentTime;[[1,1,6],[2.71,.35,3.4],[1.004,.6,6],[5.1,.1,1.4]].forEach(([r,a,d])=>{const o=c.createOscillator(),g=c.createGain();o.frequency.value=f*r;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*a,t+.03);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(m);o.start(t);o.stop(t+d+.1)})},end(){if(c)setTimeout(()=>c.close(),2500)}}};
const play=(short)=>{if(live)return;
 const box=document.createElement('div');box.id='intro';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label',T("הכניסה לנוה"));
 box.innerHTML=`<canvas aria-hidden="true"></canvas><p class="say" aria-live="polite"></p><div class="end" hidden><p class="nm"><span class="nv">${T("נוה")}</span></p><p class="ln">${T("כל ציור כאן הוא דלת. געו באחד, או פשוט היכנסו.")}</p><button class="btn full go">${T("להיכנס")}</button></div><div class="top"><button class="btn sk">${T("לדלג")}</button><button class="btn sn" aria-pressed="false">${T("עם צליל")}</button></div>`;
 document.body.append(box);root.classList.add('introing');const back0=document.activeElement;
 const cv=box.querySelector('canvas'),x=cv.getContext('2d'),say=box.querySelector('.say'),end=box.querySelector('.end'),snd=Snd();
 let W,H,D,U,cx,cy;const size=()=>{D=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;U=Math.min(W,H*.8);cx=W/2;cy=H*(W<H?.4:.43)};size();addEventListener('resize',size);
 const dark=root.dataset.theme==='dark',bg=img(`art/paper-${dark?'night':'day'}.webp`),col=dark?'#1b2724':'#f4efe3',ink=dark?'#eef0e6':'#17352b',P={};for(const k of'smgchr')P[k]=img(`art/p/${k}.webp`);
 const items=SCENE.flatMap(([,l],s)=>l.map(([n,h],i)=>({im:img(n.startsWith('i/')?`art/${n}.webp`:`art/v/${n}.webp`),h,s,i,a:i*2.39996+s*.7,sp:.8+((i*37+s*11)%10)/22,X:0,Y:0,R:0})));
 // מקומות סופיים: טבעות סביב הפרח, לפי צורת המסך
 const seat=()=>{const r=[];const rx=W*.5,ry=H*.5,sz=clamp(Math.sqrt(W*H)/9.2,54,112);let n=0;for(let k=0;n<items.length&&k<7;k++){const e=U*.25+sz*(.62+k*.98),c=Math.floor(2*Math.PI*e/(sz*1.06));for(let j=0;j<c&&n<items.length;j++){const a=j/c*2*Math.PI+k*.37,X=cx+e*Math.cos(a),Y=cy+e*Math.sin(a);if(X<sz*.42||X>W-sz*.42||Y<sz*.45+58||Y>H-sz*.4)continue;const low=Y>H*(W<H?.67:.6)&&Math.abs(X-cx)<Math.min(W*.5,300);if(low)continue;r.push([e,a,sz]);n++}}return r};
 let seats=null,key='';const doors=()=>{const k=W+'x'+H;if(k!==key){key=k;seats=seat();// לערבב סצנות כדי שכל טבעת תהיה מכל העולמות
   items.forEach((it,q)=>{it.seat=seats[(it.i*5+it.s)%items.length]})}};
 const T0=short?-1:0,B=short?.15:2.1,WV=5.7,WL=2.15,HOME=WV+WL*5-.2,t0=performance.now();let lastSay=-1,raf,exit=null,px=0,py=0,tx=0,ty=0,ended=false,spin=0,hits=new Set(),done=false,over=null;
 const petal=(k,a,l,w,g)=>{const i=P[k];if(!ok(i)||g<=.004)return;x.save();x.translate(cx+ox,cy+oy);x.rotate(a);x.scale(g,g);x.drawImage(i,-w/2,-l,w,l*1.035);x.restore()};let ox=0,oy=0;
 const flower=(t,s,rot)=>{const q=U*.0042*s,now=slot(),br=1+.018*Math.sin(t*1.5);// נשימה
  for(let i=0;i<12;i++){const g=back((t-B-.55-i*.045)/1);petal(i%2?'s':'m',(i*30+15)*Math.PI/180+rot-(1-g)*.8,88*q*br,32*q,g)}
  for(let i=0;i<12;i++){const g=back((t-B-i*.07)/1.1);petal('gcgm'[i%4],i*Math.PI/6+rot+(1-g)*.9,76*q*(2-br),30*q,g)}
  const rg=back((t-B-2)/.7);if(rg>0){const pu=1+.05*Math.sin(t*3);petal('r',now*Math.PI/6+rot,80*q*pu,32*q,rg)}
  for(let i=0;i<12;i++){const g=back((t-B-1-i*.03)/.8);petal('h',(i*30+15)*Math.PI/180-rot*.6,40*q,16*q,g)}
  const c=back((t-(short?.1:.2))/.9);x.save();x.translate(cx+ox,cy+oy);x.scale(c,c);x.fillStyle='#17352b';x.beginPath();x.arc(0,0,13*q,0,7);x.fill();x.fillStyle='#fbf6e8';x.beginPath();x.arc(tx*3*q,ty*3*q,5.4*q*(1+.12*Math.sin(t*1.5)),0,7);x.fill();x.restore()};
 const hit=(k,f)=>{if(!hits.has(k)){hits.add(k);snd.hit(f)}};
 const text=(i,s)=>{if(lastSay===i)return;lastSay=i;say.classList.remove('in');say.textContent=s;void say.offsetWidth;if(s)say.classList.add('in')};
 const draw=n=>{raf=requestAnimationFrame(draw);const t=(n-t0)/1000;tx+=(px-tx)*.06;ty+=(py-ty)*.06;
  x.setTransform(D,0,0,D,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle=col;x.fillRect(0,0,W,H);if(ok(bg)){x.fillStyle=draw.p??=x.createPattern(bg,'repeat');x.fillRect(0,0,W,H)}
  ox=tx*8;oy=ty*8;let s=1,rot=.0;
  if(short){if(t>2.6&&!exit)leave('');}
  else{
   if(t<2)text(0,T("רגע. לנשום."));else if(t<WV-.25){if(t>3.1){const d=new Date,h=String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');text(1,`${T("עכשיו")} ${h}. ${T("בשעון הסיני, השעה של")} ${HRS[slot()]()}.`)}else text(9,'')}
   else if(t<HOME){const w=clamp(Math.floor((t-WV)/WL),0,4);text(10+w,SCENE[w][0]());hit('w'+w,[196,220,261.6,293.7,392][w])}else text(20,'');
   hit('a',130.8);if(t>2.2)hit('b',196);if(t>HOME)hit('c',130.8);
   // הפרח מתקטן ומסתובב כשהעולם יוצא ממנו
   const g=io((t-WV+.5)/1.2),z=io((t-HOME)/1.8);s=1-.42*g-.08*z;rot=.5*g+Math.max(0,t-WV)*.16;if(ended)rot+=0}
  if(!short&&t>WV-.1){doors();spin=Math.max(0,t-HOME)*.0;
   const L=[];for(const it of items){if(!ok(it.im))continue;const st=WV+it.s*WL+it.i*.085,u=(t-st)/(2.3*it.sp+.9);
    if(t<HOME+.05*it.i){if(u<=0||u>=1)continue;const z=u*u*.92+u*.08,d=U*.12+z*Math.hypot(W,H)*.6,a=it.a+u*.55,q=(U*.09+z*U*.86)*(W<H?1:.8);L.push([z,it,cx+ox*(1+z*4)+Math.cos(a)*d,cy+oy*(1+z*4)+Math.sin(a)*d,q,Math.min(1,u*7)*(u>.86?(1-u)/.14:1),Math.sin(a*3)*.25*(1-u)])}
    else if(it.seat){const[e,a,sz]=it.seat,v=out((t-HOME-.05*it.i-it.s*.09)/1.5),aa=a+(1-v)*1.6,ee=e*v,bob=ended?Math.sin(t*1.1+it.a)*3:0,big=over===it?1.24:1;it.X=cx+ox*1.6+Math.cos(aa)*ee;it.Y=cy+oy*1.6+Math.sin(aa)*ee+bob;it.R=sz*.52;L.push([0,it,it.X,it.Y,sz*.92*v*big,v,over===it?Math.sin(t*6)*.07:0])}}
   L.sort((a,b)=>a[0]-b[0]);const front=L.filter(l=>l[0]>.3),dr=l=>{const[,it,X,Y,q,al,r]=l;if(q<2)return;x.save();x.globalAlpha=clamp(al);x.translate(X,Y);x.rotate(r);x.drawImage(it.im,-q/2,-q/2,q,q);x.restore()};
   for(const l of L)if(l[0]<=.3)dr(l);flower(t,s,rot);for(const l of front)dr(l)}
  else flower(t,s,rot);
  if(!short&&!ended&&t>HOME+1.5){ended=true;end.hidden=false;box.classList.add('idone');box.querySelector('.sk').hidden=true;end.querySelector('.go').focus({preventScroll:true})}
  if(exit){const u=(n-exit.t)/900,r=io(u)*Math.hypot(W,H)*1.05;x.globalCompositeOperation='destination-out';x.beginPath();x.arc(exit.x,exit.y,Math.max(.1,r),0,7);x.fill();
   // שולי מכחול לחור
   x.globalCompositeOperation='source-over';x.strokeStyle=ink;x.globalAlpha=.75*(1-clamp(u));for(let k=0;k<5;k++){x.lineWidth=2+k*1.6;x.beginPath();x.arc(exit.x,exit.y,r+4+k*7,k*1.3+u*2,k*1.3+u*2+4.4-k*.5);x.stroke()}x.globalAlpha=1;
   if(u>=1)close()}};
 const leave=(h,X,Y)=>{if(exit)return;if(h&&location.hash.slice(1)!==h)location.hash=h;box.classList.add('out');root.classList.remove('intro','introing');snd.hit(261.6);exit={t:performance.now(),x:X??cx,y:Y??cy}};
 const close=()=>{if(done)return;done=true;cancelAnimationFrame(raf);removeEventListener('resize',size);removeEventListener('keydown',kd,true);snd.end();box.remove();live=null;root.classList.remove('intro','introing');(document.getElementById('main')||back0)?.focus({preventScroll:true})};
 const at=e=>ended&&!exit?items.find(i=>i.seat&&Math.hypot(e.clientX-i.X,e.clientY-i.Y)<i.R):null;
 box.addEventListener('pointermove',e=>{px=(e.clientX/W-.5)*2;py=(e.clientY/H-.5)*2;over=at(e);box.style.cursor=over?'pointer':''});
 box.addEventListener('click',e=>{const b=e.target.closest('button');if(b?.classList.contains('sn')){const o=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',o);b.textContent=o?T("בלי צליל"):T("עם צליל");o?(snd.on(),snd.hit(130.8)):snd.off();return}if(b)return leave('');const i=at(e);if(i)leave(i.h,i.X,i.Y);else if(ended&&Math.hypot(e.clientX-cx,e.clientY-cy)<U*.24)leave('')});
 const kd=e=>{if(e.key==='Escape'){e.preventDefault();leave('')}else if(e.key==='Tab'){const f=[...box.querySelectorAll('button')].filter(b=>b.offsetParent),i=f.indexOf(document.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+f.length)%f.length]?.focus()}};addEventListener('keydown',kd,true);
 live={box,leave};if(!short)box.querySelector('.sk').focus({preventScroll:true});raf=requestAnimationFrame(draw)};
const start=()=>{if(!root.classList.contains('intro'))return;let seen='';try{seen=localStorage.getItem('alt-intro');localStorage.setItem('alt-intro','1')}catch{}
 // מחכים לעלים, עד שנייה וחצי
 const go=()=>play(!!seen);const w=[...'smgchr'].map(k=>img(`art/p/${k}.webp`).decode().catch(()=>{}));Promise.race([Promise.all(w),new Promise(r=>setTimeout(r,1500))]).then(go)};
document.addEventListener('click',e=>{if(e.target.closest('[data-intro]')){e.preventDefault();play(false)}});
return{play,start,slot}})();
