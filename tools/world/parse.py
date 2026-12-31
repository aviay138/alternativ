# הרפואה הסינית, איורוודה ועוד מקום בעולם, לכל בעיה. מקור: *.src בתיקייה הזו. גם tools/heal/build.py וגם tools/wm.py קוראים מכאן
import re,os,glob
H=os.path.dirname(os.path.abspath(__file__));HEB=re.compile('[א-ת]')
S={'headache':('קוקריין: דיקור לכאב ראש מתחי','Cochrane: acupuncture for tension headache','https://www.cochrane.org/evidence/CD007587_acupuncture-tension-type-headache'),
'migraine':('קוקריין: דיקור למניעת מיגרנה','Cochrane: acupuncture for migraine prevention','https://pubmed.ncbi.nlm.nih.gov/19160193/'),
'allergy':('סקירה: דיקור לאלרגיה באף, 2022','Review: acupuncture for allergic rhinitis, 2022','https://pmc.ncbi.nlm.nih.gov/articles/PMC9036742'),
'ibs':('קוקריין: דיקור למעי רגיז','Cochrane: acupuncture for IBS','https://www.cochrane.org/evidence/CD005111_acupuncture-irritable-bowel-syndrome'),
'constipation':('ניסוי: דיקור לעצירות קשה, 2016','Trial: acupuncture for severe constipation, 2016','https://pubmed.ncbi.nlm.nih.gov/27618593/'),
'back':('קוקריין: דיקור לכאב גב כרוני','Cochrane: acupuncture for chronic back pain','https://pubmed.ncbi.nlm.nih.gov/33306198/'),
'knee':('ניסוי: לחיצה עצמית לברך, 2024','Trial: self-acupressure for the knee, 2024','https://pmc.ncbi.nlm.nih.gov/articles/PMC11031685'),
'skin':('NCCIH: עור ורפואה משלימה','NCCIH: skin and complementary approaches','https://www.nccih.nih.gov/health/providers/digest/skin-conditions-and-complementary-health-approaches-science'),
'insomnia':('קוקריין: דיקור לנדודי שינה','Cochrane: acupuncture for insomnia','https://pubmed.ncbi.nlm.nih.gov/22972087/'),
'lowmood':('קוקריין: דיקור לדיכאון','Cochrane: acupuncture for depression','https://www.cochrane.org/evidence/CD004046_acupuncture-depression'),
'fatigue':('ניסוי: לחיצה עצמית לעייפות, 2016','Trial: self-acupressure for fatigue, 2016','https://pubmed.ncbi.nlm.nih.gov/27388752/'),
'acne':('קוקריין: טיפולים משלימים לאקנה','Cochrane: complementary therapies for acne','https://pubmed.ncbi.nlm.nih.gov/25597924/'),
'adhd':('קוקריין: דיקור להפרעת קשב','Cochrane: acupuncture for ADHD','https://www.cochrane.org/evidence/CD007839_acupuncture-adhd-children-and-adolescents'),
'asthma':('סקירה: לחיצות לאסתמה ולאלרגיה','Review: acupressure for asthma and allergy','https://pubmed.ncbi.nlm.nih.gov/29113981/'),
'endometriosis':('ניסוי: דיקור לכאב אנדומטריוזיס, 2023','Trial: acupuncture for endometriosis pain, 2023','https://pubmed.ncbi.nlm.nih.gov/36716811/'),
'endo2':('סקירה: דיקור ומוקסה לאנדומטריוזיס, 2023','Review: acupuncture and moxa for endometriosis, 2023','https://pubmed.ncbi.nlm.nih.gov/37453585/'),
'endo3':('דפוסים סיניים אצל 1,895 נשים עם אנדומטריוזיס','Chinese patterns in 1,895 women with endometriosis','https://search.bvsalud.org/gim/resource/pt/wpr-961692'),
'fibromyalgia':('קוקריין: דיקור לפיברומיאלגיה','Cochrane: acupuncture for fibromyalgia','https://cochrane.org/evidence/CD007070_acupuncture-fibromyalgia'),
'hypertension':('קוקריין: דיקור ליתר לחץ דם','Cochrane: acupuncture for hypertension','https://www.cochrane.org/CD008821/HTN_acupuncture-primary-hypertension-adults'),
'psoriasis':('סקירה: צמחים מקומיים לפסוריאזיס','Review: topical herbs for psoriasis','https://doi.org/10.1016/j.hermed.2022.100579'),
'ptsd':('ניסוי: דיקור לפוסט־טראומה, 2024','Trial: acupuncture for PTSD, 2024','https://www.eurekalert.org/news-releases/1034828'),
'tinnitus':('סקירה: דיקור לטנטון','Review: acupuncture for tinnitus','https://pmc.ncbi.nlm.nih.gov/articles/PMC3493359'),
'uti':('קוקריין: צמחים סיניים לדלקות שתן','Cochrane: Chinese herbs for urinary infections','https://pubmed.ncbi.nlm.nih.gov/26040964/')}
MORE={'endometriosis':['endo2','endo3']}
NT=('NCCIH: רפואה סינית, מה כדאי לדעת','NCCIH: traditional Chinese medicine, what to know','https://www.nccih.nih.gov/health/traditional-chinese-medicine-what-you-need-to-know')
NA=('NCCIH: איורוודה לעומק','NCCIH: Ayurvedic medicine in depth','https://www.nccih.nih.gov/health/ayurvedic-medicine-in-depth')
U=dict(china=('ברפואה הסינית, לעומק','In Chinese medicine, in depth'),india=('בהודו: איורוודה','In India: Ayurveda'),world=('ועוד בעולם','And elsewhere in the world'),zw=('איך זה נוצר, לפי המסורת','How it develops, by the tradition'),zp=('הדפוסים: איזה מהם מזכיר אתכם?','The patterns: which one is like you?'),
 zp1=('באותה בעיה, המטפל מחפש סימנים שונים ומטפל אחרת. זו מפה מסורתית, לא אבחון רפואי.','For the same problem the practitioner looks for different signs and treats differently. This is a traditional map, not a medical diagnosis.'),zt=('איך מטפלים','How it is treated'),zf=('אוכל ויום־יום','Food and day to day'),zr=('מה המחקר יודע','What research knows'),
 sf=('נוסחאות צמחים סיניות לוקחים רק ממטפל מוסמך, ומספרים עליהן לרופא. לא בהיריון, ובמחלת כבד או כליות שואלים קודם. חלק מהמוצרים נמצאו מזוהמים או עם תרופה מוסתרת.','Take Chinese herbal formulas only from a qualified practitioner, and tell your doctor. Not in pregnancy, and ask first with liver or kidney disease. Some products were found contaminated or with a hidden drug.'),
 si=('מוצרים איורוודיים קונים רק ממקור שנבדק: בחלקם נמצאו עופרת, כספית או ארסן.','Buy Ayurvedic products only from a tested source: some were found to contain lead, mercury or arsenic.'))
