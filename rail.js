// סרגל הצד בעמודים הסטטיים
(()=>{const R=document.getElementById('rail'),B=document.getElementById('railb'),H=document.documentElement,A=[...R.querySelectorAll('ol a')],E=A.map(a=>document.getElementById(a.hash.slice(1)));
const up=()=>{let at=-1;E.forEach((e,i)=>{if(e&&e.getBoundingClientRect().top<innerHeight*.38)at=i});const m=H.scrollHeight-innerHeight,p=m>0?Math.min(1,scrollY/m):1;if(p>.985)at=A.length-1;A.forEach((a,i)=>{a.classList.toggle('on',i===at);a.classList.toggle('dn',i<at)});R.style.setProperty('--p',p);B.firstElementChild.style.transform=`scaleY(${p})`};
addEventListener('scroll',up,{passive:true});up();const shut=()=>{H.classList.remove('ro');B.setAttribute('aria-expanded','false')};B.onclick=()=>{H.classList.add('ro');B.setAttribute('aria-expanded','true');document.getElementById('rx').focus()};R.onclick=e=>{if(e.target.closest('a,#rx'))shut()};addEventListener('keydown',e=>{if(e.key==='Escape')shut()});
document.addEventListener('error',e=>{const i=e.target,f=i.closest?.('.pho'),n=+(i.dataset.n||0);if(f&&n<3){i.dataset.n=n+1;setTimeout(()=>{i.src=i.src},1200*(n+1)+Math.random()*1500);return}if(f){f.closest('.ph.two')?.classList.remove('two');f.remove()}},true)})();

/* GoatCounter: anonymous visit counts, no cookies. Dashboard: https://alternativ.goatcounter.com */
if(/[?&]gc_off=1/.test(location.search)){document.cookie='gc_off=1;path=/;domain=.avihaydigital.com;max-age=315360000;samesite=lax'};
if(/(github\.io|avihaydigital\.com)$/.test(location.hostname)&&!window.__gcAlt&&!/(^|;\s*)gc_off=1/.test(document.cookie)){window.__gcAlt=1;var g=document.createElement('script');g.async=true;g.src='//gc.zgo.at/count.js';g.setAttribute('data-goatcounter','https://alternativ.goatcounter.com/count');document.head.appendChild(g)}
