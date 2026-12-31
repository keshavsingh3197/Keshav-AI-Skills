"""
POV Safety series episodes for KESHAV ANIM FF.  Each line: (voice key, caption speaker, Devanagari for TTS, Hinglish caption chunks).
Facts follow standard first-aid / manufacturer guidance; keep them accurate when adding episodes.
"""
W_ = ("white", "#111", 0)

DISCLAIMER = ("\n\n⚠️ Yeh video sirf jaankari ke liye hai. Emergency mein turant 112 / 108 call karein aur doctor se salah lein."
              "\n🎨 POV Safety Series — har roz dopahar 12:30 baje naya short. Subscribe karein!")

EP01 = dict(slug="ep01_cooker", scenes=[
    dict(kind="story", bg="kitchen", hiss=0.02, cam=(1.0, 1.07, 0.5, 0.55),
         props=[("cooker", 660, 1095, 1.0, {})], actors=[("mummy", 235, 820, 0.95, "worried", (1, 0.2))],
         steam=[(495, 840, -1), (825, 840, 1)], steam_k=0.8,
         chips=[("RAAT 9:10 · KITCHEN", "white", "#111", 0)],
         title=[("COOKER", "white", 120), ("KHOLOGE?", "#ffd23f", 170)],
         lines=[("narr", "", "रात के नौ बजे। कुकर चढ़े बीस मिनट हो गए... और एक भी सीटी नहीं आई।",
                 ["Raat 9 baje. Cooker chadhe 20 minute ho gaye...", "...aur ek bhi SEETI nahi aayi."])]),
    dict(kind="story", bg="kitchen:blur", hiss=0.05, cam=(1.05, 1.1, 0.5, 0.52), jitter=6,
         props=[("cooker", 470, 1300, 2.0, {"lid_rattle": 3})],
         steam=[(150, 800, -1), (790, 800, 1), (470, 640, 0)], steam_s=2.0, steam_k=1.2,
         chips=[("20 MIN  ·  SEETI: 0", "#ffd23f", "#111", 0), ("KINARE SE BHAAP!", "white", "#111", 1.0)],
         lines=[("narr", "", "ढक्कन के किनारे से भाप निकल रही है... और कुकर हिल रहा है।",
                 ["Dhakkan ke kinare se BHAAP nikal rahi hai...", "...aur cooker HIL raha hai."])]),
    dict(kind="story", bg="kitchen:blur", hiss=0.03, cam=(1.0, 1.05, 0.5, 0.5),
         props=[("cooker", 1010, 1820, 1.7, {})], actors=[("mummy", 470, 860, 1.85, "worried", (1, 0.5))],
         steam=[(740, 1400, -1), (1060, 1400, 1)], steam_s=1.6,
         chips=[("MUMMY KA PLAN:", "white", "#111", 0), ("DHAKKAN KHOLO?", "#ffd23f", "#111", 0)],
         lines=[("mummy", "Mummy", "रुको, ढक्कन खोल के देखती हूँ... दाल जल ना जाए।",
                 ["Ruko, dhakkan KHOL ke dekhti hoon...", "...daal jal na jaaye."])]),
    dict(kind="choice", hold=2.6, a=("DHAKKAN KHOLO", "abhi, isi waqt"), b=("GAS BAND + RUKO", "thanda hone do"),
         lines=[("narr", "", "आप क्या करोगे? ढक्कन खोलोगे... या रुकोगे?", ["Aap kya karoge?", "Dhakkan KHOLOGE... ya RUKOGE?"])]),
    dict(kind="story", bg="kitchen", red=True, cam=(1.08, 1.08, 0.5, 0.5), shake=(22, 1.5),
         props=[("cooker", 660, 1095, 1.0, {"lid_rattle": 30})], actors=[("mummy", 235, 820, 0.95, "shock", (1, -0.3))],
         steam=[(495, 840, -1.5), (825, 840, 1.5), (660, 800, 0), (580, 820, -0.6)], steam_s=1.4, steam_k=2.0, steam_n=22,
         chips=[("GALTI #1", "#ff3b30", "white", 0), ("PRESSURE ABHI BAAKI HAI", "white", "#111", 0)], xmark=True,
         lines=[("narr", "", "ढक्कन खोलना सबसे बड़ी गलती है। अंदर अभी भी प्रेशर है, उबलती दाल और भाप सीधे चेहरे पर आ सकती है।",
                 ["Dhakkan kholna sabse BADI GALTI hai.", "Andar abhi bhi PRESSURE hai...",
                  "...ubalti daal aur bhaap seedha CHEHRE pe."])]),
    dict(kind="steps", steps=["GAS BAND KARO", "KHUD THANDA HONE DO", "SEETI HAATH SE MAT UTHAO", "VENT PIPE + RUBBER SAAF"],
         lines=[("narr", "", "सही तरीका: पहले गैस बंद करो। कुकर को अपने आप ठंडा होने दो। सीटी हाथ से मत उठाओ। ठंडा होने के बाद वेंट पाइप और रबर साफ़ करो।",
                 ["Sahi tarika: pehle GAS BAND karo.", "Cooker ko KHUD thanda hone do.", "Seeti haath se MAT uthao.",
                  "Thanda hone ke baad VENT PIPE aur rubber saaf karo."])]),
    dict(kind="outro", bg="kitchen", cam=(1.06, 1.01, 0.5, 0.55),
         props=[("cooker", 660, 1095, 1.0, {"flame_on": False})], actors=[("mummy", 235, 820, 0.95, "happy", (0.4, 0))],
         steam=[(660, 780, 0)], steam_s=0.8, steam_k=0.3, steam_n=8,
         chips=[("SEETI NAHI = VENT / RUBBER CHECK", "#ffd23f", "#111", 0)],
         lines=[("narr", "", "किनारे से भाप और सीटी नहीं, मतलब वेंट पाइप या रबर में दिक्कत है। आप क्या करते? कमेंट में बताओ।",
                 ["Kinare se bhaap + seeti nahi = VENT ya RUBBER kharab.", "Aap kya karte? COMMENT mein batao."])]),
], seo=dict(
    title="Cooker Ki Seeti Nahi Aayi… Dhakkan Khologe? 😨 | POV Safety EP-01 #shorts",
    description="रात के 9 बजे, 20 मिनट से कुकर चढ़ा है पर एक भी सीटी नहीं… किनारे से भाप निकल रही है। मम्मी ढक्कन खोलने जा रही हैं — आप क्या करोगे?"
                "\n\n✅ सही तरीका:\n1. गैस बंद करो\n2. कुकर को अपने आप ठंडा होने दो\n3. सीटी हाथ से मत उठाओ\n4. ठंडा होने के बाद वेंट पाइप और रबर (गैस्केट) साफ़/चेक करो"
                + DISCLAIMER + "\n\n#shorts #pressurecooker #kitchensafety #safetytips #povshorts #hindishorts #lifehacks #2danimation",
    tags=["pressure cooker safety", "cooker seeti nahi aayi", "cooker kholna chahiye", "kitchen safety tips hindi",
          "pov safety shorts", "kya karoge", "hindi animation shorts", "safety facts hindi"]))

