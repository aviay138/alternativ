# תצלומים מוויקישיתוף: מפתח | קובץ | צלם | רישיון. נבנה ל־site/photos.js
import json,hashlib
SMALL={'n0-4':1,'n1-5':1,'n2-0':1,'n2-1':1,'n2-2':1,'n2-3':1,'n2-4':1,'n4-3':1,'n6-1':1,'n8-3':1,'n8-4':1,'n10-1':1,'bf-centaury':1,'bf-elm':1,'q-reishi':1,'q-wheatgrass':1,'q-kimchi':1,'q-chaga':1,'j-gut':1,'g-acup':1,'g-reiki':1,'h-feverfew':1,'o-muna':1,'o-croton':1,'o-eucal':1,'h-clove':1,'h-anise':1,'h-blackpepper':1,'h-myrrh':1,'h-nettle':1,'h-linden':1,'h-astragalus':1,'h-schisandra':1,'h-eucalyptus':1,'h-boswellia':1,'h-bilberry':1,'h-andrographis':1,'h-eleuthero':1,'h-zuta':1,'h-fig':1,'h-eyebright':1,'h-angelica':1,'h-mustard':1,'h-oak':1,'h-slipperyelm':1,'h-flax':1,'h-aronia':1,'h-grape':1,'h-tartcherry':1,'h-haritaki':1,'h-arjuna':1,'h-longpepper':1,'h-sandalwood':1,'h-tamarind':1,'h-nard':1,'h-baikal':1,'h-notoginseng':1,'h-danshen':1,'h-nutmeg':1,'h-guava':1,'h-jasmine':1,'h-sesame':1}  # מקור צר מ־960: 1 = להשתמש במקור
P='''n0-0|Quechua woman spinning and her children Peru.jpg|Peter van der Sluijs|CC BY-SA 3.0
n0-1|Chinchero.- Drop spinning by woman.jpg|Pierre André Leclercq|CC BY-SA 4.0
n0-2|Aymara ceremony copacabana 1.jpg|Kilobug|CC BY-SA 3.0
n0-3|La paz 1911b.jpg|Yves Picq|CC BY-SA 3.0
n0-4|Quechua Woman in Peru.JPG|Alexander Fiebrandt|CC BY-SA 2.0 DE
n0-5|Mujeres en el carnaval de K’uchu Muela, Villa Rivero.jpg|Nicaela Phuyu|CC BY-SA 4.0
n1-0|Shipibo ladies.jpg|Aetheling1125|CC BY-SA 3.0
n1-1|Shipibo-art-2.jpg|Luke Hancock|CC0
n1-2|Conibo am Rio Ucayali, circa 1888.jpg|Charles Kroehle|Public domain
n1-3|Chaman Shipibo.jpg|Anthony Baratier|CC BY-SA 4.0
n1-4|Don José Vela, sopla (icara) su maraca shipiba-2016.jpg|Kristi Denby, Centro Takiwasi|CC BY-SA 4.0
n1-5|Shipiba.jpg|Baybizito1234|CC BY-SA 4.0
n2-0|Benki Piyãko - Asháninka - ©NST-8500.jpg|Nelly Stul|CC BY-SA 4.0
n2-1|Asháninka Dance.jpg|Carly Rojas|CC BY-SA 2.0
n2-2|Asháninka group photograph, circa 1925.jpg|Ferdinand Anthony Stahl|Public domain
n2-3|An Asháninka man, photographed by Charles Kroehle.jpg|Charles Kroehle|Public domain
n2-4|Mujer Ashaninka del Perú.jpg|Joshua Martinez Z|CC BY-SA 4.0
n3-0|FOTO DE HOMBRE KICHWA amazonico.jpg|Sergio Carranza Basantes|CC BY-SA 4.0
n3-1|JANETH SALAZAR GREFA MUJER KICHWA AMAZONICA.jpg|Sergio Carranza Basantes|CC BY-SA 4.0
n3-2|Patricia Gualinga (cropped).jpg|Climate Alliance|CC BY 2.0
n3-3|Mujeres Kichwa lamistas en vestimentas tradicionales.jpg|Martín Huamán, Centro Takiwasi|CC BY-SA 4.0
n3-4|Músicos kichwa lamistas.jpg|Martín Huamán, Centro Takiwasi|CC BY-SA 4.0
n4-0|Mujeres mapuches en la entrega terreno a Comunidad Mapuche Lorenzo Quintrileo de Tirúa.jpg|Ministerio Bienes Nacionales|CC BY 2.0
n4-1|Mapuche Machis.jpg|Unknown author|Public domain
n4-2|Mapuche medicine women treating a patient.jpg|Women of all Nations|Public domain
n4-3|Mujer Mapuche.jpg|Gustavo Milet Ramírez|Public domain
n4-4|Kultrun.jpg|Cosmosanchez|CC BY-SA 4.0
n4-5|Trapelakucha mapuche.jpg|Nicolescribe|CC BY-SA 4.0
n4-6|Mapuches choreros celebraron el We Tripantu.jpg|Gastón Saavedra|CC BY-SA 2.0
n5-0|Traditional guarani clothes.jpg|FrankOWeaver|CC BY-SA 3.0
n5-1|Ña Silvia, spiritual leader of Pai Tavytera Indians in Amambay, inside traditional guarani hut.jpg|FrankOWeaver|CC BY-SA 3.0
n5-2|Mujeres Indígenas Guaraní.jpg|Mamaguasu|CC BY-SA 4.0
n5-3|Produção de artesanato na Tekoa Itakupe - Jaraguá, Terra indígena Guarani Mbya.jpg|Odara Santos|CC BY-SA 4.0
n5-4|Pai tavytera roga house of guarani indian.JPG|FrankOWeaver|CC BY-SA 3.0
n6-0|Chichicastenango Market (Guatemala, March 2020) - 2 women.jpg|Bruno Rijsman|CC BY-SA 2.0
n6-1|Guatemalan woman hand loom 1970s.jpg|Steve Richards (YoTuT)|CC BY 2.0
n6-2|Chichicastenango market, confraternity members (15932984856).jpg|Arian Zwegers|CC BY 2.0
n6-3|Sellers in Chichicastenango Market.jpg|AnjaliSanders|CC BY-SA 4.0
n7-0|Danza Los Quetzales de Cuetzalan.jpg|Luce051|CC BY-SA 4.0
n7-1|Mujer indígena de Cuetzalan.JPG|Noyolcont|CC BY-SA 3.0
n7-2|Voladores de Yohualichan.jpg|Francisco Popoca|CC BY-SA 4.0
n7-3|Muestra de Cocina tradicional nahua de la Sierra de Zongolica, Veracruz 01.jpg|Isaacvp|CC BY-SA 4.0
n7-4|Casa y Habitante de Cuetzalan, Puebla.jpg|Samantha Barajas|CC BY-SA 4.0
n8-0|History of the discovery and conquest of Costa Rica (1913) (14783305763).jpg|R. Fernández Guardia, 1913|No restrictions
n8-1|Palenque bribri. Costa Rica.jpg|Everjean|CC BY 2.0
n8-2|History of the discovery and conquest of Costa Rica (1913) (14763101702).jpg|R. Fernández Guardia, 1913|No restrictions
n8-3|Cacao artesanal en Yorkin Costa Rica.JPG|Axxis10|CC BY-SA 3.0
n8-4|Rattle MET midp89.4.677.jpg|The Metropolitan Museum of Art|CC0
n8-5|DíaDelIndígena.JPG|MJPRDP|CC BY 3.0 US
n9-0|Kunawoman.jpg|Imakjak|CC BY-SA 2.5
n9-1|Mola Guna, Panamá.jpg|Harminon2|CC BY 4.0
n9-2|The shaman of the Kuna people.jpg|Mijail Lopez|CC BY-SA 4.0
n9-3|Kuna Yala (2005) 06.jpg|LBM1948|CC BY-SA 4.0
n9-4|Kuna yala.jpg|Immersia|CC BY-SA 3.0
n10-0|Garifuna dancers in Dangriga, Belize.jpg|Rick Goldman|CC BY-SA 2.0
n10-1|Garifuna SanIsidro 1996-05 2.jpg|Wikimedia Commons|CC BY-SA 3.0
n10-2|GarifunaDrummers.jpg|Mike Murga|CC BY 2.0
n10-3|BelizeanGarifuna.jpg|Yeshvir Daamineni|CC BY 2.0
n10-4|Garifuna Celebration, 19th November, Dangriga, Belize.jpg|Garinagu Melivn|CC BY 4.0
points|Ming Bronze Acupuncture Statue (9834291045).jpg|Gary Todd|CC0
tongue|Person with tongue sticking out.jpg|Tommas Gunnarsson|CC BY-SA 4.0
dance|Sunset Party Dancing Girl Silhouette.jpg|D. Sharon Pruitt|CC BY 2.0
guides|Old books - old textures.jpg|Tom Woodward|CC BY-SA 2.0
q-spirulina|Spirulina tablets.jpg|Perdita|Public domain
q-chlorella|Chlorella vulgaris NIES2170.jpg|NEON|CC BY-SA 3.0
q-wheatgrass|Wheatgrass.jpg|Anthon01|CC BY-SA 3.0
q-kelp|Kelp In Freycinet Tasmania.jpg|Bjørn Christian Tørrissen|CC BY-SA 3.0
q-maca|Lepidium meyenii.jpg|Vahe Martirosyan|CC BY 2.0
q-guarana|Guarana.jpg|Wesley2048|Public domain
q-garcinia|കുടപ്പുളി.JPG|Vssun|CC BY-SA 3.0
q-vinegar|Apple Cider Vinegar (4108653248).jpg|Veganbaking.net|CC BY-SA 2.0
q-blackgarlic|Black garlic.jpg|Foodista|CC BY 2.0
q-propolis|Propolis2.JPG|Maša Sinreih, Valentina Vivod|CC BY-SA 3.0
q-kimchi|Various kimchi.jpg|국립국어원|CC BY-SA 2.0 KR
q-turkey|Trametes versicolor G4 (1).JPG|Jerzy Opioła|CC BY-SA 3.0
q-reishi|Ganoderma lucidum 01.jpg|Eric Steinert|CC BY-SA 3.0
q-lions|Lion's-mane mushroom imported from iNaturalist photo 29576097 on 21 March 2024.jpg|Alison Northup|CC BY 4.0
q-cordyceps|2010-08-06 Cordyceps militaris 1.jpg|Andreas Kunze|CC BY-SA 3.0
q-chaga|Inonotus obliquus.jpg|Tocekas|CC BY-SA 3.0
q-shiitake|Shiitakegrowing.jpg|frankenstoen|CC BY 2.0
q-maitake|Grifola frondosa (29715305790).jpg|Lukas|CC BY-SA 2.0
q-tremella|Tremella fuciformis 337510.jpg|Ron Pastorino|CC BY-SA 3.0
q-agaricus|Agaricus subrufescens.jpg||CC BY-SA 3.0
j-greens|Kiwi Smoothie.jpg|rawpixel.com|CC0
j-gut|Various kimchi.jpg|국립국어원|CC BY-SA 2.0 KR
j-eating|Oliven V1.jpg|Poyraz 72|CC BY-SA 4.0
j-brain|Walnuts - whole and open with halved kernel.jpg|Ivar Leidus|CC BY-SA 4.0
j-vitamins|B vitamin supplement tablets.jpg|Ragesoss|CC BY-SA 3.0
j-mushrooms|Trametes versicolor G4 (1).JPG|Jerzy Opioła|CC BY-SA 3.0
j-beauty|Mélange du Beurre de karité et huiles essentielles dans une boite pour massage 02.jpg|Adoscam|CC BY-SA 4.0
j-winter|Ginger rhizome.jpg|Mk2010|CC BY-SA 4.0
j-hair|Rosemary in bloom.JPG|Margalob|CC BY-SA 4.0
j-calm|Lavender field at La Seigneurie de l'Île d'Orléans 2.jpg|Wilfredo Rodríguez|CC0
j-immune|Echinacea purpurea Grandview Prairie.jpg|Eric Hunt|CC BY-SA 4.0
j-intimacy|Rosa damascena 002.JPG|H. Zell|CC BY-SA 3.0
h-chamomile|Kamomillasaunio (Matricaria recutita).JPG|kallerna|CC BY-SA 3.0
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
g-music|Ūd MET DP340079.jpg|The Metropolitan Museum of Art|CC0
h-rosemary|Rosemary in bloom.JPG|Margalob|CC BY-SA 4.0
h-basil|Ocimum basilicum 8zz.jpg|David J. Stang|CC BY-SA 4.0
h-tulsi|Tulsi or Tulasi Holy basil.jpg|Shashidhara halady|CC BY-SA 3.0
h-oregano|Origanum vulgare - harilik pune.jpg|Ivar Leidus|CC BY-SA 3.0
h-cinnamon|Cinnamon-other.jpg|photo8|CC BY 2.0
b-cinnamon|Cinnamomum verum - Köhler–s Medizinal-Pflanzen-182.jpg||
h-clove|Syzygium aromaticum - Köhler–s Medizinal-Pflanzen-030.jpg||
h-cardamom|02017 0119 Kardamom, Winter in den Beskiden.jpg|Silar|CC BY-SA 4.0
h-cumin|Cuminum cyminum - Köhler–s Medizinal-Pflanzen-198.jpg||
h-nigella|Nsativa001Wien.jpg|AndreHolz|CC BY-SA 3.0
h-fenugreek|Illustration Trigonella foenum-graecum0 clean.jpg|Otto Wilhelm Thomé|Public domain
h-coriander|Coriandrum sativum - Köhler–s Medizinal-Pflanzen-193.jpg||
h-dill|Illustration Anethum graveolens clean.jpg|Otto Wilhelm Thomé|Public domain
h-parsley|Petroselinum.jpg|Jonathunder|GFDL 1.2
h-anise|Koehler1887-PimpinellaAnisum.jpg||
h-caraway|Carum carvi - Köhler–s Medizinal-Pflanzen-172.jpg||
h-bay|Starr-071024-0195-Laurus nobilis-leaves-Enchanting Floral Gardens of Kula-Maui (24867859296).jpg|Forest and Kim Starr|CC BY 3.0
h-blackpepper|Piper nigrum - Köhler–s Medizinal-Pflanzen-107.jpg||
h-garlic|Garlic Bulbs 2.jpg|JJ Harrison|CC BY 3.0
h-calendula|Calendula officinalis, pot marigold.JPG|Betty Cai|CC BY-SA 4.0
h-echinacea|Echinacea purpurea Grandview Prairie.jpg|Eric Hunt|CC BY-SA 4.0
h-elder|Sambucus nigra 004.jpg|Willow|CC BY 2.5
h-nettle|Fen nettle (Urtica dioica ssp. galeopsifolia) - geograph.org.uk - 5423125.jpg|Evelyn Simak|CC BY-SA 2.0
h-dandelion|Taraxacum officinale - Köhler–s Medizinal-Pflanzen-135.jpg||
h-milkthistle|Milk thistle flowerhead.jpg|fir0002|GFDL 1.2
h-artichoke|Artichoke J1.jpg|Jamain|CC BY-SA 3.0
h-hawthorn|Hawthorn fruit.JPG|Elstro|CC BY 3.0
h-hibiscus|Roselle, Hibiscus sabdariffa, 2014 01.JPG|Invertzoo|CC BY-SA 4.0
h-rosehip|Divlja ruza cvijet 270508.jpg|Roberta F.|CC BY-SA 3.0
h-rose|Rosa damascena 002.JPG|H. Zell|CC BY-SA 3.0
h-linden|Tilia-cordata2.JPG|Wikimedia Commons|CC BY-SA 3.0
h-hops|Inflorescences femelles de houblon (Humulus lupulus) 01.jpg|JackyM59|CC BY-SA 4.0
h-calipoppy|Kaldari Eschscholzia californica 01.jpg|Kaldari|CC0
h-skullcap|Scutellaria lateriflora 01.JPG|Rolf Engstrand|CC BY-SA 3.0
h-yarrow|Achillea millefolium (bright).jpg|SAplants|CC BY-SA 4.0
h-mullein|Starr 040723-0030 Verbascum thapsus.jpg|Forest & Kim Starr|CC BY 3.0
h-plantain|Grote weegbree bloeiwijze Plantago major subsp. major.jpg|Rasbak|CC BY-SA 3.0
h-licorice|Illustration Glycyrrhiza glabra0.jpg|Otto Wilhelm Thomé|Public domain
h-goji|Lycium barbarum - Wolfberries China 7-05.jpg|Paul Gross, Richard Zhang|Public domain
h-astragalus|Astragalus membranaceus.jpg|Doronenko|CC BY 2.5
h-schisandra|Schisandra sinensis.jpg|Doronenko|CC BY 2.5
h-peony|Lactiflora1b.UME.jpg|Ulf Eliasson|CC BY-SA 3.0
h-chrysanthemum|Chrysanthemum.JPG|Aruna|CC BY-SA 3.0
h-greentea|Csinensis.jpg|AxelBoldt|Public domain
h-gotukola|Centella asiatica.jpg|Mark Marathon|CC BY-SA 3.0
h-bacopa|Starr 010818-0007 Bacopa monnieri.jpg|Forest & Kim Starr|CC BY 3.0
h-moringa|DrumstickFlower.jpg|Venkatx5|CC BY-SA 3.0
h-neem|Neem Tree in Rajasthan, India.jpg|TheSlumPanda|CC BY-SA 4.0
h-amla|Amla fruit.jpg|Dharaniyakumar|CC BY 4.0
h-shatavari|Asparagus racemosus.JPG|Neha.Vindhya|CC BY-SA 3.0
h-aloe|Aloe vera flower inset.png|MidgleyDJ|CC BY-SA 3.0
h-witchhazel|Hamamelis virginiana FlowersLeaves BotGardBln0906.JPG|Wikimedia Commons|CC BY-SA 3.0
h-arnica|Arnica montana - Köhler–s Medizinal-Pflanzen-015.jpg||
h-comfrey|Symphytum officinale 01.jpg|Agnieszka Kwiecień|CC BY 2.5
h-eucalyptus|Eucalyptus leaves.jpg|tom burke|CC BY 2.0
h-boswellia|Boswellia serrata (Salai) in Kinnarsani WS, AP W2 IMG 5840.jpg|J.M.Garg|CC BY-SA 4.0
h-myrrh|Commiphora myrrha - Köhler–s Medizinal-Pflanzen-019.jpg||
h-vitex|Vitex agnus-castus 1.JPG|Cillas|CC BY-SA 4.0
h-blackcohosh|Actaea racemosa 002.JPG|H. Zell|CC BY-SA 3.0
h-raspberryleaf|Fertődi kármin málna.JPG|Kollányi Gábor|CC BY-SA 3.0
h-redclover|Trifolium pratense - Keila2.jpg|Ivar Leidus|CC BY-SA 4.0
h-sawpalmetto|Serenoa repens - Turner Brockman - 685949466.jpeg|Turner Brockman|CC BY-SA 4.0
h-horsetail|Equisetum arvense foliage.jpg|MPF|CC BY-SA 3.0
h-cranberry|Cranberry bog.jpg|Keith Weller|Public domain
h-bilberry|203 Vaccinum myrtillus L.jpg|Amédée Masclef|Public domain
h-oliveleaf|Olive leaves.jpg|Houss 2020|CC BY-SA 4.0
h-mallow|Mallow January 2008-1.jpg|Alvesgaspar|CC BY-SA 3.0
h-wormwood|Artemisia absinthium P1210748.jpg|David Monniaux|CC BY-SA 3.0
h-gentian|Gentiana lutea 090705.jpg|Bernd Haynold|CC BY-SA 2.5
h-willow|Salix alba leaves.jpg|MPF|CC BY-SA 3.0
h-andrographis|Andrographis paniculata (Kalpa) in Narshapur forest, AP W2 IMG 0867.jpg|J.M.Garg|CC BY-SA 4.0
h-eleuthero|Eleutherococcus senticosus.jpg|Stanislav Doronenko|CC BY 2.5
h-zuta|Micromeria fruticosa.JPG|Gideon Pisanty|CC BY 3.0
h-sumac|Sommacco.jpg|Dedda71|CC BY-SA 3.0
h-savory|Satureja thymbra in bloom.jpg|Davidbena|CC BY-SA 4.0
h-tayun|Dittrichia viscosa InflorescencesCloseup2 27September2009 DehesaBoyaldePuertollano.jpg|Javier martin|Public domain
h-katela|Chiliadenus iphionoides.JPG|Eitan Ferman|CC BY-SA 3.0
h-caper|Illustration Capparis spinosa0.jpg|Otto Wilhelm Thomé|Public domain
h-carob|Ceratonia siliqua Keciboynuzu 1370984 Nevit.jpg|Nevit Dilmen|CC BY-SA 3.0
h-pomegranate|Pomegranate Juice (2019).jpg|Augustus Binu|CC BY-SA 3.0
h-fig|Ficus carica L, 1771.jpg|Georg Dionysius Ehret|Public domain
h-mastic|Pistacia lentiscus.jpg|Lumbar|CC BY-SA 3.0
h-trisage|SalviaFruticosa1 ST 06.JPG|Ester Inbar|Attribution
h-chicory|Cichorium intybus - amantedarmanin - 129658822.jpeg|amantedarmanin|CC BY 4.0
h-purslane|Common Purslane, United States imported from iNaturalist photo 541953905.jpg|Tyler Ekholm|CC BY 4.0
h-hyssop|Illustration Hyssopus officinalis0.jpg|Otto Wilhelm Thomé|Public domain
h-borage|Borago officinalis (2025).jpg|Christian Orlandi|CC BY-SA 4.0
h-marjoram|Origanum majorana 002.JPG|H. Zell|CC BY-SA 3.0
h-spearmint|Minze.jpg|Simon Eugster|CC BY-SA 3.0
h-pennyroyal|Gardenology.org-IMG 2751 rbgs11jan.jpg|Raffi Kojian|CC BY-SA 3.0
h-catnip|Catnip flowers.jpg|D. Gordon E. Robertson|CC BY-SA 3.0
h-motherwort|Motherwort.jpg|D. Gordon E. Robertson|CC BY-SA 3.0
h-vervain|Verbena officinalis sabliere-morriere-plailly 60 30062008 1.jpg|Olivier Pichard|CC BY-SA 3.0
h-meadowsweet|20140715Filipendula ulmaria.jpg|AnRo0002|CC0
h-agrimony|Illustration Agrimonia eupatoria0.jpg|Otto Wilhelm Thomé|Public domain
h-eyebright|Augentrost.jpg|Wikimedia Commons|CC BY-SA 3.0
h-goldenrod|Solidago virgaurea kz12.jpg|Krzysztof Ziarnek|CC BY-SA 4.0
h-burdock|ArctiumLappa1.jpg|Christian Fischer|CC BY-SA 3.0
h-yellowdock|Rumex crispus vallee-de-grace-amiens 80 12062007 3.jpg|Olivier Pichard|CC BY-SA 3.0
h-cleavers|Galium aparine Lincolnshire 2024.jpg|Kieran Roy Powell|CC BY 4.0
h-coltsfoot|Coltsfoot.jpg|Andreas Trepte|CC BY-SA 2.5
h-elecampane|InulaHelenium.jpg|Natthager|CC BY-SA 4.0
h-angelica|Koehler1887-GardenAngelica.jpg||
h-horseradish|Armoracia rusticana.jpg|Pethan|CC BY-SA 3.0
h-mustard|Sinapis alba - Köhler–s Medizinal-Pflanzen-265.jpg||
h-onion|Mixed onions.jpg|Colin|CC BY-SA 3.0
h-juniper|Jeneverbes.jpg|Rasbak|CC BY-SA 3.0
h-pine|Skuleskogen pine.jpg|Mickaël Delcey|CC BY-SA 3.0
h-birch|Betula pendula Finland.jpg|Percita|CC BY-SA 2.0
h-oak|Quercus robur.jpg|Wikimedia Commons|CC BY-SA 3.0
h-slipperyelm|Mature Ulmus rubra in graveyard.jpg|Wikimedia Commons|Attribution
h-flax|Linum usitatissimum - Köhler–s Medizinal-Pflanzen-088.jpg||
h-pumpkinseed|Pepita de calabaza.jpg|Dmitry Makeev|CC BY-SA 4.0
h-oat|AvenaSativa3.jpg|Christian Fischer|CC BY-SA 4.0
h-uvaursi|Arctostaphylos uva-ursi 25924.JPG|Walter Siegmund|CC BY 2.5
h-blackcurrant|Ribes nigrum a1.JPG|Jerzy Opioła|CC BY-SA 3.0
h-seabuckthorn|Hippophae rhamnoides-01 (xndr).JPG|Svdmolen|CC BY-SA 3.0
h-aronia|Aronia melanocarpa cv Rubina P1020524.JPG|Manfred Sause|CC BY-SA 3.0
h-grape|Cabernet Sauvignon Gaillac.jpg|Wikimedia Commons|CC BY-SA 3.0
h-tartcherry|Prunus cerasus - Köhler–s Medizinal-Pflanzen-113.jpg||
h-pygeum|Prunus africana MS 3588.jpg|Marco Schmidt|CC BY-SA 2.5
h-butchersbroom|Butcher's-broom (Ruscus aculeatus), Hampshire 01.jpg|bobwardell|CC0
h-melilot|Bombus lapidarius - Melilotus officinalis - Tallinn.jpg|Ivar Leidus|CC BY-SA 4.0
h-goldenseal|Hydrastis canadensis.jpg|Eric Hunt|CC BY-SA 4.0
h-barberry|Illustration Berberis vulgaris0.jpg|Otto Wilhelm Thomé|Public domain
h-primrose|Oenothera biennis, Vic-la-Gardiole 01.jpg|Christian Ferrer|CC BY-SA 4.0
h-stevia|Stevia rebaudiana flowers.jpg|Ethel Aardvark|CC BY 3.0
h-rooibos|Rooibos geschnitten.jpg|soultea.de, André Helbig|CC BY-SA 3.0
h-baobab|Baobab and elephant, Tanzania.jpg|Ferdinand Reus|CC BY-SA 2.0
h-tribulus|Tribulus terrestris (Family Zygophyllaceae).jpg|Juan Carlos Fonseca Mata|CC BY-SA 4.0
h-haritaki|Harra (Terminalia chebula) leafless tree at 23 Mile, Duars, WB W IMG 5905.jpg|J.M.Garg|CC BY-SA 3.0
h-arjuna|Fruit I IMG 9577.jpg|J.M.Garg|CC BY-SA 3.0
h-guggul|Guggul at natural habitat.jpeg|Geethaka99|CC BY-SA 4.0
h-gymnema|Gymnema sylvestre R.Br - Flickr - lalithamba.jpg|Lalithamba|CC BY 2.0
h-bittermelon|Momordica charantia charantia - amantedarmanin - 133139850.jpeg|amantedarmanin|CC BY 4.0
h-guduchi|Tinospora cordifolia.jpg|Tmd|Public domain
h-mucuna|Mucuna pruriens flower.jpg|Agong1|CC BY-SA 3.0
h-curryleaf|Curry Trees.jpg|Rantingsteve|Public domain
h-asafoetida|Asa foetida Kaempfer.jpg|Engelbert Kaempfer|Public domain
h-ajwain|Carom Flowers.jpg|Bames24|CC BY-SA 3.0
h-longpepper|Piper longum print.jpg|Wikimedia Commons|Public domain
h-sandalwood|Santalum album - Köhler–s Medizinal-Pflanzen-128.jpg||
h-lotus|Sacred lotus Nelumbo nucifera.jpg|T. Voekler|CC BY-SA 3.0
h-vetiver|Vetiver grass.jpg|Ratel|CC BY-SA 4.0
h-henna|Lawsonia inermis (3709419835).jpg|Dinesh Valke|CC BY-SA 2.0
h-tamarind|Tamarindus indica pods.JPG|B.navez|CC BY 2.5
h-nard|Nardostachys grandiflora.jpg|Joseph Dalton Hooker|Public domain
h-rehmannia|Rehmannia.JPG|Shizhao|CC BY 2.5
h-baikal|Scutellaria baicalensis flowers.jpg|Doronenko|CC BY 3.0
h-honeysuckle|Honeysuckle-2.jpg|Aftabbanoori|CC BY-SA 3.0
h-forsythia|Forsythia suspensa1.jpg|KENPEI|CC BY-SA 3.0
h-magnolia|Magnolia officinalis habit.jpg|Bruce Marlin|CC BY-SA 3.0
h-jujube|Ziziphus jujuba.jpg|Tokyo Watcher|CC BY-SA 3.0
h-notoginseng|Panax notoginseng.png|Chinese Academy of Sciences|Public domain
h-danshen|Salviamiltiorrhiza.jpg|First Light|CC BY 3.0
h-mulberry|Rosales - Morus alba - 3.jpg|Emőke Dénes|CC BY-SA 4.0
h-kudzu|Kudzu on trees in Atlanta, Georgia.jpg|Scott Ehardt|Public domain
h-staranise|Illicium verum 1zz.jpg|David J. Stang|CC BY-SA 4.0
h-lemongrass|Gardenology.org-IMG 2892 rbgs11jan.jpg|Raffi Kojian|CC BY-SA 3.0
h-nutmeg|Myristica fragrans - Köhler–s Medizinal-Pflanzen-097.jpg||
h-teatree|Melaleuca alternifolia flowers.jpg|Geoff Derrin|CC BY-SA 4.0
h-guava|Psidium guajava fruit.jpg|Wikimedia Commons|CC BY-SA 3.0
h-papaya|Carica papaya - Köhler–s Medizinal-Pflanzen-029.jpg||
h-pineapple|Pineapple and cross section.jpg|fir0002|GFDL 1.2
h-bergamot|Bergamot orange - whole and slice.jpg|Ivar Leidus|CC BY-SA 4.0
h-bitterorange|Citrus aurantium.jpg|A. Barra|CC BY-SA 4.0
h-jasmine|Jasminum officinale - Bot. Mag. 31, 1787.jpg|Curtis's Botanical Magazine|Public domain
h-geranium|(MHNT) Pelargonium graveolens flower and leaves.jpg|Didier Descouens|CC BY-SA 4.0
h-myrtle|Myrtus communis L. subsp. communis - 52505075873.png|Ligurian Vascular Flora|CC BY 2.0
h-date|Dates005.jpg|Nepenthes|CC BY-SA 3.0
h-etrog|Chinesische Zedrat Zitrone.jpg|Johann Werfring|CC BY-SA 3.0
h-helichrysum|Helichrysum italicum (immortelle).JPG|Zubro|CC BY-SA 3.0
h-violet|Viola odorata fg01.JPG|Fritz Geller-Grimm|CC BY-SA 2.5
h-cowslip|Primula veris 230405.jpg|BerndH|CC BY-SA 3.0
h-sesame|Sesamum indicum - Köhler–s Medizinal-Pflanzen-129.jpg||
h-watercress|Watercress (2).JPG|Masparasol|CC BY 3.0
h-mistletoe|Viscum album 2026 G1.jpg|George Chernilevsky|CC BY 4.0
h-selfheal|Prunella vulgaris - harilik käbihein.jpg|Ivar Leidus|CC BY-SA 3.0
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
b-saffron|Crocus sativus - Köhler–s Medizinal-Pflanzen-194.jpg||
bf-rockrose|Sonnenröschen.jpg|Tigerente|CC BY-SA 3.0
bf-mimulus|Mimulus guttatus 5639.JPG|Walter Siegmund|CC BY-SA 3.0
bf-cherryplum|Wildpflaume Althof-2.jpg|An-d|CC BY-SA 3.0
bf-aspen|PopulusTremula001.JPG|Šarūnas Šimkus|CC BY-SA 3.0
bf-redchestnut|Aesculus × carnea Ozarow Maz 2.jpg|Svetit|CC BY-SA 4.0
bf-cerato|Ceratostigma willmottianum kz1.jpg|Krzysztof Ziarnek|CC BY-SA 4.0
bf-scleranthus|Scleranthus annuus eF.jpg|Fornax|Public domain
bf-gentian|Gentiana amarella L ag1.jpg|Wikimedia Commons|Public domain
bf-gorse|Ulex europaeus Mynydd Carningli flowers.jpg|Kieran Roy Powell|CC BY 4.0
bf-hornbeam|Carpinus betulus - Hunsrück 001.jpg|Willow|CC BY 2.5
bf-wildoat|Bromus ramosus IP0706072.JPG|Leo Michels|CC0
bf-clematis|Clematis-vitalba-Waldrebe(Samenstand).jpg|Michael Gasperl|CC BY-SA 3.0
bf-honeysuckle|Lonicera caprifolium002.jpg|Meneerke bloem|CC BY-SA 3.0
bf-whitechestnut|Illustration Aesculus hippocastanum0 clean.jpg|Kilom691|Public domain
bf-waterviolet|Illustration Hottonia palustris0.jpg|Wikimedia Commons|Public domain
bf-impatiens|Impatiens glandulifera 0004.JPG|H. Zell|CC BY-SA 3.0
bf-heather|CallunaVulgaris.jpg|Aqwis|CC BY-SA 3.0
bf-centaury|Centaurium erythraea 220603.jpg|BerndH|CC BY-SA 3.0
bf-walnut|Noyer centenaire en automne.JPG|Thesupermat|CC BY-SA 3.0
bf-holly|Ilex-aquifolium (Europaeische Stechpalme-1).jpg|Jürgen Howaldt|CC BY-SA 2.0 de
bf-larch|L'A de Bran, (1798 m) Val d'Anniviers. Europese larix (Larix decidua) 01.JPG|Dominicus Johannes Bergsma|CC BY-SA 4.0
bf-elm|Ulmus-minor-atinia-brighton-south-east-entrance-to-preston-park.jpg|Alex Z|CC0
bf-sweetchestnut|Chestnuts.jpg|Fir0002|GFDL 1.2
bf-starofbeth|Ornithogalum umbellatum close-up2.jpg|Meneerke bloem|CC BY-SA 3.0
bf-crabapple|Malus sylvestris 005.JPG|H. Zell|CC BY-SA 3.0
bf-beech|Fagus-sylvatica-cansiglio-forest-italy.jpg|GooseCanada|CC BY-SA 4.0
bf-belladonna|Atropa belladonna (16627871072).jpg|Joan Simon|CC BY-SA 2.0
bf-pulsatilla|Pasque Flower (Pulsatilla vulgaris) (17022184800).jpg|Bernard DUPONT|CC BY-SA 2.0'''
D={}
for l in P.split('\n'):
    k,f,a,c=l.split('|')
    if k=='g-kapha':continue
    m=hashlib.md5(f.replace(' ','_').encode()).hexdigest();D[k]=[f,a,c,m[0]+'/'+m[:2]]+([1] if k in SMALL else [])
open('/home/claude/site/photos.js','w').write("// תצלומים וציורים בוטניים מוויקישיתוף: [קובץ, צלם, רישיון, תיקייה, 1 אם המקור קטן]. ציור בוטני (b-) הוא מאטלס קהלר, 1887, נחלת הכלל. נבנה מ־i18n/photos.py\nconst PH="+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('],"','],\n"')+";\n");print(len(D))
