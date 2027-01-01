"""RK-61  Hide and seek: Gudiya hides in Dadi's old steel trunk in the store room and the hasp drops shut
(storyboard: storyboards/rk61_sandook_mein_chhupi_gudiya.md). Advice: child entrapment / suffocation prevention
(airtight boxes suffocate in minutes; remove latches and doors from unused trunks and fridges or lock them from
outside; children never hide inside boxes; a missing child at home: check trunks, cupboards, cars, water tanks first;
after rescue: fresh air, keep awake and watched, 108 if drowsy, confused or breathing badly, CPR if not breathing)."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

STORE = "e-store-room"
DIM = (10, 10, 30, 0.35)


def trunk(open=0.0, latch=True, knock=False, x=900):
    return ("prop", "e-trunk", x, 990, 1.0, {"open": open, "latch": latch, "knock": knock})


STORY = dict(slug="rk61_sandook_mein_chhupi_gudiya",
             thumb=dict(scene=2, face=("beti", "shock", 1660, 600, 1.0),
                        text=[("SANDOOK MEIN BAND!", "white", 120), ("KAHAAN DHOONDHOGE?", RED, 120)]),
             scenes=[
    # 1 - hook: the perfect hiding place
    dict(kind="story", layers=[("bg", STORE), trunk(open=1.0, latch=False),
                               ("actor", "beti", 1280, 574, 0.46, "happy", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("glow", 1220, 140, 300, "#ffe9a8", 0.35)],
         tint=DIM, cam=(1.0, 1.1, 0.55, 0.6),
         chips=[("SHAAM 7:10 · STORE ROOM", "white", "#111", 0)],
         title=[("LUKA-CHHUPI", "white", 110), ("SABSE SECRET JAGAH...", YEL, 90)],
         lines=[("beti", "Gudiya", "इस बार कोई नहीं ढूँढ पाएगा! दादी का पुराना संदूक, एकदम सीक्रेट!", ["Is baar KOI nahi dhoondh paayega!", "Dadi ka purana SANDOOK,", "ekdum SECRET!"], "little girl whispering, giggling, climbing in"),
                ("sunny", "Sunny", "सैंतालीस, अड़तालीस, उनचास, पचास! आ रहा हूँ!", ["47, 48, 49, PACHAAS!", "AA raha hoon!"], "teen boy counting loudly from another room")]),
    # 2 - the lid drops; the hasp falls over the staple
    dict(kind="story", layers=[("bg", STORE), trunk(knock=True),
                               ("glow", 1220, 140, 300, "#ffe9a8", 0.3)],
         tint=DIM, cam=(1.1, 1.3, 0.47, 0.82), fx=[("thud", 0.2), ("knock", 2.0, -6)],
         chips=[("DHAKKAN GIRA · KUNDI BAAHAR SE LAG GAYI", RED, "white", 0.4)],
         lines=[("beti", "Gudiya", "अरे... ढक्कन खुल नहीं रहा... भैया? कुंडी लग गई क्या?", ["Arre... DHAKKAN khul nahi raha...", "Bhaiya? KUNDI lag gayi kya?"], "little girl inside a box, muffled, starting to panic")]),
    # 3 - living room: the seekers (light beat)
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "sunny", 700, 460, 0.58, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 1150, 460, 0.58, "happy", (-1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.0, 1.08, 0.45, 0.5),
         chips=[("DRAWING ROOM", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "परदे के पीछे नहीं, सोफ़े के नीचे नहीं... पक्का लड्डू के डिब्बे में छिपी है!", ["PARDE ke peechhe nahi, SOFE ke neeche nahi...", "pakka LADDOO ke dibbe mein chhupi hai!"], "teen boy, joking, munching a laddoo"),
                ("beta", "Rahul", "डिब्बे में गुड़िया नहीं, तेरा पेट जा रहा है, सनी!", ["Dibbe mein Gudiya nahi,", "tera PET ja raha hai, Sunny!"], "teenager, laughing")]),
    # 4 - dramatic irony: inside the trunk it is getting hot and airless
    dict(kind="story", layers=[("bg", STORE + ":blur"), trunk(knock=True, x=960),
                               ("glow", 960, 860, 360, "#ff6a3a", 0.25)],
         tint=(20, 0, 0, 0.45), red=True, cam=(1.2, 1.32, 0.5, 0.8), fx=[("knock", 0.8, -10)],
         chips=[("7 MINUTE BAAD", "white", "#111", 0), ("BAND SANDOOK: HAWA KHATAM, GARMI BADHI", RED, "white", 0.5)],
         lines=[("beti", "Gudiya", "भैया... बहुत गर्मी है... साँस... ठीक से नहीं आ रही...", ["Bhaiya... bahut GARMI hai...", "SAANS... theek se nahi aa rahi..."], "little girl, weak, breathless, muffled, crying softly")]),
    # 5 - Mummy notices; Sunny wants to search outside
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "mummy", 560, 460, 0.58, "worried", (1, 0.2), {"pose": "cheeks"}),
                               ("actor", "sunny", 1000, 460, 0.58, "worried", (1, 0.2), {"pose": "point", "dir": 1, "move": (240, 0, 0.4, 1.0), "walk": True}),
                               ("actor", "beta", 1300, 460, 0.58, "worried", (-1, 0.2))],
         tint=NIGHT, cam=(1.08, 1.16, 0.6, 0.5),
         chips=[("15 MINUTE · KOI AAWAAZ NAHI", RED, "white", 0)],
         lines=[("mummy", "Mummy", "गुड़िया कहाँ है? पंद्रह मिनट हो गए, कोई आवाज़ भी नहीं!", ["GUDIYA kahaan hai?", "PANDRAH minute ho gaye,", "koi AAWAAZ bhi nahi!"], "mother, worried, sharp"),
                ("sunny", "Sunny", "पक्का बाहर पार्क में छिपी है! मैं गली में देखता हूँ!", ["Pakka BAAHAR park mein chhupi hai!", "Main GALI mein dekhta hoon!"], "teen boy, rushing to the door")]),
    dict(kind="choice", hold=2.8, a=("BAAHAR DHOONDHO", "gali, park, padosi"), b=("PEHLE GHAR KI BAND JAGAH", "sandook, almari, gaadi, tanki"),
         lines=[("narr", "", "आप कहाँ ढूँढते? पहले बाहर गली और पार्क में... या पहले घर के अंदर की बंद जगहें?",
                 ["Aap kahaan dhoondhte?", "Pehle BAAHAR gali aur park mein...", "ya pehle GHAR ki BAND jagah?"], ASK)]),
    # 7 - Rahul: closed spaces first; why minutes matter
    dict(kind="story", layers=[("bg", "flat-night:blur"),
                               ("actor", "beta", 960, 330, 1.0, "worried", (1, 0.0), {"pose": "stop"})],
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("SANDOOK · ALMARI · GAADI · TANKI", YEL, "#111", 0), ("BAND DABBE MEIN HAWA SIRF KUCH MINUTE", RED, "white", 1.2)],
         lines=[("beta", "Rahul", "रुक सनी! पहले घर की बंद जगहें: संदूक, अलमारी, गाड़ी की डिक्की, पानी की टंकी।", ["RUK Sunny! Pehle GHAR ki band jagah:", "SANDOOK, ALMARI,", "gaadi ki DIKKI, paani ki TANKI."], "teenager, firm, thinking fast"),
                ("beta", "Rahul", "बाहर तो वो चीख़ भी सकती है। बंद डिब्बे में हवा बस कुछ ही मिनट चलती है!", ["BAAHAR to woh cheekh bhi sakti hai.", "BAND dabbe mein hawa bas", "KUCH hi minute chalti hai!"], "teenager, urgent")]),
    # 8 - store room: a faint knock; the hasp is down
    dict(kind="story", layers=[("bg", STORE), trunk(knock=True),
                               ("actor", "beta", 1350, 470, 0.56, "shock", (-1, 0.4), {"pose": "point", "dir": -1, "move": (-90, 0, 0, 0.4), "walk": True}),
                               ("actor", "mummy", 1620, 470, 0.56, "shock", (-1, 0.3), {"pose": "cheeks"}),
                               ("glow", 1220, 140, 300, "#ffe9a8", 0.35)],
         tint=DIM, cam=(1.0, 1.1, 0.6, 0.65), fx=[("knock", 0.3, -8), ("knock", 1.4, -8)],
         chips=[("THAK... THAK...", RED, "white", 0)],
         lines=[("beta", "Rahul", "सुनो! ठक ठक... संदूक से! कुंडी बाहर से लगी है!", ["SUNO! Thak thak... SANDOOK se!", "KUNDI baahar se lagi hai!"], "teenager, shouting, running to the trunk"),
                ("mummy", "Mummy", "गुड़िया! खोलो, जल्दी खोलो!", ["GUDIYA!", "Kholo, JALDI kholo!"], "mother screaming")]),
    # 9 - out of the trunk: drowsy, sweaty; Papa wants to give water and let her sleep
    dict(kind="story", layers=[("bg", STORE), trunk(open=1.0, latch=False, x=700),
                               ("actor", "beti", 1120, 1000 - 110 - 308, 0.44, "sad", (-1, 0.5), {"sit": True, "sweat": True, "still": True}),
                               ("prop", "e-bench", 1120, 1000, 1.0, {"w": 380, "colour": "#6e5a44"}),
                               ("actor", "papa", 1400, 460, 0.6, "relief", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "beta", 1640, 470, 0.56, "worried", (-1, 0.3))],
         tint=DIM, cam=(1.04, 1.12, 0.62, 0.6),
         chips=[("SUST · PASEENA · ULJHI HUI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "म्म... नींद... आ रही है...", ["Mmm... NEEND...", "aa rahi hai..."], "little girl, drowsy, very weak"),
                ("papa", "Papa", "शुक्र है मिल गई! चल, पानी पी और सो जा, थक गई है बेचारी।", ["SHUKAR hai mil gayi!", "Chal, PAANI pi aur SO ja,", "thak gayi hai bechaari."], "father, relieved, rushing in")]),
    dict(kind="choice", hold=2.6, a=("PAANI PILAO, SULA DO", "thak gayi hai"), b=("KHULI HAWA, JAGAAKE RAKHO", "aur 108 ko call"),
         lines=[("narr", "", "आप क्या करते? पानी पिलाकर सुला देते... या खुली हवा में जगाकर रखते, और एक सौ आठ?",
                 ["Aap kya karte? PAANI pilaakar sula dete...", "ya KHULI hawa mein jagaakar, aur 108?"], ASK)]),
    # 11 - balcony: fresh air, keep her talking, 108
    dict(kind="story", layers=[("bg", "balcony"),
                               ("actor", "beti", 860, 990 - 110 - 308, 0.44, "sad", (1, 0.3), {"sit": True}),
                               ("prop", "e-bench", 860, 990, 1.0, {"w": 380}),
                               ("actor", "mummy", 1120, 460, 0.58, "worried", (-1, 0.3), {"pose": "open"}),
                               ("actor", "beta", 560, 460, 0.58, "worried", (1, 0.2), {"pose": "phone"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.55),
         chips=[("KHULI HAWA · JAGAAKE RAKHO · 108", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सोना नहीं गुड़िया, मुझसे बात कर। उसे नींद में पानी दिया तो गले में जा सकता है। मैं एक सौ आठ लगा रहा हूँ।", ["SONA nahi Gudiya, mujhse BAAT kar.", "Neend mein PAANI gale mein ja sakta hai.", "Main 108 laga raha hoon."], "teenager, calm, phone at ear"),
                ("mummy", "Mummy", "साँस चल रही है, आँखें खोल रही है। बोल बेटा, मेरा नाम क्या है?", ["SAANS chal rahi hai, AANKHEIN khol rahi hai.", "Bol beta, mera NAAM kya hai?"], "mother, fanning her, gentle"),
                ("beti", "Gudiya", "मम्मी... आप मम्मी हो।", ["Mummy...", "aap MUMMY ho."], "little girl, weak, a tiny smile")]),
    # 12 - hospital: the doctor explains
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1520, 620, 0.5, "relief", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1040, 450, 0.58, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 640, 450, 0.6, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 400, 460, 0.58, "worried", (1, 0.2))],
         cam=(1.0, 1.08, 0.5, 0.5), fx=[("siren", 0.0, -14)],
         chips=[("RAAT 9:00 · HOSPITAL", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "बंद संदूक में हवा कम और गर्मी ज़्यादा होती जाती है। कुछ ही मिनट में बेहोशी, फिर जान का ख़तरा।", ["BAND sandook mein HAWA kam, GARMI zyada.", "Kuch hi MINUTE mein behoshi,", "phir JAAN ka khatra."], "doctor, serious"),
                ("doctor", "Doctor", "अच्छा हुआ जल्दी मिली, और आपने सुलाया नहीं, जगाकर रखा। साँस रुकी होती तो सीपीआर, एक सौ आठ वाले बताते।", ["Achha hua JALDI mili, aur SULAAYA nahi.", "SAANS ruki hoti to CPR,", "108 wale batate."], "doctor, kind, clear")]),
    # 13 - next day: Papa takes the hasp off; the old fridge
    dict(kind="story", layers=[("bg", STORE), trunk(open=0.0, latch=False, x=700),
                               ("actor", "papa", 1100, 460, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "dadi", 400, 480, 0.56, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1380, 470, 0.56, "worried", (1, 0.2), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.08, 0.55, 0.55),
         chips=[("AGLI SUBAH", "white", "#111", 0), ("SANDOOK KI KUNDI NIKAAL DI", YEL, "#111", 0.8)],
         lines=[("dadi", "Dadi", "इस संदूक में मेरी शादी की साड़ियाँ थीं... पर गुड़िया से बढ़कर कुछ नहीं। कुंडी निकाल दो।", ["Is sandook mein meri SHAADI ki saadiyan thin...", "par GUDIYA se badhkar kuch nahi.", "KUNDI nikaal do."], "grandmother, emotional, firm"),
                ("papa", "Papa", "निकाल दी माँ। और ये पुरानी फ़्रिज... कबाड़ी आने तक यहीं पड़ी रहने दो?", ["Nikaal di Maa.", "Aur ye PURANI FRIDGE...", "KABAADI aane tak yahin padi rehne do?"], "son, unsure")]),
    dict(kind="choice", hold=2.6, a=("KABAADI TAK RAKHO", "bas kuch din ki baat"), b=("DARWAZA ABHI NIKAALO", "ya baahar se taala"),
         lines=[("narr", "", "आप क्या करते? पुरानी फ़्रिज को कबाड़ी आने तक ऐसे ही रखते... या उसका दरवाज़ा अभी निकालते?",
                 ["Aap kya karte? Purani FRIDGE kabaadi tak aise hi...", "ya uska DARWAZA abhi nikaalte?"], ASK)]),
    # 15 - Rahul: the fridge is the same trap; warm close with a laugh
    dict(kind="story", layers=[("bg", STORE),
                               ("actor", "beta", 1380, 470, 0.56, "worried", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 1060, 590, 0.44, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 780, 470, 0.56, "happy", (1, 0.2))],
         cam=(1.06, 1.16, 0.7, 0.5),
         chips=[("PURANI FRIDGE: DARWAZA NIKAALO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "फ़्रिज भी वही जाल है, पापा, अंदर से खुलती नहीं। दरवाज़ा आज ही निकालो, या बाहर से ताला।", ["FRIDGE bhi wahi JAAL hai, Papa,", "ANDAR se khulti nahi.", "Darwaza AAJ hi nikaalo, ya baahar se TAALA."], "teenager, firm"),
                ("beti", "Gudiya", "अगली बार मैं परदे के पीछे छिपूँगी। वहाँ हवा भी आती है!", ["Agli baar main PARDE ke peechhe chhupungi.", "Wahan HAWA bhi aati hai!"], "little girl, recovered, cheeky"),
                ("sunny", "Sunny", "और तेरे पैर भी दिखते हैं! पर ठीक है, हम हमेशा पहले संदूक देखेंगे।", ["Aur tere PAIR bhi dikhte hain!", "Par theek hai, hum hamesha", "pehle SANDOOK dekhenge."], "teen boy, laughing, ruffling her hair")]),
    dict(kind="steps", steps_title="BAND SANDOOK, PURANI FRIDGE: YAAD RAKHO",
         steps=["BAND DABBE MEIN HAWA SIRF KUCH MINUTE", "SANDOOK/FRIDGE: KUNDI-DARWAZA NIKAALO", "YA BAAHAR SE TAALA", "BACHCHE KABHI BAND DABBE MEIN NA CHHUPEIN",
                "BACHCHA GAAYAB? PEHLE SANDOOK, ALMARI, GAADI, TANKI", "MILE TO: KHULI HAWA, JAGAAKE RAKHO", "SUST/ULJHAN/SAANS DIKKAT → 108 · SAANS NAHI → CPR"],
         lines=[("narr", "", "बंद संदूक, पुरानी फ़्रिज या अलमारी में हवा बस कुछ ही मिनट चलती है, और ये अंदर से नहीं खुलते। पुराने संदूक की कुंडी और बेकार फ़्रिज का दरवाज़ा निकाल दो, या उन पर बाहर से ताला लगाओ। बच्चों को सिखाओ कि खेल में कभी बंद डिब्बे में न छिपें। घर में बच्चा न मिले, तो पहले संदूक, अलमारी, गाड़ी की डिक्की और पानी की टंकी देखो। बच्चा मिले तो खुली हवा में ले जाओ और जगाकर रखो। सुस्त हो, उलझा हो, या साँस में दिक़्क़त हो, तो एक सौ आठ, और साँस न चले तो सीपीआर।",
                 ["Band dabbe mein HAWA sirf kuch minute.", "Sandook, fridge: KUNDI-darwaza nikaalo.", "Ya BAAHAR se taala.", "Bachche kabhi BAND dabbe mein na chhupein.",
                  "Bachcha gaayab? Pehle SANDOOK, almari, gaadi, tanki.", "Mile to: KHULI hawa, JAGAAKE rakho.", "Sust ya saans dikkat: 108. Saans nahi: CPR."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 520, 480, 0.56, "happy", (1, 0.2)),
                               ("actor", "papa", 760, 450, 0.6, "happy", (1, 0.2)),
                               ("actor", "beti", 960, 560, 0.46, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 1180, 460, 0.58, "happy", (-1, 0.2)),
                               ("actor", "beta", 1420, 460, 0.58, "happy", (-1, 0.2), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("BAAHAR YA PEHLE SANDOOK?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में कोई पुराना संदूक या बेकार फ़्रिज है? उसकी कुंडी आज ही देखो, और कमेंट में बताओ।",
                 ["Aapke ghar mein purana SANDOOK ya bekaar FRIDGE hai?", "Uski KUNDI aaj hi dekho, aur COMMENT mein batao."], None)]),
], seo=dict(
    title="Luka-Chhupi Mein Sandook Mein Band Ho Gayi Gudiya! Pehle Kahaan Dhoondhoge? 😱📦 | Raat Ki Kahaani",
    description=("लुका-छुपी में गुड़िया दादी के पुराने स्टील के संदूक में छिप गई, और ढक्कन गिरते ही बाहर की कुंडी लग गई। "
                 "अंदर गर्मी बढ़ रही है, हवा कम हो रही है... और सनी उसे बाहर गली में ढूँढने भाग रहा है। आप क्या करते?\n\n"
                 "✅ बंद संदूक, पुरानी फ़्रिज से बच्चों को कैसे बचाएँ:\n"
                 "1. बंद डिब्बे में हवा बस कुछ ही मिनट चलती है, और ये अंदर से नहीं खुलते\n"
                 "2. पुराने संदूक की कुंडी और बेकार फ़्रिज का दरवाज़ा निकाल दो\n"
                 "3. या उन पर बाहर से ताला लगाओ\n"
                 "4. बच्चों को सिखाओ: खेल में कभी बंद डिब्बे, संदूक या फ़्रिज में न छिपें\n"
                 "5. बच्चा न मिले तो पहले घर की बंद जगहें: संदूक, अलमारी, गाड़ी की डिक्की, पानी की टंकी\n"
                 "6. बच्चा मिले तो खुली हवा, जगाकर रखो, सोने मत दो\n"
                 "7. सुस्त, उलझा या साँस में दिक़्क़त: 108; साँस न चले तो CPR\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #hideandseek #2danimation"),
    tags=["child trapped in trunk", "sandook mein band", "old fridge danger", "hide and seek safety", "raat ki kahani",
          "hindi animated story", "child suffocation prevention", "missing child at home", "suspense story hindi", "moral story hindi"]))
