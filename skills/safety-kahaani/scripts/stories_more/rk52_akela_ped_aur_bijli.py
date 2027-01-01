"""RK-52  storm in the wheat field: everyone runs for the lone tree (storyboard: storyboards/rk52_akela_ped_aur_bijli.md)
Lightning safety per NDMA: indoors / closed car when thunder roars, never a lone tree, pole or water, crouch on the balls of
the feet if caught in the open (never lie flat), stay off metal, wait 30 min after the last thunder, Damini app; a struck
person carries no charge: help, CPR if not breathing, 108."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

STORM = (20, 26, 50, 0.22)
RAIN = dict(rain="all", amb="storm")


def field(*actors, bolt=None, extra=()):
    """d-khet-storm with optional lightning strike (target x, y) and extra props in front."""
    lay = [("bg", "d-khet-storm"), *actors, *extra]
    if bolt:
        lay.append(("prop", "d-bolt", bolt[0] - 80, -20, 1.4, {"to": bolt, "at": (0.6, 2.4)}))
    return lay


def pump(*actors):
    return [("bg", "d-pumphouse"), ("glow", 980, 140, 300, "#ffd58a", 0.3), *actors]


def phone_close(style, mood, bg, scr, x=560, look=(1, 0.2)):
    return [("bg", bg), ("actor", style, x, 430, 1.15, mood, look, {"pose": "phone"}),
            ("prop", "d-phone", 1360, 560, 0.86, scr), ("glow", 1360, 560, 420, "#bcd4ff", 0.18)]


DAMINI = {"screen": "alert", "alert": ["DAMINI: BIJLI ALERT", "Agle 30 min aapke ilaake mein bijli girne ka khatra",
                                       "Pakki chhat ke neeche jaayein"]}
CALL = {"screen": "call", "name": "Bhola", "number": "+91 9XXXX XXX21"}

STORY = dict(slug="rk52_akela_ped_aur_bijli", thumb=dict(scene=6, face=("beti", "shock", 1660, 620, 1.1),
                                                         text=[("TOOFAN MEIN", "white", 130), ("PED KE NEECHE?", RED, 140)]),
             scenes=[
    # 1 - hook: Gudiya counts the gap between flash and thunder: the storm is close
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("actor", "kaka", 420, 520, 0.52, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "papa", 660, 520, 0.52, "worried", (1, -0.2)),
                               ("actor", "beti", 1180, 590, 0.44, "shock", (-1, -0.3), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 1420, 520, 0.52, "worried", (-1, -0.2))],
         tint=(30, 20, 40, 0.25), cam=(1.0, 1.08, 0.55, 0.5), chips=[("SHAAM 5:10 · GEHU KI KATAAI", "white", "#111", 0)],
         title=[("SHAAM 5:10", "white", 110), ("AASMAAN KAALA HO GAYA...", YEL, 96)], fx=[("thunder", 2.2, -6)],
         lines=[("beti", "Gudiya", "भैया, बिजली चमकी! एक... दो... तीन... धड़ाम! सिर्फ़ तीन सेकंड!", ["Bhaiya, BIJLI chamki!", "Ek... do... teen... DHADAAM!", "Sirf TEEN second!"], "little girl, excited then scared, counting"),
                ("beta", "Rahul", "तीन सेकंड मतलब तूफ़ान बस एक किलोमीटर दूर है।", ["Teen second matlab TOOFAN", "bas EK kilometre door hai."], "teenager, uneasy, looking at the sky"),
                ("kaka", "Ramdeen Kaka", "अरे बस दो कतार और। बारिश से पहले गेहूँ समेट लो।", ["Arre bas DO kataar aur.", "Baarish se pehle GEHU samet lo."], "old farmer, unbothered, cheerful")]),
    # 2 - the storm breaks: Kaka sends everyone to the lone peepal
    dict(kind="story", layers=field(("actor", "kaka", 520, 528, 0.5, "worried", (1, 0.2), {"pose": "point", "dir": 1, "move": (160, 0, 0.1, 0.9), "walk": True}),
                                    ("actor", "papa", 760, 528, 0.5, "worried", (1, 0.2), {"move": (160, 0, 0.1, 0.9), "walk": True}),
                                    ("actor", "beti", 960, 600, 0.42, "shock", (1, 0.2), {"pose": "cover", "move": (140, 0, 0.1, 0.9), "walk": True}),
                                    ("actor", "beta", 300, 528, 0.5, "worried", (1, 0.2), {"pose": "phone"})),
         tint=STORM, **RAIN, cam=(1.0, 1.06, 0.55, 0.55), chips=[("TEZ BAARISH · BIJLI · AANDHI", RED, "white", 0)], fx=[("thunder", 0.3)],
         lines=[("kaka", "Ramdeen Kaka", "बारिश आ गई! सब पीपल के नीचे! इतना बड़ा पेड़ है, भीगेंगे नहीं।", ["Baarish aa gayi! Sab PEEPAL ke neeche!", "Itna BADA ped hai, bheegenge nahi."], "old farmer shouting over rain"),
                ("papa", "Papa", "हाँ, चलो चलो! गेहूँ की गठरी भी वहीं रखो।", ["Haan, chalo chalo!", "GEHU ki gathri bhi wahin rakho."], "father, hurrying, shouting")]),
    # 3 - Rahul's phone: a Damini lightning alert
    dict(kind="story", layers=phone_close("beta", "shock", "d-khet-storm:blur", DAMINI), tint=STORM, **RAIN, cam=(1.0, 1.07, 0.6, 0.5),
         chips=[("DAMINI APP · BIJLI KI CHETAVANI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "रुको! दामिनी ऐप का अलर्ट: अगले आधे घंटे इसी इलाक़े में बिजली गिरने का ख़तरा!", ["RUKO! DAMINI app ka alert:", "agle AADHE ghante isi ilaake mein", "BIJLI girne ka khatra!"], "teenager shouting, reading the phone"),
                ("kaka", "Ramdeen Kaka", "ऐप-वैप छोड़! पेड़ के नीचे चल, भीग जाएगा!", ["App-vaap CHHOD!", "PED ke neeche chal, bheeg jaayega!"], "old farmer, impatient, off screen")]),
    dict(kind="choice", hold=2.8, a=("PED KE NEECHE", "bada ped, bheegenge nahi"), b=("PUMP GHAR TAK DAUDO", "pakki chhat, 2 minute door"),
         lines=[("narr", "", "आप क्या करते? सबके साथ अकेले पेड़ के नीचे रुकते... या दौड़कर पक्के पंप घर में जाते?",
                 ["Aap kya karte?", "AKELE PED ke neeche rukte...", "ya daudkar PAKKE pump ghar mein?"], ASK)]),
    # 5 - Rahul's call: the lone tree is the tallest thing in the field
    dict(kind="story", layers=field(("actor", "kaka", 1100, 540, 0.48, "angry", (-1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "papa", 900, 540, 0.48, "worried", (-1, 0.2)),
                                    ("actor", "beti", 720, 610, 0.4, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                                    ("actor", "beta", 520, 528, 0.5, "worried", (1, 0.2), {"pose": "stop"})),
         tint=STORM, **RAIN, cam=(1.1, 1.18, 0.5, 0.55), chips=[("AKELA PED = SABSE OONCHA NISHAANA", RED, "white", 0)], fx=[("thunder", 1.0, -4)],
         lines=[("beta", "Rahul", "काका, खुले खेत में अकेला पेड़ सबसे ऊँची चीज़ है, बिजली उसी पर गिरती है! पंप घर पक्का है, वहाँ चलो!",
                 ["Kaka, khule khet mein AKELA PED sabse oonchi cheez hai,", "BIJLI usi par girti hai!", "PUMP GHAR pakka hai, wahaan chalo!"], "teenager, urgent, firm"),
                ("kaka", "Ramdeen Kaka", "अरे, हम तो बाप-दादा से पेड़ के नीचे ही...", ["Arre, hum to BAAP-DAADA se", "ped ke neeche hi..."], "old farmer, stubborn"),
                ("beti", "Gudiya", "काका, चलो ना! मैं आपका हाथ पकड़ती हूँ!", ["Kaka, chalo na!", "Main aapka HAATH pakadti hoon!"], "little girl, pleading, tugging his hand")]),
    # 6 - reveal: as they run, lightning hits the peepal
    dict(kind="story", layers=field(("actor", "kaka", 860, 528, 0.5, "shock", (-1, 0.2), {"move": (-150, 0, 0.0, 0.7), "walk": True}),
                                    ("actor", "beti", 620, 600, 0.42, "shock", (-1, 0.2), {"move": (-150, 0, 0.0, 0.7), "walk": True}),
                                    ("actor", "papa", 1080, 528, 0.5, "shock", (-1, 0.2), {"pose": "cover", "move": (-150, 0, 0.0, 0.7), "walk": True}),
                                    ("actor", "beta", 220, 528, 0.5, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                                    bolt=(1250, 140), extra=[("prop", "flames", 1190, 250, 0.7, {"w": 90})]),
         tint=STORM, **RAIN, shake=(14, 1.2), red=True, cam=(1.0, 1.12, 0.6, 0.45), chips=[("PEEPAL PAR BIJLI GIRI!", RED, "white", 0.6)],
         fx=[("thunder", 0.6, 2)],
         lines=[("beti", "Gudiya", "आआह! बिजली पेड़ पर गिरी!", ["AAAH!", "BIJLI ped par giri!"], "little girl screaming"),
                ("papa", "Papa", "हे भगवान... हम सब ठीक वहीं खड़े होते!", ["Hey Bhagwan...", "hum sab THEEK WAHIN khade hote!"], "father, breathless, horrified")]),
    # 7 - inside the pump house: off the metal, off the walls
    dict(kind="story", layers=pump(("actor", "papa", 760, 420, 0.58, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "beta", 1180, 420, 0.58, "worried", (-1, 0.2), {"pose": "stop"}),
                                   ("actor", "kaka", 1560, 430, 0.56, "sad", (-1, 0.2)),
                                   ("actor", "beti", 1360, 500, 0.46, "sad", (-1, 0.2))),
         tint=(10, 10, 30, 0.12), rain="windows", amb="storm", cam=(1.04, 1.0, 0.5, 0.55), chips=[("PUMP GHAR · PAKKI CHHAT", "white", "#111", 0)],
         fx=[("thunder", 1.4, -8)],
         lines=[("papa", "Papa", "अँधेरा है, मोटर वाला स्विच दबा के बत्ती जला दूँ?", ["Andhera hai,", "MOTOR wala switch daba ke batti jala doon?"], "father, catching his breath"),
                ("beta", "Rahul", "नहीं पापा! तूफ़ान में मोटर, बिजली का बोर्ड, लोहे का पाइप, कुछ मत छुओ। दीवार से टेक भी मत लगाओ।",
                 ["NAHI Papa! Toofan mein MOTOR, BOARD,", "LOHE ka pipe, kuch mat CHHUO.", "DEEWAAR se tek bhi mat lagao."], "teenager, firm, holding his arm")]),
    # 8 - light beat: Kaka's lost turban
    dict(kind="story", layers=pump(("actor", "beti", 820, 500, 0.46, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "kaka", 1080, 430, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "papa", 1340, 420, 0.58, "relief", (-1, 0.2))),
         tint=(10, 10, 30, 0.12), rain="windows", amb="storm", cam=(1.12, 1.2, 0.55, 0.5), chips=[("SAB SALAAMAT", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "काका, आपकी पगड़ी कहाँ गई?", ["Kaka, aapki PAGDI kahaan gayi?"], "little girl, giggling"),
                ("kaka", "Ramdeen Kaka", "पेड़ के नीचे छोड़ आया! पगड़ी गई तो गई, सिर तो बचा!", ["PED ke neeche chhod aaya!", "PAGDI gayi to gayi, SIR to bacha!"], "old farmer laughing, slapping his bald head"),
                ("papa", "Papa", "हा हा! और सिर पे बाल भी नहीं जो भीगते!", ["Ha ha! Aur sir pe BAAL bhi nahi", "jo bheegte!"], "father laughing, teasing")]),
    # 9 - phone rings: Bhola is stuck in the open field
    dict(kind="story", layers=phone_close("dost", "shock", "d-khet-storm:blur", {"screen": "chat", "title": "Bhola", "msgs": [("in", "Bhaiya hum beech khet mein hain"), ("in", "Koi chhat nahi, ped bhi nahi!")]}, x=560),
         tint=STORM, **RAIN, red=True, cam=(1.0, 1.08, 0.45, 0.5), chips=[("BHOLA AUR KALLU · BEECH KHET MEIN", RED, "white", 0)], fx=[("phone_ring", 0.0, -6), ("thunder", 2.0, -4)],
         lines=[("dost", "Bhola", "राहुल भैया! मैं और कल्लू बीच खेत में हैं, न छत, न गाड़ी! ज़मीन पे लेट जाएँ?",
                 ["RAHUL bhaiya! Main aur Kallu BEECH khet mein hain,", "na chhat, na gaadi!", "ZAMEEN pe let jaayein?"], "young farmhand on the phone, panicking, shouting over rain")]),
    dict(kind="choice", hold=2.8, a=("ZAMEEN PE LET JAAO", "sabse neeche ho jaao"), b=("PANJON PE BAITHO", "pair jodkar, sir jhukaakar"),
         lines=[("narr", "", "खुले में फँसे हों, तो क्या करें? ज़मीन पर सीधे लेट जाएँ... या पंजों पर बैठकर सिर झुका लें?",
                 ["Khule mein phanse hon to?", "ZAMEEN pe let jaayein...", "ya PANJON pe baithkar sir jhuka lein?"], ASK)]),
    # 11 - Rahul's instructions on the phone
    dict(kind="story", layers=[("bg", "d-pumphouse:blur"), ("actor", "beta", 960, 470, 1.3, "worried", (1, 0.1), {"pose": "phone"})],
         tint=(10, 10, 30, 0.1), cam=(1.0, 1.06, 0.5, 0.45), chips=[("LETO MAT · PANJON PE BAITHO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "लेटना मत! ज़मीन में भी करंट दौड़ता है। पंजों पे बैठो, पैर जोड़ के, सिर घुटनों में, कान बंद।",
                 ["LETNA mat! ZAMEEN mein bhi current daudta hai.", "PANJON pe baitho, pair JODKE,", "sir GHUTNON mein, kaan band."], "teenager on the phone, fast and clear"),
                ("beta", "Rahul", "हँसिया दूर फेंको, और एक-दूसरे से थोड़ा दूर रहो!", ["HANSIYA door phenko,", "aur ek-doosre se thoda DOOR raho!"], "teenager, urgent")]),
    # 12 - in the field: Bhola crouches, Kallu shelters by the electric pole
    dict(kind="story", layers=field(("actor", "dost", 640, 690, 0.56, "shock", (1, 0.1), {"sit": True, "pose": "cover"}),
                                    ("actor", "sunny", 1300, 470, 0.56, "worried", (-1, 0.2), {"pose": "phone"}),
                                    extra=[("prop", "khamba", 1420, 980, 1.0, {}), ("prop", "d-crops", 640, 1090, 1.0, {"w": 560, "h": 300})]),
         tint=STORM, **RAIN, cam=(1.05, 1.14, 0.55, 0.6), chips=[("KHAMBA BHI OONCHA NISHAANA", RED, "white", 0.5)], fx=[("thunder", 1.6, -4)],
         lines=[("sunny", "Kallu", "मैं तो खंभे के पास खड़ा हूँ, यहाँ थोड़ा कम भीग रहा हूँ!", ["Main to KHAMBE ke paas khada hoon,", "yahaan thoda KAM bheeg raha hoon!"], "teenage boy, shivering, careless"),
                ("dost", "Bhola", "कल्लू! खंभे से दूर हट, नीचे बैठ, पंजों पे!", ["KALLU! KHAMBE se door hat,", "neeche baith, PANJON pe!"], "young farmhand screaming, crouched low")]),
    # 13 - reveal: lightning hits near the pole; Kallu collapses
    dict(kind="story", layers=field(("actor", "dost", 640, 690, 0.56, "shock", (1, 0.1), {"sit": True, "pose": "cover"}),
                                    ("actor", "sunny", 1180, 930, 0.5, "pain", (1, 0.0), {"rot": 82, "still": True}),
                                    bolt=(1420, 330), extra=[("prop", "khamba", 1420, 980, 1.0, {"sparks": True}),
                                                             ("prop", "d-crops", 640, 1090, 1.0, {"w": 560, "h": 300})]),
         tint=STORM, **RAIN, shake=(16, 1.0), red=True, cam=(1.0, 1.1, 0.7, 0.65), chips=[("KALLU GIR GAYA!", RED, "white", 0.6)],
         fx=[("thunder", 0.6, 3)],
         lines=[("dost", "Bhola", "कल्लू! कल्लू! ये साँस नहीं ले रहा भैया! इसे छुऊँ तो करंट लगेगा?",
                 ["KALLU! Kallu!", "Ye SAANS nahi le raha bhaiya!", "Ise CHHUOON to current lagega?"], "young farmhand, terrified, crying into the phone")]),
    dict(kind="choice", hold=2.8, a=("CHHOONA MAT", "current lag jaayega"), b=("TURANT MADAD", "saans dekho, CPR, 108"),
         lines=[("narr", "", "बिजली के मारे इंसान को छूने से करंट लगता है? आप दूर रहते... या तुरंत मदद करते?",
                 ["Bijli ke maare ko CHHOONE se current lagta hai?", "Aap DOOR rehte... ya turant MADAD karte?"], ASK)]),
    # 15 - Rahul: no charge stays in the body; start CPR, he calls 108
    dict(kind="story", layers=[("bg", "d-pumphouse:blur"), ("actor", "beta", 820, 470, 1.25, "worried", (1, 0.1), {"pose": "phone"}),
                               ("actor", "papa", 1500, 520, 0.95, "worried", (-1, 0.2), {"pose": "phone"})],
         tint=(10, 10, 30, 0.1), cam=(1.0, 1.06, 0.45, 0.45), chips=[("BIJLI KE MAARE MEIN CURRENT NAHI RAHTA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "छू सकते हो! बिजली के मारे इंसान में करंट नहीं रहता। साँस नहीं, तो छाती के बीच ज़ोर से, तेज़ दबाओ, रुकना मत!",
                 ["CHHOO sakte ho! Bijli ke maare mein CURRENT nahi rehta.", "SAANS nahi, to CHHAATI ke beech", "zor se, TEZ dabao, rukna mat!"], "teenager, fast, steady"),
                ("papa", "Papa", "हैलो, एक सौ आठ? खेत में बिजली गिरी है, एक लड़का बेहोश है!", ["Hello, 108?", "KHET mein bijli giri hai,", "ek ladka BEHOSH hai!"], "father on another phone, urgent")]),
    # 16 - field: Bhola gives CPR, Kallu gasps back
    dict(kind="story", layers=field(("actor", "sunny", 820, 880, 0.5, "sad", (1, 0.0), {"rot": 82, "still": True}),
                                    ("actor", "dost", 1240, 640, 0.56, "worried", (-1, 0.4), {"sit": True, "pose": "stop"}),
                                    extra=[("prop", "d-crops", 1300, 1090, 1.0, {"w": 460, "h": 330})]),
         tint=STORM, rain="all", amb="rain", cam=(1.05, 1.12, 0.55, 0.62), chips=[("CHHAATI KE BEECH · ZOR SE · TEZ", YEL, "#111", 0)],
         lines=[("dost", "Bhola", "दबा रहा हूँ... एक, दो, तीन, चार... कल्लू, उठ जा यार!", ["Daba raha hoon... EK, DO, TEEN, CHAAR...", "KALLU, uth ja yaar!"], "young farmhand, counting, sobbing, pushing"),
                ("sunny", "Kallu", "खाँस... खाँस... भोला? क्या हुआ?", ["*khaans khaans*...", "BHOLA? Kya hua?"], "teenage boy, weak, coughing back to life")]),
    # 17 - rain eases; Kaka wants to leave, Rahul says wait 30 minutes (light beat)
    dict(kind="story", layers=pump(("actor", "kaka", 1500, 430, 0.56, "happy", (-1, 0.2), {"pose": "point", "dir": 1, "move": (60, 0, 0.0, 0.3), "walk": True}),
                                   ("actor", "beta", 1180, 420, 0.58, "worried", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 900, 500, 0.46, "happy", (1, 0.2), {"pose": "phone"})),
         tint=(10, 10, 30, 0.08), cam=(1.0, 1.08, 0.65, 0.5), chips=[("AAKHRI GARAJ KE 30 MINUTE BAAD", YEL, "#111", 0)], fx=[("thunder", 0.4, -16)],
         lines=[("kaka", "Ramdeen Kaka", "बारिश थम गई! चलो, घर चलो!", ["Baarish THAM gayi!", "Chalo, GHAR chalo!"], "old farmer, eager"),
                ("beta", "Rahul", "अभी नहीं काका। आख़िरी गरज के तीस मिनट बाद तक अंदर ही।", ["Abhi NAHI Kaka.", "AAKHRI garaj ke TEES minute baad tak andar hi."], "teenager, calm"),
                ("beti", "Gudiya", "मैंने फ़ोन में टाइमर लगा दिया! तीस मिनट!", ["Maine phone mein TIMER laga diya!", "TEES minute!"], "little girl, proud"),
                ("kaka", "Ramdeen Kaka", "अब घर जाना भी फ़ोन बताएगा? ठीक है बाबा, बैठ गया।", ["Ab ghar jaana bhi PHONE batayega?", "Theek hai baba, BAITH gaya."], "old farmer, grumbling, amused")]),
    # 18 - after the storm: the 108 paramedic, Kaka's thanks
    dict(kind="story", layers=[("bg", "khet-night"),
                               ("actor", "sunny", 520, 560, 0.5, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "doctor", 760, 520, 0.52, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 300, 530, 0.51, "relief", (1, 0.2)),
                               ("actor", "kaka", 1180, 520, 0.52, "relief", (-1, 0.2), {"pose": "pray"}),
                               ("actor", "beta", 1420, 525, 0.51, "relief", (-1, 0.2)),
                               ("glow", 760, 420, 380, "#cfe0ff", 0.18)],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.55), chips=[("RAAT 7:00 · 108 AMBULANCE", "white", "#111", 0)], fx=[("siren", 0.0, -12)],
         lines=[("doctor", "Paramedic", "सी पी आर ने जान बचाई। फिर भी अस्पताल में पूरी जाँच होगी, बिजली अंदर भी चोट करती है।",
                 ["CPR ne JAAN bachaayi.", "Phir bhi HOSPITAL mein poori jaanch hogi,", "bijli ANDAR bhi chot karti hai."], "paramedic, calm, kind"),
                ("kaka", "Ramdeen Kaka", "बाप-दादा की आदत ग़लत थी बेटा। आज तूने सबको बचा लिया।", ["BAAP-DAADA ki aadat galat thi beta.", "Aaj tune SABKO bacha liya."], "old farmer, moved, folding his hands")]),
    dict(kind="steps", steps_title="BIJLI-TOOFAN: YAAD RAKHO",
         steps=["GARAJ SUNI? PAKKI CHHAT YA BAND GAADI", "AKELA PED, KHAMBA, PAANI: DOOR", "KHULE MEIN? PANJON PE, PAIR JODKAR",
                "SIR JHUKAO, KAAN DHAKO · LETO MAT", "LOHA, MOTOR, NAL, DEEWAAR SE DOOR", "AAKHRI GARAJ KE 30 MIN BAAD NIKLO",
                "DAMINI APP: PEHLE SE CHETAVANI", "MAARE KO CHHOO SAKTE HO: CPR + 108"],
         lines=[("narr", "", "गरज सुनाई दे, तो तुरंत पक्की छत के नीचे या बंद गाड़ी में जाओ। अकेले पेड़, खंभे और पानी से दूर रहो। खुले में फँसो तो पंजों पर बैठो, पैर जोड़कर, सिर झुकाकर, कान ढककर, पर ज़मीन पर लेटो मत। अंदर भी लोहे, मोटर, नल और दीवार से दूर रहो। आख़िरी गरज के तीस मिनट बाद ही बाहर निकलो। दामिनी ऐप पहले से बिजली की चेतावनी देता है। और बिजली के मारे इंसान में करंट नहीं रहता: उसे छुओ, साँस न हो तो सी पी आर दो, और एक सौ आठ पर कॉल करो।",
                 ["GARAJ suni? PAKKI chhat ya band gaadi.", "Akela PED, KHAMBA, PAANI: door.", "Khule mein? PANJON pe, pair jodkar.",
                  "Sir JHUKAO, kaan DHAKO, LETO mat.", "LOHA, motor, nal, deewaar se door.", "Aakhri garaj ke 30 MINUTE baad niklo.",
                  "DAMINI app: pehle se chetavani.", "Maare ko CHHOO sakte ho: CPR + 108."], None)]),
    dict(kind="outro", layers=[("bg", "khet-dusk"),
                               ("actor", "kaka", 440, 520, 0.52, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 680, 520, 0.52, "happy", (1, 0.2)),
                               ("actor", "beti", 900, 590, 0.44, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1120, 520, 0.52, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "dost", 1360, 520, 0.52, "happy", (-1, 0.2))],
         tint=(30, 20, 40, 0.15), cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKE PHONE MEIN DAMINI HAI?", "white", 92), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके गाँव में तूफ़ान में लोग कहाँ छुपते हैं? कमेंट में बताओ, और ये वीडियो खेत वाले हर परिवार तक पहुँचाओ।",
                 ["Toofan mein aapke gaon mein log KAHAAN chhupte hain?", "COMMENT karo, aur ye video har KISAAN tak pahunchao."], None)]),
], seo=dict(
    title="Toofan Mein Sab Akele Ped Ke Neeche Bhaage! Bijli Se Kaise Bachein? ⚡😱 | Raat Ki Kahaani",
    description=("गेहूँ की कटाई चल रही थी, आसमान काला हुआ और रामदीन काका चिल्लाए 'सब पीपल के नीचे!' "
                 "तभी राहुल के फ़ोन पर दामिनी ऐप का अलर्ट आया... आप क्या करते?\n\n"
                 "✅ बिजली-तूफ़ान में (NDMA की सलाह):\n"
                 "1. गरज सुनो तो तुरंत पक्की छत के नीचे या बंद गाड़ी में जाओ\n"
                 "2. अकेले पेड़, बिजली के खंभे, तालाब और पानी से दूर रहो\n"
                 "3. खुले में फँसो तो पंजों पर बैठो, पैर जोड़कर\n"
                 "4. सिर झुकाओ, कान ढको; ज़मीन पर लेटो मत\n"
                 "5. लोहे की चीज़ें, मोटर, नल, बिजली के बोर्ड और दीवार से दूर\n"
                 "6. आख़िरी गरज के 30 मिनट बाद ही बाहर निकलो\n"
                 "7. दामिनी ऐप (Damini) बिजली गिरने की पहले से चेतावनी देता है\n"
                 "8. बिजली के मारे इंसान में करंट नहीं रहता: छुओ, साँस न हो तो CPR, और 108\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #lightningsafety #damini #2danimation"),
    tags=["lightning safety", "raat ki kahani", "hindi animated story", "bijli girne se bachav", "damini app",
          "thunderstorm safety hindi", "kisan safety", "cpr hindi", "suspense story hindi", "moral story hindi"]))
