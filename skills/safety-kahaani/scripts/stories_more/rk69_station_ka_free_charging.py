"""RK-69  Juice jacking: phone at 3% on a railway platform, a 'FREE MOBILE CHARGING' kiosk and a 'Trust this device?' pop-up
(storyboard: storyboards/rk69_station_ka_free_charging.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

KIOSK = ("prop", "g-usb-kiosk", 1080, 1000, 0.8, {})


def platform(*actors, kiosk=True):
    return [("bg", "g-station"), *([KIOSK] if kiosk else []), *actors]


def screen(kind, bg="g-station:blur", **kw):
    return [("bg", bg), ("prop", "g-phone", 960, 480, 0.94, {"screen": kind, **kw}), ("glow", 960, 480, 520, "#cfe0ff", 0.2)]


STORY = dict(slug="rk69_station_ka_free_charging", thumb=dict(scene=3, face=("beta", "shock", 1660, 600, 1.0),
                                                              text=[("PHONE 3%... FREE CHARGING", "white", 110), ("TRUST DABAOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: 3%, the ticket is on the phone, the charger is at home
    dict(kind="story", layers=platform(("actor", "beta", 520, 610, 0.6, "shock", (1, 0.2), {"pose": "phone"}),
                                       ("actor", "sunny", 820, 610, 0.6, "happy", (-1, 0.2), {"pose": "point", "dir": 1}),
                                       ("glow", 560, 560, 160, "#ff6b6b", 0.3)),
         tint=NIGHT, cam=(1.0, 1.08, 0.45, 0.5), chips=[("RAAT 10:31 · PLATFORM 3 · BATTERY 3%", "white", "#111", 0)],
         title=[("RAAT 10:31", "white", 110), ("BATTERY 3%...", RED, 110)],
         lines=[("beta", "Rahul", "तीन प्रतिशत! ई-टिकट भी इसी में है, और चार्जर घर पर भूल आया!", ["TEEN percent! E-TICKET bhi isi mein hai,", "aur CHARGER ghar pe bhool aaya!"], "college boy, panicking, staring at his phone"),
                ("sunny", "Sunny", "वो देख, फ़्री मोबाइल चार्जिंग! किसी भले आदमी ने केबल भी छोड़ रखी है।", ["Wo dekh, FREE MOBILE CHARGING!", "Kisi BHALE aadmi ne CABLE bhi chhod rakhi hai."], "friend, cheerful, pointing")]),
    # 2 - plug in (close on the kiosk)
    dict(kind="story", layers=[("bg", "g-station"), ("prop", "g-usb-kiosk", 960, 1240, 1.25, {"cable": True}),
                               ("actor", "beta", 1400, 560, 0.7, "happy", (-1, 0.2), {"pose": "phone"})],
         tint=NIGHT, cam=(1.04, 1.12, 0.5, 0.4), chips=[("ANJAAN USB PORT · ANJAAN CABLE", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "चल, थोड़ा सा भी चार्ज हो जाए तो टिकट दिखा दूँगा। लगा दिया!", ["Chal, thoda sa bhi CHARGE ho jaaye", "to TICKET dikha doonga. LAGA diya!"], "college boy, relieved, plugging in")]),
    # 3 - the pop-up
    dict(kind="story", layers=screen("trust", battery=3), cam=(1.0, 1.1, 0.5, 0.42),
         chips=[("'TRUST THIS DEVICE?'", RED, "white", 0)],
         lines=[("beta", "Rahul", "ये क्या? 'ट्रस्ट दिस डिवाइस'? फ़ोटो, फ़ाइलें... चार्जिंग के लिए ट्रस्ट क्यों चाहिए?", ["Ye kya? 'TRUST this device'?", "PHOTO, FILES... charging ke liye TRUST kyon?"], "college boy, puzzled, reading slowly"),
                ("sunny", "Sunny", "अरे 'ट्रस्ट' दबा ना! वरना चार्ज नहीं होगा। ट्रेन आने वाली है!", ["Arre 'TRUST' daba na!", "Warna CHARGE nahi hoga. TRAIN aane wali hai!"], "friend, impatient, off screen")]),
    dict(kind="choice", hold=2.8, a=("TRUST DABAO", "jaldi charge ho, train aa rahi"), b=("DON'T TRUST · CABLE NIKALO", "charging mein data kyon?"),
         lines=[("narr", "", "आप राहुल की जगह होते तो? ट्रस्ट दबाकर चार्ज करते... या मना करके केबल निकाल लेते?",
                 ["Aap Rahul ki jagah hote to?", "TRUST daba ke charge...", "ya mana karke CABLE nikaalte?"], ASK)]),
    # 5 - Rahul pulls it out
    dict(kind="story", layers=platform(("actor", "beta", 820, 610, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                                       ("actor", "sunny", 520, 610, 0.6, "shock", (1, 0.2), {"pose": "cheeks"}), kiosk=False)
         + [("prop", "g-usb-kiosk", 1240, 1000, 0.8, {})],
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.5), chips=[("USB = BIJLI + DATA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं! चार्जिंग में फ़ाइल ट्रांसफ़र का क्या काम? यूएसबी की तार में बिजली के साथ डेटा भी चलता है।", ["NAHI! Charging mein FILE TRANSFER ka kya kaam?", "USB mein BIJLI ke saath DATA bhi chalta hai."], "college boy, firm, yanking the cable out"),
                ("beta", "Rahul", "और ये केबल किसकी है, कौन जाने। अंदर कुछ भी लगा हो सकता है।", ["Aur ye CABLE kiski hai, kaun jaane.", "ANDAR kuchh bhi laga ho sakta hai."], "college boy, suspicious, holding the cable up")]),
    # 6 - reveal: the man on the bench
    dict(kind="story", layers=platform(("actor", "dost", 1660, 640, 0.56, "sad", (-1, 0.2), {"sit": "chair", "pose": "phone"}),
                                       ("actor", "beta", 1240, 610, 0.6, "worried", (1, 0.2)),
                                       ("actor", "sunny", 980, 610, 0.6, "shock", (1, 0.2)), kiosk=False),
         tint=NIGHT, cam=(1.0, 1.1, 0.7, 0.5), chips=[("BENCH WALE AMAN BHAIYA", "white", "#111", 0)],
         lines=[("dost", "Aman", "भाई, अच्छा किया। पिछले महीने मैंने यहीं लगाया था, ट्रस्ट भी दबाया। दो दिन बाद फ़ोन में अनजान ऐप, और खाते से अठारह हज़ार ग़ायब।", ["Bhai, ACHHA kiya. Pichhle mahine maine YAHIN lagaaya,", "TRUST bhi dabaaya.", "Do din baad khaate se ATHAARAH HAZAAR gaayab."], "young man, bitter, tapping his phone"),
                ("sunny", "Sunny", "अठारह हज़ार? एक मुफ़्त चार्जिंग के लिए?", ["ATHAARAH hazaar?", "Ek MUFT charging ke liye?"], "friend, stunned")]),
    # 7 - light beat: Sunny's 'security system'
    dict(kind="story", layers=platform(("actor", "sunny", 760, 610, 0.6, "happy", (1, 0.2), {"pose": "gesture"}),
                                       ("actor", "beta", 1060, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"}), kiosk=False),
         tint=NIGHT, cam=(1.04, 1.12, 0.45, 0.45), chips=[("SUNNY KA 'SECURITY SYSTEM'", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "मेरा फ़ोन कभी हैक नहीं होता। मैं उसे हमेशा बंद रखता हूँ, बैटरी बचाने के लिए!", ["Mera phone kabhi HACK nahi hota.", "Main use hamesha BAND rakhta hoon!"], "friend, proud, very serious"),
                ("beta", "Rahul", "इसीलिए तेरी मम्मी मुझे फ़ोन करती हैं, 'सनी कहाँ है'!", ["ISILIYE teri mummy mujhe phone karti hain,", "'SUNNY kahaan hai'!"], "college boy, laughing")]),
    # 8 - a stranger's laptop
    dict(kind="story", layers=platform(("actor", "ajnabi", 1500, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                                       ("actor", "beta", 1150, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                                       ("actor", "sunny", 880, 610, 0.6, "happy", (1, 0.2)), kiosk=False),
         tint=NIGHT, cam=(1.0, 1.08, 0.65, 0.5), chips=[("ANJAAN KA LAPTOP · 'MERI CABLE LE LO'", RED, "white", 0)],
         lines=[("ajnabi", "Anjaan", "भाई, मेरे लैपटॉप से लगा लो, केबल मेरी है। दो मिनट में दस प्रतिशत, बस ट्रस्ट दबा देना।", ["Bhai, mere LAPTOP se laga lo, CABLE meri hai.", "Bas TRUST daba dena."], "stranger, friendly, too eager")]),
    dict(kind="choice", hold=2.8, a=("LAPTOP SE LAGA LO", "bhala aadmi hai"), b=("MANA KARO", "wall socket + apna adapter"),
         lines=[("narr", "", "अब क्या करें? अनजान के लैपटॉप से फ़ोन जोड़ें... या दीवार वाले सॉकेट में अपना चार्जर ढूँढें?",
                 ["Ab kya karein?", "ANJAAN ke laptop se...", "ya WALL SOCKET mein apna charger?"], ASK)]),
    # 10 - no thanks; the right way
    dict(kind="story", layers=S.close("beta", "worried", "g-station:blur", {"pose": "stop"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("ANJAAN LAPTOP = ANJAAN USB", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "शुक्रिया भैया, पर नहीं। अनजान लैपटॉप भी अनजान यूएसबी ही है। मुझे दीवार का सॉकेट चाहिए, और अपना चार्जर।", ["SHUKRIYA bhaiya, par NAHI.", "ANJAAN laptop bhi anjaan USB hi hai.", "Mujhe WALL SOCKET chahiye, aur apna CHARGER."], "college boy, polite but firm")]),
    # 11 - light beat 2: Sunny's mother packed everything
    dict(kind="story", layers=[("bg", "g-station"),
                               ("actor", "sunny", 900, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1200, 610, 0.6, "relief", (-1, 0.2), {"pose": "clasp"}),
                               ("glow", 1000, 760, 240, "#fff2c8", 0.25)],
         tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.5), chips=[("SUNNY KA BAG · MUMMY NE PACK KIYA", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "रुक! मम्मी ने बैग में सब डाला है... पराठे, विक्स, टॉर्च... और ये रहा अडैप्टर और केबल!", ["RUK! Mummy ne bag mein sab daala hai...", "PARATHE, Vicks, torch...", "aur ye raha ADAPTER aur CABLE!"], "friend, digging through his bag, triumphant"),
                ("beta", "Rahul", "आंटी ज़िंदाबाद! चल, बेंच के पास वाले दीवार के सॉकेट में लगाते हैं।", ["AUNTY zindabaad!", "Chal, BENCH ke paas WALL SOCKET mein."], "college boy, laughing with relief")]),
    # 12 - waiting room socket: own adapter, own cable, no pop-up
    dict(kind="story", layers=[("bg", "g-station"),
            ("actor", "beta", 1680, 640, 0.56, "happy", (-1, 0.2), {"pose": "phone", "sit": "chair"}),
            ("actor", "sunny", 1300, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
            ("glow", 1700, 600, 160, "#9fc4ff", 0.35)],
         tint=NIGHT, cam=(1.1, 1.18, 0.75, 0.5), chips=[("APNA ADAPTER · WALL SOCKET · KOI POP-UP NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "देख, नौ प्रतिशत हो गया, और कोई 'ट्रस्ट' वाला सवाल नहीं। दीवार के सॉकेट से सिर्फ़ बिजली आती है, डेटा नहीं।", ["Dekh, NAU percent, aur koi 'TRUST' wala sawaal nahi.", "WALL SOCKET se sirf BIJLI aati hai,", "DATA nahi."], "college boy, relaxed now"),
                ("sunny", "Sunny", "और ट्रेन? दस बजकर चालीस! भाग!", ["Aur TRAIN? 10:40! BHAAG!"], "friend, jumping up")]),
    # 13 - next evening: Sunny's mall kiosk
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beta", 640, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("glow", 700, 560, 200, "#9fc4ff", 0.3)],
         tint=NIGHT, cam=(1.0, 1.08, 0.4, 0.5), chips=[("AGLI SHAAM · SUNNY KA CALL", RED, "white", 0)], fx=[("phone_ring", 0.0)],
         lines=[("sunny", "Sunny", "राहुल! पिछले हफ़्ते मॉल में मैंने ट्रस्ट दबाया था। अब बैंक के ओटीपी आ रहे हैं, जो मैंने माँगे ही नहीं!", ["Rahul! Pichhle hafte MALL mein maine TRUST dabaaya tha.", "Ab bank ke OTP aa rahe hain,", "jo maine MAANGE hi nahi!"], "teenage boy on the phone, panicking fast"),
                ("beta", "Rahul", "कोई ओटीपी किसी को मत बताना! कोई भी फ़ोन करे, बैंक वाला बनकर भी।", ["Koi OTP kisi ko MAT batana!", "Koi bhi phone kare, BANK wala bankar bhi."], "college boy, urgent")]),
    dict(kind="choice", hold=2.6, a=("RUKO, SHAAYAD KUCHH NAHI", "OTP hi to aaya hai"), b=("BANK + 1930 TURANT", "phone update, anjaan app hatao"),
         lines=[("narr", "", "सनी क्या करे? रुककर देखे, शायद कुछ न हो... या तुरंत बैंक और उन्नीस सौ तीस को बताए?",
                 ["Sunny kya kare?", "RUK ke dekhe...", "ya TURANT bank aur 1930?"], ASK)]),
    # 15 - act now
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "sunny", 500, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 900, 610, 0.6, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 1320, 600, 0.62, "worried", (-1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.06, 0.5, 0.5), chips=[("BANK HELPLINE · 1930 · CYBERCRIME.GOV.IN", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बैंक की हेल्पलाइन पर ऑनलाइन लेन-देन रोकवाओ, उन्नीस सौ तीस पर बताओ। अनजान ऐप हटाओ, पासवर्ड बदलो, फ़ोन अपडेट करो।", ["BANK helpline pe lenden ROKWAAO, 1930 pe batao.", "ANJAAN app hatao, PASSWORD badlo,", "phone UPDATE karo."], "college boy, calm, ticking points on his fingers"),
                ("papa", "Papa", "और फ़ोन की सेटिंग में यूएसबी को 'सिर्फ़ चार्जिंग' पर रखो। बाहर चार्ज करना हो, तो अपना पावर बैंक।", ["Aur USB ko 'SIRF CHARGING' pe rakho.", "Bahar charge karna ho to apna POWER BANK."], "father, steady")]),
    # 16 - warm close
    dict(kind="story", layers=[("bg", "balcony"),
                               ("actor", "sunny", 760, 610, 0.6, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1060, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.5), chips=[("PAISE BACH GAYE · TURANT BATAANE SE", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "बैंक ने कहा, समय पर बता दिया, इसलिए पैसे बच गए। यार, तू उस रात 'ट्रस्ट' दबा देता, तो हम दोनों रोते।", ["Bank ne kaha, SAMAY pe bataaya, isliye paise BACH gaye.", "Tu us raat TRUST daba deta,", "to hum DONO rote."], "friend, grateful, quiet"),
                ("beta", "Rahul", "चार्जर भूलना चलेगा, सावधानी भूलना नहीं।", ["CHARGER bhoolna chalega,", "SAAVDHAANI bhoolna nahi."], "college boy, smiling")]),
    dict(kind="steps", steps_title="PUBLIC CHARGING: YAAD RAKHO",
         steps=["PUBLIC USB PORT SE CHARGE MAT KARO", "APNA ADAPTER + WALL SOCKET", "YA APNA POWER BANK", "ANJAAN CABLE / LAPTOP NAHI",
                "'TRUST' / FILE TRANSFER? MANA", "USB = SIRF CHARGING", "PHONE UPDATE RAKHO", "SHAK? BANK + 1930"],
         lines=[("narr", "", "स्टेशन, मॉल या एयरपोर्ट के फ़्री यूएसबी पोर्ट से फ़ोन चार्ज मत करो। अपना अडैप्टर दीवार के सॉकेट में लगाओ, या अपना पावर बैंक रखो। अनजान केबल या अनजान लैपटॉप से फ़ोन मत जोड़ो। चार्ज करते समय 'ट्रस्ट' या फ़ाइल ट्रांसफ़र पूछे, तो मना करो, और यूएसबी को सिर्फ़ चार्जिंग पर रखो। फ़ोन हमेशा अपडेट रखो। कुछ भी अजीब लगे, तो तुरंत बैंक और उन्नीस सौ तीस पर बताओ।",
                 ["Public USB port se charge MAT karo.", "Apna ADAPTER + wall socket.", "Ya apna POWER BANK.", "ANJAAN cable / laptop nahi.",
                  "'TRUST' / file transfer? MANA.", "USB = sirf CHARGING.", "Phone UPDATE rakho.", "Shak? BANK + 1930."], None)]),
    dict(kind="outro", layers=platform(("actor", "sunny", 640, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                       ("actor", "beta", 940, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                       ("actor", "dost", 1500, 640, 0.56, "happy", (-1, 0.2), {"sit": "chair"}), kiosk=False),
         tint=NIGHT, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAP KAHAAN CHARGE KARTE HO?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपने भी कभी फ़्री चार्जिंग पर फ़ोन लगाया है? कमेंट में बताओ, और ये वीडियो उस दोस्त को भेजो जो हमेशा चार्जर भूलता है।",
                 ["Aapne bhi kabhi FREE CHARGING pe phone lagaaya?", "COMMENT karo, CHARGER bhoolne wale dost ko bhejo."], None)]),
], seo=dict(
    title="Phone 3%, Station Pe 'Free Charging'! 'Trust' Dabaoge? 😱🔌 Juice Jacking | Raat Ki Kahaani",
    description=("रात 10:31, प्लेटफ़ॉर्म 3। राहुल का फ़ोन 3% पर, ई-टिकट उसी में, चार्जर घर पर। सामने 'फ़्री मोबाइल चार्जिंग'... "
                 "केबल लगाते ही फ़ोन पूछता है 'Trust this device?' आप क्या करते?\n\n"
                 "✅ पब्लिक चार्जिंग से बचो (RBI / साइबर सुरक्षा सलाह):\n"
                 "1. स्टेशन, मॉल, एयरपोर्ट के फ़्री USB पोर्ट से फ़ोन चार्ज मत करो\n"
                 "2. अपना अडैप्टर दीवार के सॉकेट में लगाओ\n"
                 "3. या अपना पावर बैंक साथ रखो\n"
                 "4. अनजान केबल या अनजान लैपटॉप से फ़ोन मत जोड़ो\n"
                 "5. 'Trust' / फ़ाइल ट्रांसफ़र पूछे तो मना करो\n"
                 "6. USB को 'सिर्फ़ चार्जिंग' पर रखो\n"
                 "7. फ़ोन का सॉफ़्टवेयर अपडेट रखो\n"
                 "8. अनजाने OTP या लेन-देन दिखें: तुरंत बैंक, 1930 और cybercrime.gov.in\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #juicejacking #cybersafety #2danimation"),
    tags=["juice jacking", "public usb charging danger", "railway station charging", "trust this device popup", "raat ki kahani",
          "hindi animated story", "phone hacking hindi", "1930 helpline", "suspense story hindi", "moral story hindi"]))