EP02 = dict(slug="ep02_phone_battery", scenes=[
    dict(kind="story", bg="room", cam=(1.0, 1.07, 0.45, 0.6),
         props=[("phone", 200, 1170, 0.55, {})], actors=[("beta", 640, 830, 0.95, "worried", (-1, 0.4))],
         chips=[("RAAT 11:40 · BEDROOM", "white", "#111", 0)],
         title=[("PHONE PHOOL GAYA", "white", 110), ("CHARGE KAROGE?", "#ffd23f", 140)],
         lines=[("narr", "", "रात के पौने बारह बजे। फ़ोन चार्ज पर लगा है... और बहुत गरम हो गया है।",
                 ["Raat 11:40. Phone charge pe laga hai...", "...aur bahut GARAM ho gaya hai."])]),
    dict(kind="story", bg="room:blur", cam=(1.05, 1.1, 0.5, 0.5), jitter=2,
         props=[("phone", 470, 1450, 2.4, {"socket": (-50, -50), "plugged": False})],
         chips=[("BATTERY: 5%  ·  GARAM!", "#ffd23f", "#111", 0), ("PEECHE SE PHOOLA HUA", "white", "#111", 1.0)],
         lines=[("narr", "", "पीछे से फ़ोन फूल गया है, स्क्रीन ऊपर उठ रही है।",
                 ["Peeche se phone PHOOL gaya hai...", "...screen upar UTH rahi hai."])]),
    dict(kind="story", bg="room:blur", cam=(1.0, 1.05, 0.5, 0.5),
         actors=[("beta", 540, 860, 1.85, "worried", (-1, 0.5))],
         chips=[("BETE KA PLAN:", "white", "#111", 0), ("CHARGE PE HI CHALAO", "#ffd23f", "#111", 0)],
         lines=[("beta", "Beta", "बस पाँच परसेंट है, चार्ज पे लगा के ही चला लेता हूँ।",
                 ["Bas 5 PERCENT hai...", "...charge pe laga ke hi chala leta hoon."])]),
    dict(kind="choice", hold=2.6, a=("CHARGE PE CHALAO", "bas 5% hai yaar"), b=("PLUG NIKALO", "phone door rakho"),
         lines=[("narr", "", "आप क्या करोगे? चार्ज पे चलाओगे... या प्लग निकालोगे?",
                 ["Aap kya karoge?", "Charge pe CHALAOGE... ya PLUG nikaloge?"])]),
    dict(kind="story", bg="room", red=True, cam=(1.08, 1.08, 0.4, 0.6), shake=(20, 1.5), smoke=True,
         props=[("phone", 200, 1170, 0.55, {})], actors=[("beta", 640, 830, 0.95, "shock", (-1, 0.2))],
         steam=[(200, 980, 0), (240, 990, 0.6)], steam_s=1.0, steam_k=1.4, steam_n=18,
         chips=[("GALTI #1", "#ff3b30", "white", 0), ("PHOOLI BATTERY = AAG KA KHATRA", "white", "#111", 0)], xmark=True,
         lines=[("narr", "", "फूली हुई बैटरी को चार्ज करना सबसे बड़ी गलती है। लिथियम बैटरी गरम होकर धुआँ और आग पकड़ सकती है।",
                 ["Phooli battery ko charge karna BADI GALTI hai.", "Lithium battery garam hokar DHUAAN...",
                  "...aur AAG pakad sakti hai."])]),
    dict(kind="steps", steps=["SWITCH BAND, PLUG NIKALO", "BED / TAKIYE SE DOOR RAKHO", "DABAO YA CHHED MAT KARO",
                              "SERVICE CENTER: NAYI BATTERY"],
         lines=[("narr", "", "सही तरीका: स्विच बंद करो और प्लग निकालो। फ़ोन को बिस्तर और तकिये से दूर, सख़्त जगह पर रखो। बैटरी को दबाओ या छेद मत करो। सर्विस सेंटर पर बैटरी बदलवाओ।",
                 ["Sahi tarika: SWITCH band karo, plug nikalo.", "Phone ko BED aur takiye se door rakho.",
                  "Battery ko DABAO ya chhed MAT karo.", "SERVICE CENTER pe battery badalwao."])]),
    dict(kind="outro", bg="room", cam=(1.06, 1.01, 0.45, 0.6),
         props=[("phone", 200, 1170, 0.55, {"plugged": False, "hot": False})], actors=[("beta", 640, 830, 0.95, "happy", (-0.4, 0))],
         chips=[("GARAM + PHOOLA = BATTERY KHARAB", "#ffd23f", "#111", 0)],
         lines=[("narr", "", "फ़ोन गरम और फूला हुआ, मतलब बैटरी ख़राब। रात भर तकिये के नीचे चार्ज कभी नहीं। आप क्या करते? कमेंट में बताओ।",
                 ["Garam + phoola phone = BATTERY KHARAB.", "Raat bhar TAKIYE ke neeche charge kabhi nahi.",
                  "Aap kya karte? COMMENT mein batao."])]),
], seo=dict(
    title="Phone Phool Gaya, Phir Bhi Charge Karoge? 😨🔋 | POV Safety EP-02 #shorts",
    description="रात के 11:40 बजे, फ़ोन चार्ज पर बहुत गरम है और पीछे से फूल गया है। बेटा कहता है — बस 5% है, चार्ज पे ही चला लूँ। आप क्या करोगे?"
                "\n\n✅ सही तरीका:\n1. स्विच बंद करो, प्लग निकालो\n2. फ़ोन को बिस्तर/तकिये से दूर, सख़्त सतह पर रखो\n3. फूली बैटरी को दबाओ या छेद मत करो\n4. सर्विस सेंटर पर बैटरी बदलवाओ"
                + DISCLAIMER + "\n\n#shorts #phonebattery #batterysafety #safetytips #povshorts #hindishorts #mobiletips #2danimation",
    tags=["phone battery swollen", "phone phool gaya", "battery blast safety", "mobile charging safety hindi",
          "pov safety shorts", "kya karoge", "hindi animation shorts", "safety facts hindi"]))

