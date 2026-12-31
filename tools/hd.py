# hd/*.src -> site/data/h/<צמח>.json (נטען רק כשנכנסים לעמוד הצמח) + תעודת זהות לכל צמח ב־herbs2.js
# שורה ראשונה: @צמח|חלקים|מוצא|טעם|טבע|משפחה ; d הכירו c מה יש בו u בעולם p הכנה (א: ב; ג: ד) k גידול וקנייה ; "עברית || English"
import re,json,glob,os,hashlib,shutil
PART=dict(lf='עלים|Leaves',rt='שורש או פקעת|Root or bulb',fl='פרחים|Flowers',fr='פרי|Fruit',sd='זרעים|Seeds',bk='קליפה או עץ|Bark or wood',hb='החלק העליון|Aerial parts',gl='ג׳ל העלה|Leaf gel',rs='שרף|Resin')
ORIG={'med':'אגן הים התיכון|Mediterranean','me':'המזרח התיכון ומרכז אסיה|Middle East and central Asia','as':'אסיה|Asia','in':'הודו ודרום אסיה|India and south Asia','cn':'סין ומזרח אסיה|China and east Asia','eu':'אירופה|Europe','na':'צפון אמריקה|North America','sa':'מרכז ודרום אמריקה|Central and South America','af':'אפריקה|Africa','au':'אוסטרליה והאוקיינוס השקט|Australia and the Pacific'}
TASTE={'sw':'מתוק|sweet','so':'חמוץ|sour','bt':'מר|bitter','pu':'חריף|pungent','ar':'ריחני|aromatic','as':'עפיץ|astringent','sa':'מלוח|salty','mu':'רירי ורך|soft and slippery'}
NAT=dict(w='מחמם|warming',c='מקרר|cooling',n='מאוזן|neutral')
FAM='''Lamiaceae שפתניים|Mint;Asteraceae מורכבים|Daisy;Apiaceae סוככיים|Carrot;Fabaceae קטניות|Legume;Rosaceae ורדיים|Rose;Myrtaceae הדסיים|Myrtle;Malvaceae חלמיתיים|Mallow;Rutaceae פיגמיים|Citrus;Araliaceae קיסוסיים|Ivy;Zingiberaceae זנגביליים|Ginger;Solanaceae סולניים|Nightshade;Ranunculaceae נוריתיים|Buttercup;Poaceae דגניים|Grass;Plantaginaceae לחכיים|Plantain;Piperaceae פלפליים|Pepper;Oleaceae זיתיים|Olive;Ericaceae אברשיים|Heath;Caprifoliaceae יערתיים|Honeysuckle;Burseraceae בשמיים|Frankincense;Brassicaceae מצליבים|Cabbage;Verbenaceae ורבניים|Vervain;Schisandraceae שיזנדריים|Schisandra;Santalaceae סנדליים|Sandalwood;Pedaliaceae שומשומיים|Sesame;Orobanchaceae עלקתיים|Broomrape;Moraceae תותיים|Mulberry;Lythraceae כופריים|Loosestrife;Lauraceae עריים|Laurel;Geraniaceae גרניים|Geranium;Cucurbitaceae דלועיים|Gourd;Combretaceae טרמינליים|Terminalia;Boraginaceae זיפניים|Borage;Asparagaceae אספרגיים|Asparagus;Arecaceae דקליים|Palm;Anacardiaceae אלתיים|Cashew;Amaryllidaceae נרקיסיים|Amaryllis;Zygophyllaceae זוגניים|Caltrop;Vitaceae גפניים|Grape;Violaceae סיגליים|Violet;Urticaceae סרפדיים|Nettle;Ulmaceae בוקיציים|Elm;Theaceae תיים|Tea;Scrophulariaceae לועניתיים|Figwort;Sapindaceae סבוניים|Soapberry;Salicaceae ערבתיים|Willow;Rubiaceae פואתיים|Coffee;Rhamnaceae אשחריים|Buckthorn;Primulaceae רקפתיים|Primrose;Portulacaceae רגלתיים|Purslane;Polygonaceae ארכוביתיים|Knotweed;Pinaceae אורניים|Pine;Phyllanthaceae פילנטיים|Leaf-flower;Passifloraceae שעוניתיים|Passionflower;Papaveraceae פרגיים|Poppy;Paeoniaceae אדמוניתיים|Peony;Onagraceae נר הלילה|Evening primrose;Nelumbonaceae לוטוסיים|Lotus;Myristicaceae מוסקטיים|Nutmeg;Moringaceae מורינגיים|Moringa;Menispermaceae סהרוניים|Moonseed;Meliaceae אזדרכתיים|Mahogany;Magnoliaceae מגנוליים|Magnolia;Linaceae פשתיים|Flax;Iridaceae אירוסיים|Iris;Hypericaceae פרעיים|St John's wort;Hamamelidaceae המאמליים|Witch hazel;Grossulariaceae דמדמניתיים|Currant;Ginkgoaceae גינקואיים|Ginkgo;Gentianaceae ערבזיים|Gentian;Fagaceae אלוניים|Beech;Equisetaceae שבטבטיים|Horsetail;Elaeagnaceae יצהרוניים|Oleaster;Cupressaceae ברושיים|Cypress;Crassulaceae טבוריתיים|Stonecrop;Caricaceae פפאיתיים|Papaya;Capparaceae צלפיים|Caper;Cannabaceae קנביים|Hemp;Bromeliaceae ברומליים|Pineapple;Betulaceae ליבניים|Birch;Berberidaceae ברבריסיים|Barberry;Asphodelaceae עיריתיים|Asphodel;Apocynaceae הרדופיים|Dogbane;Adoxaceae סמבוקיים|Elder;Acanthaceae קוציציים|Acanthus'''
FAM={x.split(' ',1)[0]:x.split(' ',1)[1] for x in FAM.split(';')}
def build(pair):
    ID={};D={};cur=None;U=lambda s:pair(*s.split('|'))
    for f in sorted(glob.glob('hd/*.src')):
        for l in open(f,encoding='utf8').read().split('\n'):
            if not l:continue
            if l[0]=='@':
                i,p,o,t,n,m=l[1:].split('|');assert i not in ID,i;cur=i
                ID[i]=[[U(PART[x]) for x in p.split(',')],U(ORIG[o]),[U(TASTE[x]) for x in t.split(',')],U(NAT[n]),U(FAM[m]),m];continue
            a,b=l[2:].split(' || ');assert re.search('[א-ת]',a) and not re.search('[א-ת]',b),l;D.setdefault(cur,{})[l[0]]=(a.strip(),b.strip())
    O='../site/data/h/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O);hh=hashlib.md5()
    P=lambda s:[(lambda q:[q[0].strip(),q[1].strip()] if len(q)>1 else ['',q[0].strip()])(x.strip().split(':',1)) for x in s.split(';')]
    for i,x in sorted(D.items()):
        assert set(x)==set('dcupk'),i
        s=json.dumps({g:{k:(P(v[j]) if k=='p' else v[j]) for k,v in x.items()} for j,g in enumerate(('he','en'))},ensure_ascii=False,separators=(',',':'));hh.update(s.encode())
        open(O+i+'.json','w',encoding='utf8').write(s)
    print(len(ID),'identity',len(D),'deep herbs')
    open('../site/herbs2.js','a',encoding='utf8').write('// תעודת זהות לכל צמח, וגרסת קובצי העומק. מתוך i18n/hd\nconst HID='+json.dumps(ID,ensure_ascii=False)+',HDV="'+hh.hexdigest()[:8]+'",HDP='+json.dumps(sorted(D))+';\n')
    return ID
