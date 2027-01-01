"""RK-84  A wedding invitation that is really an .apk: OTPs start vanishing (storyboard: storyboards/rk84_shaadi_card_apk.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def phone(screen, bg="kitchen:blur", tap=False, who=None):
    """Close-up of Mummy's phone; who = (style, mood, opts) beside it."""
    lay = [("bg", bg), ("prop", "j-chat-phone", 720, 540, 1.0, {"screen": screen, "tap": tap})]
    if who:
        lay.append(("actor", who[0], 1420, 470, 1.0, who[1], (-1, 0.2), who[2]))
    return lay


STORY = dict(slug="rk84_shaadi_card_apk", thumb=dict(scene=2, face=("mummy", "shock", 1660, 600, 1.0),
                                                     text=[("SHAADI KA CARD.APK", "white", 120), ("INSTALL KAROGE?", RED, 130)]),
             scenes=[
    # 1 - hook: an invitation from a number nobody saved
    dict(kind="story", layers=[("bg", "kitchen"),
                               ("actor", "mummy", 820, 600, 0.58, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "dadi", 1180, 600, 0.56, "happy", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("SUBAH 10:15 · RASOI", "white", "#111", 0)],
         title=[("SHAADI KA CARD...", "white", 110), ("YA JAAL?", YEL, 120)],
         lines=[("mummy", "Mummy", "अरे, शर्मा जी की बेटी की शादी का कार्ड आया है! पर ये नंबर तो सेव नहीं है...", ["Arre, Sharma ji ki beti ki SHAADI ka card!", "Par ye NUMBER to save nahi hai..."], "mother, pleased then puzzled"),
                ("dadi", "Dadi", "खोलो बहू, देखें कब की है। लड्डू मिलेंगे!", ["KHOLO bahu, dekhen kab ki hai.", "LADDOO milenge!"], "grandmother, excited")]),
    # 2 - the 'card' wants to be installed
    dict(kind="story", layers=phone("chat", tap=True, who=("mummy", "worried", {"pose": "point", "dir": -1})),
         cam=(1.0, 1.1, 0.4, 0.5), chips=[("Shaadi_Card.apk · 4.2 MB", RED, "white", 0.3)],
         lines=[("mummy", "Mummy", "कार्ड खोलने के लिए 'इंस्टॉल करें' लिखा है... आजकल कार्ड भी इंस्टॉल होते हैं क्या?", ["Card kholne ke liye 'INSTALL karein' likha hai...", "aajkal card bhi INSTALL hote hain kya?"], "mother, unsure, squinting at the phone"),
                ("dadi", "Dadi", "सब डिजिटल है बहू, दबा दो।", ["Sab DIGITAL hai bahu, daba do."], "grandmother, offscreen, impatient")]),
    # 3 - the permission screen, and the dal is burning
    dict(kind="story", layers=phone("perm", bg="kitchen-night:blur", tap=True, who=("mummy", "worried", {"pose": "cheeks"})),
         cam=(1.08, 1.0, 0.4, 0.45), red=True, chips=[("SMS PADHNE + BHEJNE KI ANUMATI", RED, "white", 0.2)],
         lines=[("mummy", "Mummy", "अब ये एस एम एस पढ़ने और भेजने की इजाज़त माँग रहा है। कार्ड को एस एम एस से क्या काम?", ["Ab ye SMS padhne aur BHEJNE ki ijaazat maang raha hai.", "CARD ko SMS se kya kaam?"], "mother, suspicious"),
                ("dadi", "Dadi", "अरे जल्दी करो, दाल जल रही है!", ["Arre JALDI karo, DAAL jal rahi hai!"], "grandmother, flustered"),
                ("mummy", "Mummy", "ठीक है ठीक है... अलाउ।", ["Theek hai theek hai... ALLOW."], "mother, hurried, tapping")]),
    # 4 - an hour later: Rahul's phone got a strange message from Mummy's number
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beta", 1240, 600, 0.6, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 900, 600, 0.6, "shock", (1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 640, 600, 0.58, "worried", (1, 0.2))],
         cam=(1.0, 1.06, 0.6, 0.5), chips=[("EK GHANTE BAAD", "white", "#111", 0)],
         lines=[("beta", "Rahul", "मम्मी, आपके नंबर से मेरे पास अजीब मैसेज आया: 'शादी का कार्ड देखो', साथ में फ़ाइल!", ["Mummy, aapke NUMBER se ajeeb message aaya:", "'SHAADI ka card dekho', saath mein FILE!"], "teenager, alarmed"),
                ("mummy", "Mummy", "मैंने तो किसी को कुछ नहीं भेजा!", ["Maine to kisi ko KUCHH nahi bheja!"], "mother, confused, scared")]),
    # 5 - the inbox: OTPs arriving and vanishing
    dict(kind="story", layers=phone("sms", bg="flat-day:blur", who=("beta", "shock", {"pose": "point", "dir": -1})),
         cam=(1.0, 1.12, 0.38, 0.5), shake=(3, 1.0), chips=[("OTP AAYE... AUR GAAYAB", RED, "white", 0.4)], fx=[("phone_ring", 0.2, -10)],
         lines=[("beta", "Rahul", "देखो! बैंक के ओ टी पी आ रहे हैं और ख़ुद ग़ायब हो रहे हैं। चौबीस हज़ार कट भी गए!", ["Dekho! Bank ke OTP aa rahe hain", "aur KHUD gaayab ho rahe hain.", "CHAUBEES HAZAAR kat bhi gaye!"], "teenager, panicking"),
                ("beta", "Rahul", "वो कार्ड नहीं था, मम्मी, वो ऐप था। आपके एस एम एस पढ़ रहा है!", ["Wo card NAHI tha, Mummy, wo APP tha.", "Aapke SMS PADH raha hai!"], "teenager, realising")]),
    dict(kind="choice", hold=2.8, a=("PHONE RESTART KARO", "shayad glitch hai"), b=("TURANT FLIGHT MODE", "net aur SMS dono band"),
         lines=[("narr", "", "आप क्या करते? फ़ोन रीस्टार्ट करके देखते... या तुरंत फ़्लाइट मोड?",
                 ["Aap kya karte?", "Phone RESTART karke dekhte...", "ya turant FLIGHT MODE?"], ASK)]),
    # 7 - flight mode; what a restart would have cost
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beta", 900, 600, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1160, 600, 0.6, "sad", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.04, 1.14, 0.55, 0.45), chips=[("FLIGHT MODE ON · APP KA RAASTA BAND", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "फ़्लाइट मोड ऑन। रीस्टार्ट के बाद ऐप फिर चालू हो जाता, और उन दो मिनट में अगला ओ टी पी भी उनका।", ["FLIGHT MODE on.", "Restart ke baad app PHIR chalu ho jaata,", "aur agla OTP bhi UNKA."], "teenager, fast, focused"),
                ("beta", "Rahul", "अब सेटिंग्स में जाकर ये ऐप अनइंस्टॉल।", ["Ab SETTINGS mein jaakar", "ye app UNINSTALL."], "teenager, tapping through settings")]),
    # 8 - light beat: the bank number on the back of the card
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("actor", "dadi", 700, 470, 1.0, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1240, 470, 1.0, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.06, 0.5, 0.45),
         lines=[("mummy", "Mummy", "बैंक को फ़ोन, कार्ड के पीछे वाले नंबर पर। पर ये तो इतना छोटा लिखा है...", ["BANK ko phone, card ke PEECHHE wale number pe.", "Par ye to itna CHHOTA likha hai..."], "mother, squinting"),
                ("dadi", "Dadi", "ये लो मेरा चश्मा। ऐप के चक्कर में मैंने दबवाया, अब पढ़वाऊँगी भी मैं!", ["Ye lo mera CHASHMA.", "App ke chakkar mein maine DABWAYA,", "ab PADHWAAUNGI bhi main!"], "grandmother, guilty but funny")]),
    # 9 - a call from 'the bank'
    dict(kind="story", layers=[("bg", "office-night"),
                               ("actor", "nakli", 900, 560, 0.62, "happy", (1, 0.2), {"pose": "phone"})],
         tint=(0, 0, 0, 0.2), cam=(1.0, 1.1, 0.45, 0.5), fx=[("phone_ring", 0.0)],
         chips=[("ANJAAN NUMBER · 'BANK SE'", RED, "white", 0)],
         lines=[("nakli", "Call", "मैडम, बैंक से बोल रहा हूँ। आपके अकाउंट में फ़्रॉड हुआ है। ब्लॉक करने के लिए अभी आया ओ टी पी बताइए।", ["Madam, BANK se bol raha hoon.", "Aapke account mein FRAUD hua hai.", "Block ke liye abhi aaya OTP bataiye."], "smooth caller, fake concern, slightly too polite")]),
    # 10 - Mummy is tempted
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 820, 600, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1100, 600, 0.6, "shock", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "dadi", 1360, 600, 0.58, "worried", (-1, 0.2))],
         cam=(1.06, 1.0, 0.45, 0.5),
         lines=[("mummy", "Mummy", "बैंक वाले ख़ुद फ़ोन कर रहे हैं, राहुल... बता दूँ ओ टी पी?", ["BANK wale khud phone kar rahe hain, Rahul...", "bata doon OTP?"], "mother, torn, whispering")]),
    dict(kind="choice", hold=2.8, a=("OTP BATA DO", "bank hi to hai"), b=("PHONE KAATO", "khud bank ka asli number"),
         lines=[("narr", "", "आप क्या करते? बैंक है, ओ टी पी बता देते... या फ़ोन काटकर ख़ुद असली नंबर मिलाते?",
                 ["Aap kya karte?", "Bank hai, OTP BATA dete...", "ya phone KAAT ke khud asli number milaate?"], ASK)]),
    # 12 - reveal: the caller is the same gang
    dict(kind="story", layers=[("bg", "office-night"),
                               ("actor", "nakli", 900, 560, 0.62, "angry", (1, 0.2), {"pose": "phone"}),
                               ("actor", "ajnabi", 1200, 560, 0.62, "angry", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=(0, 0, 0, 0.2), red=True, cam=(1.0, 1.12, 0.55, 0.45),
         chips=[("OTP BATATE = BAAKI KHATA BHI KHAALI", RED, "white", 0.3)],
         lines=[("nakli", "Call", "काट दिया! लड़का समझदार निकला।", ["KAAT diya!", "Ladka SAMAJHDAAR nikla."], "fraudster, annoyed"),
                ("ajnabi", "Saathi", "बचे हुए पचास हज़ार भी जाने वाले थे...", ["Bache hue PACHAAS HAZAAR bhi", "jaane wale the..."], "second fraudster, sulking")]),
    # 13 - Rahul explains, Mummy calls the real bank
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("actor", "beta", 700, 470, 1.0, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1260, 470, 1.0, "relief", (-1, 0.2), {"pose": "phone"})],
         cam=(1.06, 1.0, 0.5, 0.45), chips=[("BANK KA ASLI NUMBER · CARD BLOCK", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बैंक कभी ओ टी पी नहीं माँगता। ये वही गिरोह है, उन्हें पता है आप घबराई हो।", ["BANK kabhi OTP nahi maangta.", "Ye WAHI giroh hai,", "unhe pata hai aap GHABRAAYI ho."], "teenager, firm"),
                ("mummy", "Mummy", "हैलो, बैंक? मेरा कार्ड, नेट बैंकिंग और यू पी आई अभी ब्लॉक कीजिए।", ["Hello, bank? Mera CARD, net banking", "aur UPI abhi BLOCK kijiye."], "mother on the official helpline, steadier now")]),
    # 14 - 1930: report fast
    dict(kind="story", layers=[("bg", "balcony-day"),
                               ("actor", "beta", 760, 560, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1040, 560, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("fg", "balcony-rail")],
         cam=(1.0, 1.1, 0.45, 0.5), chips=[("1930 · CYBER HELPLINE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "हैलो, एक नौ तीन शून्य? मम्मी के खाते से चौबीस हज़ार नौ सौ निन्यानवे गए, एक ए पी के फ़ाइल से।", ["Hello, 1930? Mummy ke khaate se 24,999 gaye,", "ek APK FILE se."], "teenager on the phone, clear"),
                ("police", "1930 Officer", "जल्दी बताया, अच्छा किया। बैंक को पैसा रोकने की अर्ज़ी भेज रहे हैं। साइबर क्राइम डॉट जी ओ वी डॉट इन पर शिकायत भी दर्ज करो।", ["JALDI bataya, achha kiya.", "Bank ko paisa ROKNE ki arzi bhej rahe hain.", "cybercrime.gov.in pe SHIKAYAT bhi darj karo."], "cyber officer, calm, practical")]),
    # 15 - evening: the real invitation arrives (and laddoos)
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "kaka", 1360, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1060, 600, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "dadi", 800, 600, 0.58, "happy", (1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.65, 0.5), chips=[("SHAAM · ASLI SHARMA JI", "white", "#111", 0)],
         lines=[("kaka", "Sharma Ji", "भाभी जी, प्रिया की शादी का कार्ड! और व्हाट्सऐप पर फ़ोटो भी भेजी है।", ["Bhabhi ji, PRIYA ki shaadi ka card!", "Aur WhatsApp pe PHOTO bhi bheji hai."], "old neighbour, beaming"),
                ("mummy", "Mummy", "फ़ोटो ही है ना? ए पी के तो नहीं?", ["PHOTO hi hai na? APK to nahi?"], "mother, cautious"),
                ("kaka", "Sharma Ji", "ए पी के? वो कौन सी मिठाई है?", ["APK? Wo kaun si MITHAI hai?"], "old man, baffled"),
                ("dadi", "Dadi", "लड्डू असली हैं ना? बस वही चाहिए!", ["LADDOO asli hain na?", "Bas WAHI chahiye!"], "grandmother, laughing")]),
    # 16 - the real card on screen: the rule
    dict(kind="story", layers=phone("pdf", bg="corridor5:blur", who=("beta", "happy", {"pose": "point", "dir": -1})),
         cam=(1.0, 1.08, 0.45, 0.5), chips=[("ASLI CARD = PHOTO / PDF", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "असली कार्ड फ़ोटो या पी डी एफ़ होता है। जो 'इंस्टॉल' माँगे, वो कार्ड नहीं, चोर है।", ["Asli card PHOTO ya PDF hota hai.", "Jo 'INSTALL' maange,", "wo card nahi, CHOR hai."], "teenager, confident"),
                ("mummy", "Mummy", "और ऐप सिर्फ़ प्ले स्टोर से। सारे पासवर्ड और यू पी आई पिन भी बदल दिए।", ["Aur app sirf PLAY STORE se.", "Saare PASSWORD aur UPI PIN bhi badal diye."], "mother, wiser, smiling")]),
    dict(kind="steps", steps_title="CHAT MEIN .APK: YAAD RAKHO",
         steps=["CHAT SE .APK KABHI INSTALL NAHI", "ASLI CARD = PHOTO YA PDF", "APP SIRF PLAY STORE SE", "SMS KI PERMISSION = KHATRA",
                "INSTALL HO GAYA? FLIGHT MODE", "APP UNINSTALL · BANK SE BLOCK", "PASSWORD, UPI PIN BADLO", "1930 · cybercrime.gov.in"],
         lines=[("narr", "", "चैट में आई ए पी के फ़ाइल कभी इंस्टॉल मत करो, चाहे वो शादी का कार्ड लगे। असली कार्ड फ़ोटो या पी डी एफ़ होता है, और ऐप सिर्फ़ प्ले स्टोर से लो। कोई ऐप एस एम एस पढ़ने या भेजने की इजाज़त माँगे, तो वो ख़तरे की घंटी है। ग़लती से इंस्टॉल हो जाए, तो तुरंत फ़्लाइट मोड, ऐप अनइंस्टॉल करो, और बैंक के असली नंबर पर कार्ड और यू पी आई ब्लॉक करवाओ। पासवर्ड और पिन बदलो, और जल्दी से जल्दी एक नौ तीन शून्य पर या साइबर क्राइम डॉट जी ओ वी डॉट इन पर शिकायत करो।",
                 ["Chat se .APK kabhi INSTALL nahi.", "Asli card PHOTO ya PDF.", "App sirf PLAY STORE se.", "SMS ki permission = KHATRA.",
                  "Install ho gaya? FLIGHT MODE.", "Uninstall, BANK se block.", "PASSWORD, UPI PIN badlo.", "Turant 1930 ya cybercrime.gov.in."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "kaka", 480, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 720, 600, 0.58, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 960, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1200, 600, 0.6, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKO .APK CARD AAYA HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपके परिवार में किसी को ऐसा 'कार्ड' आया है? कमेंट में बताओ, और ये वीडियो फ़ैमिली ग्रुप में ज़रूर भेजो।",
                 ["Aapke parivaar mein kisi ko aisa 'CARD' aaya hai?", "COMMENT mein batao, FAMILY GROUP mein bhejo."], None)]),
], seo=dict(
    title="Shaadi Ka Card.apk! Mummy Ne Install Kiya, OTP Gaayab 😱📱 | Raat Ki Kahaani",
    description=("एक अनजान नंबर से 'शर्मा जी की बेटी की शादी का कार्ड' आया, पर खोलने के लिए 'इंस्टॉल करें' लिखा था। मम्मी ने इंस्टॉल किया, "
                 "एस एम एस की इजाज़त दी... और बैंक के ओ टी पी ग़ायब होने लगे। आप क्या करते?\n\n"
                 "✅ APK फ़्रॉड से बचाव:\n"
                 "1. चैट में आई .apk फ़ाइल कभी इंस्टॉल मत करो\n"
                 "2. असली निमंत्रण फ़ोटो या PDF होता है, ऐप नहीं\n"
                 "3. ऐप सिर्फ़ Play Store से\n"
                 "4. कोई ऐप SMS पढ़ने/भेजने की इजाज़त माँगे: ख़तरा\n"
                 "5. इंस्टॉल हो गया? तुरंत फ़्लाइट मोड, फिर ऐप अनइंस्टॉल\n"
                 "6. बैंक के असली नंबर (कार्ड के पीछे) पर कार्ड/UPI ब्लॉक; बैंक कभी OTP नहीं माँगता\n"
                 "7. पासवर्ड और UPI PIN बदलो\n"
                 "8. तुरंत 1930 पर कॉल या cybercrime.gov.in पर शिकायत\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #apkfraud #cybersafety #2danimation"),
    tags=["apk file fraud", "wedding invitation scam", "sms permission malware", "otp theft", "raat ki kahani",
          "hindi animated story", "1930 helpline", "safety tips hindi", "suspense story hindi", "moral story hindi"]))
