"""RK-82  Diwali cleaning: Papa on a stool on the bed to clean the fan (storyboard: storyboards/rk82_palang_pe_stool.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def room(*items, night=False):
    """j-bedroom with the ceiling fan above the bed; items in draw order."""
    return [("bg", "j-bedroom-night" if night else "j-bedroom"), ("prop", "j-fan", 990, 0, 1.0, {"speed": 0.0}), *items]


def fan(speed):
    return ("prop", "j-fan", 990, 0, 1.0, {"speed": speed})


STOOL_ON_BED = ("prop", "stool", 990, 772, 1.05, {})
PAPA_ON_STOOL = ("actor", "papa", 990, 225, 0.46, "happy", (1, -0.6), {"pose": "point", "dir": 1})
SWITCH = ("prop", "j-switch", 520, 600, 0.5, {"on": False})

STORY = dict(slug="rk82_palang_pe_stool", thumb=dict(scene=1, face=("beti", "shock", 1660, 600, 1.0),
                                                     text=[("PALANG PE STOOL!", "white", 120), ("GIRENGE PAPA?", RED, 140)]),
             scenes=[
    # 1 - hook: Papa already up on a stool on the soft bed, and it wobbles
    dict(kind="story", layers=room(SWITCH, STOOL_ON_BED, PAPA_ON_STOOL,
                                   ("actor", "beti", 620, 560, 0.42, "worried", (1, -0.3), {"pose": "point", "dir": 1})),
         cam=(1.0, 1.08, 0.5, 0.35), shake=(2, None),
         chips=[("DOPAHAR 3:00 · DIWALI SE 2 DIN PEHLE", "white", "#111", 0)],
         title=[("DIWALI KI SAFAI", "white", 110), ("PALANG PE STOOL...", YEL, 100)],
         lines=[("beti", "Gudiya", "पापा, स्टूल हिल रहा है! गद्दा दब रहा है!", ["Papa, STOOL hil raha hai!", "GADDA dab raha hai!"], "little girl, nervous, pointing up"),
                ("papa", "Papa", "अरे कुछ नहीं होता। बस ये पंखा बचा है, फिर सफ़ाई ख़त्म!", ["Arre KUCHH nahi hota.", "Bas ye PANKHA bacha hai, phir safai KHATAM!"], "father on a stool, cheerful, stretching up")]),
    # 2 - close on the switchboard: Gudiya's hand is right there
    dict(kind="story", layers=[("bg", "j-bedroom:blur"), ("prop", "j-switch", 1180, 520, 1.6, {"on": False}),
                               ("actor", "beti", 620, 420, 1.0, "happy", (1, 0.1), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.12, 0.6, 0.5), chips=[("PANKHE KA SWITCH · GUDIYA KI PAHUNCH MEIN", RED, "white", 0.2)],
         lines=[("beti", "Gudiya", "पापा, पंखा थोड़ा चला दूँ? सारी धूल एक बार में उड़ जाएगी!", ["Papa, pankha THODA chala doon?", "Saari DHOOL ek baar mein ud jayegi!"], "little girl, helpful and innocent"),
                ("papa", "Papa", "नहीं नहीं नहीं! हाथ मत लगाना!", ["NAHI nahi nahi!", "HAATH mat lagana!"], "father shouting from above, alarmed")]),
    # 3 - Mummy and Rahul walk in on the circus
    dict(kind="story", layers=room(SWITCH, STOOL_ON_BED,
                                   ("actor", "papa", 990, 225, 0.46, "worried", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 300, 560, 0.48, "angry", (1, -0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "beta", 1560, 560, 0.48, "worried", (-1, -0.2))),
         cam=(1.04, 1.0, 0.5, 0.45),
         lines=[("mummy", "Mummy", "ये क्या सर्कस है? पलंग पर स्टूल, और ऊपर से अकेले!", ["Ye kya CIRCUS hai?", "PALANG pe stool, aur upar se AKELE!"], "mother, scolding, hands on hips"),
                ("papa", "Papa", "सीढ़ी शर्मा जी ले गए। दो मिनट का काम है।", ["SEEDHI Sharma ji le gaye.", "DO MINUTE ka kaam hai."], "father, brushing it off"),
                ("beta", "Rahul", "पापा, मेहता अंकल भी पिछले साल 'दो मिनट' में ही गिरे थे।", ["Papa, Mehta Uncle bhi pichhle saal", "'DO MINUTE' mein hi gire the."], "teenager, worried, half-joking")]),
    dict(kind="choice", hold=2.8, a=("CHADHE RAHO", "bas do minute ka kaam"), b=("NEECHE UTRO", "zameen pe seedhi lagao"),
         lines=[("narr", "", "आप पापा की जगह होते तो? दो मिनट के लिए पलंग पर स्टूल चलने देते... या नीचे उतरकर सीढ़ी लाते?",
                 ["Aap Papa ki jagah hote to?", "Do minute ke liye PALANG pe stool...", "ya NEECHE utar ke SEEDHI laate?"], ASK)]),
    # 5 - Rahul talks him down; the stool tips over the moment he steps off
    dict(kind="story", layers=room(SWITCH,
                                   ("prop", "j-stool-fallen", 1080, 1000, 1.25, {}),
                                   ("actor", "papa", 760, 540, 0.48, "shock", (1, 0.2), {"pose": "cheeks"}),
                                   ("actor", "beta", 560, 560, 0.48, "worried", (1, 0.1), {"pose": "stop"})),
         cam=(1.0, 1.14, 0.55, 0.65), shake=(10, 1.0), red=True, fx=[("thud", 0.9)],
         chips=[("STOOL PALANG SE GIRA", RED, "white", 0.9)],
         lines=[("beta", "Rahul", "पापा, पहले नीचे। गद्दा नरम है, स्टूल का एक पाया धँसा और आप सीधे फ़र्श पर।", ["Papa, pehle NEECHE.", "Gadda NARAM hai, stool ka ek paaya DHANSA", "aur aap seedhe FARSH pe."], "teenager, firm, holding Papa's hand"),
                ("papa", "Papa", "अरे बाप रे! मेरे उतरते ही स्टूल लुढ़क गया!", ["Arre BAAP re!", "Mere UTARTE hi stool ludhak gaya!"], "father, shocked, staring at the fallen stool")]),
    # 6 - why it was dangerous (close, low angle, the fan above)
    dict(kind="story", layers=[("bg", "j-bedroom:blur"), ("actor", "mummy", 700, 470, 1.05, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 1300, 470, 1.05, "sad", (-1, 0.2))],
         cam=(1.0, 1.06, 0.5, 0.45), angle="low",
         lines=[("mummy", "Mummy", "स्टूल पलंग पर, कुर्सी टेबल पर, ये सब जुगाड़ हैं। ऊपर का काम सिर्फ़ ज़मीन पर रखी मज़बूत सीढ़ी से।", ["Stool PALANG pe, kursi TABLE pe, sab JUGAAD hai.", "Upar ka kaam sirf ZAMEEN pe", "rakhi MAZBOOT seedhi se."], "mother, serious, calm"),
                ("papa", "Papa", "और नीचे कोई सीढ़ी पकड़े। ठीक है, शर्मा जी से सीढ़ी वापस लाता हूँ।", ["Aur neeche koi seedhi PAKDE.", "Theek hai, Sharma ji se seedhi WAAPAS laata hoon."], "father, giving in")]),
    # 7 - light beat at the neighbour's door
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "kaka", 1180, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 900, 600, 0.6, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("prop", "j-ladder", 1420, 1000, 0.85, {})],
         cam=(1.0, 1.08, 0.6, 0.55), chips=[("PADOSI SHARMA JI", "white", "#111", 0)],
         lines=[("kaka", "Sharma Ji", "सीढ़ी? ले जाओ भाई। पर पिछले साल वाली छतरी अभी तक नहीं लौटी!", ["SEEDHI? Le jao bhai.", "Par pichhle saal wali CHHATRI", "abhi tak NAHI lauti!"], "old neighbour, teasing, laughing"),
                ("papa", "Papa", "हा हा, छतरी भी लौटेगी, सीढ़ी भी। मिठाई के साथ!", ["Ha ha, CHHATRI bhi lautegi, SEEDHI bhi.", "MITHAI ke saath!"], "father laughing, embarrassed")]),
    # 8 - ladder set on the floor, Rahul holds it; grip slippers
    dict(kind="story", layers=room(SWITCH,
                                   ("prop", "j-ladder", 1270, 1000, 1.0, {}),
                                   ("actor", "papa", 1270, 150, 0.46, "happy", (-1, -0.5), {"pose": "point", "dir": -1}),
                                   ("actor", "beta", 1480, 560, 0.48, "happy", (-1, -0.3), {"pose": "clasp"})),
         cam=(1.0, 1.08, 0.62, 0.4),
         chips=[("SEEDHI ZAMEEN PE · KOI PAKDE · GRIP WALI CHAPPAL", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सीढ़ी ज़मीन पर, चारों पैर बराबर। मैं पकड़ा हूँ। और पापा, ये फिसलने वाली चप्पल नहीं, रबर वाली पहनो।", ["Seedhi ZAMEEN pe, chaaron pair BARABAR.", "Main PAKDA hoon.", "Aur chappal FISALNE wali nahi, RABAR wali."], "teenager, practical, steadying the ladder"),
                ("papa", "Papa", "अब लग रहा है कि ज़मीन पर हूँ, हवा में नहीं!", ["Ab lag raha hai ZAMEEN pe hoon,", "HAWA mein nahi!"], "father, relieved, joking")]),
    # 9 - Dadi walks in sweating, straight to the switch
    dict(kind="story", layers=room(("prop", "j-switch", 520, 600, 0.5, {"on": False}),
                                   ("prop", "j-ladder", 1270, 1000, 1.0, {}),
                                   ("actor", "papa", 1270, 150, 0.46, "happy", (-1, -0.5), {"pose": "point", "dir": -1}),
                                   ("actor", "dadi", 380, 560, 0.47, "pain", (1, 0.1), {"pose": "point", "dir": 1, "sweat": True})),
         cam=(1.0, 1.1, 0.3, 0.5), chips=[("DADI · SWITCH KI TARAF", RED, "white", 0.3)],
         lines=[("dadi", "Dadi", "उफ़्फ़ कितनी गर्मी है! कोई पंखा क्यों नहीं चलाता इस घर में?", ["Uff kitni GARMI hai!", "Koi PANKHA kyun nahi chalata is ghar mein?"], "grandmother, hot and grumpy, reaching for the switch")]),
    dict(kind="choice", hold=2.8, a=("PANKHA BAND HAI, BAS", "upar kaam chalu rakho"), b=("SABKO BATAO + MAIN BAND", "switch pe parchi, MCB off"),
         lines=[("narr", "", "पंखा तो बंद है... पर क्या इतना काफ़ी है? आप क्या करते?",
                 ["Pankha to BAND hai...", "par kya itna KAAFI hai?", "Aap kya karte?"], ASK)]),
    # 11 - Gudiya stops Dadi; what one flick would have done
    dict(kind="story", layers=room(("prop", "j-switch", 520, 600, 0.5, {"on": False}),
                                   ("prop", "j-ladder", 1270, 1000, 1.0, {}),
                                   ("actor", "papa", 1270, 150, 0.46, "shock", (-1, -0.5), {"pose": "cheeks"}),
                                   ("actor", "dadi", 380, 560, 0.47, "shock", (1, 0.1)),
                                   ("actor", "beti", 560, 600, 0.42, "worried", (-1, 0.1), {"pose": "stop", "move": (-40, 0, 0.0, 0.3), "walk": True})),
         cam=(1.0, 1.06, 0.45, 0.45), shake=(6, 1.0), red=True,
         chips=[("EK BATAN = HAATH PE GHOOMTE PANKH", RED, "white", 0.6)],
         lines=[("beti", "Gudiya", "दादी नहीं! पापा पंखे पर हैं! आप बटन दबातीं तो पंखुड़ियाँ सीधे पापा के हाथ पर!", ["Dadi NAHI! Papa PANKHE pe hain!", "Aap button dabaatin to", "PANKHUDIYAAN seedhe Papa ke haath pe!"], "little girl shouting, arms out"),
                ("dadi", "Dadi", "हे राम! मुझे किसी ने बताया ही नहीं!", ["Hey RAAM!", "Mujhe kisi ne BATAYA hi nahi!"], "grandmother, horrified")]),
    # 12 - the fix: tell everyone, note on the switch, fan circuit off at the MCB
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "beta", 760, 600, 0.6, "worried", (1, -0.2), {"pose": "point", "dir": 1}),
                               ("actor", "mummy", 1040, 600, 0.6, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.06, 1.0, 0.25, 0.5), chips=[("MCB BOX · PANKHE KI LINE OFF", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बंद स्विच काफ़ी नहीं। पंखे की लाइन का MCB भी बंद, और स्विच पर पर्ची: 'मत छूना, काम चालू'।", ["BAND switch kaafi nahi.", "Pankhe ki line ka MCB bhi band,", "aur switch pe PARCHI: 'mat chhoona'."], "teenager, flipping the MCB"),
                ("mummy", "Mummy", "और घर में सबको बोल दिया: पापा ऊपर हैं, कोई कुछ नहीं दबाएगा।", ["Aur ghar mein SABKO bol diya:", "Papa UPAR hain, koi kuchh nahi DABAYEGA."], "mother, firm")]),
    # 13 - thud from next door: Mehta uncle has fallen
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "table_open", 640, 900, 0.8, {"w": 420}),
                               ("actor", "kaka", 560, 830, 0.5, "pain", (1, 0.2), {"rot": 90, "still": True}),
                               ("prop", "j-stool-fallen", 940, 900, 1.3, {}),
                               ("actor", "dost", 1380, 600, 0.58, "shock", (-1, 0.2), {"pose": "cheeks"})],
         cam=(1.0, 1.12, 0.5, 0.7), shake=(8, 1.0), fx=[("crash", 0.1), ("thud", 0.4)],
         chips=[("BAGAL WALA FLAT · MEHTA UNCLE GIRE", RED, "white", 0)],
         lines=[("dost", "Bunty", "पापा! स्टूल टेबल पर रखा था... सब गिर गया! पापा, उठो!", ["PAPA! Stool TABLE pe rakha tha...", "sab GIR gaya! Papa, UTHO!"], "young man panicking"),
                ("kaka", "Mehta Uncle", "आह... गर्दन... कमर में बहुत दर्द है...", ["Aah... GARDAN...", "KAMAR mein bahut dard hai..."], "old man in pain, weak, on the floor")]),
    # 14 - Bunty wants to lift him onto the bed
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "kaka", 560, 830, 0.5, "pain", (1, 0.2), {"rot": 90, "still": True}),
                               ("prop", "j-stool-fallen", 940, 900, 1.3, {}),
                               ("actor", "dost", 1100, 600, 0.58, "worried", (-1, 0.3), {"pose": "open"}),
                               ("actor", "beta", 1420, 600, 0.58, "shock", (-1, 0.2), {"pose": "stop", "move": (-80, 0, 0.0, 0.4), "walk": True}),
                               ("actor", "papa", 1640, 600, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.06, 0.62, 0.6),
         lines=[("dost", "Bunty", "चलो, उठाकर बिस्तर पर लिटाते हैं। राहुल, पैर पकड़!", ["Chalo, UTHA ke bistar pe litaate hain.", "Rahul, PAIR pakad!"], "young man, desperate, bending to lift")]),
    dict(kind="choice", hold=2.8, a=("UTHA KE BED PE LITAO", "zameen pe kaise chhodein"), b=("HILAO MAT, 108", "gardan, kamar ka dard"),
         lines=[("narr", "", "आप क्या करते? अंकल को उठाकर बिस्तर पर लिटाते... या बिना हिलाए एक सौ आठ बुलाते?",
                 ["Aap kya karte?", "Uncle ko UTHA ke bistar pe...", "ya bina HILAAYE 108 bulaate?"], ASK)]),
    # 16 - Rahul stops the lift; why
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("actor", "beta", 760, 470, 1.05, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "dost", 1320, 480, 1.0, "sad", (-1, 0.2))],
         cam=(1.0, 1.08, 0.45, 0.45), chips=[("108", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "रुको! गर्दन या कमर में दर्द हो, चक्कर, उल्टी या बात उलझे, तो हिलाना नहीं। ग़लत उठाया तो चोट बढ़ सकती है।", ["RUKO! Gardan ya KAMAR mein dard,", "chakkar, ULTI ya baat uljhe, to HILAANA nahi.", "Galat uthaya to chot BADH sakti hai."], "teenager, urgent, calm"),
                ("papa", "Papa", "हैलो, एक सौ आठ? बुज़ुर्ग ऊँचाई से गिरे हैं, गर्दन और कमर में दर्द है। फ़्लैट पाँच सौ छह।", ["Hello, 108? Buzurg UNCHAAI se gire hain,", "GARDAN aur kamar mein dard hai.", "Flat 506."], "father on the phone, clear and fast")]),
    # 17 - paramedic confirms
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "kaka", 560, 830, 0.5, "sad", (1, 0.2), {"rot": 90, "still": True}),
                               ("prop", "j-blanket", 900, 890, 1.0, {}),
                               ("actor", "doctor", 1120, 600, 0.58, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 1380, 600, 0.58, "relief", (-1, 0.2)),
                               ("actor", "beta", 1600, 600, 0.58, "worried", (-1, 0.2))],
         cam=(1.04, 1.0, 0.55, 0.6), fx=[("siren", 0.0, -12)], chips=[("108 ENTRY · 12 MINUTE BAAD", "white", "#111", 0)],
         lines=[("doctor", "Paramedic", "शाबाश, किसी ने हिलाया नहीं, चादर से गर्म भी रखा। अब गर्दन का कॉलर और स्ट्रेचर लगाकर ले जाएँगे।", ["SHAABAASH, kisi ne hilaya nahi,", "CHAADAR se garam bhi rakha.", "Ab gardan ka COLLAR aur STRETCHER laga ke le jaayenge."], "paramedic, calm and kind"),
                ("dost", "Bunty", "मैं तो उठाने ही वाला था...", ["Main to UTHAANE hi wala tha..."], "young man, shaken, relieved")]),
    # 18 - evening: fan clean, diyas lit, Gudiya gets the last laugh
    dict(kind="story", layers=[("bg", "j-bedroom-night"), fan(2.5),
                               ("prop", "j-ladder", 1700, 1000, 0.9, {}),
                               ("actor", "papa", 760, 560, 0.48, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1000, 560, 0.48, "happy", (-1, 0.2)),
                               ("actor", "beti", 1220, 610, 0.42, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("glow", 1625, 545, 200, "#ffcf7a", 0.4, True)],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5), chips=[("SHAAM · PANKHA SAAF, SAB SALAAMAT", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "अब पंखा चलाऊँ, पापा? सब नीचे हैं ना?", ["Ab pankha CHALAAU, Papa?", "Sab NEECHE hain na?"], "little girl, cheeky"),
                ("papa", "Papa", "चला दो! और अगली दिवाली पर अपनी सीढ़ी ख़रीदेंगे, शर्मा जी की छतरी के साथ लौटाकर!", ["CHALA do! Agli Diwali apni SEEDHI khareedenge,", "Sharma ji ki CHHATRI lauta ke!"], "father laughing, warm"),
                ("mummy", "Mummy", "और जुगाड़ वाला स्टूल अब सिर्फ़ बैठने के लिए।", ["Aur JUGAAD wala stool", "ab sirf BAITHNE ke liye."], "mother, smiling, teasing")]),
    dict(kind="steps", steps_title="UNCHAAI KA KAAM: YAAD RAKHO",
         steps=["STOOL-PALANG / KURSI-TABLE NAHI", "MAZBOOT SEEDHI, ZAMEEN PE", "NEECHE KOI SEEDHI PAKDE", "GRIP WALI CHAPPAL",
                "SWITCH BAND + MCB BAND", "SABKO BATAO: UPAR KAAM CHALU", "GIRE? GARDAN/KAMAR DARD: HILAO MAT", "TURANT 108"],
         lines=[("narr", "", "ऊँचाई का काम कभी पलंग पर स्टूल या टेबल पर कुर्सी रखकर मत करो। ज़मीन पर रखी मज़बूत सीढ़ी लो, और नीचे कोई उसे पकड़े। पैरों में फिसलने वाली नहीं, ग्रिप वाली चप्पल। पंखे का स्विच बंद करो, उसकी लाइन का एम सी बी भी, और घर में सबको बता दो कि ऊपर काम चल रहा है। कोई गिर जाए और गर्दन या कमर में दर्द हो, चक्कर, उल्टी या उलझन हो, तो उसे हिलाओ मत, और तुरंत एक सौ आठ बुलाओ।",
                 ["Stool-PALANG, kursi-TABLE nahi.", "MAZBOOT seedhi, zameen pe.", "Neeche koi PAKDE.", "GRIP wali chappal.",
                  "Switch BAND, MCB bhi band.", "SABKO batao: upar kaam chalu.", "Gire? Gardan, kamar dard: HILAO mat.", "Turant 108."], None)]),
    dict(kind="outro", layers=[("bg", "j-bedroom-night"), fan(2.5),
                               ("actor", "dadi", 520, 560, 0.47, "happy", (1, 0.2)),
                               ("actor", "papa", 740, 560, 0.48, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 960, 560, 0.48, "happy", (1, 0.2)),
                               ("actor", "beta", 1180, 560, 0.48, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1380, 610, 0.42, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("AAPKE GHAR MEIN SEEDHI HAI?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में पंखा कौन साफ़ करता है, और किस पर चढ़कर? कमेंट में बताओ, और ये वीडियो उन्हें ज़रूर दिखाओ।",
                 ["Aapke ghar mein PANKHA kaun saaf karta hai,", "aur kis pe CHADH ke? COMMENT mein batao."], None)]),
], seo=dict(
    title="Diwali Ki Safai: Palang Pe Stool, Upar Pankha! Papa Girenge? 😱🪜 | Raat Ki Kahaani",
    description=("दिवाली से दो दिन पहले, पापा पलंग पर स्टूल रखकर अकेले पंखा साफ़ कर रहे हैं। स्टूल हिल रहा है, और पंखे का स्विच "
                 "गुड़िया की पहुँच में है। आप क्या करते?\n\n"
                 "✅ ऊँचाई पर काम करते समय:\n"
                 "1. पलंग पर स्टूल या टेबल पर कुर्सी कभी नहीं\n"
                 "2. ज़मीन पर रखी मज़बूत सीढ़ी, चारों पैर बराबर\n"
                 "3. नीचे कोई सीढ़ी पकड़े, अकेले मत चढ़ो\n"
                 "4. फिसलने वाली नहीं, ग्रिप वाली चप्पल\n"
                 "5. पंखे का स्विच बंद करो और उसकी लाइन का MCB भी\n"
                 "6. घर में सबको बताओ कि ऊपर काम चल रहा है\n"
                 "7. कोई गिरे और गर्दन/कमर में दर्द, चक्कर, उल्टी या उलझन हो: उसे हिलाओ मत\n"
                 "8. तुरंत 108 बुलाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #diwalisafety #ladder #2danimation"),
    tags=["ladder fall safety", "diwali cleaning safety", "ceiling fan cleaning", "fall from height first aid", "raat ki kahani",
          "hindi animated story", "108 ambulance", "safety tips hindi", "suspense story hindi", "moral story hindi"]))
