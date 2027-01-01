"""RK-68  'Galti se paise bhej diye': a crying stranger, a fake 'credited' SMS and a payment request disguised as a refund
(storyboard: storyboards/rk68_galti_se_bheje_paise.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def rasoi(*actors):
    return [("bg", "kitchen"), *actors]


def screen(kind, bg="kitchen:blur"):
    return [("bg", bg), ("prop", "g-phone", 960, 480, 0.94, {"screen": kind}), ("glow", 960, 540, 520, "#cfe0ff", 0.2)]


def ramesh(mood="sad", opts=None):
    return S.close("ajnabi", mood, "street-day:blur", {"pose": "phone", **(opts or {})})


STORY = dict(slug="rk68_galti_se_bheje_paise", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                          text=[("'GALTI SE 5000 BHEJ DIYE'", "white", 110), ("WAPAS KAROGE?", RED, 150)]),
             scenes=[
    # 1 - hook: a sobbing stranger on the line
    dict(kind="story", layers=rasoi(("actor", "mummy", 760, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                    ("glow", 1240, 470, 200, "#ffb36b", 0.25)),
         cam=(1.0, 1.08, 0.4, 0.5), chips=[("DOPAHAR 12:10 · MUMMY AKELI", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         title=[("DOPAHAR 12:10", "white", 110), ("ANJAAN KA ROTA HUA CALL", YEL, 100)],
         lines=[("ajnabi", "Ramesh", "बहनजी... मैंने ग़लती से आपके नंबर पर पाँच हज़ार भेज दिए। मेरी माँ की दवाई के पैसे थे...", ["Behenji... maine GALTI se aapke number pe", "PAANCH HAZAAR bhej diye...", "meri MAA ki dawai ke paise the..."], "man sobbing on the phone, desperate"),
                ("mummy", "Mummy", "अरे, रोइए मत भैया। मेरे नंबर पर? रुकिए, देखती हूँ।", ["Arre, ROIYE mat bhaiya.", "Mere number pe? Rukiye, DEKHTI hoon."], "mother, kind, a little flustered")]),
    # 2 - Ramesh pushes the SMS
    dict(kind="story", layers=ramesh("sad"), cam=(1.0, 1.06, 0.5, 0.45), chips=[("'SMS AAYA HOGA, DEKHIYE'", RED, "white", 0)],
         lines=[("ajnabi", "Ramesh", "आपको मैसेज आया होगा, क्रेडिटेड लिखा होगा। बस वापस कर दीजिए, भगवान आपका भला करेगा।", ["Aapko MESSAGE aaya hoga, CREDITED likha hoga.", "Bas WAPAS kar dijiye,", "BHAGWAN aapka bhala karega."], "man, pleading, voice breaking, slightly rushed")]),
    # 3 - the SMS
    dict(kind="story", layers=screen("sms"), cam=(1.0, 1.1, 0.5, 0.42), chips=[("SMS: RS 5,000 CREDITED", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "हाँ, लिखा तो है, पाँच हज़ार क्रेडिटेड। बेचारे की माँ बीमार है...", ["Haan, likha to hai, 5,000 CREDITED.", "Bechaare ki MAA bimaar hai..."], "mother, reading slowly, softening")]),
    # 4 - the 'refund' is a payment request
    dict(kind="story", layers=screen("collect"), cam=(1.04, 1.12, 0.5, 0.5), chips=[("'REQUEST BHEJI HAI, PAY DABAAO'", RED, "white", 0)],
         lines=[("ajnabi", "Ramesh", "मैंने आपको रिक्वेस्ट भेजी है बहनजी। बस 'पे' दबाकर अपना पिन डाल दीजिए, दो सेकंड का काम है।", ["Maine aapko REQUEST bheji hai behenji.", "Bas 'PAY' dabaake apna PIN daal dijiye,", "do second ka kaam hai."], "man, suddenly quick and practical"),
                ("mummy", "Mummy", "पिन डालूँ? पर पैसे तो मुझे लौटाने हैं...", ["PIN daaloon?", "Par paise to mujhe LAUTAANE hain..."], "mother, unsure, thumb hovering")]),
    dict(kind="choice", hold=2.8, a=("PIN DAALO, LAUTA DO", "maa ki dawai ke paise hain"), b=("PEHLE BANK APP DEKHO", "SMS nahi, balance"),
         lines=[("narr", "", "आप मम्मी की जगह होते तो? उसकी माँ के लिए पिन डालकर पैसे लौटाते... या पहले अपना बैंक ऐप खोलकर देखते?",
                 ["Aap Mummy ki jagah hote to?", "PIN daal ke lauta dete...", "ya pehle BANK APP dekhte?"], ASK)]),
    # 6 - Gudiya home from school spots the sender
    dict(kind="story", layers=rasoi(("actor", "mummy", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                    ("actor", "beti", 1160, 680, 0.5, "shock", (-1, 0.2), {"pose": "stop", "move": (-120, 0, 0.0, 0.4), "walk": True})),
         cam=(1.0, 1.08, 0.45, 0.55), chips=[("GUDIYA SCHOOL SE AAYI", "white", "#111", 0)], fx=[("door_open", 0.0)],
         lines=[("beti", "Gudiya", "मम्मी, रुको! ये एसएमएस तो किसी मोबाइल नंबर से आया है! बैंक का मैसेज ऐसे नंबर से नहीं आता।", ["Mummy, RUKO! Ye SMS to MOBILE NUMBER se aaya hai!", "BANK ka message aise nahi aata."], "little girl, out of breath, school bag on"),
                ("beti", "Gudiya", "एसएमएस नहीं, बैंक का ऐप खोलो। पैसे आए होंगे तो बैलेंस में दिखेंगे।", ["SMS nahi, BANK ka APP kholo.", "Paise aaye to BALANCE mein dikhenge."], "little girl, firm, pointing")]),
    # 7 - reveal 1: the balance never changed
    dict(kind="story", layers=screen("bank"), cam=(1.0, 1.08, 0.5, 0.45), red=True, chips=[("BALANCE: KOI 5,000 NAHI AAYE", RED, "white", 0.2)],
         lines=[("mummy", "Mummy", "बैलेंस बारह हज़ार तीन सौ चालीस, जितना था उतना। आज कोई पाँच हज़ार आए ही नहीं!", ["Balance 12,340, JITNA tha utna.", "Aaj koi paanch hazaar AAYE hi nahi!"], "mother, stunned, reading the bank app")]),
    # 8 - reveal 2: what PIN would have done
    dict(kind="story", layers=rasoi(("actor", "beti", 620, 680, 0.5, "worried", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 1000, 600, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         cam=(1.06, 1.12, 0.55, 0.45), chips=[("PIN = PAISE JAANA, AANA NAHI", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "और वो 'रिक्वेस्ट' लौटाने की नहीं, माँगने की थी। पिन डालते ही आपके पाँच हज़ार उसके पास।", ["Aur wo REQUEST lautaane ki nahi, MAANGNE ki thi.", "PIN daalte hi aapke 5,000 USKE paas."], "little girl, serious"),
                ("mummy", "Mummy", "हे भगवान... मैं तो उसकी माँ के लिए रो रही थी!", ["Hey BHAGWAN...", "Main to uski MAA ke liye ro rahi thi!"], "mother, shaken, hand on her cheek")]),
    # 9 - he turns nasty
    dict(kind="story", layers=ramesh("angry", {"pose": "point"}), cam=(1.0, 1.1, 0.5, 0.45), shake=(4, 0.8), red=True,
         chips=[("DOBARA CALL · DHAMKI", RED, "white", 0)], fx=[("phone_ring", 0.0)],
         lines=[("ajnabi", "Ramesh", "बहनजी, आप चोर हो! मेरे पैसे दबाकर बैठी हो! अभी पुलिस में जाऊँगा, आपका खाता बंद करवा दूँगा!", ["Behenji, aap CHOR ho!", "Mere paise daba ke baithi ho!", "Abhi POLICE mein jaaunga!"], "man shouting, aggressive, no more tears")]),
    dict(kind="choice", hold=2.8, a=("DARR KE BHEJ DO", "police ka jhanjhat kaun le"), b=("'APNE BANK SE BOLO'", "na QR, na PIN, call kaato"),
         lines=[("narr", "", "और जब वो धमकाए? डरकर पैसे भेज देते... या साफ़ बोलते, 'अपने बैंक से बात करो', और कॉल काटते?",
                 ["Aur jab wo DHAMKAAYE?", "Darr ke BHEJ dete...", "ya 'apne BANK se bolo' aur CALL kaato?"], ASK)]),
    # 11 - Mummy's line
    dict(kind="story", layers=S.close("mummy", "angry", "kitchen:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("GALTI SACH MEIN HUI? TO BANK SE", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "सुनो भैया, अगर सच में ग़लती हुई है तो अपने बैंक से शिकायत करो, बैंक देख लेगा। मैं न कुछ स्कैन करूँगी, न पिन डालूँगी।", ["Suno bhaiya, sach mein GALTI hui hai", "to apne BANK se shikayat karo.", "Na kuchh SCAN karungi, na PIN daalungi."], "mother, calm, cold and firm"),
                ("ajnabi", "Ramesh", "अरे बहनजी, सुनिए तो...", ["Arre behenji, suniye to..."], "man, deflated")]),
    # 12 - light beat: Dadi's postman logic
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 560, 610, 0.6, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "beti", 880, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1200, 600, 0.62, "relief", (-1, 0.2))],
         cam=(1.0, 1.08, 0.4, 0.55), chips=[("DADI NE SAB SUNA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "हमारे ज़माने में ग़लती से चिट्ठी आती थी, तो डाकिया ख़ुद वापस ले जाता था!", ["Hamare zamaane mein galti se CHITTHI aati thi,", "to DAAKIYA khud wapas le jaata tha!"], "grandmother, amused, wagging a finger"),
                ("beti", "Gudiya", "अब डाकिया नहीं दादी, बैंक!", ["Ab DAAKIYA nahi Dadi, BANK!"], "little girl, giggling"),
                ("dadi", "Dadi", "और ये रमेश रोज़ किसी न किसी को ग़लती से पैसे भेजता है? बड़ा लापरवाह है!", ["Aur ye RAMESH roz kisi ko galti se paise bhejta hai?", "Bada LAAPARWAAH hai!"], "grandmother, deadpan, everyone laughs")]),
    # 13 - evening: the neighbour who paid
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "aurat", 640, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True}),
                               ("actor", "mummy", 1120, 600, 0.62, "worried", (-1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.4, 0.5), chips=[("SHAAM 7 BAJE · PADOSAN MEENA", "white", "#111", 0)],
         lines=[("aurat", "Meena", "दीदी, पिछले हफ़्ते मुझे भी ऐसा ही फ़ोन आया था। मैंने पिन डाल दिया... पाँच हज़ार गए। मैं शर्म से किसी को बताई भी नहीं।", ["Didi, pichhle hafte mujhe bhi aisa hi PHONE aaya.", "Maine PIN daal diya... 5,000 GAYE.", "SHARAM se kisi ko bataaya bhi nahi."], "neighbour woman, embarrassed, teary"),
                ("mummy", "Mummy", "शर्म उसको आनी चाहिए, तुमको नहीं। चलो, अभी शिकायत करते हैं।", ["SHARAM usko aani chahiye, tumko nahi.", "Chalo, ABHI shikayat karte hain."], "mother, warm, taking her hand")]),
    dict(kind="choice", hold=2.6, a=("BLOCK KARO, BHOOL JAO", "ab kya fayda"), b=("1930 + CHAKSHU PE REPORT", "number band ho, doosre bachein"),
         lines=[("narr", "", "अब क्या करें? नंबर ब्लॉक करके भूल जाएँ... या उन्नीस सौ तीस और चक्षु पर रिपोर्ट करें?",
                 ["Ab kya karein?", "BLOCK karke BHOOL jaayein...", "ya 1930 aur CHAKSHU pe REPORT?"], ASK)]),
    # 15 - report: 1930 for Meena's loss, Chakshu for the number
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beta", 520, 610, 0.6, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "aurat", 900, 600, 0.62, "relief", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 1280, 600, 0.62, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("glow", 580, 560, 200, "#9fc4ff", 0.3)],
         tint=NIGHT, cam=(1.06, 1.0, 0.45, 0.5), chips=[("1930 · CYBERCRIME.GOV.IN · CHAKSHU (SANCHAR SAATHI)", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "मीना आंटी, आपके पैसे गए हैं तो उन्नीस सौ तीस पर, और साइबरक्राइम पोर्टल पर। जितना जल्दी, उतना अच्छा।", ["Meena aunty, paise GAYE hain to 1930 pe,", "aur CYBERCRIME portal pe.", "Jitna JALDI, utna achha."], "son, helpful, typing"),
                ("beta", "Rahul", "और मम्मी, आपके पैसे नहीं गए, फिर भी वो नंबर संचार साथी के चक्षु पर रिपोर्ट कर दिया। ताकि वो नंबर बंद हो।", ["Aur Mummy, aapke paise nahi gaye,", "phir bhi number CHAKSHU pe report kiya,", "taaki wo number BAND ho."], "son, proud")]),
    # 16 - Papa's honest question + warm close
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "papa", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 980, 600, 0.62, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "beti", 1300, 680, 0.5, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.5), chips=[("RAAT · PAPA GHAR AAYE", "white", "#111", 0)],
         lines=[("papa", "Papa", "और अगर कभी सच में किसी के पैसे हमारे खाते में आ जाएँ?", ["Aur agar kabhi SACH mein kisi ke paise", "hamare khaate mein aa jaayein?"], "father, thoughtful"),
                ("mummy", "Mummy", "तो भी अपने बैंक को बताओ, लौटाना बैंक के रास्ते से। किसी के कहने पर स्कैन या पिन, कभी नहीं।", ["To bhi apne BANK ko batao,", "lautana BANK ke raaste se.", "Kisi ke kehne pe SCAN ya PIN, kabhi nahi."], "mother, confident"),
                ("beti", "Gudiya", "आज की हीरो कौन? मैं!", ["Aaj ki HERO kaun? MAIN!"], "little girl, proud, everyone laughs")]),
    dict(kind="steps", steps_title="'GALTI SE PAISE' SCAM: YAAD RAKHO",
         steps=["SMS / SCREENSHOT PE BHAROSA NAHI", "BANK APP MEIN BALANCE DEKHO", "PAISE LENE MEIN PIN NAHI LAGTA",
                "UNKI REQUEST / QR KABHI NAHI", "'APNE BANK SE BOLO', CALL KAATO", "DHAMKI? DARO MAT, BLOCK",
                "PAISE GAYE? TURANT 1930", "NUMBER CHAKSHU PE REPORT"],
         lines=[("narr", "", "कोई कहे कि ग़लती से पैसे भेज दिए, तो एसएमएस या स्क्रीनशॉट पर भरोसा मत करो; अपने बैंक ऐप में बैलेंस देखो। पैसे लेने के लिए कभी पिन नहीं लगता; पिन सिर्फ़ पैसे भेजने के लिए है। उनकी भेजी रिक्वेस्ट या क्यू आर कभी मत खोलो। बोलो कि अपने बैंक से शिकायत करें, और कॉल काट दो। धमकी से डरो मत। पैसे कट जाएँ तो तुरंत उन्नीस सौ तीस पर कॉल करो, और ऐसा नंबर संचार साथी के चक्षु पर रिपोर्ट करो।",
                 ["SMS / screenshot pe BHAROSA nahi.", "Bank APP mein BALANCE dekho.", "Paise LENE mein PIN nahi lagta.", "Unki REQUEST / QR kabhi nahi.",
                  "'Apne BANK se bolo', call kaato.", "DHAMKI? Daro mat, BLOCK.", "Paise gaye? Turant 1930.", "Number CHAKSHU pe REPORT."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 380, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "mummy", 680, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 900, 680, 0.5, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 1150, 600, 0.62, "happy", (1, 0.2)),
                               ("actor", "beta", 1420, 610, 0.6, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKO AISA CALL AAYA?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपको भी 'ग़लती से पैसे भेज दिए' वाला कॉल आया है? कमेंट में बताओ, और ये वीडियो घर की मम्मियों और दादियों को ज़रूर दिखाओ।",
                 ["Aapko bhi 'GALTI SE PAISE' wala call aaya?", "COMMENT mein batao, MUMMY-DADI ko dikhao."], None)]),
], seo=dict(
    title="'Behenji, Galti Se 5000 Bhej Diye!' Wapas Karoge? 😢📱 Fake Credit SMS Scam | Raat Ki Kahaani",
    description=("दोपहर को मम्मी को एक अनजान का रोता हुआ फ़ोन: 'ग़लती से आपके नंबर पर पाँच हज़ार भेज दिए, माँ की दवाई के पैसे थे!' "
                 "SMS में लिखा था 'क्रेडिटेड'... और उसने 'लौटाने' के लिए रिक्वेस्ट भेज दी। आप क्या करते?\n\n"
                 "✅ 'ग़लती से पैसे भेजे' ठगी से बचो (RBI / NPCI की सलाह):\n"
                 "1. SMS या स्क्रीनशॉट पर भरोसा मत करो\n"
                 "2. अपने बैंक ऐप में बैलेंस ख़ुद देखो\n"
                 "3. पैसे लेने के लिए कभी UPI PIN नहीं लगता; PIN = पैसे भेजना\n"
                 "4. उनकी भेजी पेमेंट रिक्वेस्ट या QR कभी मत खोलो\n"
                 "5. बोलो 'अपने बैंक से शिकायत करो', और कॉल काटो\n"
                 "6. धमकी से मत डरो; नंबर ब्लॉक करो\n"
                 "7. पैसे कट गए? तुरंत 1930 और cybercrime.gov.in\n"
                 "8. ठगी वाला नंबर संचार साथी पोर्टल के 'चक्षु' पर रिपोर्ट करो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #upifraud #fakesms #2danimation"),
    tags=["wrong transfer scam", "galti se paise bhej diye", "fake credit sms", "upi collect request fraud", "raat ki kahani",
          "hindi animated story", "chakshu sanchar saathi", "1930 helpline", "suspense story hindi", "moral story hindi"]))
