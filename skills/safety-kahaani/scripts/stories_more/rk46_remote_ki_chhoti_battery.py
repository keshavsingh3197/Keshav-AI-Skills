"""RK-46  A toddler swallows the coin cell from the TV remote and seems perfectly fine (storyboard: storyboards/rk46_remote_ki_chhoti_battery.md)
Safety lines follow paediatric emergency guidance (IAP / AIIMS, poison-centre advice): a swallowed button battery can
burn the food pipe within about two hours even when the child looks well; go to emergency at once, take the packet;
do not make the child vomit, give nothing to eat or drink unless a doctor says so; tape battery covers, keep spares
locked away, store used cells safely. (RK-15 covered a coin and choking; here there is no choking, which is the trap.)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

STORY = dict(slug="rk46_remote_ki_chhoti_battery", thumb=dict(scene=9, face=("mummy", "shock", 1660, 600, 1.0),
                                                              text=[("BACHCHI HAS RAHI HAI...", "white", 110), ("PAR BATTERY ANDAR!", RED, 130)]),
             scenes=[
    # 1 - hook: the remote is dead and its battery is missing
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "papa", 760, 620, 0.64, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("prop", "b-remote", 1110, 940, 0.5, {"open": True, "cell": False}),
                               ("actor", "beti", 1360, 760, 0.34, "happy", (-1, 0.2), {"pose": "clasp"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.55), chips=[("RAAT 8:15 · CRICKET KA FINAL", "white", "#111", 0)],
         title=[("RAAT 8:15", "white", 110), ("BATTERY KAHAN GAYI?", YEL, 100)],
         lines=[("papa", "Papa", "ये रिमोट फिर बंद! और इसका ढक्कन खुला क्यों है? वो छोटी गोल बैटरी कहाँ गई?", ["Ye REMOTE phir band!", "Aur iska DHAKKAN khula kyun hai?", "Wo CHHOTI GOL battery kahan gayi?"], "father, irritated, the match is on"),
                ("beti", "Pinky", "चमक चमक!", ["CHAMAK chamak!"], "two-year-old toddler babbling happily, clapping")]),
    # 2 - close on the empty slot; Rahul remembers
    dict(kind="story", layers=[("bg", "flat-night:blur"),
                               ("prop", "b-remote", 900, 560, 1.4, {"open": True, "cell": False}),
                               ("glow", 1160, 560, 160, "#ffffff", 0.2)],
         tint=NIGHT, cam=(1.0, 1.14, 0.6, 0.5), chips=[("KHAALI KHAANA · CELL GAAYAB", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "पापा... पिंकी अभी रिमोट से खेल रही थी। उसने कुछ चमकदार मुँह में डाला था, मुझे लगा सिक्का है।", ["Papa... Pinky abhi REMOTE se khel rahi thi.", "Usne kuch CHAMAKDAAR muh mein daala tha,", "mujhe laga SIKKA hai."], "teen son, slowly realising, worried")]),
    # 3 - she looks fine: the trap
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "mummy", 760, 620, 0.64, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1000, 760, 0.34, "happy", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 1300, 620, 0.64, "happy", (-1, 0.2), {"pose": "gesture"})],
         tint=NIGHT, cam=(1.04, 1.16, 0.55, 0.55), chips=[("NA KHAANSI · NA RONA · BILKUL KHUSH", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "पिंकी, मुँह खोलो... कुछ नहीं है। देखो, हँस रही है, खाँस भी नहीं रही।", ["Pinky, muh kholo... KUCH nahi hai.", "Dekho, HAS rahi hai, KHAANS bhi nahi rahi."], "mother, checking, half relieved"),
                ("papa", "Papa", "सीधा पेट में गई होगी। कल पॉटी में निकल जाएगी, सिक्के भी तो निकल जाते हैं। मैच देखने दो।", ["Seedha PET mein gayi hogi. Kal POTTY mein nikal jaayegi,", "sikke bhi to nikal jaate hain. MATCH dekhne do."], "father, dismissive, eyes on the TV")]),
    dict(kind="choice", hold=2.8, a=("THEEK HAI, SUBAH DEKHENGE", "bachchi to khush hai"), b=("ABHI EMERGENCY", "battery sikka nahi hai"),
         lines=[("narr", "", "बच्ची हँस रही है, साँस ठीक है। आप क्या करते? सुबह देखते... या अभी, इसी वक़्त इमरजेंसी?",
                 ["Bachchi HAS rahi hai, saans theek hai.", "Aap kya karte? SUBAH dekhte...", "ya ABHI, isi waqt EMERGENCY?"], ASK)]),
    # 5 - Rahul: a battery is not a coin
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beta", 700, 630, 0.62, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 1020, 620, 0.64, "shock", (-1, 0.2)),
                               ("actor", "mummy", 1560, 620, 0.64, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.5), chips=[("BATTERY ≠ SIKKA · 2 GHANTE", RED, "white", 0)],
         lines=[("beta", "Rahul", "नहीं पापा! ये सिक्का नहीं, बैटरी है। खाने की नली में अटकी, तो दो घंटे में अंदर जला देती है, बिना खाँसी, बिना रोए।", ["NAHI Papa! Ye sikka nahi, BATTERY hai.", "Khaane ki NALI mein atki, to DO GHANTE mein andar jala deti hai,", "bina khaansi, bina roye."], "teen son, urgent, firm"),
                ("mummy", "Mummy", "बैटरी का पैकेट भी ले लो, डॉक्टर को दिखाना है। चलो!", ["Battery ka PACKET bhi le lo,", "DOCTOR ko dikhana hai. CHALO!"], "mother, grabbing keys, decisive")]),
    # 6 - in the car: two kind, wrong ideas
    dict(kind="story", layers=S.car(papa="worried", mummy="worried", beta="worried", beti="happy"),
         cam=(1.0, 1.06, 0.5, 0.5), chips=[("HOSPITAL KI TARAF · 8:31", "white", "#111", 0)], fx=[("horn", 0.4, -12)],
         lines=[("papa", "Papa", "एक केला खिला दो, बैटरी नीचे खिसक जाएगी!", ["Ek KELA khila do,", "battery NEECHE khisak jaayegi!"], "father driving fast, anxious"),
                ("mummy", "Mummy", "या उँगली डालके उल्टी करवा दूँ? बाहर आ जाएगी!", ["Ya UNGLI daal ke ULTI karwa doon?", "BAAHAR aa jaayegi!"], "mother, desperate, turning back")]),
    dict(kind="choice", hold=2.6, a=("KELA KHILAO / ULTI KARWAO", "battery khisak jaayegi"), b=("KUCH NAHI, SEEDHA HOSPITAL", "muh se kuch nahi"),
         lines=[("narr", "", "आप क्या करते? केला खिलाते या उल्टी करवाते... या मुँह से कुछ नहीं, सीधा अस्पताल?",
                 ["Aap kya karte?", "KELA khilaate ya ULTI karwaate...", "ya muh se KUCH nahi, seedha HOSPITAL?"], ASK)]),
    # 8 - Rahul in the back seat
    dict(kind="story", layers=S.car(papa="worried", mummy="shock", beta="worried", beti="happy", bopts={"pose": "stop"}),
         cam=(1.08, 1.26, 0.45, 0.4), chips=[("MUH SE KUCH NAHI · ULTI NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "कुछ खिलाना-पिलाना नहीं, उल्टी भी नहीं! उल्टी में बैटरी साँस की नली में जा सकती है।", ["Kuch khilaana-pilaana NAHI, ULTI bhi nahi!", "Ulti mein battery SAANS ki nali mein ja sakti hai."], "teen son, firm from the back seat"),
                ("beta", "Rahul", "और पेट भरा हो तो बेहोशी देकर निकालने में देर होती है। बस गाड़ी चलाओ, पापा।", ["Aur PET bhara ho to behoshi deke nikaalne mein DER hoti hai.", "Bas GAADI chalao, Papa."], "teen son, calmer")]),
    # 9 - the X-ray: reveal 1
    dict(kind="story", layers=[("bg", "hospital"),
                               ("prop", "b-xray", 760, 400, 0.85, {}),
                               ("actor", "doctor", 1180, 640, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "mummy", 1500, 640, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"})],
         cam=(1.0, 1.12, 0.5, 0.45), chips=[("X-RAY · 'DOHRA GHERA' = BATTERY", RED, "white", 0)],
         lines=[("doctor", "Doctor", "ये दोहरा घेरा देखिए, सिक्के में ये नहीं होता। बैटरी खाने की नली में अटकी है, यहाँ गले के नीचे।", ["Ye DOHRA GHERA dekhiye, SIKKE mein ye nahi hota.", "Battery khaane ki NALI mein atki hai,", "yahan GALE ke neeche."], "doctor, calm, fast, pointing at the film"),
                ("doctor", "Doctor", "बच्चे ठीक दिखते हैं, इसलिए लोग सुबह तक रुकते हैं। तब तक ये नली में छेद कर देती है। अभी एंडोस्कोपी।", ["Bachche THEEK dikhte hain, isliye log SUBAH tak rukte hain.", "Tab tak ye nali mein CHHED kar deti hai.", "ABHI endoscopy."], "doctor, grave, decisive")]),
    # 10 - the wait, then reveal 2
    dict(kind="story", layers=[("bg", "hospital:blur"),
                               ("actor", "papa", 660, 600, 0.75, "sad", (1, 0.2), {"pose": "pray"}),
                               ("actor", "doctor", 1280, 600, 0.75, "relief", (-1, 0.2), {"pose": "open"})],
         cam=(1.04, 1.18, 0.5, 0.45), chips=[("RAAT 9:40 · ENDOSCOPY KE BAAD", "white", "#111", 0)], fx=[("door_open", 0.1, -10)],
         lines=[("doctor", "Doctor", "निकल गई। नली पर बस हल्का सा लाल निशान। सवा घंटे में ले आए, और कुछ खिलाया नहीं, तो तुरंत निकाल सके।", ["NIKAL gayi. Nali pe bas HALKA sa laal nishaan.", "Sawa GHANTE mein le aaye, aur kuch KHILAAYA nahi,", "to TURANT nikaal sake."], "doctor, relieved, kind"),
                ("papa", "Papa", "और मैं... मैच देख रहा था।", ["Aur main... MATCH dekh raha tha."], "father, ashamed, voice breaking")]),
    # 11 - light beat
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "papa", 700, 620, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 960, 760, 0.34, "happy", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 1220, 620, 0.62, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.1, 0.55, 0.55), chips=[("PINKY BILKUL THEEK", "white", "#111", 0)],
         lines=[("papa", "Papa", "आज से इस घर में रिमोट बंद। मैं ख़ुद उठ के चैनल बदलूँगा!", ["Aaj se is ghar mein REMOTE band.", "Main KHUD uth ke channel badlunga!"], "father, solemn vow, comic"),
                ("mummy", "Mummy", "चलो, इसी बहाने बीस साल में पहली बार कसरत!", ["Chalo, isi bahaane BEES saal mein", "pehli baar KASRAT!"], "mother, laughing, teasing"),
                ("beti", "Pinky", "पापा, चमक चमक!", ["Papa, CHAMAK chamak!"], "toddler, giggling")]),
    # 12 - next day: 'just put it up high'
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 900, 620, 0.64, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 600, 630, 0.62, "worried", (1, 0.2))],
         cam=(1.04, 1.16, 0.6, 0.45), chips=[("AGLE DIN · ALMARI KE UPAR", "white", "#111", 0)],
         lines=[("papa", "Papa", "बस, रिमोट अलमारी के ऊपर रख दिया। अब पिंकी का हाथ वहाँ तक कहाँ पहुँचेगा!", ["Bas, remote ALMARI ke upar rakh diya.", "Ab Pinky ka haath WAHAN tak kahan pahunchega!"], "father, satisfied")]),
    dict(kind="choice", hold=2.6, a=("BAS UPAR RAKH DO", "haath nahi pahunchega"), b=("TAPE + TAALA + POORA GHAR CHECK", "dhakkan bandh, spare locked"),
         lines=[("narr", "", "आप क्या करते? बस ऊपर रख देते... या ढक्कन पर टेप, बैटरियाँ ताले में, और पूरा घर चेक?",
                 ["Aap kya karte? Bas UPAR rakh dete...", "ya dhakkan pe TAPE, batteriyaan TAALE mein,", "aur POORA ghar check?"], ASK)]),
    # 14 - reveal 3: two-year-olds climb
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "stool", 1180, 1040, 0.9, {}),
                               ("actor", "beti", 1180, 640, 0.34, "happy", (1, 0.2), {"pose": "point", "dir": 1, "move": (0, -40, 0, 0.6)}),
                               ("actor", "beta", 820, 630, 0.62, "shock", (1, 0.2), {"pose": "stop", "move": (180, 0, 0.3, 0.8), "walk": True})],
         shake=(5, 1.0), cam=(1.0, 1.14, 0.6, 0.5), chips=[("10 MINUTE BAAD · STOOL KHEENCH LIYA!", RED, "white", 0)],
         lines=[("beta", "Rahul", "पिंकी! नीचे! पापा, देखो, स्टूल खींच के चढ़ गई। दो साल के बच्चे चढ़ना सीख जाते हैं!", ["PINKY! Neeche!", "Papa, dekho, STOOL kheench ke chadh gayi.", "Do saal ke bachche CHADHNA seekh jaate hain!"], "teen son, lunging to catch her")]),
    # 15 - tape, lock, and the hidden cells around the house
    dict(kind="story", layers=[("bg", "flat-day:blur"),
                               ("prop", "b-remote", 720, 560, 1.1, {"open": False, "cell": False, "taped": True}),
                               ("prop", "b-cellpack", 1380, 560, 1.1, {"locked": True})],
         cam=(1.0, 1.08, 0.5, 0.5), chips=[("DHAKKAN PE TAPE · SPARE CELL TAALE MEIN", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "ढक्कन पर मोटा टेप, और नई-पुरानी सारी बैटरियाँ इस ताले वाले डिब्बे में।", ["Dhakkan pe mota TAPE,", "aur nayi-puraani saari batteriyaan is TAALE wale dibbe mein."], "teen son, practical"),
                ("mummy", "Mummy", "और कार की चाबी, रसोई का तराज़ू, थर्मामीटर, गाने वाले कार्ड, खिलौने... सबमें यही बैटरी है।", ["Aur CAR ki chaabi, rasoi ka TARAAZU, THERMOMETER,", "gaane wale CARD, khilone...", "sabmein yahi battery hai."], "mother, counting on her fingers")]),
    # 16 - warm close
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "mummy", 760, 620, 0.64, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 980, 760, 0.34, "happy", (-1, 0.2)),
                               ("actor", "beta", 1240, 630, 0.62, "happy", (-1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.5), chips=[("RAAT · SAB GHAR PAR", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "एक छोटी सी बैटरी, और बस दो घंटे। तू न होता तो हम सुबह का इंतज़ार करते।", ["Ek CHHOTI si battery, aur bas DO GHANTE.", "Tu na hota to hum SUBAH ka intezaar karte."], "mother, emotional, hugging her son"),
                ("beta", "Rahul", "इसलिए याद रखना: बैटरी निगली, तो तुरंत, चाहे बच्चा हँसता रहे।", ["Isliye yaad rakhna: battery NIGLI,", "to TURANT, chahe bachcha HASTA rahe."], "teen son, gentle")]),
    dict(kind="steps", steps_title="BUTTON BATTERY: YAAD RAKHO",
         steps=["NIGLI? TURANT EMERGENCY", "BACHCHA THEEK DIKHE TAB BHI", "2 GHANTE MEIN NALI JALTI HAI", "ULTI MAT KARWAO",
                "KUCH KHILAO-PILAO MAT", "PACKET DOCTOR KO DIKHAO", "DHAKKAN PE TAPE · SPARE TAALE MEIN", "UPAR RAKHNA KAAFI NAHI"],
         lines=[("narr", "", "बच्चा बटन वाली बैटरी निगल ले, तो तुरंत इमरजेंसी, चाहे वो बिलकुल ठीक दिखे। खाने की नली में अटकी बैटरी दो घंटे में अंदर जला सकती है। उल्टी मत करवाओ, और डॉक्टर के कहे बिना कुछ खिलाओ-पिलाओ मत। बैटरी का पैकेट साथ ले जाओ। रिमोट और खिलौनों के ढक्कन पर टेप लगाओ, नई और पुरानी बैटरियाँ ताले में रखो। सिर्फ़ ऊपर रखना काफ़ी नहीं, बच्चे चढ़ जाते हैं।",
                 ["Nigli? TURANT emergency.", "Bachcha THEEK dikhe tab bhi.", "2 GHANTE mein nali jalti hai.", "ULTI mat karwao.",
                  "Kuch KHILAO-PILAO mat.", "PACKET doctor ko dikhao.", "Dhakkan pe TAPE, spare TAALE mein.", "UPAR rakhna kaafi NAHI."], None)]),
    dict(kind="outro", layers=[("bg", "flat-night"),
                               ("actor", "papa", 620, 620, 0.62, "happy", (1, 0.2)),
                               ("actor", "mummy", 860, 620, 0.62, "happy", (1, 0.2)),
                               ("actor", "beti", 1060, 760, 0.34, "happy", (-1, 0.2)),
                               ("actor", "beta", 1280, 630, 0.6, "happy", (-1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKE REMOTE PE TAPE HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में किन-किन चीज़ों में ये छोटी बैटरी है? कमेंट में गिनो, और ये वीडियो हर छोटे बच्चे वाले घर को भेजो।",
                 ["Aapke ghar mein kin cheezon mein ye CHHOTI battery hai?", "COMMENT mein gino, aur har CHHOTE BACHCHE wale ghar ko bhejo."], None)]),
], seo=dict(
    title="Remote Ki Chhoti Battery Nigal Li! Bachchi Has Rahi Hai... Subah Tak Rukoge? 😨🔋 | Raat Ki Kahaani",
    description=("क्रिकेट का फ़ाइनल, और रिमोट बंद। उसकी छोटी गोल बैटरी ग़ायब है, और दो साल की पिंकी हँस-हँस कर 'चमक चमक' कह रही है। "
                 "न खाँसी, न रोना... पापा कहते हैं 'कल पॉटी में निकल जाएगी।' आप क्या करते?\n\n"
                 "✅ बटन बैटरी निगल ली तो:\n"
                 "1. तुरंत इमरजेंसी, चाहे बच्चा बिलकुल ठीक दिखे, हँस-खेल रहा हो\n"
                 "2. खाने की नली में अटकी बैटरी लगभग 2 घंटे में अंदर जला सकती है; ये सिक्के जैसी नहीं\n"
                 "3. उल्टी मत करवाओ\n"
                 "4. डॉक्टर के कहे बिना कुछ खिलाओ-पिलाओ मत\n"
                 "5. बैटरी का पैकेट/डिवाइस साथ ले जाओ\n"
                 "6. रिमोट, खिलौने, चाबी के ढक्कन पर टेप; पेंच वाले ढक्कन बेहतर\n"
                 "7. नई और पुरानी बैटरियाँ ताले वाले डिब्बे में; सिर्फ़ ऊपर रखना काफ़ी नहीं\n"
                 "8. कार की चाबी, तराज़ू, थर्मामीटर, म्यूज़िकल कार्ड: सबमें ये बैटरी होती है · मदद: 108 / 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #buttonbattery #childsafety #2danimation"),
    tags=["button battery swallowed", "raat ki kahani", "hindi animated story", "coin cell battery danger", "toddler safety home",
          "battery nigal li", "parenting tips hindi", "child safety hindi", "family story hindi", "moral story hindi"]))
