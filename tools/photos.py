# תצלומים מוויקישיתוף: מפתח | קובץ | צלם | רישיון. נבנה ל־site/photos.js
import json,hashlib
SMALL={'g-acup':1,'g-reiki':1,'h-feverfew':1,'o-muna':1,'o-croton':1,'o-eucal':1}  # מקור צר מ־960: 1 = להשתמש במקור
P='''h-chamomile|Kamomillasaunio (Matricaria recutita).JPG|kallerna|CC BY-SA 3.0
h-lemonbalm|Lemon balm plant.jpg|Amitchell125|CC BY-SA 4.0
h-lavender|Lavender field at La Seigneurie de l'Île d'Orléans 2.jpg|Wilfredo Rodríguez|CC0
h-passion|Passiflora incarnata flower and bud.jpg|E.nielsen|CC BY-SA 3.0
h-valerian|Valeriana officinalis inflorescence - Niitvälja.jpg|Ivar Leidus|CC BY-SA 4.0
h-peppermint|Pfefferminze natur peppermint.jpg||CC BY 3.0
h-ginger|Ginger rhizome.jpg|Mk2010|CC BY-SA 4.0
h-thyme|Thyme-Bundle.jpg|Evan-Amos|CC0
h-ivy|Hedera helix Dover.jpg|kallerna|CC BY-SA 4.0
h-pelargonium|Pelargonium sidoides kz03.jpg|Krzysztof Ziarnek|CC BY-SA 4.0
h-marsh|Althaea officinalis, Carnegie, 2025-07-02.jpg|Cbaile19|CC0
h-sage|(MHNT) Salvia officinalis flowers.jpg|Didier Descouens|CC BY-SA 4.0
h-ezov|Origanum syriacum, March 2015.jpg|Davidbena|CC BY-SA 3.0
h-louisa|Aloysia citriodora 002.jpg|H. Zell|CC BY-SA 3.0
h-fennel|Foeniculum July 2011-1a.jpg|Alvesgaspar|CC BY-SA 3.0
h-psyllium|Plantago afra kz6.jpg|Krzysztof Ziarnek|CC BY-SA 4.0
h-senna|Senna alexandrina Mill.-Cassia angustifolia L. (Senna Plant).jpg|Lalithamba|CC BY 2.0
h-turmeric|Turmeric inflorescence.jpg|SKsiddhartthan|CC BY-SA 4.0
h-capsaicin|Madame Jeanette and other chillies.jpg|Takeaway|CC BY-SA 4.0
h-devil|Harpagophytum 5.jpg|Henri Pidoux|Attribution
h-chestnut|Gebarsten bolster van een paardenkastanje (Aesculus) 13-10-2022 (d.j.b.) 02.jpg|Dominicus Johannes Bergsma|CC BY-SA 4.0
h-sjw|(MHNT) Hypericum perforatum flower and buttons.jpg|Didier Descouens|CC BY-SA 4.0
h-saffron|Saffron - premium spice.jpg|Shaharbano|CC BY 4.0
h-ashwagandha|WithaniaFruit.jpg|Wowbobwow12|CC BY-SA 3.0
h-ginseng|Ginsengpflanze.jpg|FloraFarm GmbH / Katharina Lohrie|CC BY 3.0
h-rhodiola|Rhodiola rosea a2.jpg|Opioła Jerzy|CC BY 2.5
h-feverfew|Feverfew.jpg||CC BY 2.5
h-butterbur|Petasites hybridus inflorescence - Keila.jpg|Ivar Leidus|CC BY-SA 4.0
h-kava|Starr 070515-7054 Piper methysticum.jpg|Forest & Kim Starr|CC BY 3.0
h-ginkgo|GINKGOBAUM-2.jpg|Cayambe, Ginkgotree|CC BY-SA 3.0
g-acup|Acupuncture1-1.jpg|Kyle Hunter|Public domain
g-taichi|20091004 tai chi Hong Kong Kowloon 6895.jpg|Jakub Hałun|CC BY-SA 4.0
g-merid|Acupuncture chart, stomach channel of foot yangming, Chinese Wellcome L0037487.jpg|Wellcome Collection|CC BY 4.0
g-tcm|Xi'an traditionnal medecine market (20).JPG|Vberger|Public domain
g-ayur|20191205 Spice market, Old Delhi 0711 6765.jpg|Jakub Hałun|CC BY-SA 4.0
g-yoga|Padmasana - Yoga Class - Chamrail - Howrah 2013-08-24 2027.JPG|Biswarup Ganguly|CC BY 3.0
g-massage|Spa Picture 2.jpg|IQP|CC BY-SA 3.0
g-reflex|Foot Massage at Tara Spa (5918684646).jpg|Tara Angkor Hotel|CC BY 2.0
g-reiki|Reiki-Treatment.jpg|Andy Beer, Fiorellino|CC BY-SA 3.0
g-medit|Sacred Lotus in a Pond 2.jpg|Daftation|CC BY-SA 4.0
g-aroma|Lavandula fields.jpg|Neptuul|CC BY-SA 4.0
g-music|Healing with Tibetan Singing Bowls on Arambol Beach.jpg|Alexey Komarov|CC BY-SA 4.0
g-jewish|שבעת המינים.jpg||CC BY-SA 4.0
g-natur|Dülmen, Wildpark -- 2018 -- 1417-21.jpg|Dietmar Rabich|CC BY-SA 4.0
cacao|Cocoa Pods.JPG|Medicaster|Public domain
kitchen|Vegetable market in Heraklion.jpg|Hans Hillewaert|CC BY-SA 3.0
meals|Red lentil soup bowl.jpg|jules|CC BY 2.0
make|6312 sourdough bread.jpg|Virtual-Pano|CC BY-SA 4.0
lab|Marseille soap bars (lemon verbena and lavender).jpg|DimiTalen|CC0
roots|Urubamba - Valle Sagrado 3.JPG|Charles Gadbois|CC BY 3.0
map|Machu Picchu, 2023 (012).jpg|Draceane|CC BY-SA 4.0
soul|Lotus flower (978659).jpg|Hong Zhang|CC0
practice|Dülmen, Börnste, Waldweg -- 2024 -- 6257.jpg|Dietmar Rabich|CC BY-SA 4.0
rambam|Oliven V1.jpg|Poyraz 72|CC BY-SA 4.0
know|Dülmen, Wildpark -- 2015 -- 8871-7.jpg|Dietmar Rabich|CC BY-SA 4.0
herbs|Hibiscus Delight tisane.jpg|Violette79|CC BY 2.0
ways|Dülmen, Wildpark -- 2018 -- 1417-21.jpg|Dietmar Rabich|CC BY-SA 4.0
o-cedar|Moroccan Atlantic cedar.jpg|Nikos D. Karabelas|CC BY 4.0
o-orange|Oranges - whole-halved-segment.jpg|Ivar Leidus|CC BY-SA 4.0
o-lemon|P1030323.JPG|Elena Chochkova|CC BY-SA 4.0
o-bergamot|Bergamot orange - whole and slice.jpg|Ivar Leidus|CC BY-SA 4.0
o-geranium|(MHNT) Pelargonium graveolens flower and leaves.jpg|Didier Descouens|CC BY-SA 4.0
o-teatree|Melaleuca alternifolia flowers.jpg|Geoff Derrin|CC BY-SA 4.0
o-eucal|Eucalyptus globulus subsp. maidenii.jpg|Ian Brooker, David Kleinig|CC BY 3.0 AU
o-boswellia|Boswellia sacra.jpg|Scott Zona|CC BY 2.0
o-patchouli|Pogostemon cablin 001.jpg|Valérie75|CC BY-SA 3.0
o-vetiver|Vetiver grass.jpg|Ratel|CC BY-SA 4.0
o-ylang|Cananga odorata 01.JPG|Vinayaraj|CC BY-SA 3.0
o-rosemary|Rosemary in bloom.JPG|Margalob|CC BY-SA 4.0
o-muna|Muña.jpg|Digary|CC BY-SA 4.0
o-uncaria|Uncaria tomentosa.png|Vangeliq.petrova|CC BY-SA 4.0
o-croton|Sangre de Grado.jpg|natikka|CC BY 2.5
o-cinchona|Starr 020501-0057 Cinchona pubescens.jpg|Forest & Kim Starr|CC BY 3.0
o-guayusa|View of Ilex guayusa from above.jpg|Anna Premo|Free Art License
o-matico|Buddleja globosa.jpg|Corsario CL|CC BY-SA 4.0
o-chia|Salvia hispanica kz2.jpg|Krzysztof Ziarnek|CC BY-SA 4.0
o-opuntia|Dikenli İncir (Opuntia ficus-indica) Gaziantep Turkey.IMG 1104.jpg|YG01|CC BY 4.0
o-epazote|Dysphania ambrosioides NRCS-1 (cropped).jpg|Robert H. Mohlenbrock|Public domain
o-lobata|Neurolaena lobata, known as Jackass Bitters. (9239761603).jpg|Dick Culbert|CC BY 2.0
o-coca|Erythroxylum coca - Köhler–s Medizinal-Pflanzen-204.jpg||
o-mate|Ilex paraguariensis - Köhler–s Medizinal-Pflanzen-074.jpg||
o-boldo|Peumus boldus - Köhler–s Medizinal-Pflanzen-104.jpg||
o-quassia|Quassia amara - Köhler–s Medizinal-Pflanzen-117.jpg||
g-kapha|Pomegranate (opened).jpg|Ivar Leidus|CC BY-SA 4.0
b-chamomile|Matricaria recutita - Köhler–s Medizinal-Pflanzen-091.jpg||
b-lemonbalm|Melissa officinalis - Köhler–s Medizinal-Pflanzen-094.jpg||
b-lavender|Lavandula angustifolia - Köhler–s Medizinal-Pflanzen-087.jpg||
b-valerian|Valeriana officinalis - Köhler–s Medizinal-Pflanzen-143 clean.jpg||
b-peppermint|Mentha × piperita - Köhler–s Medizinal-Pflanzen-095.jpg||
b-ginger|Zingiber officinale - Köhler–s Medizinal-Pflanzen-146.jpg||
b-thyme|Thymus vulgaris - Köhler–s Medizinal-Pflanzen-271.jpg||
b-marsh|Althaea officinalis - Köhler–s Medizinal-Pflanzen-008.jpg||
b-sage|Salvia officinalis - Köhler–s Medizinal-Pflanzen-126.jpg||
b-fennel|Foeniculum vulgare - Köhler–s Medizinal-Pflanzen-148.jpg||
b-senna|Senna alexandrina - Köhler–s Medizinal-Pflanzen-264.jpg||
b-turmeric|Curcuma longa - Köhler–s Medizinal-Pflanzen-199.jpg||
b-capsaicin|Capsicum annuum - Köhler–s Medizinal-Pflanzen-027.jpg||
b-saffron|Crocus sativus - Köhler–s Medizinal-Pflanzen-194.jpg||'''
D={}
for l in P.split('\n'):
    k,f,a,c=l.split('|')
    if k=='g-kapha':continue
    m=hashlib.md5(f.replace(' ','_').encode()).hexdigest();D[k]=[f,a,c,m[0]+'/'+m[:2]]+([1] if k in SMALL else [])
open('/home/claude/site/photos.js','w').write("// תצלומים וציורים בוטניים מוויקישיתוף: [קובץ, צלם, רישיון, תיקייה, 1 אם המקור קטן]. ציור בוטני (b-) הוא מאטלס קהלר, 1887, נחלת הכלל. נבנה מ־i18n/photos.py\nconst PH="+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('],"','],\n"')+";\n");print(len(D))
