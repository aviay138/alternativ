// שפות. העברית היא המקור: כל משפט באתר עובר דרך T(), ובאנגלית הוא מוחלף לפי en.js.
// משפט שאין לו תרגום מוצג בעברית. להוספת תוכן: כותבים בעברית בקובץ התוכן, ומוסיפים שורה ל־en.js.
let LANG='he';
const T=s=>LANG==='en'&&typeof TR_EN!=='undefined'?TR_EN[s]??s:s;
const setLang=(()=>{const HEB=/[א-ת]/,ATTR=['aria-label','placeholder'],root=document.documentElement;let nodes=null,data=null;
 // הטקסט הקבוע של index.html, נאסף פעם אחת לפני שהאתר ממלא את עצמו
 const grab=()=>{nodes=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);for(let n;n=w.nextNode();)if(HEB.test(n.data)&&!n.parentElement.closest('script,#lang')){const m=n.data.match(/^(\s*)([^]*?)(\s*)$/);nodes.push(()=>{n.data=m[1]+T(m[2])+m[3]})}
  for(const a of ATTR)for(const e of document.body.querySelectorAll(`[${a}]`)){const v=e.getAttribute(a);if(HEB.test(v))nodes.push(()=>e.setAttribute(a,T(v)))}};
 // מאגרי התוכן: שומרים היכן ישב כל משפט ומחליפים במקום
 const scan=()=>{data=[];const seen=new Set(),go=o=>{if(!o||typeof o!=='object'||seen.has(o))return;seen.add(o);for(const k in o){const v=o[k];if(typeof v==='string'){if(HEB.test(v))data.push([o,k,v])}else go(v)}};
  [LEVELS,STATES,SRC,HERBS,FOODS,POINTS,AREAS,C,DEEP,POSES,EATS,DRINKS,MENUS,FORMS,LAB,AROMA,BLENDS,SHOP,RITES,HEALERS,KINDS,PLACES,NEWS,THERAPIES,PATH,REIKI,KNOW,RSRC,RULES,RDAY,RFOOD,RNOT,RBC,STAGES,WHO,BABYN,CHILDN,ROOTS,MAKE,MEALS,GUIDE,WHATIS,MRULES,CACAO,DTIPS,NAT,GAPS,HX,HID,FD,WAYS,PTX,HOOK,PZONE,SEQ,DP,TONGUE,DOSHA].forEach(go)};
 const load=()=>typeof TR_EN!=='undefined'?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src='en.js?v=60819f45';s.onload=()=>{const b=document.createElement('script');b.src='book-en.js';b.onload=b.onerror=ok;document.head.append(b)};s.onerror=()=>{s.remove();no()};document.head.append(s)});
 return async(l,boot)=>{if(!nodes){grab();scan()}if(l==='en')try{await load()}catch{l='he'}
  LANG=l;root.lang=l;root.dir=l==='en'?'ltr':'rtl';for(const [o,k,v] of data)o[k]=T(v);for(const f of nodes)f();
  for(const b of document.querySelectorAll('.lang')){b.textContent=l==='en'?'עברית':'English';b.lang=l==='en'?'he':'en'}
  root.classList.remove('wait');boot()}})();