def load():
    W={}
    for f in sorted(glob.glob(H+'/*.src')):
        c=None
        for n,l in enumerate(open(f,encoding='utf8'),1):
            l=l.strip()
            if not l or l[0]=='#':continue
            w=f'{os.path.basename(f)}:{n}'
            if l[0]=='@':
                i,_,s=l[1:].partition('|');i=i.strip();s=s.strip();assert i not in W,w;assert not s or s in S,(w,s);c=W[i]={'src':[s]*bool(s)+MORE.get(i,[]),'zp':([],[]),'ow':[]};continue
            k,_,r=l.partition(':');r=r.strip()
            assert '—' not in r,(w,'קו מפריד')
            q=[x.strip() for x in r.split(' || ')]
            if k=='ow':assert len(q)==4 and HEB.search(q[0]+q[2]) and not HEB.search(q[1]+q[3]),w;c['ow'].append(q);continue
            assert len(q)==2 and HEB.search(q[0]) and not HEB.search(q[1]),(w,len(q))
            if k=='zp':
                for L in(0,1):p=[x.strip() for x in q[L].split(' | ')];assert len(p)==3,(w,p);c['zp'][L].append(p)
            else:assert k in('zs','zw','zt','zf','zr','iw') and k not in c,(w,k);c[k]=q
    for i,c in W.items():assert all(k in c for k in('zs','zw','zt','zf','zr','iw')) and len(c['zp'][0])>=3 and c['ow'],i
    return W