EP03 = dict(slug="ep03_burn", scenes=[
    dict(kind="story", bg="kitchen-day", cam=(1.0, 1.07, 0.5, 0.55),
         props=[("tawa", 660, 1095, 1.0, {})], actors=[("mummy", 235, 820, 0.95, "pain", (1, 0.3))],
         steam=[(600, 1040, -0.3), (720, 1040, 0.3)], steam_k=0.5, steam_n=10,
         chips=[("SUBAH 7:15 · KITCHEN", "white", "#111", 0)],
         title=[("HAATH JAL GAYA", "white", 110), ("TOOTHPASTE?", "#ffd23f", 150)],
         lines=[("narr", "", "सुबह सवा सात बजे। रोटी पलटते हुए मम्मी का हाथ गरम तवे से लग गया।",
                 ["Subah 7:15. Roti palatte hue...", "...mummy ka haath GARAM TAWE se lag gaya."])]),
    dict(kind="story", bg="kitchen-day:blur", cam=(1.05, 1.1, 0.55, 0.5), jitter=3,
         props=[("hand_burn", 600, 900, 1.9, {})],
         chips=[("JALAN · LAAL NISHAAN", "#ffd23f", "#111", 0), ("CHHALA BAN RAHA HAI", "white", "#111", 1.0)],
         lines=[("narr", "", "हाथ पर लाल निशान है, जलन बढ़ रही है, छाला बनने लगा है।",
                 ["Haath pe LAAL nishaan hai, jalan badh rahi hai...", "...CHHALA banne laga hai."])]),
    dict(kind="story", bg="kitchen-day:blur", cam=(1.0, 1.05, 0.5, 0.5),
         actors=[("beta", 540, 860, 1.85, "worried", (1, 0.5))], front_props=[("toothpaste", 800, 1290, 1.4, {})],
         chips=[("BETE KA PLAN:", "white", "#111", 0), ("TOOTHPASTE LAGAO", "#ffd23f", "#111", 0)],
         lines=[("beta", "Beta", "मम्मी, टूथपेस्ट लगा दो, ठंडक मिलेगी!",
                 ["Mummy, TOOTHPASTE laga do...", "...thandak milegi!"])]),
    dict(kind="choice", hold=2.6, a=("TOOTHPASTE LAGAO", "ya barf / makkhan"), b=("THANDA PAANI", "20 minute tak"),
         lines=[("narr", "", "आप क्या करोगे? टूथपेस्ट लगाओगे... या ठंडा पानी?",
                 ["Aap kya karoge?", "TOOTHPASTE lagaoge... ya THANDA PAANI?"])]),
    dict(kind="story", bg="kitchen-day:blur", red=True, cam=(1.08, 1.08, 0.55, 0.5), shake=(18, 1.5),
         props=[("hand_burn", 600, 900, 1.9, {})], front_props=[("toothpaste", 700, 1350, 1.3, {})],
         chips=[("GALTI #1", "#ff3b30", "white", 0), ("TOOTHPASTE GARMI ANDAR ROKTA HAI", "white", "#111", 0)], xmark=True,
         lines=[("narr", "", "टूथपेस्ट, बर्फ़ या मक्खन लगाना गलती है। ये गर्मी को अंदर रोकते हैं, जलन और इन्फ़ेक्शन बढ़ा सकते हैं।",
                 ["Toothpaste, barf ya makkhan = GALTI.", "Ye GARMI ko andar rokte hain...",
                  "...jalan aur INFECTION badha sakte hain."])]),
    dict(kind="steps", steps=["BEHTA THANDA PAANI: 20 MIN", "ANGUTHI / CHOODI UTAARO", "SAAF KAPDE SE DHEELA DHAKO",
                              "CHHALA MAT PHODO"],
         lines=[("narr", "", "सही तरीका: बहते ठंडे पानी में बीस मिनट तक रखो। अँगूठी और चूड़ी तुरंत उतारो, सूजन आ सकती है। साफ़ कपड़े से ढीला ढको। छाला मत फोड़ो, बड़ा जला हो तो डॉक्टर के पास जाओ।",
                 ["Sahi tarika: BEHTE thande paani mein 20 MINUTE.", "ANGUTHI aur choodi turant utaaro.",
                  "SAAF kapde se dheela dhako.", "Chhala MAT phodo, bada jala ho to DOCTOR."])]),
    dict(kind="outro", bg="kitchen-day", cam=(1.06, 1.01, 0.5, 0.55),
         props=[("tawa", 660, 1095, 1.0, {"flame_on": False})], actors=[("mummy", 235, 820, 0.95, "happy", (0.4, 0))],
         chips=[("JALNE PE: SIRF THANDA PAANI", "#ffd23f", "#111", 0)],
         lines=[("narr", "", "जलने पर पानी, पानी, पानी। टूथपेस्ट नहीं। आप क्या करते? कमेंट में बताओ।",
                 ["Jalne pe: PAANI, PAANI, PAANI.", "Toothpaste NAHI.", "Aap kya karte? COMMENT mein batao."])]),
], seo=dict(
    title="Haath Jal Gaya… Toothpaste Lagaoge? 😨🔥 | POV Safety EP-03 #shorts",
    description="सुबह रोटी पलटते हुए मम्मी का हाथ गरम तवे से लग गया। बेटा कहता है — टूथपेस्ट लगा दो! आप क्या करोगे?"
                "\n\n✅ सही तरीका:\n1. बहते ठंडे (बर्फ़ीले नहीं) पानी में 20 मिनट\n2. अँगूठी/चूड़ी तुरंत उतारो\n3. साफ़ कपड़े या क्लिंग फ़िल्म से ढीला ढको\n4. छाला मत फोड़ो — बड़ा, गहरा या चेहरे का जला हो तो डॉक्टर"
                "\n❌ टूथपेस्ट, बर्फ़, मक्खन, तेल नहीं" + DISCLAIMER
                + "\n\n#shorts #burnfirstaid #firstaid #kitchensafety #safetytips #povshorts #hindishorts #2danimation",
    tags=["burn first aid hindi", "jalne par kya kare", "toothpaste on burn", "haath jal gaya kya lagaye",
          "pov safety shorts", "kya karoge", "hindi animation shorts", "first aid tips hindi"]))

EPISODES = [EP01, EP02, EP03]

from episodes_week2 import WEEK2  # noqa: E402  (imports DISCLAIMER from this module, so it must come last)

EPISODES += WEEK2

from episodes_dialogue import DIALOGUE  # noqa: E402

EPISODES += DIALOGUE

from episodes_dialogue2 import DIALOGUE2  # noqa: E402

EPISODES += DIALOGUE2
