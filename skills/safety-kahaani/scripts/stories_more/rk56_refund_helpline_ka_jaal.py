"""RK-56  Mummy calls the top search result for an airline refund helpline (storyboard: storyboards/rk56_refund_helpline_ka_jaal.md)
Lesson: take customer-care numbers only from the official app / website / ticket; a sponsored search result or a 10-digit
mobile "helpline" is a red flag; a UPI PIN is only for sending money, never for receiving; never install an app a caller
suggests; refunds go back to the original payment source on their own; report the number (Chakshu on Sanchar Saathi,
cybercrime.gov.in) and call 1930 at once if money is lost. RK-25 was a QR "scan to receive" scam; this is about search
results, the PIN screen and a remote-screen app."""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def ghar(*actors, bg="flat-day"):
    return [("bg", bg), *actors]


def phone_close(style, mood, scr, bg="flat-day:blur", x=560, opts=None, at=(1360, 560, 0.86)):
    return [("bg", bg), ("actor", style, x, 430, 1.15, mood, (1, 0.2), dict({"pose": "phone"}, **(opts or {}))),
            ("prop", "d-phone", *at, scr)]


SEARCH = {"screen": "search", "query": "airline refund helpline",
          "results": [("AD", "Aasmaan Airways Refund Helpline 24x7 Instant", "Call 98XXX-4X210"),
                      ("OFFICIAL", "Aasmaan Airways - Contact Us, Refund Status", "Customer care: in the app & on your ticket")]}
UPI = {"screen": "upi", "amount": "Rs 8,400", "payee": "refund.desk@okpay"}
DEBIT = {"screen": "alert", "alert": ["Rs 8,400 DEBITED", "A/c XX21 to refund.desk@okpay", "Refund nahi, paise GAYE"]}
OFFICIAL = {"screen": "search", "query": "Aasmaan Airways app · My Trips",
            "results": [("OFFICIAL", "E-ticket ASM-7Q2K · Cancelled · Refund initiated", "Official care: 1800-XXX-XXXX (ticket par)")]}
REAL_CALL = {"screen": "call", "name": "Aasmaan Airways (official)", "number": "1800-XXX-XXXX"}
REPORT = {"screen": "report", "title": "Report fraud call", "msgs": [("on", "Sanchar Saathi > Chakshu"), ("on", "cybercrime.gov.in"),
                                                                    ("off", "Paise kate? Turant 1930")]}

