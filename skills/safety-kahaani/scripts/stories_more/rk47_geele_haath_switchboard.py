"""RK-47  wet hands on a cracked switchboard; Papa grabs Mummy's hand to pull her off (storyboard: storyboards/rk47_geele_haath_switchboard.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# c-utility: utility corner (wall/floor line y 770). Cracked board x 1000-1250 / y 330-500, DB box (MAIN/MCB) x 1310-1456 /
# y 226-406, puddle under the board, door on the right. A person at scale 0.6 pointing right (pose point) with face at
# (900, 316) has the hand on the board.
STUCK = ("actor", "mummy", 900, 316, 0.6, "pain", (1, -0.2), {"pose": "point", "dir": 1, "still": True})
ZAP = [("prop", "c-spark", 1100, 402, 1.0, {}), ("glow", 1100, 402, 260, "#9fd0ff", 0.55, True)]
SHOCK_SHAKE = (7, None)

GEELE_HAATH = dict(slug="rk47_geele_haath_switchboard", thumb=dict(scene=2, face=("papa", "shock", 1660, 600, 1.0),
                                                                   text=[("GEELE HAATH, TOOTA BOARD", "white", 100), ("HAATH PAKDOGE?", RED, 140)]),
                   scenes=[
    # 1 - hook: the board sparked yesterday; Mummy's hands are wet from the washing
    dict(kind="story", layers=[("bg", "c-utility"),
                               ("prop", "balti", 640, 960, 0.9, {"colour": "#2f7fd1"}),
                               ("actor", "mummy", 960, 402, 0.55, "worried", (1, -0.3), {"pose": "gesture"}),
                               ("actor", "beti", 1660, 572, 0.42, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.55, 0.45), chips=[("SUBAH 7:40 · KAPDE DHULAI", "white", "#111", 0)],
         title=[("GEELE HAATH...", "white", 110), ("TOOTA SWITCHBOARD", YEL, 100)],
         lines=[("mummy", "Mummy", "उफ़, मशीन फिर बंद हो गई! इस बोर्ड से कल भी चिंगारी निकली थी।", ["Uff, MACHINE phir band ho gayi!", "Is BOARD se kal bhi CHINGAARI nikli thi."], "mother, annoyed, wiping wet hands on her saree"),
                ("beti", "Gudiya", "मम्मी, आपके हाथ गीले हैं! पापा ने बोला था, उस टूटे बोर्ड को मत छूना।", ["Mummy, aapke haath GEELE hain!", "Papa ne bola tha, TOOTE board ko mat chhoona."], "little girl, worried, pointing"),
                ("mummy", "Mummy", "बस एक सेकंड, गुड़िया। स्विच दबाकर देखती हूँ।", ["Bas ek SECOND, Gudiya.", "SWITCH dabaakar dekhti hoon."], "mother, dismissive, reaching for the board")]),
    # 2 - the current grabs her: she cannot let go
    dict(kind="story", layers=[("bg", "c-utility"), STUCK, *ZAP,
                               ("actor", "beti", 1620, 572, 0.42, "shock", (-1, 0.1), {"pose": "cheeks"})],
         shake=SHOCK_SHAKE, red=True, cam=(1.0, 1.25, 0.55, 0.4), chips=[("KARANT!", RED, "white", 0)],
         lines=[("mummy", "Mummy", "आह्ह! हाथ... हाथ चिपक गया! छूट नहीं रहा!", ["AAHH! Haath... haath CHIPAK gaya!", "CHHOOT nahi raha!"], "mother screaming in pain, voice shaking"),
                ("beti", "Gudiya", "मम्मी! पापा! भैया! जल्दी आओ!", ["MUMMY! PAPA! BHAIYA!", "JALDI aao!"], "little girl screaming")]),
    # 3 - Papa runs in, hand out, to pull her off
    dict(kind="story", layers=[("bg", "c-utility"), STUCK, *ZAP,
                               ("actor", "papa", 1560, 437, 0.6, "shock", (-1, 0.1), {"pose": "point", "dir": -1, "move": (-300, 0, 0.0, 0.6), "walk": True}),
                               ("actor", "beta", 1760, 450, 0.58, "shock", (-1, 0.1), {"pose": "stop"})],
         shake=(5, None), red=True, cam=(1.12, 1.0, 0.7, 0.5), chips=[("PAPA DAUDE", "white", "#111", 0)], fx=[("door_open", 0.1)],
         lines=[("papa", "Papa", "ममता! रुको, मैं खींचता हूँ! मेरा हाथ पकड़ो!", ["MAMTA! Ruko, main KHEENCHTA hoon!", "Mera HAATH pakdo!"], "father shouting, running in, panicking"),
                ("beta", "Rahul", "पापा, रुको! छूना मत!", ["PAPA, RUKO!", "CHHOONA mat!"], "teenager shouting from the doorway")]),
    dict(kind="choice", hold=2.8, a=("HAATH PAKAD KE KHEENCHO", "jaldi chhudao"), b=("CHHOONA NAHI · MAIN OFF", "pehle bijli kaato"),
         lines=[("narr", "", "आप क्या करते? हाथ पकड़कर खींचते... या बिना छुए पहले मेन स्विच बंद करते?",
                 ["Aap kya karte?", "HAATH pakadkar kheenchte...", "ya bina chhue pehle MAIN SWITCH band karte?"], ASK)]),
    # 5 - reveal: Papa grabbed her wrist; the current throws him across the floor
    dict(kind="story", layers=[("bg", "c-utility"), STUCK, *ZAP,
                               ("actor", "papa", 1460, 860, 0.55, "pain", (-1, 0.3), {"rot": -78}),
                               ("actor", "beta", 1760, 450, 0.58, "angry", (-1, 0.2), {"pose": "point", "dir": -1})],
         shake=(14, 1.2), red=True, cam=(1.0, 1.12, 0.6, 0.6), chips=[("PAPA KO BHI JHATKA!", RED, "white", 0.2)], fx=[("thud", 0.4)],
         lines=[("papa", "Papa", "आह! हाथ झनझना गया... मैं उछलकर गिरा!", ["AAH! Haath JHANJHANA gaya...", "Main UCHHALKAR gira!"], "father groaning on the floor, stunned"),
                ("beta", "Rahul", "करंट वाले को छुओगे, तो करंट आप में भी दौड़ेगा! कोई नहीं छुएगा!", ["Current wale ko CHHUOGE,", "to current AAP mein bhi daudega!", "KOI nahi chhuega!"], "teenager shouting, firm, scared")]),
    # 6 - Rahul goes for the DB box by the door
    dict(kind="story", layers=[("bg", "c-utility"), STUCK, *ZAP,
                               ("actor", "beta", 1272, 344, 0.6, "worried", (1, -0.3), {"back": True, "pose": "stop"}),
                               ("actor", "beti", 1700, 572, 0.42, "shock", (-1, 0.1), {"pose": "cheeks"})],
         shake=(4, None), cam=(1.0, 1.3, 0.66, 0.38), chips=[("DARWAAZE KE PAAS · MAIN SWITCH", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बिजली का मेन स्विच! दरवाज़े के पास वाला डिब्बा, लाल वाला नीचे!", ["Bijli ka MAIN SWITCH!", "DARWAAZE ke paas wala dibba,", "LAAL wala neeche!"], "teenager, breathless, yanking the box open")]),
    # 7 - close-up: MAIN goes down
    dict(kind="story", layers=[("bg", "c-utility:blur"), ("prop", "c-mcb", 960, 560, 1.5, {"ext": (0.0, 1.0)})],
         cam=(1.0, 1.12, 0.5, 0.5), chips=[("MAIN SWITCH: OFF", RED, "white", 1.0)], fx=[("thud", 1.6)],
         lines=[("beta", "Rahul", "मेन... बंद! बिजली कट गई!", ["MAIN... BAND!", "Bijli KAT gayi!"], "teenager, shouting as he flicks it down")]),
    # 8 - power off: Mummy on the floor, breathing
    dict(kind="story", layers=[("bg", "c-utility-night"),
                               ("actor", "mummy", 820, 880, 0.55, "pain", (1, -0.2), {"rot": 82}),
                               ("actor", "beta", 1360, 497, 0.53, "worried", (-1, 0.5), {"pose": "open"}),
                               ("actor", "papa", 1620, 457, 0.58, "pain", (-1, 0.3), {"pose": "clutch"})],
         tint=(0, 0, 0, 0.25), cam=(1.08, 1.0, 0.45, 0.6), chips=[("BIJLI BAND · AB CHHU SAKTE HAIN", "white", "#111", 0)],
         lines=[("beta", "Rahul", "मम्मी! आवाज़ सुन रही हो? आँखें खोलो!", ["MUMMY! Awaaz sun rahi ho?", "AANKHEIN kholo!"], "teenager kneeling, frightened"),
                ("mummy", "Mummy", "हाँ... उँगलियाँ जल रही हैं... दिल ज़ोर से धड़क रहा है।", ["Haan... UNGLIYAAN jal rahi hain...", "DIL zor se dhadak raha hai."], "mother, weak, dazed"),
                ("beta", "Rahul", "साँस चल रही है। न चलती, तो सीपीआर करते। गुड़िया, एक सौ आठ लगाओ!", ["SAANS chal rahi hai.", "Na chalti, to CPR karte.", "Gudiya, 108 lagao!"], "teenager, steadier, taking charge")]),
    # 9 - light beat: Gudiya's very thorough 108 call
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 760, 650, 0.42, "worried", (1, 0.1), {"pose": "phone"}),
                               ("actor", "papa", 1240, 540, 0.55, "pain", (-1, 0.2), {"pose": "clutch"})],
         cam=(1.0, 1.1, 0.45, 0.55), chips=[("108 · AMBULANCE", RED, "white", 0)], fx=[("phone_ring", 0.0, -8)],
         lines=[("beti", "Gudiya", "हेलो, एक सौ आठ? मम्मी को स्विचबोर्ड से करंट लगा। साँस चल रही है। फ़्लैट पाँच सौ चार, गुलमोहर सोसाइटी।", ["Hello, 108? Mummy ko SWITCHBOARD se current laga.", "SAANS chal rahi hai.", "Flat 504, GULMOHAR Society."], "little girl on the phone, trying to sound grown up"),
                ("beti", "Gudiya", "और हाँ, पापा को भी लगा। वो रो नहीं रहे, बस अजीब शक्ल बना रहे हैं।", ["Aur haan, PAPA ko bhi laga.", "Wo RO nahi rahe,", "bas AJEEB shakl bana rahe hain."], "little girl, serious, unaware it is funny"),
                ("papa", "Papa", "गुड़िया! ये बताना ज़रूरी था?", ["GUDIYA!", "Ye batana ZAROORI tha?"], "father, embarrassed, wincing")]),
    # 10 - hospital: small burn outside, the doctor checks the heart
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "mummy", 1480, 290, 0.45, "sad", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1080, 520, 0.56, "worried", (1, 0.1), {"pose": "open"}),
                               ("actor", "papa", 700, 520, 0.56, "sad", (1, 0.1), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("HOSPITAL · ECG", "white", "#111", 0)], fx=[("phone_ring", 0.0, -20)],
         lines=[("doctor", "Doctor", "बाहर से जला छोटा दिखता है, पर करंट अंदर से गुज़रता है। इसलिए ईसीजी किया, दिल ठीक है।", ["Bahar se jala CHHOTA dikhta hai,", "par current ANDAR se guzarta hai.", "ECG kiya, DIL theek hai."], "doctor, calm, clear"),
                ("doctor", "Doctor", "और आपने उनका हाथ पकड़ा? आप भी चिपक सकते थे। पहले बिजली बंद, फिर छूना।", ["Aur aapne unka HAATH pakda?", "Aap bhi CHIPAK sakte the.", "Pehle BIJLI band, phir chhoona."], "doctor, kind but firm, to the father"),
                ("papa", "Papa", "जी... घबराहट में दिमाग़ ने काम ही नहीं किया।", ["Ji... GHABRAAHAT mein", "dimaag ne KAAM hi nahi kiya."], "father, ashamed, quiet")]),
    # 11 - next day: the electrician offers a cheap fix
    dict(kind="story", layers=[("bg", "c-utility"),
                               ("actor", "driver", 1010, 437, 0.6, "happy", (1, -0.2), {"pose": "point", "dir": 1}),
                               ("actor", "papa", 1440, 437, 0.6, "happy", (-1, 0.1), {"pose": "open"}),
                               ("actor", "beta", 1720, 455, 0.58, "worried", (-1, 0.1))],
         cam=(1.0, 1.08, 0.6, 0.45), chips=[("AGLE DIN · ELECTRICIAN", "white", "#111", 0)],
         lines=[("driver", "Electrician", "भैया, टेप लपेट देता हूँ, सौ रुपये में काम चल जाएगा।", ["Bhaiya, TAPE lapet deta hoon,", "SAU rupaye mein kaam chal jaayega."], "electrician, casual, chewing paan"),
                ("papa", "Papa", "हाँ, टेप ही लगा दो। नया बोर्ड कौन लगवाए अभी।", ["Haan, TAPE hi laga do.", "Naya BOARD kaun lagwaaye abhi."], "father, cost-conscious, hurried")]),
    dict(kind="choice", hold=2.6, a=("TAPE KA JUGAAD", "sasta, aaj hi"), b=("NAYA BOARD + RCCB", "deewar sukhao, sahi wiring"),
         lines=[("narr", "", "आप क्या करवाते? सौ रुपये का टेप... या नया बोर्ड और आरसीसीबी?",
                 ["Aap kya karwaate?", "Sau rupaye ka TAPE...", "ya NAYA board aur RCCB?"], ASK)]),
    # 13 - reveal: the damp wall would make the tape useless; the RCCB test trips in an instant
    dict(kind="story", layers=[("bg", "c-utility:blur"), ("prop", "c-mcb", 960, 560, 1.5, {"rccb": True, "ext": (0.0, 1.0)})],
         cam=(1.0, 1.1, 0.5, 0.5), chips=[("RCCB · TEST BUTTON DABAO", YEL, "#111", 0.5)], fx=[("thud", 2.2)],
         lines=[("beta", "Rahul", "पापा, दीवार में सीलन है। टेप गीला होते ही करंट फिर बाहर आएगा।", ["Papa, deewar mein SEELAN hai.", "TAPE geela hote hi", "current PHIR bahar aayega."], "teenager, firm, pointing at the damp patch"),
                ("driver", "Electrician", "बेटा सही बोल रहा। ये आरसीसीबी है, करंट ज़रा भी लीक हुआ तो पलक झपकते बिजली काट देगा।", ["Beta SAHI bol raha.", "Ye RCCB hai: current zara bhi LEAK hua,", "to PALAK jhapakte bijli kaat dega."], "electrician, convinced, pressing the test button"),
                ("driver", "Electrician", "महीने में एक बार ये टी बटन दबाकर जाँचना।", ["Mahine mein ek baar", "ye T BUTTON dabaakar jaanchna."], "electrician, matter-of-fact")]),
    # 14 - warm close
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 900, 540, 0.55, "relief", (1, 0.1), {"pose": "open"}),
                               ("actor", "beti", 680, 650, 0.42, "happy", (1, 0.1)),
                               ("actor", "papa", 1160, 540, 0.55, "sad", (-1, 0.1), {"pose": "clasp"}),
                               ("actor", "beta", 1420, 548, 0.54, "happy", (-1, 0.1), {"pose": "gesture"})],
         cam=(1.04, 1.0, 0.5, 0.5), chips=[("SAB SALAAMAT", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "आज से गीले हाथ से कोई स्विच नहीं। पक्का वादा।", ["Aaj se GEELE haath se", "koi SWITCH nahi. Pakka vaada."], "mother, warm, hand bandaged"),
                ("papa", "Papa", "और मैं करंट लगे इंसान को कभी हाथ से नहीं खींचूँगा।", ["Aur main current lage insaan ko", "kabhi HAATH se nahi kheenchunga."], "father, sincere"),
                ("beta", "Rahul", "और पापा का टेप वाला जुगाड़ भी हमेशा के लिए बंद!", ["Aur Papa ka TAPE wala jugaad", "bhi HAMESHA ke liye band!"], "teenager teasing, everyone laughs")]),
    dict(kind="steps", steps_title="KARANT LAGE TO: YAAD RAKHO",
         steps=["GEELE HAATH SE SWITCH NAHI", "KARANT WALE KO CHHOONA NAHI", "PEHLE MAIN / MCB BAND YA PLUG", "WARNA SOOKHI JAGAH + SOOKHI LAKDI",
                "SAANS DEKHO · NAHI? CPR (SEEKHA HO)", "108 · THEEK LAGE TAB BHI DOCTOR", "TOOTA BOARD BADLO · TAPE NAHI", "RCCB / ELCB LAGWAO"],
         lines=[("narr", "", "गीले हाथ से कभी स्विच मत छुओ। किसी को करंट लगे, तो उसे छूना नहीं। पहले मेन स्विच या एमसीबी बंद करो, या प्लग निकालो। बिजली बंद न हो सके, तो किसी सूखी जगह पर खड़े होकर सूखी लकड़ी या प्लास्टिक से उसे अलग करो। फिर साँस देखो; साँस न चले और आपने सीखा हो, तो सीपीआर। एक सौ आठ बुलाओ, और ठीक लगे तब भी डॉक्टर को दिखाओ। टूटा बोर्ड टेप से नहीं, बदलकर ठीक करो, और घर में आरसीसीबी लगवाओ।",
                 ["Geele haath se SWITCH nahi.", "Karant wale ko CHHOONA nahi.", "Pehle MAIN / MCB band, ya plug.", "Warna SOOKHI jagah, sookhi LAKDI.",
                  "SAANS dekho. Nahi? CPR, agar seekha ho.", "108. Theek lage tab bhi DOCTOR.", "Toota board BADLO, tape nahi.", "RCCB lagwao."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "beti", 620, 650, 0.42, "happy", (1, 0.1)),
                               ("actor", "mummy", 840, 540, 0.55, "happy", (1, 0.1)),
                               ("actor", "papa", 1080, 540, 0.55, "happy", (-1, 0.1), {"pose": "open"}),
                               ("actor", "beta", 1320, 548, 0.54, "happy", (-1, 0.1), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAP KHEENCHTE YA MAIN OFF?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपको पता है आपके घर का मेन स्विच कहाँ है? कमेंट में बताओ, और ये वीडियो पूरे परिवार को दिखाओ।",
                 ["Aapko pata hai ghar ka MAIN SWITCH kahaan hai?", "COMMENT mein batao, aur ye video PARIVAR ko dikhao."], None)]),
], seo=dict(
    title="Geele Haath, Toota Switchboard: Mummy Ko Karant! Haath Pakdoge? 😱⚡ | Raat Ki Kahaani",
    description=("सुबह कपड़े धोते हुए मम्मी ने गीले हाथ से टूटे स्विचबोर्ड को छुआ, और हाथ चिपक गया! "
                 "पापा दौड़े, 'मेरा हाथ पकड़ो, मैं खींचता हूँ!' आप क्या करते?\n\n"
                 "✅ करंट लगे तो:\n"
                 "1. गीले हाथ से कभी स्विच मत छुओ\n"
                 "2. करंट लगे इंसान को छूना नहीं, करंट आप में भी आएगा\n"
                 "3. पहले मेन स्विच / एमसीबी बंद करो, या प्लग निकालो\n"
                 "4. बिजली बंद न हो सके: सूखी जगह (रबर मैट, लकड़ी का पटरा) पर खड़े होकर सूखी लकड़ी/प्लास्टिक से अलग करो\n"
                 "5. साँस देखो; साँस नहीं और आपने सीखा है, तो सीपीआर\n"
                 "6. 108 बुलाओ; ठीक लगे तब भी डॉक्टर को दिखाओ (अंदर की चोट, दिल की धड़कन)\n"
                 "7. टूटा/जला बोर्ड टेप से नहीं, बदलवाओ; सीलन वाली दीवार ठीक करवाओ\n"
                 "8. घर में आरसीसीबी / ईएलसीबी (30mA) लगवाओ और महीने में टेस्ट बटन दबाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #electricshock #rccb #2danimation"),
    tags=["switchboard shock rescue", "raat ki kahani", "hindi animated story", "rccb elcb", "geele haath switch",
          "karant lage to kya kare", "toota switchboard", "home electrical safety", "suspense story hindi", "moral story hindi"]))

STORY = GEELE_HAATH
