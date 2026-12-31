"""RK-70  Monkeys on the rooftop: Gudiya takes biscuits up while the clothes dry, smiles at a monkey, and a troop closes in
(storyboard: storyboards/rk70_chhat_pe_bandar.md)"""
import stories as S
from stories import YEL, RED, ASK


def chhat(*items):
    return [("bg", "g-chhat"), *items]


def bandar(x, by, s=0.62, pose="sit", flip=True, **kw):
    return ("prop", "g-monkey", x, by, s, {"pose": pose, "flip": flip, **kw})


STORY = dict(slug="rk70_chhat_pe_bandar", thumb=dict(scene=2, face=("beti", "shock", 1660, 620, 1.1),
                                                     text=[("CHHAT PE BANDAR!", "white", 130), ("MUSKURAOGE YA BHAAGOGE?", RED, 100)]),
             scenes=[
    # 1 - hook: biscuits on the roof, one monkey on the parapet, and a big friendly grin
    dict(kind="story", layers=chhat(bandar(1500, 640, 0.6, "sit"),
                                    ("actor", "beti", 760, 640, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                                    ("prop", "g-biscuits", 980, 1000, 1.0, {})),
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("DOPAHAR 3:30 · CHHAT · KAPDE SOOKH RAHE", "white", "#111", 0)],
         title=[("DOPAHAR 3:30", "white", 110), ("CHHAT PE KAUN AAYA?", YEL, 100)],
         lines=[("beti", "Gudiya", "मम्मी ने कपड़े उतारने भेजा, और मैं बिस्किट भी ले आई! अरे... एक बंदर! कितना प्यारा!", ["Mummy ne KAPDE utaarne bheja,", "aur main BISCUIT bhi le aayi!", "Arre... ek BANDAR! Kitna pyaara!"], "little girl, delighted, then surprised"),
                ("beti", "Gudiya", "बंदर मामा, बिस्किट खाओगे? देखो, मैं हँस रही हूँ!", ["BANDAR MAMA, biscuit khaoge?", "Dekho, main HANS rahi hoon!"], "little girl, sweet, grinning wide, holding up the packet")]),
    # 2 - the grin is a challenge: teeth back, and more of them arrive
    dict(kind="story", layers=chhat(bandar(1300, 1010, 0.95, "threat"),
                                    bandar(1700, 640, 0.55, "sit", look=-1),
                                    bandar(1680, 990, 0.85, "walk"),
                                    bandar(1120, 640, 0.5, "sit"),
                                    ("actor", "beti", 640, 640, 0.5, "shock", (1, 0.2), {"pose": "clutch"})),
         shake=(3, 0.6), red=True, cam=(1.0, 1.12, 0.65, 0.6), chips=[("EK... DO... TEEN... CHAAR BANDAR", RED, "white", 0.2)],
         lines=[("beti", "Gudiya", "ये तो दाँत दिखा रहा है! और... और आ गए! पेड़ से, टंकी से... चार!", ["Ye to DAANT dikha raha hai!", "Aur AA gaye! Ped se, TANKI se... CHAAR!"], "little girl, voice shaking, backing up")]),
    # 3 - Rahul at the stair door
    dict(kind="story", layers=chhat(("actor", "beta", 170, 610, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                    ("actor", "beti", 760, 640, 0.5, "shock", (-1, 0.2), {"pose": "clutch"}),
                                    bandar(1240, 1010, 0.95, "threat")),
         cam=(1.0, 1.06, 0.3, 0.5), chips=[("RAHUL SEEDHI KE DARWAAZE PE", "white", "#111", 0)],
         lines=[("beta", "Rahul", "गुड़िया! हिलना मत! और दाँत मत दिखाना, उसकी आँखों में मत घूरना!", ["Gudiya! HILNA mat!", "DAANT mat dikhana,", "uski AANKHON mein mat ghoorna!"], "teenage brother, urgent but low voice"),
                ("beti", "Gudiya", "भैया, मैं दरवाज़े तक भाग जाऊँ? बस दस क़दम हैं!", ["Bhaiya, main DARWAAZE tak bhaag jaaun?", "Bas DAS kadam hain!"], "little girl, terrified, whispering")]),
    dict(kind="choice", hold=2.8, a=("BHAAGO DARWAAZE TAK", "bas das kadam"), b=("RUKO, NAZAR NEECHE", "na daant, na ghoorna"),
         lines=[("narr", "", "आप गुड़िया की जगह होते तो? दरवाज़े की तरफ़ भागते... या रुककर नज़र नीचे करते?",
                 ["Aap Gudiya ki jagah hote to?", "DARWAAZE ki taraf bhaagte...", "ya RUK ke NAZAR neeche?"], ASK)]),
    # 5 - Gudiya freezes; the monkey sits back
    dict(kind="story", layers=chhat(("actor", "beti", 760, 640, 0.5, "worried", (1, 0.4), {"pose": "clasp"}),
                                    bandar(1220, 1010, 0.95, "sit"),
                                    bandar(1600, 990, 0.8, "sit", look=-1)),
         cam=(1.06, 1.14, 0.5, 0.6), chips=[("BANDAR KE LIYE MUSKAAN = DAANT = LADAAI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "शाबाश। बंदर के लिए मुस्कान का मतलब दाँत दिखाना, यानी लड़ाई। घूरना भी चुनौती है।", ["SHAABAASH. Bandar ke liye MUSKAAN = DAANT dikhana,", "yaani LADAAI. GHOORNA bhi chunauti hai."], "brother, calm and slow, off to the side"),
                ("beti", "Gudiya", "मैंने नीचे देखा... और वो बैठ गया!", ["Maine NEECHE dekha...", "aur wo BAITH gaya!"], "little girl, amazed, still trembling")]),
    # 6 - reveal: on the next roof, Pintu runs
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("actor", "sunny", 900, 640, 0.56, "shock", (-1, 0.2), {"move": (-520, 0, 0.0, 0.7), "walk": True}),
                               ("prop", "g-monkey", 1500, 1040, 0.85, {"pose": "walk", "flip": True, "move": (-560, 0, 0.1, 0.8)}),
                               ("prop", "g-monkey", 1800, 1040, 0.8, {"pose": "walk", "flip": True, "move": (-520, 0, 0.2, 0.9)})],
         shake=(5, 0.5), red=True, cam=(1.0, 1.1, 0.4, 0.55), chips=[("BAGAL KI CHHAT · PINTU BHAAGA", RED, "white", 0)],
         fx=[("thud", 2.6)],
         lines=[("beti", "Gudiya", "भैया, उधर देखो! पिंटू भैया भागे... और बंदर उनके पीछे!", ["Bhaiya, UDHAR dekho!", "PINTU bhaiya bhaage... aur bandar PEECHHE!"], "little girl, horrified, pointing across"),
                ("sunny", "Pintu", "आह! मम्मी! इसने हाथ पर नोच लिया!", ["AAH! MUMMY!", "Isne HAATH pe noch liya!"], "teenage boy screaming, falling, from the next roof")]),
    # 7 - the big one wants the packet
    dict(kind="story", layers=chhat(("actor", "beti", 760, 640, 0.5, "shock", (1, 0.3), {"pose": "clutch"}),
                                    ("prop", "g-biscuits", 900, 1000, 1.0, {}),
                                    bandar(1140, 1020, 1.0, "threat")),
         shake=(4, 0.7), red=True, cam=(1.08, 1.2, 0.55, 0.62), chips=[("NAZAR PACKET PE HAI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "ये मेरे पैकेट की तरफ़ आ रहा है! ये मेरा बिस्किट है!", ["Ye mere PACKET ki taraf aa raha hai!", "Ye MERA biscuit hai!"], "little girl, clutching the packet, scared and stubborn")]),
    dict(kind="choice", hold=2.8, a=("PACKET PAKDE RAHO", "mera biscuit hai"), b=("PACKET GIRAO, DHEERE CHALO", "biscuit jaaye, haath nahi"),
         lines=[("narr", "", "अब क्या करें? पैकेट कसकर पकड़े रहें... या नीचे गिराकर धीरे-धीरे दरवाज़े की ओर चलें?",
                 ["Ab kya karein?", "PACKET kaskar pakde rahein...", "ya GIRA ke DHEERE-DHEERE chalein?"], ASK)]),
    # 9 - drop it, back away calmly, never turn and run
    dict(kind="story", layers=chhat(("actor", "beti", 760, 640, 0.5, "worried", (-1, 0.4), {"move": (-380, 0, 0.3, 1.0), "walk": True}),
                                    ("actor", "beta", 200, 610, 0.6, "worried", (1, 0.2), {"pose": "open"}),
                                    ("prop", "g-biscuits", 1000, 1010, 1.0, {"torn": True}),
                                    bandar(1120, 1010, 0.95, "sit", food=True),
                                    bandar(1500, 1000, 0.85, "walk")),
         cam=(1.0, 1.08, 0.35, 0.55), chips=[("PACKET GIRAAYA · PEETH NAHI MODI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पैकेट गिरा दो, और मुँह उनकी तरफ़ रखकर धीरे-धीरे पीछे आओ। पीठ मोड़कर भागना नहीं। बिस्किट जाए, हाथ नहीं।", ["Packet GIRA do. Munh unki taraf rakh ke", "DHEERE-DHEERE peechhe aao.", "BISCUIT jaaye, HAATH nahi."], "brother, steady, reaching out an open hand"),
                ("beti", "Gudiya", "गिरा दिया... सब पैकेट पर टूट पड़े!", ["GIRA diya...", "Sab PACKET pe toot pade!"], "little girl, stepping back slowly")]),
    # 10 - inside, door shut; light beat
    dict(kind="story", layers=[("bg", "stairwell"),
                               ("actor", "beti", 760, 260, 0.5, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1000, 300, 0.56, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.08, 0.45, 0.35), chips=[("ANDAR · DARWAAZA BAND", "white", "#111", 0)], fx=[("door_open", 0.0)],
         lines=[("beti", "Gudiya", "मेरा पूरा पैकेट ले गए! चौदह बिस्किट थे!", ["Mera POORA packet le gaye!", "CHAUDAH biscuit the!"], "little girl, sulking"),
                ("beta", "Rahul", "और मेरी एक जुराब भी तार से ले गए। अब वो बंदर स्टाइल में घूमेगा!", ["Aur meri ek JURAAB bhi taar se le gaye.", "Ab wo bandar STYLE mein ghoomega!"], "brother, laughing"),
                ("beti", "Gudiya", "हा हा! एक जुराब वाला बंदर!", ["Ha ha! Ek JURAAB wala bandar!"], "little girl, giggling through tears")]),
    # 11 - Pintu downstairs: washed 15 minutes, off for the vaccine
    dict(kind="story", layers=[("bg", "corridor"),
                               ("actor", "aurat", 520, 600, 0.62, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "sunny", 880, 610, 0.6, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("actor", "beta", 1300, 610, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.08, 0.45, 0.5), chips=[("SAABUN-PAANI 15 MINUTE · ANTI-RABIES TEEKA", YEL, "#111", 0)],
         lines=[("aurat", "Pintu ki Mummy", "खरोंच छोटी है, पर बंदर से भी रेबीज़ हो सकता है। पंद्रह मिनट साबुन और बहते पानी से धोया, अब अस्पताल, टीका लगवाने।", ["Kharonch CHHOTI hai, par bandar se bhi RABIES.", "PANDRAH minute saabun-paani se dhoya,", "ab hospital, TEEKA lagwaane."], "mother, worried but organised, holding her son's arm"),
                ("sunny", "Pintu", "मैं भागा, इसीलिए उसने पकड़ा। गुड़िया तो वहीं रुक गई थी!", ["Main BHAAGA, isiliye usne pakda.", "Gudiya to WAHIN ruk gayi thi!"], "teenage boy, wincing, embarrassed")]),
    # 12 - why do they come? Dadi's Tuesday bananas
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 520, 610, 0.6, "happy", (1, 0.2), {"pose": "pray"}),
                               ("actor", "beti", 900, 680, 0.5, "worried", (-1, 0.2)),
                               ("actor", "beta", 1300, 610, 0.6, "worried", (-1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.08, 0.4, 0.5), chips=[("SHAAM · DADI KA MANGALVAAR", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "आज मंगलवार है। मैं तो हर हफ़्ते छत पर बंदरों को केले खिलाती हूँ, हनुमान जी के नाम पर। पुण्य मिलता है।", ["Aaj MANGALVAAR hai. Main har hafte chhat pe", "bandaron ko KELE khilaati hoon,", "HANUMAN JI ke naam pe."], "grandmother, devout, content"),
                ("beti", "Gudiya", "दादी... इसीलिए तो वो रोज़ छत पर आते हैं।", ["Dadi... ISILIYE to wo roz chhat pe aate hain."], "little girl, softly")]),
    dict(kind="choice", hold=2.6, a=("KHILAATE RAHO", "punya ka kaam hai"), b=("KHILAANA BAND, NIGAM KO BATAO", "daan mandir mein, chhat pe nahi"),
         lines=[("narr", "", "दादी क्या करें? छत पर खिलाती रहें... या खिलाना बंद करके नगर निगम या वन विभाग को बताएँ?",
                 ["Dadi kya karein?", "Chhat pe KHILAATI rahein...", "ya band karke NAGAR NIGAM ko batayein?"], ASK)]),
    # 14 - the answer, with respect
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beta", 580, 610, 0.6, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "dadi", 1000, 610, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 1380, 600, 0.62, "happy", (-1, 0.2))],
         cam=(1.06, 1.0, 0.5, 0.5), chips=[("KHILAANE SE DARR KHATAM, HAMLE ZYAADA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "दादी, खिलाने से वो इंसानों से डरना छोड़ देते हैं, और खाना छीनने लगते हैं। पिंटू के हाथ पर उसी का निशान है।", ["Dadi, KHILAANE se wo insaanon se darna chhod dete hain,", "aur khaana CHHEENNE lagte hain.", "Pintu ke haath pe usi ka NISHAAN hai."], "grandson, gentle, respectful"),
                ("beta", "Rahul", "प्रसाद मंदिर में दान कर दो। और झुंड रोज़ आए, तो नगर निगम या वन विभाग को बताएँगे।", ["PRASAD mandir mein daan kar do.", "Jhund roz aaye to NAGAR NIGAM ya VAN VIBHAG ko."], "grandson, warm")]),
    # 15 - warm close
    dict(kind="story", layers=[("bg", "balcony-day"),
                               ("actor", "dadi", 760, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1060, 680, 0.5, "happy", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.45, 0.55), chips=[("DADI AUR GUDIYA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "ठीक है, अब केले मंदिर जाएँगे। हनुमान जी नाराज़ नहीं होंगे, उन्हें तो मेरी गुड़िया सलामत चाहिए।", ["Theek hai, ab KELE mandir jaayenge.", "Hanuman ji NARAAZ nahi honge,", "unhe to meri GUDIYA salaamat chahiye."], "grandmother, tender, hugging"),
                ("beti", "Gudiya", "और मैं अब छत पर बिस्किट कभी नहीं ले जाऊँगी!", ["Aur main ab chhat pe BISCUIT kabhi nahi le jaaungi!"], "little girl, promise, smiling")]),
    dict(kind="steps", steps_title="BANDAR: YAAD RAKHO",
         steps=["BANDAR KO KHAANA MAT DO", "CHHAT PE KHAANA / PACKET NAHI", "DAANT MAT DIKHAO, GHOORO MAT", "BHAAGO MAT, RUKO",
                "PACKET / THAILA GIRAO", "DHEERE PEECHHE, PHIR ANDAR", "KAATA/NOCHA? 15 MIN SAABUN-PAANI", "TURANT ANTI-RABIES TEEKA"],
         lines=[("narr", "", "बंदरों को कभी खाना मत दो, और छत पर खाने का पैकेट लेकर मत जाओ। बंदर के सामने दाँत मत दिखाओ, मुस्कुराना भी उसे लड़ाई लगता है, और उसकी आँखों में मत घूरो। भागो मत, वहीं रुको। खाना या थैला नीचे गिरा दो, और मुँह उसकी तरफ़ रखकर धीरे-धीरे पीछे हटो, फिर अंदर जाकर दरवाज़ा बंद करो। बंदर काटे या नोचे, तो घाव को पंद्रह मिनट साबुन और बहते पानी से धोओ, और उसी दिन अस्पताल जाकर एंटी-रेबीज़ टीका लगवाओ।",
                 ["Bandar ko KHAANA mat do.", "Chhat pe khaana / PACKET nahi.", "DAANT mat dikhao, GHOORO mat.", "BHAAGO mat, RUKO.",
                  "Packet / thaila GIRAO.", "DHEERE peechhe, phir ANDAR.", "Kaata/nocha? 15 MIN saabun-paani.", "Turant ANTI-RABIES teeka."], None)]),
    dict(kind="outro", layers=chhat(("actor", "dadi", 460, 610, 0.6, "happy", (1, 0.2)),
                                    ("actor", "beti", 820, 680, 0.5, "happy", (1, 0.2)),
                                    ("actor", "beta", 1180, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                    bandar(1700, 640, 0.55, "sit", look=-1)),
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKI CHHAT PE BHI BANDAR?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपकी छत या गली में भी बंदर आते हैं? कमेंट में बताओ, और ये वीडियो घर के बच्चों को ज़रूर दिखाओ।",
                 ["Aapki CHHAT pe bhi BANDAR aate hain?", "COMMENT karo, aur BACHCHON ko dikhao."], None)]),
], seo=dict(
    title="Chhat Pe Bandaron Ka Jhund! Muskaraoge Ya Bhaagoge? 😱🐒 Monkey Safety | Raat Ki Kahaani",
    description=("दोपहर 3:30, छत पर कपड़े सूख रहे हैं। गुड़िया बिस्किट लेकर ऊपर गई और एक बंदर को देखकर मुस्कुराई... "
                 "बंदर ने दाँत दिखाए, और देखते ही देखते चार बंदर! आप क्या करते?\n\n"
                 "✅ बंदर से बचाव:\n"
                 "1. बंदरों को कभी खाना मत दो; छत पर खाने का पैकेट मत ले जाओ\n"
                 "2. दाँत मत दिखाओ (मुस्कान भी उन्हें धमकी लगती है), आँखों में मत घूरो\n"
                 "3. भागो मत, वहीं रुको\n"
                 "4. खाना या थैला नीचे गिरा दो\n"
                 "5. मुँह उनकी तरफ़ रखकर धीरे-धीरे पीछे हटो, फिर अंदर जाकर दरवाज़ा बंद\n"
                 "6. झुंड रोज़ आए तो नगर निगम / वन विभाग को बताओ\n"
                 "7. काटे या नोचे: घाव को 15 मिनट साबुन और बहते पानी से धोओ\n"
                 "8. उसी दिन अस्पताल जाकर एंटी-रेबीज़ टीका (डॉक्टर की सलाह से पूरा कोर्स)\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #monkeyattack #rabies #2danimation"),
    tags=["monkey attack safety", "bandar se kaise bache", "monkey bite first aid", "dont feed monkeys", "raat ki kahani",
          "hindi animated story", "rooftop safety kids", "anti rabies vaccine", "suspense story hindi", "moral story hindi"]))