STORY = dict(slug="rk56_refund_helpline_ka_jaal", thumb=dict(scene=5, face=("mummy", "shock", 1660, 600, 1.0),
                                                             text=[("REFUND KE LIYE", "white", 120), ("PIN DAALO?", RED, 160)]),
             scenes=[
    # 1 - hook: no refund for 15 days, so Mummy searches and picks the top result
    dict(kind="story", layers=phone_close("mummy", "angry", SEARCH, at=(1500, 650, 0.78)), cam=(1.0, 1.07, 0.55, 0.5),
         chips=[("DOPAHAR 3:00 · FLIGHT CANCEL · REFUND ATKA", "white", "#111", 0)],
         title=[("DOPAHAR 3 BAJE", "white", 110), ("REFUND KAHAAN HAI?", YEL, 110)],
         lines=[("mummy", "Mummy", "फ़्लाइट कैंसल हुए पंद्रह दिन, आठ हज़ार चार सौ का रिफ़ंड अब तक नहीं! गूगल पे 'एयरलाइन रिफ़ंड हेल्पलाइन'... ये सबसे ऊपर वाला, चौबीस घंटे!",
                 ["Flight cancel hue PANDRAH din,", "8,400 ka REFUND ab tak nahi!", "Ye SABSE UPAR wala number, 24 ghante!"], "mother, fed up, scrolling")]),
    # 2 - Dadi's faith in the top result
    dict(kind="story", layers=ghar(("actor", "dadi", 1120, 557, 0.52, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 820, 520, 0.56, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 560, 590, 0.46, "happy", (1, 0.2))),
         cam=(1.04, 1.1, 0.6, 0.5), chips=[("'SPONSORED' · 10 ANK KA MOBILE NUMBER", RED, "white", 0.8)], fx=[("phone_ring", 1.6, -12)],
         lines=[("dadi", "Dadi", "सबसे ऊपर है, तो सबसे सच्चा होगा बहू। गूगल झूठ थोड़ी बोलता है।", ["Sabse UPAR hai, to sabse SACHCHA hoga bahu.", "GOOGLE jhooth thodi bolta hai."], "grandmother, confident, sweet"),
                ("mummy", "Mummy", "रिंग जा रही है... हेलो? आसमान एयरवेज़?", ["RING ja rahi hai...", "Hello? Aasmaan Airways?"], "mother, hopeful")]),
    # 3 - the "agent": refund in two minutes, just enter the PIN
    dict(kind="story", layers=[("bg", "office-night:blur"), ("actor", "nakli", 960, 560, 1.45, "happy", (-1, 0.2), {"pose": "phone"})],
         tint=(0, 0, 0, 0.25), cam=(1.0, 1.06, 0.5, 0.45), chips=[("'REFUND DESK' · BAHUT MEETHI AAWAAZ", YEL, "#111", 0)],
         lines=[("nakli", "'Refund Desk'", "जी मैम, आपका रिफ़ंड अटका है, मैं अभी करवाता हूँ। आपके यू पी आई ऐप में एक रिक्वेस्ट आएगी, बस पिन डाल दीजिए, पैसे आपके खाते में।",
                 ["Ji ma'am, aapka REFUND atka hai, main abhi karwata hoon.", "Aapke UPI app mein ek REQUEST aayegi,", "bas PIN daal dijiye, paise aapke khaate mein."], "smooth call-centre voice, polite, fast")]),
    # 4 - the screen says PAYING
    dict(kind="story", layers=phone_close("mummy", "worried", UPI, opts={"pose": "point", "dir": 1}), cam=(1.04, 1.12, 0.62, 0.5),
         chips=[("SCREEN: PAYING · MONEY WILL BE DEBITED", RED, "white", 0)],
         lines=[("mummy", "Mummy", "यहाँ तो लिखा है 'पेइंग, रिफ़ंड डेस्क, आठ हज़ार चार सौ'...", ["Yahaan to likha hai 'PAYING,", "refund desk, 8,400'..."], "mother, reading slowly, uneasy"),
                ("nakli", "'Refund Desk'", "वो सिस्टम का फ़ॉर्मैट है मैम। जल्दी पिन डालिए, रिक्वेस्ट दो मिनट में एक्सपायर हो जाएगी!", ["Wo SYSTEM ka format hai ma'am.", "JALDI PIN daaliye,", "request DO MINUTE mein expire ho jaayegi!"], "caller, rushing her")]),
    dict(kind="choice", hold=2.8, a=("PIN DAALO", "refund jaldi aa jaayega"), b=("RUKO, PADHO", "'debited' likha hai"),
         lines=[("narr", "", "आप क्या करते? रिफ़ंड के लिए पिन डाल देते... या रुककर स्क्रीन पढ़ते?",
                 ["Aap kya karte?", "Refund ke liye PIN daal dete...", "ya RUKKAR screen padhte?"], ASK)]),
    # 6 - Mummy stops: a PIN sends money
    dict(kind="story", layers=ghar(("actor", "mummy", 900, 520, 0.58, "angry", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "dadi", 1180, 557, 0.52, "shock", (-1, 0.2), {"pose": "cheeks"})),
         cam=(1.14, 1.22, 0.55, 0.45), chips=[("PIN = PAISE BHEJNA, LENA NAHI", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "रुको... पिन तो पैसे भेजने के लिए होता है। पैसे लेने में पिन कभी नहीं लगता!", ["RUKO... PIN to paise BHEJNE ke liye hota hai.", "Paise LENE mein PIN kabhi nahi lagta!"], "mother, sudden clarity, firm")]),
    # 7 - reveal: what the PIN would have done
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("prop", "d-phone", 960, 560, 0.95, DEBIT)],
         tint=(0, 0, 0, 0.35), red=True, shake=(5, 0.8), cam=(1.0, 1.1, 0.5, 0.45), chips=[("AGAR PIN DAAL DETI...", RED, "white", 0)],
         lines=[("dadi", "Dadi", "हे राम! रिफ़ंड आने की जगह आठ हज़ार चार सौ और चले जाते?", ["Hey RAAM! Refund aane ki jagah", "8,400 AUR chale jaate?"], "grandmother, horrified")]),
    # 8 - the caller switches: install an app and he'll do it
    dict(kind="story", layers=[("bg", "office-night:blur"), ("actor", "nakli", 960, 560, 1.45, "angry", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=(0, 0, 0, 0.35), cam=(1.0, 1.08, 0.5, 0.45), chips=[("'REFUNDASSIST' APP KA LINK AAYA", RED, "white", 0.5)],
         lines=[("nakli", "'Refund Desk'", "कोई बात नहीं मैम, टेक्निकल प्रॉब्लम है। मैं एक ऐप का लिंक भेजता हूँ, 'रिफ़ंड असिस्ट', इंस्टॉल कीजिए, मैं आपकी स्क्रीन से ख़ुद रिफ़ंड डाल दूँगा।",
                 ["Koi baat nahi ma'am, TECHNICAL problem hai.", "Ek APP ka link bhejta hoon, 'REFUND ASSIST',", "install kijiye, main SCREEN se khud daal dunga."], "caller, still polite, a little impatient")]),
    dict(kind="choice", hold=2.8, a=("APP INSTALL KARO", "agent khud kar dega"), b=("CALL KAATO", "caller ka app = khatra"),
         lines=[("narr", "", "अब? उसका बताया ऐप इंस्टॉल करते... या कॉल काट देते?", ["Ab?", "Uska bataaya APP install karte...", "ya CALL kaat dete?"], ASK)]),
    # 10 - Rahul gets home just in time
    dict(kind="story", layers=ghar(("actor", "beta", 1240, 520, 0.56, "shock", (-1, 0.2), {"pose": "stop", "move": (-120, 0, 0.0, 0.4), "walk": True}),
                                   ("actor", "mummy", 860, 520, 0.56, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "dadi", 600, 557, 0.52, "worried", (1, 0.2))),
         cam=(1.0, 1.08, 0.6, 0.5), chips=[("SCREEN-SHARE APP = SAB KUCH DIKHTA HAI", RED, "white", 0)], fx=[("door_open", 0.0, -8)],
         lines=[("beta", "Rahul", "मम्मी, कॉल काटो! ऐसे ऐप से वो आपकी पूरी स्क्रीन देख लेगा: ओ टी पी, पिन, बैंक, सब।", ["Mummy, CALL kaato!", "Aise APP se wo aapki poori SCREEN dekh lega:", "OTP, PIN, BANK, sab."], "teenager, bursting in, urgent"),
                ("mummy", "Mummy", "काट दिया! पर नंबर तो गूगल पे सबसे ऊपर था...", ["KAAT diya!", "Par number to GOOGLE pe sabse upar tha..."], "mother, shaken")]),
    # 11 - why the top result was fake, and where the real number is
    dict(kind="story", layers=phone_close("beta", "worried", OFFICIAL, opts={"pose": "point", "dir": 1}), cam=(1.0, 1.06, 0.6, 0.5),
         chips=[("NUMBER SIRF APP / SITE / TICKET SE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "वो 'स्पॉन्सर्ड' था, कोई भी पैसे देकर ऊपर आ सकता है। और दस अंक का मोबाइल नंबर! असली नंबर सिर्फ़ एयरलाइन की ऐप, वेबसाइट या टिकट पर।",
                 ["Wo 'SPONSORED' tha, koi bhi paise dekar upar aa sakta hai.", "Aur DAS ANK ka mobile number!", "Asli number sirf APP, WEBSITE ya TICKET pe."], "teenager, explaining, calm")]),
    # 12 - the real airline: refund already on its way, no PIN ever
    dict(kind="story", layers=phone_close("mummy", "relief", REAL_CALL, bg="flat-night:blur"), cam=(1.04, 1.1, 0.5, 0.5),
         chips=[("ASLI CUSTOMER CARE", "white", "#1f6f5c", 0)],
         lines=[("aurat", "Asli Customer Care", "मैम, आपका रिफ़ंड प्रोसेस हो चुका है, कुछ दिनों में उसी अकाउंट में आएगा जिससे पेमेंट हुआ था। हम कभी पिन, ओ टी पी या ऐप इंस्टॉल नहीं माँगते।",
                 ["Ma'am, aapka refund PROCESS ho chuka hai,", "USI account mein aayega jisse payment hua tha.", "Hum kabhi PIN, OTP ya APP install nahi maangte."], "airline agent on the phone, professional, calm")]),
    # 13 - light beat: Dadi's contact names
    dict(kind="story", layers=ghar(("actor", "dadi", 860, 557, 0.52, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 1120, 590, 0.46, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "beta", 1360, 520, 0.56, "happy", (-1, 0.2)), bg="flat-night"),
         tint=NIGHT, cam=(1.06, 1.12, 0.55, 0.5), chips=[("DADI KI CONTACT LIST", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "अब मैं असली नंबर 'असली आसमान' नाम से सेव करती हूँ, और उस वाले को 'चोर'!", ["Ab main asli number 'ASLI AASMAAN' naam se save karti hoon,", "aur us wale ko 'CHOR'!"], "grandmother, pleased with herself"),
                ("beti", "Gudiya", "दादी, चोर को सेव नहीं, ब्लॉक करते हैं!", ["Dadi, CHOR ko save nahi,", "BLOCK karte hain!"], "little girl, giggling"),
                ("dadi", "Dadi", "अच्छा! ब्लॉक... ब्लॉक... ये लाल वाला बटन?", ["Achha! BLOCK... block...", "ye LAAL wala button?"], "grandmother, laughing, squinting at the phone")]),
    # 14 - report the number even though no money was lost
    dict(kind="story", layers=phone_close("mummy", "worried", REPORT, bg="flat-night:blur", opts={"pose": "point", "dir": 1}), tint=NIGHT,
         cam=(1.0, 1.06, 0.6, 0.5), chips=[("PAISE NAHI GAYE, PHIR BHI REPORT", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "पैसे नहीं गए, फिर भी रिपोर्ट करूँगी: संचार साथी के 'चक्षु' पे ये नंबर, और साइबरक्राइम डॉट गॉव डॉट इन पर।",
                 ["Paise nahi gaye, phir bhi REPORT karungi:", "SANCHAR SAATHI ke 'CHAKSHU' pe ye number,", "aur CYBERCRIME.GOV.IN par."], "mother, determined"),
                ("beta", "Rahul", "और अगर पैसे कट जाते, तो उसी वक़्त उन्नीस सौ तीस।", ["Aur agar paise KAT jaate,", "to usi waqt 1930."], "teenager, nodding")]),
    # 15 - warm close
    dict(kind="story", layers=ghar(("actor", "mummy", 700, 520, 0.56, "relief", (1, 0.2), {"pose": "open"}),
                                   ("actor", "dadi", 960, 557, 0.52, "happy", (-1, 0.2)),
                                   ("actor", "beta", 1220, 520, 0.56, "happy", (-1, 0.2)),
                                   ("actor", "beti", 460, 590, 0.46, "happy", (1, 0.2)), bg="flat-night"),
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.5), chips=[("RAAT 9:00 · REFUND RAASTE MEIN, PAISE SALAAMAT", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "आज पिन न डालने से आठ हज़ार चार सौ बच गए। और ग़ुस्से में जल्दी करने की आदत भी छूटी।", ["Aaj PIN na daalne se 8,400 bach gaye.", "Aur GUSSE mein jaldi karne ki aadat bhi chhooti."], "mother, smiling, relieved"),
                ("dadi", "Dadi", "और मैंने सीखा, सबसे ऊपर वाला हमेशा सच्चा नहीं होता।", ["Aur maine seekha, SABSE UPAR wala", "hamesha SACHCHA nahi hota."], "grandmother, wise, amused"),
                ("beta", "Rahul", "दादी, गूगल नहीं, 'ऐड'!", ["Dadi, Google nahi, 'AD'!"], "teenager laughing, everyone laughs")]),
    dict(kind="steps", steps_title="NAKLI CUSTOMER CARE: YAAD RAKHO",
         steps=["NUMBER SIRF APP / SITE / TICKET SE", "'SPONSORED' YA MOBILE NUMBER = SHAK", "PIN SIRF PAISE BHEJNE KE LIYE",
                "PAISE LENE MEIN PIN NAHI LAGTA", "CALLER KE KEHNE PE APP INSTALL NAHI", "REFUND APNE AAP USI ACCOUNT MEIN",
                "FRAUD CALL? CHAKSHU PE REPORT", "PAISE KATE? TURANT 1930"],
         lines=[("narr", "", "कस्टमर केयर का नंबर सिर्फ़ कंपनी की ऑफ़िशियल ऐप, वेबसाइट या टिकट से लो। सर्च में सबसे ऊपर का 'स्पॉन्सर्ड' नंबर या दस अंक का मोबाइल नंबर हो, तो शक करो। यू पी आई पिन सिर्फ़ पैसे भेजने के लिए है, पैसे लेने में पिन कभी नहीं लगता। कॉल करने वाले के कहने पर कोई ऐप इंस्टॉल मत करो। रिफ़ंड अपने आप उसी अकाउंट में आता है जिससे पेमेंट हुआ था। फ़्रॉड कॉल का नंबर संचार साथी के चक्षु पर या साइबरक्राइम डॉट गॉव डॉट इन पर रिपोर्ट करो, और पैसे कट जाएँ तो तुरंत उन्नीस सौ तीस।",
                 ["Number sirf OFFICIAL app / site / ticket se.", "'SPONSORED' ya MOBILE number = SHAK.", "PIN sirf paise BHEJNE ke liye.",
                  "Paise LENE mein PIN nahi lagta.", "Caller ke kehne pe APP install nahi.", "Refund apne aap USI account mein.",
                  "Fraud call? CHAKSHU pe REPORT.", "Paise kate? Turant 1930."], None)]),
    dict(kind="outro", layers=ghar(("actor", "beti", 520, 590, 0.46, "happy", (1, 0.2)),
                                   ("actor", "mummy", 760, 520, 0.56, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "dadi", 1020, 557, 0.52, "happy", (-1, 0.2)),
                                   ("actor", "beta", 1280, 520, 0.56, "happy", (-1, 0.2), {"pose": "stop"})),
         cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("CUSTOMER CARE NUMBER KAHAAN SE LETE HO?", "white", 80), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप कस्टमर केयर का नंबर कहाँ से लेते हो? कमेंट में बताओ, और ये वीडियो घर के बड़ों को ज़रूर दिखाओ।",
                 ["Aap CUSTOMER CARE ka number kahaan se lete ho?", "COMMENT karo, aur ye video ghar ke BADON ko dikhao."], None)]),
], seo=dict(
    title="Google Pe Sabse Upar Wala Helpline Number... Nakli! Refund Ke Liye PIN? 😨📞 | Raat Ki Kahaani",
    description=("फ़्लाइट कैंसल, पंद्रह दिन से रिफ़ंड अटका। मम्मी ने गूगल पर 'एयरलाइन रिफ़ंड हेल्पलाइन' खोजा और सबसे ऊपर वाला नंबर मिलाया। "
                 "'एजेंट' बोला, 'यू पी आई में पिन डालिए, रिफ़ंड आ जाएगा'... आप क्या करते?\n\n"
                 "✅ नकली कस्टमर केयर से बचो:\n"
                 "1. हेल्पलाइन नंबर सिर्फ़ ऑफ़िशियल ऐप, वेबसाइट या टिकट/ईमेल से लो\n"
                 "2. सर्च में 'Sponsored' नंबर या 10 अंक का मोबाइल 'हेल्पलाइन' = शक\n"
                 "3. UPI पिन सिर्फ़ पैसे भेजने के लिए है\n"
                 "4. पैसे लेने में कभी पिन या QR स्कैन नहीं लगता\n"
                 "5. कॉल करने वाले के कहने पर कोई ऐप (स्क्रीन शेयर) इंस्टॉल मत करो\n"
                 "6. रिफ़ंड अपने आप उसी अकाउंट/कार्ड में आता है जिससे पेमेंट हुआ\n"
                 "7. फ़्रॉड कॉल: संचार साथी पर 'चक्षु' या cybercrime.gov.in पर रिपोर्ट\n"
                 "8. पैसे कट जाएँ: तुरंत 1930\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #customercarescam #upifraud #2danimation"),
    tags=["fake customer care number", "raat ki kahani", "hindi animated story", "refund scam hindi", "google search scam",
          "upi pin fraud", "screen sharing app fraud", "chakshu sanchar saathi", "suspense story hindi", "moral story hindi"]))
