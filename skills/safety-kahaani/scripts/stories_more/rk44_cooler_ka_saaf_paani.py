"""RK-44  Dengue: the old desert cooler's 'clean' water, a fever, and the painkiller from the drawer
(storyboard: storyboards/rk44_cooler_ka_saaf_paani.md)
Safety lines follow NCVBDC / MoHFW dengue guidance: Aedes breeds in clean standing water and bites by day; empty, scrub
and dry coolers, pots, trays and tyres every week; full sleeves, repellent, nets; with fever see a doctor and get tested;
no aspirin or ibuprofen-type painkillers on your own; warning signs (severe stomach pain, persistent vomiting, bleeding
gums/nose, drowsiness or restlessness), often as the fever falls, mean hospital at once. No doses are given."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

STORY = dict(slug="rk44_cooler_ka_saaf_paani", thumb=dict(scene=7, face=("papa", "shock", 1660, 600, 1.0),
                                                          text=[("COOLER KA 'SAAF' PAANI", "white", 110), ("DENGUE KA GHAR?", RED, 140)]),
             scenes=[
    # 1 - hook: fever at night, pain behind the eyes
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beti", 520, 470, 0.44, "pain", (1, 0.2), {"sit": "chair", "sweat": True}),
                               ("actor", "mummy", 900, 640, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("glow", 1200, 300, 380, "#ffcf7a", 0.25)],
         tint=NIGHT, cam=(1.0, 1.1, 0.4, 0.5), chips=[("RAAT 11 BAJE · BUKHAAR 103°F", RED, "white", 0)],
         title=[("RAAT 11 BAJE", "white", 110), ("103 BUKHAAR...", YEL, 110)],
         lines=[("beti", "Gudiya", "मम्मी, सर फट रहा है... और आँखों के पीछे भी दर्द। पूरा बदन टूट रहा है।", ["Mummy, SAR phat raha hai...", "aur AANKHON ke peeche bhi dard.", "Poora BADAN toot raha hai."], "girl of ten, weak, feverish, whimpering"),
                ("mummy", "Mummy", "एक सौ तीन! और ये हाथ पे दाने? हफ़्ते भर से दिन में मच्छर काट रहे थे...", ["EK SAU TEEN! Aur ye haath pe DAANE?", "Hafte bhar se DIN mein machhar kaat rahe the..."], "mother, frightened, reading a thermometer")]),
    # 2 - the neighbour's shortcut
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "aurat", 1420, 640, 0.6, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("prop", "pills", 1160, 760, 0.8, {}),
                               ("actor", "mummy", 900, 640, 0.6, "worried", (1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.16, 0.7, 0.5), chips=[("SHARMA AUNTY KA 'NUSKHA'", YEL, "#111", 0)], fx=[("knock", 0.1, -8)],
         lines=[("aurat", "Sharma Aunty", "अरे, दराज़ में वो दर्द की गोली रखी है ना? एक दे दो, सुबह तक बुख़ार ग़ायब!", ["Arre, DARAAZ mein wo DARD ki goli rakhi hai na?", "Ek de do, SUBAH tak bukhaar gayab!"], "neighbour woman, confident, caring"),
                ("mummy", "Mummy", "हाँ, पापा के कमर दर्द वाली... ला देती हूँ।", ["Haan, Papa ke KAMAR dard wali...", "LA deti hoon."], "mother, tired, almost agreeing")]),
    dict(kind="choice", hold=2.8, a=("DRAAZ KI DARD KI GOLI", "subah tak bukhaar gayab"), b=("DOCTOR + TEST", "khud se koi goli nahi"),
         lines=[("narr", "", "आप क्या करते? दराज़ से दर्द की गोली देते... या पहले डॉक्टर और जाँच?",
                 ["Aap kya karte?", "DARAAZ se dard ki goli dete...", "ya pehle DOCTOR aur JAANCH?"], ASK)]),
    # 4 - Rahul stops it
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beta", 660, 640, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "mummy", 980, 640, 0.6, "shock", (-1, 0.2)),
                               ("actor", "aurat", 1300, 640, 0.6, "worried", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.12, 0.45, 0.5), chips=[("DENGUE HO SAKTA HAI · KHUD SE GOLI NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "रुको मम्मी! ये डेंगू हो सकता है। उसमें एस्पिरिन, आइबुप्रोफ़ेन जैसी गोली से ख़ून बहने का ख़तरा बढ़ता है।", ["RUKO Mummy! Ye DENGUE ho sakta hai.", "Usmein ASPIRIN, IBUPROFEN jaisi goli se", "KHOON behne ka khatra badhta hai."], "teen son, urgent, holding mother's wrist"),
                ("beta", "Rahul", "डॉक्टर से पूछे बिना कोई गोली नहीं। अभी गीली पट्टी और पानी, सुबह सबसे पहले जाँच।", ["DOCTOR se pooche bina koi goli nahi.", "Abhi GEELI PATTI aur paani, subah sabse pehle JAANCH."], "teen son, calm, firm")]),
    # 5 - clinic: reveal 1 + the doctor's question
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1260, 640, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 860, 720, 0.46, "sad", (1, 0.2)),
                               ("actor", "mummy", 560, 640, 0.6, "worried", (1, 0.2))],
         cam=(1.0, 1.1, 0.6, 0.55), chips=[("SUBAH 9 BAJE · DENGUE TEST (NS1) POSITIVE", RED, "white", 0.6)],
         lines=[("doctor", "Doctor", "अच्छा किया वो गोली नहीं दी। डेंगू में प्लेटलेट्स गिरते हैं; ऊपर से ऐसी दवा, तो अंदर ख़ून बह सकता था।", ["Achha kiya wo goli NAHI di.", "Dengue mein PLATELETS girte hain;", "upar se aisi dawa, to andar KHOON beh sakta tha."], "doctor, calm, serious"),
                ("doctor", "Doctor", "बुख़ार के लिए सिर्फ़ मेरी बताई दवा। ख़ूब पानी, ओआरएस, नारियल पानी। और घर में पानी कहाँ रुका है?", ["Bukhaar ke liye sirf MERI batayi dawa.", "Khoob PAANI, ORS, naariyal paani.", "Aur ghar mein paani KAHAN ruka hai?"], "doctor, kind, then probing")]),
    # 6 - light beat: Papa's beloved cooler
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 820, 620, 0.62, "angry", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1200, 640, 0.6, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.04, 1.16, 0.5, 0.45), chips=[("PAPA KA 20 SAAL PURANA COOLER", "white", "#111", 0)],
         lines=[("papa", "Papa", "मेरा कूलर? बीस साल से साथ है! उसका पानी तो काँच जैसा साफ़ है।", ["Mera COOLER? BEES saal se saath hai!", "Uska paani to KAANCH jaisa saaf hai."], "father, offended, dramatic"),
                ("beta", "Rahul", "पापा, आपको कूलर से ज़्यादा प्यार है या गुड़िया से?", ["Papa, aapko COOLER se zyada pyaar hai", "ya GUDIYA se?"], "teen son, teasing, grinning")]),
    # 7 - the terrace: larvae in the 'clean' water
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "b-cooler", 700, 1040, 1.05, {"open": True, "larvae": True}),
                               ("prop", "b-mosquito", 700, 300, 1.0, {"n": 6}),
                               ("actor", "papa", 1160, 640, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 1450, 650, 0.58, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.12, 0.42, 0.62), chips=[("TANKI MEIN LARVA · CHHOTE CHHOTE KEEDE", RED, "white", 0.4)],
         lines=[("papa", "Papa", "ये क्या तैर रहा है? पानी तो साफ़ है!", ["Ye kya TAIR raha hai?", "Paani to SAAF hai!"], "father, shocked, leaning in"),
                ("beta", "Rahul", "डेंगू का मच्छर साफ़, रुके पानी में ही अंडे देता है, गंदे में नहीं। ये उसके लार्वा हैं।", ["Dengue ka machhar SAAF, RUKE paani mein hi ande deta hai,", "gande mein nahi. Ye uske LARVA hain."], "teen son, grim")]),
    # 8 - Papa's half-fix
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "b-cooler", 520, 1040, 0.8, {"open": True, "larvae": True}),
                               ("prop", "balti", 960, 1040, 0.7, {}),
                               ("actor", "papa", 1240, 620, 0.66, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.06, 1.24, 0.62, 0.45), chips=[("'SUNDAY KO DEKHENGE'", YEL, "#111", 0)],
         lines=[("papa", "Papa", "ठीक है, ऊपर से एक बाल्टी ताज़ा पानी भर देता हूँ। सफ़ाई इतवार को करेंगे।", ["Theek hai, upar se ek BALTI taaza paani bhar deta hoon.", "SAFAAI itwaar ko karenge."], "father, casual, relaxed")]),
    dict(kind="choice", hold=2.6, a=("UPAR SE PAANI, SUNDAY KO", "abhi taaza paani daal do"), b=("ABHI KHAALI, RAGDO, SUKHAO", "ande deewar pe chipke hain"),
         lines=[("narr", "", "आप क्या करते? ऊपर से ताज़ा पानी डालकर इतवार का इंतज़ार... या अभी ख़ाली करके रगड़ते?",
                 ["Aap kya karte?", "Upar se TAAZA paani daal ke itwaar ka intezaar...", "ya ABHI khaali karke RAGADTE?"], ASK)]),
    # 10 - empty, scrub, dry, every week
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "b-cooler", 700, 1040, 1.05, {"open": True, "clean": True}),
                               ("actor", "mummy", 1160, 640, 0.6, "relief", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1450, 650, 0.58, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.48, 0.6), chips=[("KHAALI · RAGDO · SUKHAO · HAR HAFTE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "अंडे दीवार पर चिपके रहते हैं, सूखे में भी महीनों ज़िंदा। इसलिए ख़ाली करो, ब्रश से रगड़ो, धूप में सुखाओ, फिर भरो।", ["ANDE deewar pe chipke rehte hain, sookhe mein bhi MAHINON zinda.", "Isliye KHAALI karo, brush se RAGDO,", "dhoop mein SUKHAO, phir bharo."], "teen son, clear, scrubbing"),
                ("mummy", "Mummy", "और गमलों की प्लेट, फ्रिज की ट्रे, छत का टायर, चिड़िया का बर्तन... सब हर हफ़्ते।", ["Aur GAMLON ki plate, FRIDGE ki tray,", "chhat ka TYRE, chidiya ka bartan...", "sab HAR HAFTE."], "mother, determined, ticking off a list")]),
    # 11 - reveal 2: next door, nobody emptied anything
    dict(kind="story", layers=[("bg", "balcony-day"),
                               ("prop", "b-mosquito", 900, 420, 1.3, {"n": 9, "spread": 360, "seed": 5}),
                               ("actor", "aurat", 1180, 640, 0.6, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 760, 650, 0.58, "worried", (1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.1, 0.55, 0.5), chips=[("SHARMA JI KI BALCONY · PURAANA TYRE, BHARE GAMLE", RED, "white", 0)],
         lines=[("aurat", "Sharma Aunty", "हमारे घर में भी दो लोग बुख़ार में हैं। हमें लगा बस मौसम है...", ["Hamare ghar mein bhi DO log bukhaar mein hain.", "Humein laga bas MAUSAM hai..."], "neighbour woman, worried, guilty"),
                ("beta", "Rahul", "आंटी, ये टायर और गमलों का रुका पानी। एक हफ़्ते में लार्वा, पूरी सोसाइटी के लिए मच्छर।", ["Aunty, ye TYRE aur GAMLON ka ruka paani.", "Ek HAFTE mein larva, poori SOCIETY ke liye machhar."], "teen boy, polite, serious")]),
    # 12 - day 4: fever gone... then the warning signs
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 760, 720, 0.46, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("actor", "papa", 1100, 620, 0.62, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.14, 0.45, 0.55), chips=[("CHAUTHA DIN · BUKHAAR UTAR GAYA", "white", "#111", 0), ("PET DARD · ULTI · MASOODON SE KHOON", RED, "white", 4.5)],
         lines=[("papa", "Papa", "बुख़ार उतर गया! देखा, कल से स्कूल!", ["Bukhaar UTAR gaya!", "Dekha, kal se SCHOOL!"], "father, cheerful, relieved"),
                ("beti", "Gudiya", "पापा... पेट में बहुत दर्द है... फिर उल्टी आ रही है। और देखो, ब्रश करते मसूड़ों से ख़ून...", ["Papa... PET mein bahut dard hai...", "phir ULTI aa rahi hai.", "Aur dekho, MASOODON se khoon..."], "girl, weak, frightened, holding her stomach")]),
    dict(kind="choice", hold=2.8, a=("BUKHAAR GAYA, AARAAM", "ab to theek ho rahi hai"), b=("YE KHATRE KE NISHAN, HOSPITAL", "abhi, isi waqt"),
         lines=[("narr", "", "बुख़ार उतर गया, पर पेट दर्द, उल्टी, ख़ून। आप क्या करते? घर पर आराम... या अभी अस्पताल?",
                 ["Bukhaar utar gaya, par PET dard, ULTI, KHOON.", "Aap kya karte? Ghar pe AARAAM...", "ya ABHI hospital?"], ASK)]),
    # 14 - the car: Mummy remembers the doctor's words
    dict(kind="story", layers=S.car(papa="worried", mummy="worried", beta="worried", beti="pain"),
         cam=(1.0, 1.06, 0.5, 0.5), chips=[("HOSPITAL KI TARAF · TURANT", RED, "white", 0)], fx=[("horn", 0.6, -10)],
         lines=[("mummy", "Mummy", "डॉक्टर ने बोला था, बुख़ार उतरने के बाद के दिन सबसे ख़तरनाक होते हैं। ये वही निशान हैं!", ["Doctor ne bola tha, bukhaar UTARNE ke baad ke din", "sabse KHATARNAAK hote hain.", "Ye wahi NISHAN hain!"], "mother, urgent, in the car"),
                ("beti", "Gudiya", "मम्मी, बहुत नींद आ रही है...", ["Mummy, bahut NEEND aa rahi hai..."], "girl, drowsy, faint")]),
    # 15 - hospital: reveal 3
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1240, 640, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 760, 630, 0.62, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 480, 640, 0.6, "worried", (1, 0.2))],
         cam=(1.04, 1.18, 0.62, 0.5), chips=[("EMERGENCY · DRIP SHURU", YEL, "#111", 0)], fx=[("door_open", 0.1, -10)],
         lines=[("doctor", "Doctor", "सही वक़्त पर लाए। शरीर में पानी की कमी हो रही थी, प्लेटलेट्स गिर रहे थे। घर पर आराम कराते, तो शॉक में जा सकती थी।", ["SAHI waqt pe laaye. Shareer mein PAANI ki kami ho rahi thi,", "PLATELETS gir rahe the.", "Ghar pe aaraam karaate, to SHOCK mein ja sakti thi."], "doctor, serious, then reassuring"),
                ("papa", "Papa", "और मैं उसे कल स्कूल भेजने वाला था...", ["Aur main use kal SCHOOL bhejne wala tha..."], "father, quiet, shaken")]),
    # 16 - Sunday drive on the terrace: warm close with a laugh
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "b-cooler", 460, 1040, 0.8, {"open": True, "clean": True}),
                               ("actor", "papa", 820, 630, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1060, 720, 0.46, "happy", (-1, 0.2)),
                               ("actor", "aurat", 1300, 640, 0.6, "happy", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1560, 650, 0.58, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.55, 0.55), chips=[("DO HAFTE BAAD · RAVIVAAR SUBAH 10 BAJE", "white", "#111", 0)],
         lines=[("papa", "Papa", "हर इतवार, दस मिनट, पूरी छत! कूलर अब पहले से ज़्यादा चमकता है।", ["Har ITWAAR, DAS minute, poori chhat!", "Cooler ab pehle se zyada CHAMAKTA hai."], "father, proud, cheerful"),
                ("beti", "Gudiya", "और मैं पूरी बाँह के कपड़े पहनूँगी, दिन में सोऊँ तो भी मच्छरदानी!", ["Aur main POORI BAAH ke kapde pehnungi,", "din mein soun to bhi MACHHARDAANI!"], "girl, recovered, bright"),
                ("aurat", "Sharma Aunty", "और मेरी दराज़ की गोली अब सिर्फ़ डॉक्टर के कहने पर!", ["Aur meri DARAAZ ki goli", "ab sirf DOCTOR ke kehne pe!"], "neighbour woman laughing at herself")]),
    dict(kind="steps", steps_title="DENGUE: YAAD RAKHO",
         steps=["MACHHAR SAAF RUKE PAANI MEIN", "COOLER, GAMLE, TYRE: HAR HAFTE KHAALI", "RAGDO + SUKHAO (ANDE CHIPKE)", "DIN MEIN KAATTA HAI: POORI BAAH",
                "BUKHAAR? DOCTOR + TEST", "ASPIRIN / IBUPROFEN KHUD SE NAHI", "PET DARD, ULTI, KHOON, SUSTI = HOSPITAL", "BUKHAAR UTRE TAB BHI NAZAR"],
         lines=[("narr", "", "डेंगू का मच्छर साफ़, रुके पानी में पलता है और दिन में काटता है। कूलर, गमलों की प्लेट, टायर, सब हर हफ़्ते ख़ाली करो, रगड़ो और सुखाओ। पूरी बाँह के कपड़े, मच्छरदानी। बुख़ार हो तो डॉक्टर को दिखाओ और जाँच कराओ। एस्पिरिन या आइबुप्रोफ़ेन जैसी दर्द की गोली ख़ुद से कभी नहीं। पेट में तेज़ दर्द, बार-बार उल्टी, कहीं से ख़ून, या सुस्ती दिखे तो तुरंत अस्पताल, बुख़ार उतर जाए तब भी।",
                 ["Machhar SAAF ruke paani mein.", "Cooler, gamle, tyre: HAR HAFTE khaali.", "RAGDO + SUKHAO.", "DIN mein kaatta hai: POORI baah.",
                  "Bukhaar? DOCTOR + TEST.", "Aspirin / ibuprofen KHUD se nahi.", "Pet dard, ulti, khoon, susti = HOSPITAL.", "Bukhaar utre tab bhi NAZAR."], None)]),
    dict(kind="outro", layers=[("bg", "rooftop"),
                               ("prop", "b-cooler", 1500, 1040, 0.8, {}),
                               ("actor", "mummy", 520, 640, 0.58, "happy", (1, 0.2)),
                               ("actor", "papa", 760, 630, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 980, 720, 0.46, "happy", (-1, 0.2)),
                               ("actor", "beta", 1180, 650, 0.58, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKA COOLER KAB SAAF HUA?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके कूलर का पानी आख़िरी बार कब बदला था? कमेंट में बताओ, और ये वीडियो पूरी सोसाइटी को भेजो।",
                 ["Aapke COOLER ka paani aakhri baar KAB badla tha?", "COMMENT mein batao, aur poori SOCIETY ko bhejo."], None)]),
], seo=dict(
    title="Cooler Ka 'Saaf' Paani Aur 103 Bukhaar! Dard Ki Goli Doge? 😨🦟 | Raat Ki Kahaani",
    description=("गुड़िया को रात में 103 बुख़ार, आँखों के पीछे दर्द। पड़ोसन कहती है 'दराज़ वाली दर्द की गोली दे दो!' "
                 "और छत पर पापा का बीस साल पुराना कूलर, जिसका पानी 'काँच जैसा साफ़' है... चौथे दिन बुख़ार उतरा, तभी असली ख़तरा आया। आप क्या करते?\n\n"
                 "✅ डेंगू से बचाव (NCVBDC / स्वास्थ्य मंत्रालय की सलाह):\n"
                 "1. डेंगू का मच्छर (एडीज़) साफ़, रुके पानी में पलता है, दिन में काटता है\n"
                 "2. कूलर, गमलों की प्लेट, फ्रिज ट्रे, टायर, बर्तन: हर हफ़्ते ख़ाली करो\n"
                 "3. अंडे दीवार से चिपके रहते हैं: रगड़ो और सुखाओ, फिर भरो\n"
                 "4. पूरी बाँह के कपड़े, रिपेलेंट, मच्छरदानी (दिन में भी)\n"
                 "5. बुख़ार हो तो डॉक्टर को दिखाओ, जाँच कराओ\n"
                 "6. एस्पिरिन, आइबुप्रोफ़ेन जैसी दर्द की गोली ख़ुद से नहीं; दवा सिर्फ़ डॉक्टर की सलाह से\n"
                 "7. ख़तरे के निशान: पेट में तेज़ दर्द, बार-बार उल्टी, मसूड़ों/नाक से ख़ून, सुस्ती, बेचैनी: तुरंत अस्पताल\n"
                 "8. बुख़ार उतरने के बाद के 1-2 दिन भी नज़र रखो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #dengue #monsoonhealth #2danimation"),
    tags=["dengue prevention", "raat ki kahani", "hindi animated story", "dengue warning signs", "cooler mosquito breeding",
          "aedes mosquito", "health awareness hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))
