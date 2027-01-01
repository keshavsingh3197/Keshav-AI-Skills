"""RK-67  WhatsApp 'VIP stock tips' group: a fake trading app doubles Papa's money, then wants a 'tax fee' to withdraw
(storyboard: storyboards/rk67_vip_stock_tips_group.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def ghar(*actors, bg="flat-night"):
    return [("bg", bg), *actors]


def screen(kind, bg="flat-night:blur", **kw):
    """The phone held up to camera over a blurred room."""
    return [("bg", bg), ("prop", "g-phone", 960, 480, 0.94, {"screen": kind, **kw}), ("glow", 960, 540, 520, "#9fc4ff", 0.25)]


def call(mood="happy", opts=None):
    return S.close("nakli", mood, "office-night:blur", {"pose": "phone", **(opts or {})})


STORY = dict(slug="rk67_vip_stock_tips_group", thumb=dict(scene=1, face=("papa", "happy", 1660, 600, 1.0),
                                                          text=[("10,000 BANE 1 LAKH!", "white", 120), ("PAR NIKALNE KI FEES?", RED, 110)]),
             scenes=[
    # 1 - hook: Papa is rich on a screen; Mummy smells something
    dict(kind="story", layers=ghar(("actor", "papa", 640, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 1000, 600, 0.62, "worried", (-1, 0.2), {"pose": "clasp"}),
                                   ("glow", 700, 560, 220, "#9fc4ff", 0.35)),
         tint=NIGHT, cam=(1.0, 1.08, 0.45, 0.5), chips=[("RAAT 9:40 · PAPA KA PHONE", "white", "#111", 0)],
         title=[("RAAT 9:40", "white", 110), ("EK HAFTE MEIN 10 GUNA?", YEL, 100)],
         lines=[("papa", "Papa", "सुनती हो! दस हज़ार लगाए थे, एक हफ़्ते में एक लाख चार हज़ार हो गए!", ["SUNTI ho! Das hazaar lagaaye the,", "ek hafte mein EK LAAKH ho gaye!"], "father bursting with excitement, waving his phone"),
                ("mummy", "Mummy", "एक हफ़्ते में दस गुना? किस बैंक में इतना ब्याज मिलता है जी?", ["Ek hafte mein DAS GUNA?", "Kis bank mein itna BYAAJ milta hai ji?"], "mother, slow, suspicious")]),
    # 2 - the group: the winners and the 'guarantee'
    dict(kind="story", layers=screen("chat"), cam=(1.0, 1.1, 0.5, 0.45), chips=[("ANJAAN NE GROUP MEIN JODA", RED, "white", 0)],
         lines=[("papa", "Papa", "पता नहीं किसने मुझे इस ग्रुप में जोड़ा। देखो, सुनीता जी ने आज तीन लाख कमाए, सब धन्यवाद बोल रहे हैं।", ["Pata nahi kisne mujhe is GROUP mein joda.", "Sunita ji ne aaj TEEN LAAKH kamaaye!"], "father reading from the phone, impressed"),
                ("nakli", "Group Admin", "सर, हमारा ऐप सेबी रजिस्टर्ड है। तीन सौ प्रतिशत रिटर्न, गारंटी के साथ। बस आज ही जुड़िए।", ["Sir, hamara app SEBI registered hai.", "300% return, GUARANTEE ke saath."], "smooth voice note, salesman, too sweet")]),
    # 3 - he taps WITHDRAW: the 'tax fee'
    dict(kind="story", layers=screen("withdraw"), cam=(1.04, 1.12, 0.5, 0.5), red=True, chips=[("NIKAALNE KE LIYE 'TAX FEE'", RED, "white", 0.2)],
         fx=[("phone_ring", 0.1, -10)],
         lines=[("papa", "Papa", "विदड्रॉ दबाया तो लिखा है, पहले बीस प्रतिशत टैक्स फ़ीस भरो, बीस हज़ार नौ सौ साठ। दस मिनट में ऑफ़र ख़त्म!", ["WITHDRAW dabaaya to likha hai,", "pehle 20% TAX FEE bharo!", "Das minute mein OFFER khatam!"], "father, rushed, reading the pop-up"),
                ("papa", "Papa", "बीस हज़ार देकर एक लाख मिलेंगे, सौदा तो अच्छा है!", ["BEES hazaar de ke EK LAAKH,", "sauda to ACHHA hai!"], "father convincing himself")]),
    dict(kind="choice", hold=2.8, a=("TAX FEE BHARO", "20,000 do, 1 lakh lo"), b=("RUKO, PEHLE JAANCH", "nikaalne ke liye fees kyon?"),
         lines=[("narr", "", "आप पापा की जगह होते तो? बीस हज़ार भरकर एक लाख निकालते... या रुककर जाँच करते?",
                 ["Aap Papa ki jagah hote to?", "Bees hazaar bhar ke EK LAAKH...", "ya RUK ke JAANCH?"], ASK)]),
    # 5 - Rahul walks in: fees to withdraw = fraud
    dict(kind="story", layers=ghar(("actor", "papa", 480, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 1020, 610, 0.6, "shock", (-1, 0.2), {"pose": "stop", "move": (-100, 0, 0.0, 0.4), "walk": True}),
                                   ("actor", "mummy", 1380, 600, 0.62, "worried", (-1, 0.2))),
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5), chips=[("RAHUL COLLEGE SE LAUTA", "white", "#111", 0)],
         lines=[("beta", "Rahul", "पापा, रुको! असली ऐप में टैक्स मुनाफ़े से अपने आप कटता है। पैसे निकालने के लिए अलग से फ़ीस माँगे, मतलब धोखा!", ["Papa, RUKO! Asli app mein TAX apne aap katta hai.", "Nikaalne ke liye FEES maange,", "matlab DHOKHA!"], "son, firm and fast, hand up"),
                ("papa", "Papa", "पर ग्राफ़ तो ऊपर जा रहा है! पैसे दिख रहे हैं!", ["Par GRAPH to upar ja raha hai!", "Paise DIKH rahe hain!"], "father, unwilling to believe")]),
    # 6 - reveal: Sharma Uncle paid the fee... and the next one... and the next
    dict(kind="story", layers=[("bg", "corridor"),
                               ("actor", "kaka", 760, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True}),
                               ("actor", "papa", 1100, 600, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 1360, 610, 0.6, "worried", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.1, 0.4, 0.5), chips=[("PADOSI SHARMA JI · WAHI APP", RED, "white", 0)], fx=[("knock", 0.0)],
         lines=[("kaka", "Sharma Uncle", "मैंने भरी थी वो टैक्स फ़ीस। फिर जीएसटी फ़ीस आई, फिर 'खाता अनफ़्रीज़' फ़ीस। दो लाख गए, एक पैसा नहीं निकला।", ["Maine bhari thi wo TAX FEE.", "Phir GST fee, phir 'UNFREEZE' fee.", "DO LAAKH gaye, ek paisa nahi nikla."], "retired man, broken, ashamed"),
                ("kaka", "Sharma Uncle", "वो एक लाख कभी था ही नहीं, बेटा। बस स्क्रीन पर नंबर थे।", ["Wo ek laakh kabhi THA hi nahi, beta.", "Bas SCREEN pe NUMBER the."], "old man, quiet, bitter")]),
    # 7 - check the registration yourself
    dict(kind="story", layers=screen("sebi", bg="corridor:blur"), cam=(1.0, 1.08, 0.5, 0.45), chips=[("SEBI.GOV.IN PE KHUD JAANCHO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "देखो, सेबी की असली वेबसाइट पर नाम डाला: कोई रिकॉर्ड नहीं। ये रजिस्टर्ड है ही नहीं।", ["Dekho, SEBI ki asli website pe naam daala:", "NO RECORD. Ye REGISTERED hai hi nahi."], "son, calm, showing the screen"),
                ("papa", "Papa", "पर ऐप पर तो सेबी का लोगो था, नंबर भी था...", ["Par app pe to SEBI ka LOGO tha,", "NUMBER bhi tha..."], "father, deflating")]),
    # 8 - the rules, in plain words (close on Rahul)
    dict(kind="story", layers=S.close("beta", "worried", "flat-night:blur", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("SHARE MARKET MEIN GUARANTEE NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "लोगो, नंबर, स्क्रीनशॉट, सब नक़ली बनते हैं। और शेयर बाज़ार में कोई गारंटी नहीं होती। जो गारंटी दे, वही चोर।", ["LOGO, number, SCREENSHOT, sab nakli bante hain.", "Share market mein koi GUARANTEE nahi.", "Jo guarantee de, wahi CHOR."], "son, serious, looking at Papa")]),
    # 9 - light beat: Gudiya's logic, Mummy's jab
    dict(kind="story", layers=ghar(("actor", "beti", 400, 680, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "papa", 720, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                                   ("actor", "mummy", 1060, 600, 0.62, "happy", (-1, 0.2), {"pose": "gesture"}),
                                   ("actor", "beta", 1400, 610, 0.6, "happy", (-1, 0.2)), bg="flat-midnight"),
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.55), chips=[("GUDIYA KA SAWAAL", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पापा, अगर पैसे सच में दस गुना होते, तो एडमिन अंकल ख़ुद क्यों नहीं लगाते? आपको क्यों बता रहे हैं?", ["Papa, paise sach mein DAS GUNA hote,", "to ADMIN uncle khud kyon nahi lagaate?"], "little girl, innocent and sharp"),
                ("mummy", "Mummy", "और सब्ज़ी वाले से दो रुपये के लिए बहस करते हैं, यहाँ बीस हज़ार ऐसे ही!", ["Aur SABZI wale se do rupaye pe BEHES,", "yahaan BEES HAZAAR aise hi!"], "mother teasing, hands on hips"),
                ("papa", "Papa", "अच्छा बाबा, ग़लती हो गई! अब ताना मत मारो।", ["Achha baba, GALTI ho gayi!", "Ab TAANA mat maaro."], "father, sheepish laugh")]),
    # 10 - next morning: the 'recovery officer'
    dict(kind="story", layers=call("happy", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5), chips=[("AGLI SUBAH · 'CYBER CELL' KA CALL", RED, "white", 0)],
         fx=[("phone_ring", 0.0)],
         lines=[("nakli", "'Recovery Officer'", "नमस्ते सर, साइबर सेल से। आपकी शिकायत मिली है। आपके दस हज़ार वापस दिला देंगे, बस पाँच हज़ार प्रोसेसिंग फ़ीस।", ["Namaste sir, CYBER CELL se.", "Aapke das hazaar WAPAS dila denge,", "bas 5,000 PROCESSING fee."], "caller, official and polite, too smooth")]),
    dict(kind="story", layers=ghar(("actor", "papa", 760, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 1100, 610, 0.6, "worried", (-1, 0.2), {"pose": "stop"}), bg="flat-day"),
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("SHIKAYAT KI NAHI, PHIR BHI 'SHIKAYAT MILI'?", YEL, "#111", 0)],
         lines=[("papa", "Papa", "राहुल, साइबर सेल वाले पैसे वापस दिला रहे हैं! बस पाँच हज़ार फ़ीस...", ["Rahul, CYBER CELL wale paise wapas dila rahe hain!", "Bas 5,000 FEES..."], "father, hopeful, whispering"),
                ("beta", "Rahul", "पापा, हमने तो अभी शिकायत की ही नहीं! इन्हें कैसे पता चला?", ["Papa, humne to abhi SHIKAYAT ki hi nahi!", "Inhe KAISE pata chala?"], "son, alarmed")]),
    dict(kind="choice", hold=2.8, a=("RECOVERY FEE DO", "das hazaar wapas aayenge"), b=("CALL KAATO · 1930", "police fees nahi leti"),
         lines=[("narr", "", "आप क्या करते? पैसे वापस पाने के लिए फ़ीस देते... या कॉल काटकर उन्नीस सौ तीस पर ख़ुद शिकायत करते?",
                 ["Aap kya karte?", "Wapas paane ke liye FEES dete...", "ya CALL kaat ke 1930?"], ASK)]),
    # 13 - Papa cuts it; the official way
    dict(kind="story", layers=ghar(("actor", "papa", 520, 600, 0.62, "angry", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 900, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 1280, 600, 0.62, "happy", (-1, 0.2)), bg="flat-day"),
         cam=(1.06, 1.0, 0.45, 0.5), chips=[("1930 · CYBERCRIME.GOV.IN", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पुलिस पैसे वापस दिलाने की कोई फ़ीस नहीं लेती। ये उसी गैंग का दूसरा जाल है।", ["Police paise wapas dilaane ki koi FEES nahi leti.", "Ye usi GANG ka doosra JAAL hai."], "son, steady"),
                ("papa", "Papa", "रखो फ़ोन! ... उन्नीस सौ तीस? हाँ, ठगी की शिकायत। ग्रुप का नाम, ऐप, और जो पैसे भेजे, उसकी ट्रांज़ैक्शन आईडी, सब है।", ["Rakho PHONE!", "1930? Haan, THAGI ki shikayat.", "Group, app, TRANSACTION ID, sab hai."], "father, hanging up angrily, then calm on a new call")]),
    # 14 - the family group: Dadi was about to join the same group
    dict(kind="story", layers=[("bg", "room-winter"),
                               ("actor", "dadi", 860, 600, 0.6, "happy", (1, 0.2), {"pose": "phone", "sit": True}),
                               ("actor", "beti", 1180, 680, 0.5, "shock", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.1, 0.5, 0.5), chips=[("USI WAQT · DADI KA KAMRA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "गुड़िया, ये देख! मुझे भी कोई 'वीआईपी प्रॉफ़िट क्लब' में जोड़ रहा है। मेरी पेंशन भी दस गुना हो जाएगी!", ["Gudiya, ye dekh! Mujhe bhi 'VIP PROFIT CLUB' mein...", "Meri PENSION bhi das guna!"], "grandmother, delighted"),
                ("beti", "Gudiya", "दादी, नहीं! पापा के दस हज़ार उसी ने खाए हैं! पापा!", ["Dadi, NAHI! Papa ke das hazaar", "USI ne khaaye hain! PAPA!"], "little girl, shouting, running")]),
    dict(kind="choice", hold=2.6, a=("CHUPCHAAP GROUP CHHODO", "sharam ki baat hai"), b=("REPORT + SABKO BATAO", "family group mein bhi"),
         lines=[("narr", "", "अब पापा क्या करें? शर्म के मारे चुपचाप ग्रुप छोड़ दें... या रिपोर्ट करके सबको बताएँ?",
                 ["Ab Papa kya karein?", "CHUPCHAAP group chhodein...", "ya REPORT karke SABKO batayein?"], ASK)]),
    # 16 - report, block, warn everyone
    dict(kind="story", layers=ghar(("actor", "papa", 540, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "dadi", 900, 610, 0.6, "relief", (-1, 0.2), {"pose": "clasp"}),
                                   ("actor", "beta", 1260, 610, 0.6, "happy", (-1, 0.2), {"pose": "clasp"}), bg="flat-day"),
         cam=(1.0, 1.06, 0.45, 0.5), chips=[("GROUP REPORT · NUMBER BLOCK · CHAKSHU", "white", "#111", 0)],
         lines=[("papa", "Papa", "ग्रुप रिपोर्ट किया, नंबर ब्लॉक। और फ़ैमिली ग्रुप में लिख दिया: गारंटी वाला मुनाफ़ा, मतलब ठगी। शर्म ठगने वाले को आनी चाहिए, हमें नहीं।", ["Group REPORT kiya, number BLOCK.", "Family group mein likha: GUARANTEE = THAGI.", "SHARAM thagne wale ko aani chahiye."], "father, proud now, typing"),
                ("dadi", "Dadi", "अच्छा किया बेटा। मेरी पेंशन बच गई।", ["Achha kiya beta.", "Meri PENSION bach gayi."], "grandmother, warm")]),
    # 17 - the right way to invest + warm close
    dict(kind="story", layers=ghar(("actor", "beta", 700, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "papa", 980, 600, 0.62, "relief", (-1, 0.2), {"pose": "clasp"}),
                                   ("glow", 1600, 300, 360, "#fff2c8", 0.25), bg="balcony-day"),
         cam=(1.0, 1.08, 0.45, 0.5), chips=[("SIRF SEBI-REGISTERED BROKER · OFFICIAL APP", YEL, "#111", 0)],
         lines=[("papa", "Papa", "तो फिर निवेश करें ही नहीं?", ["To phir NIVESH karein hi nahi?"], "father, honest question"),
                ("beta", "Rahul", "करो, पर सेबी में रजिस्टर्ड ब्रोकर से, ऑफ़िशियल ऐप स्टोर वाले ऐप से, अपने नाम के डीमैट खाते में। पैसा सिर्फ़ अपने बैंक से।", ["Karo, par SEBI-REGISTERED broker se,", "OFFICIAL app store ke app se,", "apne naam ke DEMAT khaate mein."], "son, gentle, clear"),
                ("papa", "Papa", "दस हज़ार की फ़ीस भर दी मैंने, पर सबक़ लाख का मिला।", ["Das hazaar ki FEES bhar di maine,", "par SABAK laakh ka mila."], "father, smiling, hand on son's shoulder")]),
    dict(kind="steps", steps_title="STOCK TIPS SCAM: YAAD RAKHO",
         steps=["'GUARANTEED RETURN' = THAGI", "ANJAAN TIPS GROUP? REPORT, EXIT", "SEBI.GOV.IN PE NAAM JAANCHO",
                "SIRF REGISTERED BROKER, OFFICIAL APP", "NIKAALNE KI FEES? KABHI MAT DO", "'RECOVERY AGENT' BHI THAG HAI",
                "THAGI HUI? TURANT 1930", "CYBERCRIME.GOV.IN PE SHIKAYAT"],
         lines=[("narr", "", "शेयर बाज़ार में कोई भी गारंटी वाला मुनाफ़ा नहीं होता; जो गारंटी दे, वो ठग है। अनजान टिप्स वाले ग्रुप को रिपोर्ट करके छोड़ दो। कोई भी ऐप या सलाहकार सेबी में रजिस्टर्ड है या नहीं, सेबी की वेबसाइट पर ख़ुद जाँचो। निवेश सिर्फ़ रजिस्टर्ड ब्रोकर से, ऑफ़िशियल ऐप स्टोर वाले ऐप से करो। पैसे निकालने के लिए फ़ीस माँगे, तो कभी मत दो। पैसे वापस दिलाने वाला 'एजेंट' भी ठग ही है। ठगी हो जाए तो तुरंत उन्नीस सौ तीस पर कॉल करो, और साइबरक्राइम डॉट जी ओ वी डॉट इन पर शिकायत करो।",
                 ["'Guaranteed return' = THAGI.", "Anjaan tips group? REPORT, exit.", "SEBI.GOV.IN pe naam JAANCHO.", "Sirf REGISTERED broker, official app.",
                  "Nikaalne ki FEES? Kabhi mat do.", "'Recovery agent' bhi THAG hai.", "Thagi hui? Turant 1930.", "CYBERCRIME.GOV.IN pe shikayat."], None)]),
    dict(kind="outro", layers=ghar(("actor", "dadi", 360, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "papa", 660, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 900, 600, 0.62, "happy", (1, 0.2)),
                                   ("actor", "beta", 1130, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1400, 680, 0.5, "happy", (1, 0.2)), bg="flat-day"),
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKO BHI AISA GROUP MILA?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपको भी किसी अनजान ने स्टॉक टिप्स ग्रुप में जोड़ा है? कमेंट में बताओ, और ये वीडियो घर के बड़ों को ज़रूर दिखाओ।",
                 ["Aapko bhi kisi ne TIPS GROUP mein joda?", "COMMENT mein batao, aur BADON ko dikhao."], None)]),
], seo=dict(
    title="10,000 Bane 1 Lakh! Par Nikalne Ke Liye 'Tax Fee'? 😱📈 WhatsApp Stock Tips Group | Raat Ki Kahaani",
    description=("पापा को किसी अनजान ने 'VIP Profit Club' ग्रुप में जोड़ा। सब रोज़ लाखों कमा रहे थे, और 'SEBI registered' ऐप पर "
                 "उनके दस हज़ार एक हफ़्ते में एक लाख हो गए... पर निकालने के लिए पहले 'टैक्स फ़ीस'! आप क्या करते?\n\n"
                 "✅ निवेश ठगी से बचो (SEBI की सलाह):\n"
                 "1. 'गारंटी वाला मुनाफ़ा' = ठगी; शेयर बाज़ार में गारंटी नहीं होती\n"
                 "2. अनजान टिप्स ग्रुप को रिपोर्ट करो और छोड़ दो\n"
                 "3. सेबी की वेबसाइट (sebi.gov.in) पर रजिस्ट्रेशन ख़ुद जाँचो\n"
                 "4. निवेश सिर्फ़ SEBI-registered ब्रोकर से, ऑफ़िशियल ऐप स्टोर वाले ऐप से\n"
                 "5. पैसे निकालने के लिए फ़ीस/टैक्स माँगे तो कभी मत दो\n"
                 "6. पैसे वापस दिलाने वाला 'रिकवरी एजेंट' भी ठग है\n"
                 "7. ठगी हुई? तुरंत 1930 पर कॉल करो\n"
                 "8. cybercrime.gov.in पर शिकायत दर्ज करो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #stockmarketscam #investmentfraud #2danimation"),
    tags=["stock tips scam", "whatsapp investment group fraud", "fake trading app", "sebi registered check", "raat ki kahani",
          "hindi animated story", "recovery agent scam", "1930 helpline", "suspense story hindi", "moral story hindi"]))
