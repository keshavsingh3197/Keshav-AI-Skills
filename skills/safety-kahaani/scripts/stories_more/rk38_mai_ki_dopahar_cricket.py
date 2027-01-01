"""RK-38  May-afternoon cricket: Sunny collapses with heatstroke, hot dry skin, confused (storyboard: storyboards/rk38_mai_ki_dopahar_cricket.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Safety lines follow NDMA / MoHFW heatwave guidance: move to shade, cool fast (water, wet cloths, fanning, ice packs on
# neck / armpits / groin), loosen clothes, nothing by mouth unless fully conscious (then sips of water / ORS), call 108;
# avoid the 12-4 pm sun, drink water often, light loose cotton clothes, cover the head.

HOT = (255, 200, 80, 0.10)  # white-hot noon


def sunny_down(x=320, y=850, mood="pain", rot=86):
    """Sunny lying in the neem shade."""
    return ("actor", "sunny", x, y, 0.55, mood, (1, 0.2), {"rot": rot, "still": True, "sweat": False})


GARMI = dict(slug="rk38_mai_ki_dopahar_cricket",
             thumb=dict(scene=2, face=("sunny", "pain", 1640, 600, 1.0),
                        text=[("46°C, MAIDAN MEIN GIRA!", "white", 110), ("PAANI PILAOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: last over in 46 degrees, and Sunny sees two balls
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("prop", "a-stumps", 960, 900, 1.0, {"bat": False}),
                               ("actor", "sunny", 1160, 560, 0.62, "worried", (-1, 0.2), {"sweat": True, "pose": "wheel"}),
                               ("actor", "dost", 560, 580, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=HOT, cam=(1.0, 1.08, 0.55, 0.45), chips=[("MAI · DOPAHAR 1:40 · 46°C", "white", "#c0392b", 0)],
         title=[("DOPAHAR 1:40", "white", 110), ("46°C...", YEL, 120)],
         lines=[("dost", "Bunty", "लास्ट ओवर! सनी, छक्का मार, वरना चाय तेरे पैसे की!", ["LAST OVER! Sunny, CHHAKKA maar,", "warna CHAI tere paise ki!"], "loud careless boy, shouting across the ground"),
                ("sunny", "Sunny", "भाई... बॉल दो-दो दिख रही हैं... और सिर घूम रहा है...", ["Bhai... ball DO-DO dikh rahi hain...", "aur SIR ghoom raha hai..."], "teen boy, dazed, slurring a little")]),
    # 2 - he swings at nothing and goes down
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("prop", "a-stumps", 960, 900, 1.0, {"fallen": True, "bat": False}),
                               ("actor", "sunny", 1180, 830, 0.55, "pain", (-1, 0.2), {"rot": -80, "still": True}),
                               ("actor", "dost", 600, 580, 0.6, "happy", (1, 0.2), {"pose": "open"})],
         tint=HOT, shake=(8, 1.0), cam=(1.04, 1.25, 0.62, 0.62), chips=[("SUNNY GIR GAYA", RED, "white", 0.3)], fx=[("thud", 0.2)],
         lines=[("dost", "Bunty", "हा हा! नाटक मत कर, उठ! आउट होने का बहाना!", ["Ha ha! NAATAK mat kar, UTH!", "OUT hone ka BAHAANA!"], "loud boy, laughing, not taking it seriously"),
                ("beta", "Rahul", "बंटी, ये नाटक नहीं है! सनी! सनी!", ["Bunty, ye NAATAK nahi hai!", "SUNNY! Sunny!"], "young man, running in, alarmed")]),
    # 3 - Rahul feels the skin: burning and bone dry
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("actor", "sunny", 1180, 830, 0.55, "pain", (-1, 0.2), {"rot": -80, "still": True}),
                               ("actor", "beta", 900, 600, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 640, 680, 0.48, "worried", (1, 0.2))],
         tint=HOT, cam=(1.12, 1.45, 0.72, 0.6), chips=[("BADAN AAG JAISA · PASEENA BAND", RED, "white", 1.5)],
         lines=[("sunny", "Sunny", "मम्मी... स्कूल की बस... चली गई क्या?", ["Mummy... SCHOOL ki bus...", "chali gayi kya?"], "teen boy, confused, mumbling nonsense"),
                ("beta", "Rahul", "इसका बदन आग जैसा गरम है, और सूखा। पसीना भी बंद! ये बहकी बातें कर रहा है।", ["Iska BADAN aag jaisa garam, aur SOOKHA.", "PASEENA bhi band!", "Ye BAHKI baatein kar raha hai."], "young man, tense, kneeling")]),
    # 4 - Bunty's plan: carry him home through the sun
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("actor", "dost", 760, 580, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 1060, 580, 0.6, "worried", (-1, 0.2)),
                               ("actor", "beti", 1300, 660, 0.48, "worried", (-1, 0.2))],
         tint=HOT, cam=(1.0, 1.06, 0.5, 0.45), chips=[("GHAR: 10 MINUTE · DHOOP MEIN", "white", "#111", 0)],
         lines=[("dost", "Bunty", "चल, इसे उठाके घर ले चलते हैं। दस मिनट का रास्ता है। रास्ते में कोल्ड ड्रिंक पिला देंगे।", ["Chal, ise UTHAAKE ghar le chalte hain.", "DAS minute ka raasta hai.", "Raaste mein COLD DRINK pila denge."], "loud boy, now worried, impatient")]),
    dict(kind="choice", hold=2.8, a=("GHAR LE CHALO", "das minute dhoop mein"), b=("YAHIN CHHAAON, THANDA KARO", "aur turant 108"),
         lines=[("narr", "", "आप क्या करते? धूप में दस मिनट चलकर घर... या यहीं पेड़ की छाँव में तुरंत ठंडा करना, और एक सौ आठ?",
                 ["Aap kya karte?", "DHOOP mein das minute chalkar ghar...", "ya yahin CHHAAON mein turant THANDA, aur 108?"], ASK)]),
    # 6 - into the neem shade; cooling starts at once
    dict(kind="story", layers=[("bg", "a-maidan"),
                               sunny_down(),
                               ("actor", "beta", 620, 600, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 860, 680, 0.48, "worried", (-1, 0.2), {"pose": "phone"})],
         tint=HOT, cam=(1.06, 1.2, 0.3, 0.6), chips=[("NEEM KI CHHAAON", "white", "#2e7d32", 0)],
         lines=[("beta", "Rahul", "दस मिनट धूप में, तो इसका दिमाग़ और गरम होगा! हीटस्ट्रोक में हर मिनट कीमती है। यहीं छाँव में।", ["DAS minute dhoop mein, to dimaag aur GARAM hoga!", "HEATSTROKE mein har minute keemti.", "Yahin CHHAAON mein."], "young man, decisive, dragging him into shade"),
                ("beta", "Rahul", "गुड़िया, एक सौ आठ लगाओ! बोलो, लड़का धूप में बेहोश, बदन बहुत गरम।", ["Gudiya, 108 lagao!", "Bolo: ladka dhoop mein BEHOSH,", "badan bahut GARAM."], "young man, fast, giving orders")]),
    # 7 - Kaka arrives with a balti; clothes loosened, wet cloths, fanning
    dict(kind="story", layers=[("bg", "a-maidan"),
                               sunny_down(),
                               ("actor", "kaka", 680, 590, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("prop", "balti", 860, 1060, 0.9, {"colour": "#2f80ed"}),
                               ("actor", "beta", 1000, 600, 0.6, "worried", (-1, 0.2), {"pose": "gesture"})],
         tint=HOT, cam=(1.06, 1.0, 0.5, 0.5), chips=[("KAPDE DHEELE · GEELA KAPDA · PANKHA", YEL, "#111", 0)], fx=[("splash", 1.5)],
         lines=[("kaka", "Pandey Kaka", "मैंने छत से देखा! ये लो पानी की बाल्टी, और गीले तौलिए।", ["Maine CHHAT se dekha!", "Ye lo PAANI ki baalti, aur GEELE tauliye."], "old man, panting, kind"),
                ("beta", "Rahul", "शर्ट के बटन खोलो। पूरे बदन पे पानी, गर्दन, बगल पे गीला कपड़ा। और कॉपी से हवा करो, ज़ोर से!", ["Shirt ke BUTTON kholo. Badan pe PAANI,", "GARDAN, BAGAL pe geela kapda.", "Aur copy se HAWA karo, zor se!"], "young man, fast, practical")]),
    # 8 - Bunty with a bottle: pour it in his mouth?
    dict(kind="story", layers=[("bg", "a-maidan"),
                               sunny_down(mood="sad"),
                               ("actor", "dost", 700, 590, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("prop", "bottle", 500, 680, 0.9, {})],
         tint=HOT, cam=(1.1, 1.24, 0.3, 0.55), chips=[("AADHA HOSH · AADHA BEHOSH", RED, "white", 0)],
         lines=[("dost", "Bunty", "ठंडी बोतल ले आया! इसका मुँह खोलो, गटागट पिला देते हैं, अंदर से ठंडा होगा!", ["THANDI bottle le aaya!", "Iska MUH kholo, GATAGAT pila dete hain,", "andar se thanda hoga!"], "loud boy, breathless, eager to help")]),
    dict(kind="choice", hold=2.6, a=("MUH MEIN PAANI DAALO", "andar se thanda karo"), b=("PAANI NAHI, BAS THANDA KARO", "jab tak poora hosh na aaye"),
         lines=[("narr", "", "सनी आधा बेहोश है। आप उसके मुँह में पानी डालते... या बस बाहर से ठंडा करते रहते?",
                 ["Sunny AADHA behosh hai.", "Aap uske MUH mein paani daalte...", "ya bas BAAHAR se thanda karte?"], ASK)]),
    # 10 - reveal: the gulp would go into his lungs
    dict(kind="story", layers=[("bg", "a-maidan"),
                               sunny_down(mood="pain", rot=80),
                               ("actor", "beta", 640, 600, 0.6, "angry", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "dost", 960, 590, 0.6, "shock", (-1, 0.2))],
         tint=(120, 30, 20, 0.2), red=True, cam=(1.0, 1.14, 0.4, 0.5), chips=[("PAANI SAANS KI NALI MEIN = KHATRA", RED, "white", 0.5)], fx=[("cough", 0.8)],
         lines=[("beta", "Rahul", "रुको! ये पूरे होश में नहीं है। निगल नहीं पाएगा, पानी साँस की नली में जाएगा, दम घुट जाएगा।", ["RUKO! Ye poore HOSH mein nahi.", "Nigal nahi paayega, paani SAANS ki nali mein,", "dum GHUT jaayega."], "young man, sharp, grabbing the bottle"),
                ("dost", "Bunty", "सॉरी भाई... मुझे लगा पानी से ठीक हो जाएगा।", ["SORRY bhai...", "mujhe laga PAANI se theek ho jaayega."], "loud boy, suddenly small and guilty")]),
    # 11 - light beat: Kaka's aim
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("actor", "dost", 900, 590, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "kaka", 1200, 590, 0.6, "angry", (-1, 0.2), {"pose": "open"}),
                               ("prop", "balti", 1080, 760, 0.9, {"splash": True, "colour": "#2f80ed"})],
         tint=HOT, cam=(1.04, 1.1, 0.6, 0.45), chips=[("GALAT NISHAANA", "white", "#111", 0)], fx=[("splash", 0.4)],
         lines=[("dost", "Bunty", "काका! मैं नहीं, वो बेहोश है! मुझ पे क्यों डाला?", ["KAKA! Main nahi, WO behosh hai!", "Mujh pe kyun daala?"], "loud boy, dripping, outraged, comic"),
                ("kaka", "Pandey Kaka", "तेरा भी दिमाग़ गरम है, बेटा। दोपहर में क्रिकेट! थोड़ा ठंडा हो जा।", ["Tera bhi DIMAAG garam hai, beta.", "DOPAHAR mein cricket!", "Thoda THANDA ho ja."], "old man, deadpan, scolding, funny")]),
    # 12 - Sunny comes round; now sips of ORS
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("actor", "sunny", 360, 640, 0.56, "sad", (1, 0.2), {"sit": True, "sweat": True}),
                               ("actor", "beta", 680, 600, 0.6, "relief", (-1, 0.2), {"pose": "gesture"}),
                               ("prop", "bottle", 520, 760, 0.8, {})],
         tint=HOT, cam=(1.1, 1.22, 0.3, 0.5), chips=[("POORA HOSH? TAB GHOONT-GHOONT ORS", YEL, "#111", 2.0)],
         lines=[("sunny", "Sunny", "मैं... कहाँ हूँ? सब गीला क्यों है?", ["Main... KAHAAN hoon?", "Sab GEELA kyun hai?"], "teen boy, weak, waking up"),
                ("beta", "Rahul", "अपना नाम बताओ? आज कौन सा दिन है? ठीक है, अब बैठकर घूँट-घूँट ओ आर एस, एकदम धीरे।", ["Apna NAAM batao? Aaj kaunsa DIN hai?", "Theek hai, ab baithkar", "GHOONT-GHOONT ORS, ekdam dheere."], "young man, gentle, relieved")]),
    # 13 - the ambulance: the EMT keeps cooling on the way
    dict(kind="story", layers=[("bg", "a-maidan"),
                               ("prop", "a-ambulance", 1300, 1010, 0.95, {"flip": True}),
                               ("actor", "doctor", 760, 610, 0.6, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 460, 620, 0.6, "worried", (1, 0.2))],
         tint=HOT, cam=(1.0, 1.04, 0.7, 0.6), chips=[("108 PAHUNCHI · 14 MINUTE MEIN", "white", "#d32f2f", 0)], fx=[("siren", 0.0, -8)],
         lines=[("doctor", "Nurse Rekha", "बहुत अच्छा किया, छाँव में ठंडा करते रहे। गाड़ी में आइस पैक गर्दन, बगल पे लगाएँगे।", ["Bahut ACCHA kiya, chhaaon mein THANDA karte rahe.", "Gaadi mein ICE PACK", "gardan, bagal pe lagayenge."], "ambulance nurse, brisk, approving"),
                ("doctor", "Nurse Rekha", "हीटस्ट्रोक में दिमाग़ पकने लगता है। जितनी जल्दी ठंडा, उतना बचाव।", ["HEATSTROKE mein dimaag PAKNE lagta hai.", "Jitni JALDI thanda,", "utna BACHAAV."], "ambulance nurse, serious")]),
    # 14 - hospital: the number that was saved
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "sunny", 1480, 600, 0.56, "sad", (-1, 0.2), {"sit": True}),
                               ("actor", "doctor", 1080, 600, 0.62, "relief", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 700, 610, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True})],
         cam=(1.04, 1.12, 0.6, 0.5), chips=[("BUKHAAR NAHI · HEATSTROKE", "white", "#111", 0)],
         lines=[("doctor", "Dr. Mehta", "आते वक़्त भी बदन बहुत गरम था। दोस्तों ने तुरंत ठंडा न किया होता, तो दिमाग़ और किडनी पे असर पड़ सकता था।", ["Aate waqt bhi badan bahut GARAM tha.", "Turant THANDA na kiya hota, to", "DIMAAG aur KIDNEY pe asar pad sakta tha."], "doctor, calm, grave"),
                ("mummy", "Sunny Ki Mummy", "और मैं सोच रही थी, खेल रहा है, खेलने दो...", ["Aur main soch rahi thi,", "KHEL raha hai, khelne do..."], "mother, teary, shaken")]),
    # 15 - the next day, Bunty wants a rematch
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dost", 640, 610, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 960, 610, 0.6, "worried", (-1, 0.2)),
                               ("actor", "sunny", 1240, 610, 0.58, "worried", (-1, 0.2))],
         cam=(1.0, 1.08, 0.5, 0.5), chips=[("DO DIN BAAD · SUBAH 11 BAJE", "white", "#111", 0)],
         lines=[("dost", "Bunty", "सनी ठीक हो गया! तो आज बदला लेते हैं, एक बजे, वही मैदान, वही ओवर!", ["Sunny THEEK ho gaya!", "To aaj BADLA lete hain, EK baje,", "wahi maidan, wahi OVER!"], "loud boy, excited, grinning")]),
    dict(kind="choice", hold=2.6, a=("DOPAHAR 1 BAJE MATCH", "badla abhi"), b=("SHAAM 5 BAJE, PAANI KE SAATH", "12 se 4 dhoop nahi"),
         lines=[("narr", "", "आप कब खेलते? दोपहर एक बजे... या शाम पाँच बजे, पानी की बोतल के साथ?",
                 ["Aap kab khelte?", "DOPAHAR ek baje...", "ya SHAAM paanch baje, PAANI ke saath?"], ASK)]),
    # 17 - evening match: caps, cotton, water bottles; Sunny's giant bottle
    dict(kind="story", layers=[("bg", "a-maidan-shaam"),
                               ("prop", "a-stumps", 960, 900, 1.0, {}),
                               ("actor", "sunny", 600, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("prop", "bottle", 486, 800, 1.6, {}),
                               ("actor", "dost", 1260, 590, 0.6, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1520, 600, 0.6, "relief", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.5), chips=[("SHAAM 5 BAJE · TOPI · PAANI · HALKE KAPDE", "white", "#2e7d32", 0)],
         lines=[("beta", "Rahul", "बारह से चार धूप नहीं। हर ओवर के बाद पानी, सूती कपड़े, सिर पे टोपी।", ["12 se 4 DHOOP nahi.", "Har over ke baad PAANI,", "SOOTI kapde, sir pe TOPI."], "young man, easy, like a captain"),
                ("dost", "Bunty", "सनी, ये बोतल है या पानी की टंकी?", ["Sunny, ye BOTTLE hai", "ya paani ki TANKI?"], "loud boy, teasing"),
                ("sunny", "Sunny", "टंकी ही सही। अब मुझे दो-दो बॉल नहीं दिखनी चाहिए!", ["TANKI hi sahi.", "Ab mujhe DO-DO ball nahi dikhni chahiye!"], "teen boy, laughing, everyone laughs")]),
    dict(kind="steps", steps_title="HEATSTROKE: YAAD RAKHO",
         steps=["TURANT CHHAAON MEIN", "KAPDE DHEELE KARO", "PAANI, GEELA KAPDA, PANKHA", "BARF: GARDAN · BAGAL · JAANGH",
                "BEHOSH? MUH MEIN KUCH NAHI", "HOSH MEIN? GHOONT-GHOONT ORS", "TURANT 108", "12-4 DHOOP NAHI · PAANI PIYO"],
         lines=[("narr", "", "लू लगकर कोई गिरे, बदन बहुत गरम और सूखा हो, बहकी बातें करे, तो ये हीटस्ट्रोक है। तुरंत छाँव में ले जाओ, कपड़े ढीले करो। पानी डालो, गीले कपड़े रखो, हवा करो, बर्फ़ हो तो गर्दन, बगल और जाँघ के पास। बेहोश हो तो मुँह में कुछ मत डालो। पूरे होश में हो तो घूँट-घूँट पानी या ओ आर एस। तुरंत एक सौ आठ। और गर्मी में बारह से चार धूप से बचो, बार-बार पानी पियो, हल्के सूती कपड़े पहनो।",
                 ["Turant CHHAAON mein.", "KAPDE dheele karo.", "PAANI, geela kapda, PANKHA.", "BARF: gardan, bagal, jaangh.",
                  "BEHOSH? Muh mein KUCH nahi.", "HOSH mein? Ghoont-ghoont ORS.", "Turant 108.", "12 se 4 DHOOP nahi, PAANI piyo."], None)]),
    dict(kind="outro", layers=[("bg", "a-maidan-shaam"),
                               ("actor", "kaka", 420, 590, 0.58, "happy", (1, 0.2)),
                               ("actor", "sunny", 680, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 940, 590, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1190, 600, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1400, 660, 0.48, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAP KAB KHELTE HO?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके मोहल्ले में दोपहर में क्रिकेट होता है? कमेंट में बताओ, और ये वीडियो अपनी टीम को भेजो।",
                 ["Aapke mohalle mein DOPAHAR mein cricket?", "COMMENT mein batao, aur ye video", "apni TEAM ko bhejo."], None)]),
], seo=dict(
    title="46°C Mein Cricket, Sunny Maidan Mein Gira! Paani Pilaoge Ya Thanda Karoge? 🥵🏏 | Raat Ki Kahaani",
    description=("मई की दोपहर, 46 डिग्री, लास्ट ओवर। सनी को दो-दो बॉल दिखीं और वो गिर गया। बदन आग जैसा गरम, पसीना बंद, बहकी बातें। "
                 "दोस्त बोला 'उठाके घर ले चलो, कोल्ड ड्रिंक पिला देंगे।' आप क्या करते?\n\n"
                 "✅ हीटस्ट्रोक (लू) में (NDMA / स्वास्थ्य मंत्रालय की सलाह):\n"
                 "1. तुरंत छाँव या ठंडी जगह पर ले जाओ\n"
                 "2. कपड़े ढीले करो\n"
                 "3. पानी डालो, गीले कपड़े रखो, हवा करो\n"
                 "4. बर्फ़ हो तो गर्दन, बगल, जाँघ के पास\n"
                 "5. बेहोश या आधा होश: मुँह में कुछ नहीं\n"
                 "6. पूरे होश में: घूँट-घूँट पानी या ओ आर एस\n"
                 "7. तुरंत 108\n"
                 "8. बचाव: 12 से 4 धूप से बचो, बार-बार पानी, हल्के सूती कपड़े, सिर ढको\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #heatstroke #heatwave #2danimation"),
    tags=["heatstroke first aid", "raat ki kahani", "hindi animated story", "loo lagna", "heatwave safety india",
          "dopahar cricket", "ors", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = GARMI
