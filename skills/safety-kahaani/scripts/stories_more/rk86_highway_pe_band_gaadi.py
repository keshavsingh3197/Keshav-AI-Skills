"""RK-86  Breakdown in the left lane at night: be seen, stand in the right place (storyboard: storyboards/rk86_highway_pe_band_gaadi.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

DARK_CAR = ("prop", "car", 1040, 985, 0.75, {"lights": False, "flip": True, "colour": "#3c6fb0"})
HAZ_CAR = ("prop", "car", 1040, 985, 0.75, {"lights": False, "hazard": True, "flip": True, "colour": "#3c6fb0"})
VERGE_CAR = ("prop", "car", 560, 735, 0.6, {"lights": False, "hazard": True, "flip": True, "colour": "#3c6fb0"})


def verge(*items, car=True):
    """j-highway-verge: the car with hazards in the near lane, family on the grass behind the crash barrier."""
    return [("bg", "j-highway-verge"), *([VERGE_CAR] if car else []), *items]


STORY = dict(slug="rk86_highway_pe_band_gaadi", thumb=dict(scene=5, face=("papa", "shock", 1660, 600, 1.0),
                                                           text=[("GAADI BEECH SADAK PE BAND!", "white", 100), ("PEECHE SE TRUCK!", RED, 140)]),
             scenes=[
    # 1 - hook: the engine dies at speed
    dict(kind="story", layers=S.car("shock", "worried", "worried", "sad"), cam=(1.0, 1.06, 0.5, 0.5), shake=(3, 1.2),
         chips=[("RAAT 11:50 · NH-44", "white", "#111", 0)],
         title=[("RAAT 11:50", "white", 110), ("GAADI BEECH SADAK PE BAND!", YEL, 86)],
         lines=[("papa", "Papa", "अरे... रेस दे रहा हूँ, गाड़ी आगे ही नहीं बढ़ रही!", ["Arre... RACE de raha hoon,", "gaadi AAGE hi nahi badh rahi!"], "father, alarmed, pumping the pedal"),
                ("mummy", "Mummy", "रुक गई? इतनी रात को, हाईवे के बीच में?", ["RUK gayi? Itni raat ko,", "HIGHWAY ke beech mein?"], "mother, frightened")]),
    # 2 - outside: a dark car in the left lane, a lorry roars past
    dict(kind="story", layers=[("bg", "highway-dark"),
                               ("prop", "lorry", 2300, 875, 0.85, {"flip": True, "move": (-2900, 0, 0.3, 0.95)}),
                               DARK_CAR],
         cam=(1.0, 1.08, 0.55, 0.7), shake=(6, 1.0), fx=[("horn", 0.3)],
         chips=[("LEFT LANE MEIN BAND GAADI · KOI LIGHT NAHI", RED, "white", 0)],
         lines=[("beta", "Rahul", "पापा! ट्रक बिलकुल बगल से निकला! गाड़ी पूरी तरह अँधेरे में है!", ["Papa! TRUCK bilkul bagal se nikla!", "Gaadi poori tarah ANDHERE mein hai!"], "teenager shouting from inside the car")]),
    # 3 - Papa's plan: everyone stays in, he checks the boot
    dict(kind="story", layers=S.car("worried", "worried", "shock", "sad", bopts={"pose": "point", "dir": 1}), cam=(1.04, 1.0, 0.5, 0.45),
         lines=[("papa", "Papa", "सब अंदर बैठे रहो, बेल्ट लगाकर। मैं पीछे डिक्की से टूल निकालकर देखता हूँ।", ["Sab ANDAR baithe raho, belt laga ke.", "Main peeche DIKKI se tool nikaal ke dekhta hoon."], "father, trying to sound in control"),
                ("beta", "Rahul", "पापा, कम से कम हैज़र्ड लाइट तो ऑन करो!", ["Papa, kam se kam HAZARD light to on karo!"], "teenager, urgent"),
                ("papa", "Papa", "बैटरी बचानी है, बेटा। पाँच मिनट का काम है।", ["BATTERY bachaani hai, beta.", "PAANCH minute ka kaam hai."], "father, dismissive, opening his door")]),
    dict(kind="choice", hold=2.8, a=("SAB ANDAR, PAPA DIKKI PE", "bas paanch minute"), b=("HAZARD ON, SAB BAAHAR", "barrier ke peeche"),
         lines=[("narr", "", "आप क्या करते? सब गाड़ी में बैठे रहते और पापा पीछे डिक्की पर... या हैज़र्ड ऑन करके सब बाहर, बैरियर के पीछे?",
                 ["Aap kya karte?", "Sab ANDAR, Papa peeche DIKKI pe...", "ya HAZARD on, sab BAAHAR, barrier ke peeche?"], ASK)]),
    # 5 - reveal: the truck driver's view of a dark car and a man behind it
    dict(kind="story", layers=[("bg", "j-highway-rear"),
                               ("prop", "car", 820, 800, 0.8, {"view": "rear", "lights": False, "colour": "#3c6fb0"}),
                               ("actor", "papa", 900, 575, 0.27, "worried", (1, 0.2), {"back": True}),
                               ("glow", 960, 1080, 700, "#fff3c8", 0.35)],
         tint=(0, 0, 0, 0.25), red=True, shake=(8, 1.0), cam=(1.0, 1.22, 0.45, 0.65), fx=[("horn", 0.2), ("brakes", 0.9)],
         chips=[("TRUCK DRIVER KI NAZAR SE", RED, "white", 0), ("3 SECOND PEHLE DIKHA", RED, "white", 1.2)],
         lines=[("driver", "Truck Driver", "अरे! सामने गाड़ी! बिना लाइट! और पीछे कोई खड़ा है!", ["ARRE! Saamne GAADI! Bina LIGHT!", "Aur PEECHE koi khada hai!"], "truck driver shouting, slamming the brakes")]),
    # 6 - the near miss; Rahul takes over
    dict(kind="story", layers=[("bg", "j-highway-verge"),
                               ("prop", "lorry", 2400, 640, 0.6, {"flip": True, "move": (-3000, 0, 0.25, 0.95)}),
                               VERGE_CAR,
                               ("actor", "papa", 900, 560, 0.5, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beti", 1180, 610, 0.42, "sad", (1, 0.2), {"move": (160, 0, 0.0, 0.6), "walk": True}),
                               ("actor", "mummy", 1360, 560, 0.5, "shock", (1, 0.2), {"pose": "clasp", "move": (160, 0, 0.0, 0.6), "walk": True}),
                               ("actor", "beta", 1580, 560, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.06, 0.55, 0.6), shake=(4, 1.0), fx=[("horn", 0.0, -4)],
         chips=[("HAZARD ON · SAB BAAYIN TARAF SE BAAHAR", YEL, "#111", 0.6)],
         lines=[("beta", "Rahul", "हैज़र्ड ऑन! सब बाईं तरफ़ से उतरो, सड़क वाली तरफ़ से नहीं! पापा, गाड़ी के पीछे से हटो!", ["HAZARD on! Sab BAAYIN taraf se utro,", "sadak wali taraf se NAHI!", "Papa, gaadi ke PEECHE se hato!"], "teenager, loud and clear"),
                ("papa", "Papa", "ट्रक... बस एक हाथ से निकला...", ["Truck... bas EK HAATH se nikla..."], "father, trembling")]),
    # 7 - behind the barrier: the right place to wait
    dict(kind="story", layers=verge(("actor", "papa", 960, 560, 0.5, "worried", (1, 0.2), {"pose": "clasp"}),
                                    ("actor", "mummy", 1180, 560, 0.5, "worried", (1, 0.2)),
                                    ("actor", "beti", 1370, 610, 0.42, "sad", (1, 0.2)),
                                    ("actor", "beta", 1580, 560, 0.5, "worried", (-1, 0.2), {"pose": "open"})),
         cam=(1.04, 1.14, 0.6, 0.6), chips=[("CRASH BARRIER KE PEECHE · GHAAS PE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बैरियर के पीछे, सड़क से दूर। न गाड़ी के अंदर, न पीछे, न बगल में। पीछे से कोई टकराए तो गाड़ी आगे उछलती है।", ["Barrier ke PEECHE, sadak se door.", "Na gaadi ke ANDAR, na PEECHE, na BAGAL mein.", "Takkar hui to gaadi AAGE uchhalti hai."], "teenager, steady"),
                ("mummy", "Mummy", "गुड़िया, मेरा हाथ पकड़े रहना। सड़क की तरफ़ एक क़दम भी नहीं।", ["Gudiya, mera HAATH pakde rehna.", "Sadak ki taraf ek KADAM bhi nahi."], "mother, holding her tight")]),
    # 8 - light beat: the 'useless' reflective jacket
    dict(kind="story", layers=[("bg", "j-highway-verge:blur"), ("actor", "beti", 680, 540, 0.95, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "papa", 1240, 470, 1.0, "sad", (-1, 0.2), {"pose": "open"}),
                               ("prop", "torch", 1500, 760, 0.8, {"aim": 1})],
         cam=(1.0, 1.06, 0.5, 0.45),
         lines=[("beti", "Gudiya", "पापा, डिक्की में वो चमकने वाली जैकेट है ना? जिसे आपने 'फ़ालतू ख़र्चा' बोला था!", ["Papa, dikki mein wo CHAMAKNE wali jacket hai na?", "Jise aapne 'FAALTU KHARCHA' bola tha!"], "little girl, cheeky"),
                ("papa", "Papa", "हाँ हाँ... आज वही फ़ालतू चीज़ जान बचाएगी। और ये टॉर्च, और वो लाल तिकोना।", ["Haan haan... aaj wahi FAALTU cheez jaan bachayegi.", "Aur ye TORCH, aur wo LAAL TIKONA."], "father, sheepish, putting on the reflective jacket")]),
    dict(kind="choice", hold=2.8, a=("GAADI KE PAAS", "do-teen kadam peeche"), b=("50-100 METER PEECHE", "aati gaadiyon ko pehle dikhe"),
         lines=[("narr", "", "चेतावनी वाला लाल तिकोना आप कहाँ रखते? गाड़ी के पास... या पचास से सौ मीटर पीछे?",
                 ["Warning TRIANGLE aap kahaan rakhte?", "Gaadi ke PAAS...", "ya PACHAAS se SAU meter peeche?"], ASK)]),
    # 10 - Papa walks back along the verge, behind the barrier, facing the traffic
    dict(kind="story", layers=verge(("prop", "j-triangle", 1760, 745, 0.32, {}),
                                    ("actor", "papa", 1500, 560, 0.5, "worried", (1, 0.2), {"move": (120, 0, 0.0, 0.7), "walk": True}),
                                    ("prop", "torch", 1610, 790, 0.6, {"aim": 1, "move": (120, 0, 0.0, 0.7)})),
         cam=(1.04, 1.16, 0.78, 0.6), chips=[("BARRIER KE PEECHE CHALKE · 100 METER", YEL, "#111", 0)],
         lines=[("papa", "Papa", "बैरियर के पीछे-पीछे चलूँगा, आती गाड़ियों की तरफ़ मुँह करके। तिकोना सौ क़दम पीछे।", ["Barrier ke PEECHE-peeche chalunga,", "aati gaadiyon ki taraf MOOH karke.", "Tikona SAU kadam peeche."], "father, careful, torch in hand")]),
    # 11 - reveal: what the truck driver sees now
    dict(kind="story", layers=[("bg", "j-highway-rear"),
                               ("prop", "car", 820, 760, 0.62, {"view": "rear", "lights": False, "hazard": True, "colour": "#3c6fb0"}),
                               ("prop", "j-triangle", 700, 1040, 0.7, {}),
                               ("glow", 960, 1080, 700, "#fff3c8", 0.3)],
         tint=(0, 0, 0, 0.2), cam=(1.0, 1.1, 0.45, 0.7), chips=[("100 METER = 4-5 SECOND ZYADA", YEL, "#111", 0.3)],
         lines=[("driver", "Truck Driver", "लाल तिकोना... आगे कोई गाड़ी खड़ी है, लाइट भी जल-बुझ रही है। लेन बदल लेता हूँ।", ["LAAL TIKONA... aage koi gaadi khadi hai,", "light bhi JAL-BUJH rahi hai.", "LANE badal leta hoon."], "truck driver, calm, easing off")]),
    # 12 - Rahul calls 1033
    dict(kind="story", layers=[("bg", "j-highway-verge:blur"), ("actor", "beta", 760, 470, 1.0, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1300, 470, 1.0, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.06, 1.0, 0.45, 0.45), chips=[("1033 · NHAI HELPLINE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "हैलो, एक शून्य तीन तीन? एन एच चौवालीस, किलोमीटर पत्थर छत्तीस के पास, गाड़ी लेफ़्ट लेन में बंद है, हम बैरियर के पीछे हैं।", ["Hello, 1033? NH-44, KM patthar 36 ke paas,", "gaadi LEFT LANE mein band hai,", "hum BARRIER ke peeche hain."], "teenager on the phone, clear"),
                ("mummy", "Mummy", "और कोई ख़तरा लगे, कोई घायल हो, तो सीधा एक सौ बारह।", ["Aur koi KHATRA lage, koi ghayal ho,", "to seedha 112."], "mother, firm")]),
    # 13 - highway patrol arrives; the lesson about rolling off the road
    dict(kind="story", layers=verge(("prop", "j-triangle", 1760, 745, 0.32, {}),
                                    ("actor", "police", 1560, 560, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                    ("actor", "papa", 1330, 560, 0.5, "relief", (1, 0.2), {"pose": "clasp"}),
                                    ("actor", "beta", 1120, 560, 0.5, "happy", (1, 0.2)),
                                    ("actor", "mummy", 920, 560, 0.5, "relief", (1, 0.2)),
                                    ("actor", "beti", 760, 610, 0.42, "happy", (1, 0.2))),
         police=True, cam=(1.04, 1.0, 0.45, 0.6), fx=[("siren", 0.0, -10)], chips=[("HIGHWAY PATROL · 20 MINUTE BAAD", "white", "#111", 0)],
         lines=[("police", "Highway Patrol", "बहुत बढ़िया, सब बैरियर के पीछे, तिकोना दूर। क्रेन आ रही है।", ["Bahut BADHIYA, sab barrier ke peeche,", "TIKONA door. CRANE aa rahi hai."], "patrol officer, approving"),
                ("police", "Highway Patrol", "और अगली बार इंजन जवाब दे, तो गाड़ी के रुकने से पहले ही उसे पूरी तरह सड़क से बाहर, शोल्डर पर ले आइए।", ["Agli baar ENGINE jawab de,", "to rukne se PEHLE hi gaadi", "poori tarah SHOULDER pe le aaiye."], "patrol officer, advising")]),
    # 14 - emotional close with a laugh
    dict(kind="story", layers=[("bg", "j-highway-verge:blur"), ("actor", "papa", 720, 470, 1.0, "sad", (1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "beta", 1240, 470, 1.0, "happy", (-1, 0.2))],
         police=True, cam=(1.0, 1.05, 0.5, 0.45),
         lines=[("papa", "Papa", "मैं तो डिक्की के पीछे खड़ा था, बिना लाइट... आज तुम न होते तो...", ["Main to DIKKI ke peeche khada tha, bina LIGHT...", "aaj tum na hote to..."], "father, emotional, quiet"),
                ("beta", "Rahul", "और आपकी 'फ़ालतू' जैकेट न होती तो!", ["Aur aapki 'FAALTU' jacket na hoti to!"], "teenager grinning, everyone laughs")]),
    dict(kind="steps", steps_title="HIGHWAY PE GAADI BAND: YAAD RAKHO",
         steps=["RUKNE SE PEHLE SHOULDER PE", "HAZARD LIGHT TURANT ON", "SAB BAAYIN TARAF SE BAAHAR", "CRASH BARRIER KE PEECHE RUKO",
                "GAADI KE PEECHE/BAGAL MAT KHADE HO", "TIKONA 50-100 METER PEECHE", "REFLECTIVE JACKET · TORCH", "MADAD: 1033 YA 112"],
         lines=[("narr", "", "हाईवे पर गाड़ी बंद होने लगे, तो रुकने से पहले ही उसे पूरी तरह सड़क से बाहर, शोल्डर पर ले आओ। हैज़र्ड लाइट तुरंत ऑन करो। सब ट्रैफ़िक से दूर वाली तरफ़ से उतरें, और क्रैश बैरियर के पीछे खड़े हों। गाड़ी के अंदर, पीछे या बगल में कोई न रुके। चेतावनी तिकोना पचास से सौ मीटर पीछे रखो, बैरियर के पीछे चलकर। रात में चमकने वाली जैकेट और टॉर्च रखो, और मदद के लिए एन एच ए आई हेल्पलाइन एक शून्य तीन तीन, या एक सौ बारह।",
                 ["Rukne se pehle SHOULDER pe.", "HAZARD light turant on.", "Sab BAAYIN taraf se baahar.", "Crash BARRIER ke peeche ruko.",
                  "Gaadi ke PEECHE ya bagal mat khade ho.", "TIKONA 50 se 100 meter peeche.", "Reflective JACKET, TORCH.", "Madad: 1033 ya 112."], None)]),
    dict(kind="outro", layers=verge(("prop", "j-triangle", 1760, 745, 0.32, {}),
                                    ("actor", "papa", 900, 560, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 1120, 560, 0.5, "happy", (1, 0.2)),
                                    ("actor", "beta", 1340, 560, 0.5, "happy", (-1, 0.2), {"pose": "stop"}),
                                    ("actor", "beti", 1530, 610, 0.42, "happy", (-1, 0.2))),
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKI GAADI MEIN TIKONA HAI?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपकी गाड़ी में चेतावनी तिकोना और चमकने वाली जैकेट है? कमेंट में बताओ, और ये वीडियो हर गाड़ी चलाने वाले को भेजो।",
                 ["Aapki gaadi mein TIKONA aur JACKET hai?", "COMMENT mein batao, har DRIVER ko bhejo."], None)]),
], seo=dict(
    title="Raat 11:50, Gaadi Beech Highway Pe Band! Andar Baithoge Ya Barrier Ke Peeche? 😱🚗 | Raat Ki Kahaani",
    description=("रात पौने बारह बजे NH-44 पर गाड़ी लेफ़्ट लेन में बंद हो गई। पापा बोले 'सब अंदर बैठो, मैं डिक्की देखता हूँ', "
                 "बिना लाइट के। पीछे से ट्रक आ रहे हैं... आप क्या करते?\n\n"
                 "✅ हाईवे पर गाड़ी ख़राब हो जाए तो:\n"
                 "1. गाड़ी रुकने से पहले ही पूरी तरह सड़क से बाहर, शोल्डर पर ले आओ\n"
                 "2. हैज़र्ड लाइट तुरंत ऑन\n"
                 "3. सब ट्रैफ़िक से दूर वाली (बाईं) तरफ़ से उतरें\n"
                 "4. क्रैश बैरियर के पीछे खड़े हों, सड़क से दूर\n"
                 "5. गाड़ी के अंदर, पीछे या बगल में कोई न रुके\n"
                 "6. चेतावनी तिकोना 50-100 मीटर पीछे (हाईवे पर), बैरियर के पीछे चलकर रखो\n"
                 "7. रात में रिफ़्लेक्टिव जैकेट और टॉर्च\n"
                 "8. मदद: NHAI हेल्पलाइन 1033 या 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #highwaysafety #roadsafety #2danimation"),
    tags=["car breakdown highway", "warning triangle", "hazard lights", "1033 nhai helpline", "raat ki kahani",
          "hindi animated story", "crash barrier safety", "safety tips hindi", "suspense story hindi", "moral story hindi"]))
