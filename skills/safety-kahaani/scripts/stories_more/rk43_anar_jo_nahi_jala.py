"""RK-43  Diwali: the flower pot that 'didn't light', a spark in the eye, and the morning-after cracker hunt
(storyboard: storyboards/rk43_anar_jo_nahi_jala.md)
Safety lines follow the usual Indian festival firework guidance (fire services / NDMA / AIIMS eye-injury advice): never
go back to or relight a dud, wait and soak it in water, light at arm's length with a long agarbatti, cotton clothes,
water and sand ready, adults supervise; an eye injury is not rubbed or treated at home: cover lightly, go to hospital;
a burn goes under cool running water for about 20 minutes."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

GALI = "b-diwali-gali"

STORY = dict(slug="rk43_anar_jo_nahi_jala", thumb=dict(scene=5, face=("beti", "shock", 1660, 600, 1.0),
                                                       text=[("ANAR NAHI JALA...", "white", 120), ("WAAPAS JAAOGE?", RED, 140)]),
             scenes=[
    # 1 - hook: the anar fizzles; Sunny eggs Gudiya on
    dict(kind="story", layers=[("bg", GALI),
                               ("prop", "b-anar", 1000, 880, 0.9, {"state": "dud"}),
                               ("actor", "beti", 720, 720, 0.42, "sad", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "sunny", 1360, 690, 0.5, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("glow", 1000, 760, 160, "#ff9a3d", 0.25, True)],
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.65), chips=[("DIWALI · RAAT 8:40", "white", "#111", 0)],
         title=[("DIWALI KI RAAT", "white", 110), ("ANAR NAHI JALA...", YEL, 110)],
         lines=[("beti", "Gudiya", "माचिस लगाई, और फुस्स! मेरा अनार तो जला ही नहीं!", ["Maachis lagaayi, aur FUSS!", "Mera ANAR to jala hi nahi!"], "girl of ten, disappointed, pouting"),
                ("sunny", "Sunny", "फुस्सी है! जा, झुक के देख, एक फूँक मार, जल जाएगा।", ["FUSSI hai! Ja, JHUK ke dekh,", "ek PHOONK maar, jal jaayega."], "teen cousin, careless, grinning")]),
    # 2 - close on the 'dead' anar: the ember the kids can't see
    dict(kind="story", layers=[("bg", GALI + ":blur"),
                               ("prop", "b-anar", 960, 900, 2.4, {"state": "dud"}),
                               ("glow", 975, 560, 200, "#ff7a2a", 0.35, True),
                               ("actor", "beti", 380, 600, 0.75, "happy", (1, 0.2), {"move": (160, 0, 0.1, 0.8), "walk": True})],
         tint=NIGHT, cam=(1.0, 1.16, 0.55, 0.55), chips=[("FUSE KE ANDAR... ABHI BHI LAAL", RED, "white", 0.8)],
         lines=[("beti", "Gudiya", "ठीक है, बस एक सेकंड... झुक के देखती हूँ।", ["Theek hai, bas EK second...", "JHUK ke dekhti hoon."], "girl, determined, tiptoeing closer"),
                ("beta", "Rahul", "गुड़िया! रुको, वहीं रुको!", ["GUDIYA! RUKO,", "WAHIN ruko!"], "teen brother shouting from a distance, alarmed")]),
    dict(kind="choice", hold=2.8, a=("WAAPAS JAAKE JALAO", "jhuk ke dekho, phoonk maaro"), b=("DOOR RAHO, RUKO", "fuse andar sulag sakta hai"),
         lines=[("narr", "", "आप क्या करते? फुस्सी अनार के पास वापस जाकर जलाते... या दूर रहकर इंतज़ार?",
                 ["Aap kya karte?", "FUSSI anar ke paas WAAPAS jaakar jalaate...", "ya DOOR reh kar intezaar?"], ASK)]),
    # 4 - Rahul pulls her back
    dict(kind="story", layers=[("bg", GALI),
                               ("prop", "b-anar", 1080, 880, 0.9, {"state": "dud"}),
                               ("actor", "beta", 560, 690, 0.52, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 760, 720, 0.42, "shock", (-1, 0.2), {"move": (-90, 0, 0, 0.3), "walk": True}),
                               ("glow", 1080, 760, 140, "#ff9a3d", 0.22, True)],
         tint=NIGHT, cam=(1.04, 1.14, 0.42, 0.6), chips=[("FUSSI PATAAKHA = ZINDA PATAAKHA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "जो अनार नहीं जला, उसका फ़्यूज़ अंदर सुलग सकता है। उसके पास कभी वापस नहीं जाना।", ["Jo anar nahi jala, uska FUSE andar sulag sakta hai.", "Uske paas KABHI waapas nahi jaana."], "teen brother, holding her hand, firm"),
                ("beti", "Gudiya", "पर भैया, वो तो बुझ गया था...", ["Par Bhaiya, wo to BUJH gaya tha..."], "girl, unsure")]),
    # 5 - reveal 1: it erupts exactly where she would have been bending
    dict(kind="story", layers=[("bg", GALI),
                               ("prop", "b-anar", 1080, 900, 1.4, {"state": "burst"}),
                               ("glow", 1080, 600, 420, "#ffc14d", 0.55, True),
                               ("actor", "beta", 500, 690, 0.52, "shock", (1, 0.2), {"pose": "cover"}),
                               ("actor", "beti", 660, 720, 0.42, "shock", (1, 0.2), {"pose": "cheeks"}),
                               ("actor", "sunny", 1540, 690, 0.5, "shock", (-1, 0.2), {"pose": "cheeks"})],
         tint=NIGHT, shake=(10, 1.4), red=True, cut=True, cam=(1.0, 1.3, 0.55, 0.62), angle="low", chips=[("ACHAANAK... POORA ANAR PHATA!", RED, "white", 0)],
         fx=[("thud", 0.1)],
         lines=[("beti", "Gudiya", "भैया! वो तो अब जला... मैं वहीं झुकी होती तो...", ["BHAIYA! Wo to AB jala...", "Main WAHIN jhuki hoti to..."], "girl, terrified, breathless"),
                ("sunny", "Sunny", "मेरा तो दिमाग़ ख़राब था जो फूँक मारने को बोला। सॉरी गुड़िया।", ["Mera to DIMAAG kharab tha jo PHOONK maarne ko bola.", "SORRY Gudiya."], "teen cousin, shaken, guilty")]),
    # 6 - Papa: wait, then water from a distance; Mummy: cotton clothes
    dict(kind="story", layers=[("bg", GALI),
                               ("prop", "balti", 860, 1060, 0.75, {}),
                               ("actor", "papa", 1000, 660, 0.58, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1300, 660, 0.58, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beti", 640, 730, 0.44, "sad", (1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.18, 0.6, 0.5), chips=[("15-20 MINUTE RUKO · PHIR DOOR SE PAANI", YEL, "#111", 0)],
         lines=[("papa", "Papa", "फुस्सी पटाख़े को बीस मिनट छोड़ दो। फिर दूर से पूरी बाल्टी पानी डालो, और सुबह उठाना।", ["FUSSI pataakhe ko 20 MINUTE chhod do.", "Phir DOOR se poori BALTI paani daalo,", "aur SUBAH uthaana."], "father, calm, serious"),
                ("mummy", "Mummy", "और गुड़िया, ये चमकीला लहंगा सिंथेटिक है, चिंगारी लगी तो चिपक के जलता है। सूती कुर्ता पहनो।", ["Aur Gudiya, ye chamkeela lehenga SYNTHETIC hai,", "chingari lagi to CHIPAK ke jalta hai.", "SOOTI kurta pehno."], "mother, firm but loving")]),
    # 7 - light beat on the roof: Sunny's 'safety kit'
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "balti", 560, 1040, 0.7, {"colour": "#c0392b"}),
                               ("actor", "sunny", 900, 660, 0.58, "happy", (1, 0.2), {"pose": "open"}),
                               ("prop", "b-agarbatti", 1040, 760, 1.0, {"ang": -25, "length": 300}),
                               ("actor", "dadi", 1400, 660, 0.58, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=(10, 15, 50, 0.5), cam=(1.0, 1.1, 0.6, 0.55), chips=[("CHHAT PAR · SUNNY KI 'SURAKSHA KIT'", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "देखो दादी! हाथ भर लंबी अगरबत्ती, बाल्टी में पानी, ये रेत। अब मैं हाथ भर दूर से जलाऊँगा।", ["Dekho Dadi! HAATH bhar lambi agarbatti,", "BALTI mein paani, ye RET.", "Ab main haath bhar DOOR se jalaaunga."], "teen boy, proud, showing off"),
                ("dadi", "Dadi", "वाह! दस मिनट में तू तो फ़ायर ब्रिगेड बन गया!", ["Waah! Das minute mein tu to", "FIRE BRIGADE ban gaya!"], "grandmother laughing, teasing")]),
    # 8 - the neighbours' rocket tips over; a spark hits Sunny's eye
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("actor", "sunny", 900, 660, 0.58, "pain", (1, 0.2), {"pose": "cover"}),
                               ("actor", "dadi", 1300, 660, 0.58, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("glow", 400, 500, 260, "#ffb84d", 0.35, True)],
         tint=(10, 15, 50, 0.5), shake=(10, 1.0), red=True, cut=True, cam=(1.06, 1.22, 0.52, 0.42), chips=[("PADOS KA ROCKET TEDHA UDA!", RED, "white", 0)],
         lines=[("sunny", "Sunny", "आह! मेरी आँख! कुछ गया आँख में, जल रही है!", ["AAH! Meri AANKH!", "Kuch gaya aankh mein, JAL rahi hai!"], "teen boy screaming, hands over his eye"),
                ("dadi", "Dadi", "ज़ोर से मल दे बेटा, निकल जाएगा! रुक, मैं गुलाबजल और घी लाती हूँ।", ["ZOR se mal de beta, nikal jaayega!", "Ruk, main GULAABJAL aur GHEE laati hoon."], "grandmother, panicking, meaning well")]),
    dict(kind="choice", hold=2.8, a=("MALO, GHEE DAALO", "nikal jaayega"), b=("MALO MAT, DHAKO, HOSPITAL", "aankh mein kuch nahi daalna"),
         lines=[("narr", "", "आँख में चिंगारी। आप क्या करते? मलते और घी डालते... या बिना छुए ढककर सीधे अस्पताल?",
                 ["Aankh mein CHINGARI. Aap kya karte?", "MALTE aur ghee daalte...", "ya bina CHHUE dhak kar seedhe HOSPITAL?"], ASK)]),
    # 10 - Rahul: don't rub, don't put anything, cover lightly, go
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("actor", "beta", 620, 660, 0.58, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "sunny", 900, 660, 0.58, "pain", (-1, 0.2), {"pose": "cover"}),
                               ("actor", "dadi", 1360, 660, 0.58, "worried", (-1, 0.2), {"pose": "clasp"})],
         tint=(10, 15, 50, 0.5), cam=(1.0, 1.1, 0.42, 0.55), chips=[("MALNA NAHI · KUCH DAALNA NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सनी, आँख मत मलना! दादी, घी नहीं, कुछ भी नहीं डालना। मलने से आँख पर खरोंच पड़ती है।", ["Sunny, aankh mat MALNA!", "Dadi, GHEE nahi, KUCH bhi nahi daalna.", "Malne se aankh pe KHAROCH padti hai."], "teen boy, urgent, firm"),
                ("beta", "Rahul", "ये साफ़ कप हल्के से ऊपर रखो, दबाना नहीं। पापा, गाड़ी निकालो, आँख के अस्पताल!", ["Ye saaf CUP halke se upar rakho, DABAANA nahi.", "Papa, gaadi nikalo, AANKH ke hospital!"], "teen boy, steady, taking charge")]),
    # 11 - eye hospital: reveal 2 + burns rule
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1200, 640, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 760, 650, 0.6, "sad", (1, 0.2)),
                               ("actor", "papa", 460, 640, 0.6, "worried", (1, 0.2))],
         cam=(1.0, 1.1, 0.6, 0.55), chips=[("AANKH KA EMERGENCY · RAAT 10:15", "white", "#111", 0)], fx=[("door_open", 0.1, -10)],
         lines=[("doctor", "Doctor", "बारूद का कण पुतली के पास चिपका था। मलते, तो ये आँख की पारदर्शी परत को छील देता।", ["BAAROOD ka kan putli ke paas chipka tha.", "MALTE, to ye aankh ki PARAT ko chheel deta."], "eye doctor, calm, serious"),
                ("doctor", "Doctor", "और कहीं जल जाए, तो बीस मिनट तक नल का ठंडा बहता पानी। बर्फ़ नहीं, कुछ लगाना नहीं।", ["Aur kahin JAL jaaye, to 20 MINUTE", "nal ka thanda BEHTA paani.", "BARF nahi, kuch lagaana nahi."], "doctor, clear")]),
    # 12 - light beat: the eye patch
    dict(kind="story", layers=[("bg", "hospital:blur"),
                               ("actor", "sunny", 760, 560, 0.95, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "beti", 1360, 640, 0.75, "happy", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.5, 0.45), chips=[("AANKH BACH GAYI · 2 DIN PATTI", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "आँख पे पट्टी! अब मैं समुद्री डाकू सनी!", ["Aankh pe PATTI!", "Ab main SAMUDRI DAAKU Sunny!"], "teen boy, joking, relieved"),
                ("beti", "Gudiya", "डाकू नहीं, अब तुम पटाख़ों से दूर रहने वाले सनी!", ["Daaku nahi, ab tum PATAAKHON se", "DOOR rehne wale Sunny!"], "little girl giggling")]),
    # 13 - the morning after: the cracker hunt
    dict(kind="story", layers=[("bg", "b-diwali-subah"),
                               ("actor", "dost", 760, 690, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1100, 730, 0.42, "worried", (-1, 0.2)),
                               ("prop", "b-anar", 940, 920, 0.6, {"state": "wet"})],
         cam=(1.0, 1.1, 0.5, 0.6), chips=[("AGLI SUBAH 7 BAJE · GALI MEIN ADHJALE PATAAKHE", "white", "#111", 0)],
         title=[("AGLI SUBAH", "white", 100), ("ADHJALE PATAAKHE...", YEL, 100)],
         lines=[("dost", "Golu", "गुड़िया, सब अधजले पटाख़े इकट्ठे करो! सबका बारूद एक में भरेंगे, मेगा बम बनेगा!", ["Gudiya, sab ADHJALE pataakhe ikatthe karo!", "Sabka BAAROOD ek mein bharenge,", "MEGA BOMB banega!"], "neighbour boy, excited, scheming")]),
    dict(kind="choice", hold=2.6, a=("BAAROOD IKATTHA KARO", "mega bomb banega"), b=("CHHOONA MAT, BADON KO BATAO", "paani ki balti mein daalo"),
         lines=[("narr", "", "आप क्या करते? अधजले पटाख़ों का बारूद इकट्ठा करते... या बिना छुए बड़ों को बताते?",
                 ["Aap kya karte?", "Adhjale pataakhon ka BAAROOD ikattha karte...", "ya bina CHHUE BADON ko bataate?"], ASK)]),
    # 15 - reveal 3: Mishra Dadaji's hand
    dict(kind="story", layers=[("bg", "b-diwali-subah"),
                               ("actor", "kaka", 1220, 640, 0.6, "sad", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 700, 690, 0.5, "shock", (1, 0.2)),
                               ("actor", "beti", 900, 730, 0.42, "worried", (1, 0.2))],
         cam=(1.04, 1.16, 0.65, 0.5), chips=[("MISHRA DADAJI KI DO UNGLIYAN", RED, "white", 0)],
         lines=[("kaka", "Mishra Dadaji", "पचास साल पहले मैंने भी यही किया था, बारूद भर के। ये देखो, दो उँगलियाँ नहीं हैं।", ["PACHAAS saal pehle maine bhi yahi kiya tha.", "Ye dekho, DO UNGLIYAN nahi hain."], "old man, quiet, heavy"),
                ("kaka", "Mishra Dadaji", "अधजले पटाख़े पानी की बाल्टी में डुबाओ, फिर कूड़ा गाड़ी में। हाथ से खोलना कभी नहीं।", ["Adhjale pataakhe PAANI ki balti mein dubaao,", "phir KOODA gaadi mein.", "Haath se KHOLNA kabhi nahi."], "old man, firm, kind")]),
    # 16 - warm close
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 760, 720, 0.46, "happy", (1, 0.2)),
                               ("actor", "beta", 1000, 670, 0.56, "relief", (-1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 1280, 670, 0.56, "happy", (-1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.1, 0.55, 0.55), chips=[("BHAI DOOJ KI SUBAH", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "भैया, कल रात आपने मेरा हाथ न पकड़ा होता तो...", ["Bhaiya, kal raat aapne mera HAATH na pakda hota to..."], "little girl, emotional, hugging"),
                ("beta", "Rahul", "इसीलिए तो भाई हूँ। अब टीका लगाओ, मिठाई मेरी!", ["ISIILIYE to bhai hoon.", "Ab TEEKA lagao, MITHAAI meri!"], "teen brother, warm, teasing"),
                ("sunny", "Sunny", "और मेरी मिठाई? मैंने तो एक आँख की क़ुर्बानी दी!", ["Aur meri mithaai?", "Maine to EK AANKH ki qurbaani di!"], "teen cousin with an eye patch, dramatic, everyone laughs")]),
    dict(kind="steps", steps_title="PATAAKHE: YAAD RAKHO",
         steps=["FUSSI PATAAKHA? WAAPAS MAT JAAO", "20 MIN RUKO · PHIR PAANI", "LAMBI AGARBATTI · HAATH BHAR DOOR", "SOOTI KAPDE · BALTI PAANI + RET",
                "BADE SAATH RAHEIN", "AANKH MEIN CHOT? MALO MAT · HOSPITAL", "JALE? 20 MIN BEHTA PAANI", "ADHJALE PATAAKHE CHHOONA MAT"],
         lines=[("narr", "", "जो पटाख़ा नहीं जला, उसके पास वापस मत जाओ, दोबारा मत जलाओ। बीस मिनट रुककर दूर से पानी डालो। हाथ भर लंबी अगरबत्ती से, दूर खड़े होकर जलाओ। सूती कपड़े पहनो, पास में पानी और रेत की बाल्टी रखो, और बच्चों के साथ बड़े रहें। आँख में चोट लगे तो मलो मत, कुछ मत डालो, हल्के से ढककर सीधे अस्पताल। जल जाए तो बीस मिनट बहता ठंडा पानी। और अधजले पटाख़े कभी मत छुओ।",
                 ["Fussi pataakha? WAAPAS mat jaao.", "20 min ruko, phir PAANI.", "LAMBI agarbatti, haath bhar DOOR.", "SOOTI kapde, balti PAANI + RET.",
                  "BADE saath rahein.", "Aankh mein chot? MALO mat, HOSPITAL.", "Jale? 20 min BEHTA paani.", "ADHJALE pataakhe CHHOONA mat."], None)]),
    dict(kind="outro", layers=[("bg", GALI),
                               ("actor", "kaka", 420, 680, 0.52, "happy", (1, 0.2)),
                               ("actor", "papa", 640, 670, 0.54, "happy", (1, 0.2)),
                               ("actor", "mummy", 860, 670, 0.54, "happy", (1, 0.2)),
                               ("actor", "beti", 1060, 730, 0.44, "happy", (-1, 0.2)),
                               ("actor", "beta", 1240, 680, 0.52, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 1460, 680, 0.52, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("FUSSI PATAAKHA: AAP KYA KARTE?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में दिवाली पर पानी की बाल्टी तैयार रहती है? कमेंट में बताओ, और ये वीडियो हर बच्चे को दिखाओ।",
                 ["Aapke ghar mein Diwali pe PAANI ki BALTI taiyaar rehti hai?", "COMMENT mein batao, aur har BACHCHE ko dikhao."], None)]),
], seo=dict(
    title="Anar Nahi Jala... Waapas Jaake Dekhoge? Diwali Ki Raat Ki Galti 😱🎇 | Raat Ki Kahaani",
    description=("दिवाली की रात, गुड़िया का अनार 'फुस्स' हो गया। सनी कहता है 'झुक के फूँक मार, जल जाएगा!' "
                 "फिर छत पर पड़ोस का रॉकेट टेढ़ा उड़ा, और अगली सुबह गली में अधजले पटाख़ों का 'मेगा बम' प्लान। आप क्या करते?\n\n"
                 "✅ पटाख़ों में सुरक्षा:\n"
                 "1. जो पटाख़ा नहीं जला, उसके पास वापस मत जाओ, दोबारा मत जलाओ\n"
                 "2. 15-20 मिनट रुको, फिर दूर से बाल्टी भर पानी डालो\n"
                 "3. हाथ भर लंबी अगरबत्ती से, झुके बिना, दूर से जलाओ\n"
                 "4. सूती कपड़े पहनो; पास में पानी और रेत की बाल्टी\n"
                 "5. बच्चों के साथ हमेशा बड़े रहें\n"
                 "6. आँख में चोट/कण: मलो मत, घी-गुलाबजल कुछ मत डालो, हल्के से ढककर तुरंत अस्पताल\n"
                 "7. जलने पर: 20 मिनट नल का ठंडा बहता पानी; बर्फ़, टूथपेस्ट नहीं\n"
                 "8. अधजले पटाख़े मत छुओ, बारूद मत निकालो; पानी में डुबाकर फेंको\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #diwalisafety #firecrackers #2danimation"),
    tags=["diwali firecracker safety", "raat ki kahani", "hindi animated story", "dud cracker danger", "eye injury firecracker",
          "diwali story hindi", "anar pataakha", "child safety hindi", "family story hindi", "moral story hindi"]))
