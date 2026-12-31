"""RK-85  The train starts while Papa is buying water; he runs to jump in (storyboard: storyboards/rk85_chalti_train.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# wide platform shot: train at scale 0.85 from x=-300; coach S4's doors are centred at x=776 and x=1601, sill y=726
TX, TS, TBY = -300, 0.85, 760


def train(move=None, part="all", x=TX):
    o = {"part": part}
    if move:
        o["move"] = move
    return ("prop", "j-train", x, TBY, TS, o)


def in_door(style, mood, door_x, look=(1, 0.2), opts=None, move=None):
    o = dict(opts or {})
    if move:
        o["move"] = move
    return ("actor", style, door_x, 491, 0.26, mood, look, o)


STORY = dict(slug="rk85_chalti_train", thumb=dict(scene=3, face=("papa", "shock", 1660, 600, 1.0),
                                                  text=[("TRAIN CHAL PADI!", "white", 130), ("DAUD KE CHADHOGE?", RED, 120)]),
             scenes=[
    # 1 - hook: Papa steps off for water; the signal is already green
    dict(kind="story", layers=[("bg", "j-platform"), train(),
                               in_door("mummy", "worried", 1601, (-1, 0.2)),
                               train(part="front"),
                               ("actor", "papa", 1300, 548, 0.5, "happy", (1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.08, 0.62, 0.55), chips=[("DOPAHAR 2:40 · CHANDANPUR JN.", "white", "#111", 0)],
         title=[("STATION PE 2 MINUTE", "white", 110), ("...AUR TRAIN CHAL PADI", YEL, 96)],
         lines=[("papa", "Papa", "पानी की बोतल ले आता हूँ। यहाँ ट्रेन दस मिनट रुकती है।", ["PAANI ki bottle le aata hoon.", "Yahan train DAS MINUTE rukti hai."], "father, relaxed, stepping onto the platform"),
                ("mummy", "Mummy", "जल्दी आना! सिग्नल हरा दिख रहा है...", ["JALDI aana!", "SIGNAL hara dikh raha hai..."], "mother at the train door, uneasy")]),
    # 2 - at the stall: change, and then the horn
    dict(kind="story", layers=[("bg", "j-platform:blur"),
                               ("actor", "kaka", 1300, 470, 0.95, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 680, 470, 0.95, "shock", (1, 0.2), {"pose": "cheeks"})],
         cam=(1.0, 1.1, 0.4, 0.45), fx=[("horn", 1.2)],
         lines=[("kaka", "Chaiwala", "दो बोतल, ठंडी वाली। पर छुट्टा दो ना साहब, पाँच सौ का नोट?", ["Do bottle, THANDI wali.", "Par CHHUTTA do na saab,", "PAANCH SAU ka note?"], "old vendor, grumbling"),
                ("papa", "Papa", "अरे! ये तो हमारी ट्रेन का हॉर्न है! ट्रेन चल पड़ी!", ["ARRE! Ye to hamari train ka HORN hai!", "Train CHAL padi!"], "father, panicking, spinning round")]),
    # 3 - Papa runs alongside; Rahul leans out of the door
    dict(kind="story", layers=[("bg", "j-platform"), train(move=(300, 0, 0.0, 1.0)),
                               in_door("beta", "shock", 776, (-1, 0.2), {"pose": "point", "dir": -1}, move=(300, 0, 0.0, 1.0)),
                               in_door("mummy", "shock", 1601, (-1, 0.2), {"pose": "cheeks"}, move=(300, 0, 0.0, 1.0)),
                               train(move=(300, 0, 0.0, 1.0), part="front"),
                               ("actor", "papa", 260, 548, 0.5, "shock", (1, 0.2), {"move": (380, 0, 0.0, 1.0), "walk": True})],
         cam=(1.0, 1.06, 0.45, 0.55), shake=(5, None), red=True, fx=[("horn", 0.1)],
         chips=[("TRAIN CHAL PADI · PAPA PLATFORM PE", RED, "white", 0)],
         lines=[("beta", "Rahul", "पापा, भागो! हाथ पकड़ो, मैं खींच लूँगा!", ["Papa, BHAAGO!", "HAATH pakdo, main khinch loonga!"], "teenager shouting from the train door"),
                ("mummy", "Mummy", "नहीं! चलती ट्रेन में मत चढ़ना!", ["NAHI! CHALTI train mein mat chadhna!"], "mother screaming")]),
    dict(kind="choice", hold=2.8, a=("DAUD KE CHADH JAO", "Rahul haath pakad lega"), b=("RUK JAO", "agle station pe milenge"),
         lines=[("narr", "", "आप पापा की जगह होते तो? दौड़कर चलती ट्रेन में चढ़ते... या रुककर अगले स्टेशन की सोचते?",
                 ["Aap Papa ki jagah hote to?", "DAUD ke chalti train mein chadhte...", "ya RUK ke agle station ki sochte?"], ASK)]),
    # 5 - the RPF constable holds him back at the yellow line
    dict(kind="story", layers=[("bg", "j-platform"), train(move=(1400, 0, 0.0, 1.0), x=TX + 400),
                               ("actor", "police", 980, 548, 0.5, "angry", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 760, 548, 0.5, "shock", (1, 0.2), {"pose": "open"})],
         cam=(1.04, 1.12, 0.45, 0.6), chips=[("RPF · PEELI LINE KE PEECHE", YEL, "#111", 0)],
         lines=[("police", "RPF Jawan", "रुको! चलती ट्रेन में चढ़ोगे तो सीधे पटरी और प्लेटफ़ॉर्म के बीच!", ["RUKO! Chalti train mein chadhoge", "to seedhe PATRI aur platform ke BEECH!"], "railway constable, sharp, grabbing his arm"),
                ("papa", "Papa", "पर मेरा परिवार अंदर है!", ["Par mera PARIVAAR andar hai!"], "father, desperate")]),
    # 6 - reveal: the gap he would have slipped into
    dict(kind="story", layers=[("bg", "j-platform"), train(move=(250, 0, 0.0, 1.0)),
                               ("actor", "police", 1250, 548, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         red=True, cam=(1.3, 1.45, 0.4, 0.72), shake=(3, None),
         chips=[("YAHI GAP · PAIR FISLA TO PATRI PE", RED, "white", 0.2)],
         lines=[("police", "RPF Jawan", "ये पायदान और प्लेटफ़ॉर्म के बीच का गैप देखो। हर साल लोग इसी में गिरते हैं।", ["Ye PAAYDAAN aur platform ke beech ka GAP dekho.", "Har saal log ISI mein girte hain."], "constable, grim"),
                ("police", "RPF Jawan", "ट्रेन छूटे तो छूटे, अगली मिल जाएगी। जान नहीं मिलती।", ["Train CHHOOTE to chhoote, agli mil jaayegi.", "JAAN nahi milti."], "constable, softer")]),
    # 7 - inside the coach: Rahul goes for the chain
    dict(kind="story", layers=[("bg", "j-coach"),
                               ("actor", "beti", 420, 560, 0.42, "sad", (1, 0.2), {"sit": "chair", "tear": True}),
                               ("actor", "mummy", 1500, 520, 0.5, "worried", (-1, 0.2), {"pose": "phone", "sit": "chair"}),
                               ("actor", "beta", 900, 470, 0.5, "angry", (1, -0.3), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.08, 0.5, 0.35), shake=(2, None), chips=[("COACH S4 · TRAIN RAFTAAR MEIN", "white", "#111", 0)],
         lines=[("beta", "Rahul", "चेन खींचो! पापा पीछे रह गए!", ["CHAIN kheencho!", "Papa PEECHE reh gaye!"], "teenager, frantic, reaching up"),
                ("beti", "Gudiya", "पापा... पापा को ट्रेन छोड़ गई!", ["Papa...", "Papa ko TRAIN chhod gayi!"], "little girl crying")]),
    dict(kind="choice", hold=2.8, a=("CHAIN KHEENCHO", "Papa peeche reh gaye"), b=("PAPA KO PHONE + TTE", "agle station pe milo"),
         lines=[("narr", "", "आप क्या करते? चेन खींचते... या पापा को फ़ोन करके टी टी ई को बताते?",
                 ["Aap kya karte?", "CHAIN kheenchte...", "ya Papa ko PHONE karke TTE ko bataate?"], ASK)]),
    # 9 - Mummy phones; the TTE confirms
    dict(kind="story", layers=[("bg", "j-coach"),
                               ("actor", "mummy", 760, 470, 0.52, "relief", (1, 0.2), {"pose": "phone"}),
                               ("actor", "driver", 1240, 470, 0.52, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1000, 500, 0.48, "worried", (1, 0.2))],
         cam=(1.06, 1.0, 0.55, 0.45), chips=[("TTE SAHAB", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "पापा ठीक हैं, प्लेटफ़ॉर्म पर हैं। चेन मत छूना, राहुल।", ["Papa THEEK hain, platform pe hain.", "CHAIN mat chhoona, Rahul."], "mother, relieved, firm"),
                ("driver", "TTE", "सही किया। चेन सिर्फ़ असली इमरजेंसी में: कोई गिरे, आग लगे, तबियत बिगड़े। बिना वजह खींचना जुर्म है।", ["SAHI kiya. Chain sirf ASLI emergency mein:", "koi GIRE, AAG lage, tabiyat bigde.", "Bina wajah kheenchna JURM hai."], "ticket examiner, calm, experienced"),
                ("driver", "TTE", "अगला स्टेशन रामगढ़, बीस मिनट। वहीं उतरकर स्टेशन मास्टर के पास रुकिए।", ["Agla station RAMGARH, bees minute.", "Wahin utar ke STATION MASTER ke paas rukiye."], "ticket examiner, kind")]),
    # 10 - Papa on the platform calls 139
    dict(kind="story", layers=[("bg", "j-platform"),
                               ("actor", "papa", 760, 548, 0.5, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "teacher", 1040, 548, 0.5, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.08, 0.5, 0.6), chips=[("139 · RAIL MADAD", YEL, "#111", 0)],
         lines=[("papa", "Papa", "हैलो, एक तीन नौ? मेरी ट्रेन एक दो नौ पाँच एक छूट गई, परिवार अंदर है, अगले स्टेशन रामगढ़ पर उतरेगा।", ["Hello, 139? Train 12951 CHHOOT gayi,", "PARIVAAR andar hai,", "RAMGARH pe utrega."], "father on the phone, calmer now"),
                ("teacher", "Station Master", "घबराइए मत। पंद्रह मिनट में पैसेंजर है, रामगढ़ रुकती है। मैं वहाँ के स्टेशन मास्टर को ख़बर कर देता हूँ।", ["GHABRAIYE mat. Pandrah minute mein PASSENGER hai,", "Ramgarh rukti hai.", "Wahan ke STATION MASTER ko khabar kar deta hoon."], "station master, reassuring")]),
    # 11 - light beat in the coach
    dict(kind="story", layers=[("bg", "j-coach:blur"), ("actor", "beti", 700, 520, 0.95, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1240, 470, 1.0, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.06, 0.5, 0.45),
         lines=[("beti", "Gudiya", "पापा के पास पानी है, और हमारे पास पापा नहीं!", ["Papa ke paas PAANI hai,", "aur hamare paas PAPA nahi!"], "little girl, sulking"),
                ("beta", "Rahul", "और पापा के पास टिकट भी नहीं, सब मम्मी के बैग में! अब देखो वो कैसे आते हैं।", ["Aur Papa ke paas TICKET bhi nahi,", "sab Mummy ke BAG mein!"], "teenager, half laughing")]),
    # 12 - Ramgarh: the train is still rolling, a passenger jumps
    dict(kind="story", layers=[("bg", "j-ramgarh-night"), train(move=(260, 0, 0.0, 1.0)),
                               in_door("beta", "worried", 1601, (-1, 0.2), {"pose": "point", "dir": -1}, move=(260, 0, 0.0, 1.0)),
                               train(move=(260, 0, 0.0, 1.0), part="front"),
                               ("actor", "dost", 900, 548, 0.5, "happy", (1, 0.2), {"move": (260, 0, 0.0, 0.8), "walk": True, "rot": -12})],
         tint=NIGHT, cam=(1.0, 1.08, 0.6, 0.55), chips=[("RAMGARH · TRAIN ABHI RUKI NAHI", RED, "white", 0)],
         lines=[("dost", "Yatri", "अरे पहुँच गए, कूद जाओ! चाय वाला निकल जाएगा!", ["Arre pahunch gaye, KOOD jaao!", "CHAI wala nikal jaayega!"], "careless young passenger, jumping off"),
                ("beta", "Rahul", "मैं भी उतरता हूँ, पापा को ढूँढना है!", ["Main bhi UTARTA hoon,", "Papa ko DHOONDHNA hai!"], "teenager, impatient")]),
    dict(kind="choice", hold=2.8, a=("CHALTI MEIN UTRO", "waqt bachega"), b=("PURI TARAH RUKNE DO", "phir utro"),
         lines=[("narr", "", "आप क्या करते? धीमी होती ट्रेन से उतर जाते... या पूरी तरह रुकने देते?",
                 ["Aap kya karte?", "DHEEMI hoti train se utar jaate...", "ya PURI tarah rukne dete?"], ASK)]),
    # 14 - reveal: the passenger who jumped is on the ground
    dict(kind="story", layers=[("bg", "j-ramgarh-night"), train(x=TX + 260),
                               ("actor", "dost", 700, 830, 0.5, "pain", (1, 0.2), {"rot": 70, "still": True}),
                               ("actor", "police", 1000, 548, 0.5, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "mummy", 1400, 548, 0.5, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1600, 548, 0.5, "shock", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.1, 0.4, 0.62), shake=(5, 1.0), fx=[("thud", 0.1)],
         chips=[("RUKNE SE PEHLE KOODA · GIRA", RED, "white", 0)],
         lines=[("police", "RPF Jawan", "रुकने से पहले कूदे, और गिर गए! शुक्र करो प्लेटफ़ॉर्म पर गिरे, पटरी पर नहीं।", ["Rukne se PEHLE koode, aur gir gaye!", "Shukr karo PLATFORM pe gire,", "PATRI pe nahi."], "constable, scolding, helping him"),
                ("beta", "Rahul", "मैं भी कूदने वाला था...", ["Main bhi KOODNE wala tha..."], "teenager, shaken, quiet")]),
    # 15 - reunion: Papa comes off the passenger train, bottle in hand
    dict(kind="story", layers=[("bg", "j-ramgarh-night"),
                               ("actor", "papa", 1240, 548, 0.5, "relief", (-1, 0.2), {"pose": "open", "move": (-160, 0, 0.0, 0.5), "walk": True}),
                               ("prop", "bottle", 1150, 860, 0.8, {"move": (-160, 0, 0.0, 0.5)}),
                               ("actor", "beti", 860, 610, 0.42, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 640, 548, 0.5, "relief", (1, 0.2)),
                               ("actor", "beta", 440, 548, 0.5, "happy", (1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.0, 0.55, 0.55), chips=[("RAMGARH · 45 MINUTE BAAD", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पापा आ गए!", ["PAPA aa gaye!"], "little girl, overjoyed, running"),
                ("papa", "Papa", "पानी लाया था... ठंडा था, अब गरम हो गया।", ["PAANI laaya tha...", "THANDA tha, ab GARAM ho gaya."], "father, sheepish, laughing")]),
    # 16 - emotional close
    dict(kind="story", layers=[("bg", "j-ramgarh-night:blur"), ("actor", "papa", 720, 470, 1.0, "sad", (1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "mummy", 1240, 470, 1.0, "relief", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.05, 0.5, 0.45),
         lines=[("papa", "Papa", "एक बोतल के लिए मैं जान दाँव पर लगा रहा था।", ["Ek BOTTLE ke liye", "main JAAN daav pe laga raha tha."], "father, emotional, quiet"),
                ("mummy", "Mummy", "ट्रेन फिर मिल जाती। आप नहीं मिलते।", ["TRAIN phir mil jaati.", "AAP nahi milte."], "mother, soft, holding his hand")]),
    dict(kind="steps", steps_title="TRAIN MEIN: YAAD RAKHO",
         steps=["CHALTI TRAIN MEIN MAT CHADHO", "CHALTI TRAIN SE MAT UTRO", "PEELI LINE KE PEECHE RAHO", "DARWAZE PE LATAKNA NAHI",
                "TRAIN CHHOOTI? AGLA STATION", "PARIVAAR AGLE STATION UTRE, RUKE", "MADAD: 139 · TTE · RPF", "CHAIN SIRF ASLI EMERGENCY"],
         lines=[("narr", "", "चलती ट्रेन में कभी मत चढ़ो, और चलती ट्रेन से कभी मत उतरो, चाहे वो कितनी भी धीमी लगे। प्लेटफ़ॉर्म पर पीली लाइन के पीछे रहो, और दरवाज़े पर लटककर सफ़र मत करो। ट्रेन छूट जाए तो छूटने दो: परिवार अगले स्टेशन पर उतरे और स्टेशन मास्टर के पास रुके, और आप अगली ट्रेन से पहुँचो। मदद के लिए रेल मदद एक तीन नौ, टी टी ई या आर पी एफ़। और चेन सिर्फ़ असली इमरजेंसी में।",
                 ["Chalti train mein mat CHADHO.", "Chalti train se mat UTRO.", "PEELI line ke peeche raho.", "Darwaze pe LATAKNA nahi.",
                  "Train chhooti? AGLA station.", "Parivaar agle station UTRE, RUKE.", "Madad: 139, TTE, RPF.", "CHAIN sirf asli emergency."], None)]),
    dict(kind="outro", layers=[("bg", "j-ramgarh-night"),
                               ("actor", "teacher", 360, 548, 0.5, "happy", (1, 0.2)),
                               ("actor", "papa", 600, 548, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 830, 548, 0.5, "happy", (1, 0.2)),
                               ("actor", "beta", 1060, 548, 0.5, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1260, 610, 0.42, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKI TRAIN KABHI CHHOOTI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या कभी आपकी ट्रेन छूटी है? आपने क्या किया? कमेंट में बताओ, और ये वीडियो सफ़र पर जाने वालों को भेजो।",
                 ["Kya kabhi aapki TRAIN chhooti hai?", "COMMENT mein batao, SAFAR wale doston ko bhejo."], None)]),
], seo=dict(
    title="Train Chal Padi, Papa Platform Pe! Daud Ke Chadhoge? 😱🚆 | Raat Ki Kahaani",
    description=("स्टेशन पर पापा पानी लेने उतरे, और ट्रेन चल पड़ी। राहुल दरवाज़े से हाथ बढ़ा रहा है: 'भागो पापा, पकड़ लूँगा!' "
                 "आप क्या करते?\n\n"
                 "✅ रेल सफ़र में सुरक्षा:\n"
                 "1. चलती ट्रेन में कभी मत चढ़ो\n"
                 "2. चलती ट्रेन से कभी मत उतरो, धीमी हो तब भी नहीं\n"
                 "3. प्लेटफ़ॉर्म पर पीली लाइन के पीछे रहो\n"
                 "4. दरवाज़े पर लटककर / फ़ुटबोर्ड पर सफ़र मत करो\n"
                 "5. ट्रेन छूट जाए: अगली ट्रेन से अगले स्टेशन पहुँचो\n"
                 "6. परिवार अगले स्टेशन पर उतरे और स्टेशन मास्टर के पास रुके\n"
                 "7. मदद: रेल मदद 139, TTE या RPF\n"
                 "8. अलार्म चेन सिर्फ़ असली इमरजेंसी में; बिना वजह खींचना अपराध\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #railsafety #train #2danimation"),
    tags=["moving train safety", "missed train what to do", "139 rail madad", "alarm chain pulling", "raat ki kahani",
          "hindi animated story", "platform yellow line", "safety tips hindi", "suspense story hindi", "moral story hindi"]))
