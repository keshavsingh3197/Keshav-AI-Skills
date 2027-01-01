"""RK-37  Dadi's smile droops at a wedding; the family wants to give water and let her sleep (storyboard: storyboards/rk37_dadi_ki_tedhi_muskaan.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Safety lines follow MoHFW / AIIMS stroke guidance: BE FAST signs, note the last-known-well time, call 108, nothing by
# mouth, go straight to a hospital with a CT scan and stroke treatment (the first hour matters most). No medicine named.

WARM = (60, 20, 10, 0.12)  # warm tent light


def dadi(x, y, s, mood="worried", talk=False, eye=True, sit=True, pose=None, smile=False):
    """Dadi with the stroke face (a-droop sits on her face centre; still=True keeps the head from swaying off it)."""
    o = {"still": True, "sit": sit}
    if pose:
        o["pose"] = pose
    return [("actor", "dadi", x, y, s, mood, (1, 0.2), o),
            ("prop", "a-droop", x, y, s, {"talk": talk, "eye": eye, "smile": smile})]


TEDHI = dict(slug="rk37_dadi_ki_tedhi_muskaan",
             thumb=dict(scene=1, face=("dadi", "worried", 1640, 600, 1.0),
                        text=[("DADI KI MUSKAAN TEDHI!", "white", 110), ("SULA DOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: a wedding selfie, and Dadi's smile comes out crooked
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               *dadi(760, 560, 0.6, mood="happy", eye=False, smile=True),
                               ("actor", "beti", 1060, 600, 0.5, "happy", (-1, 0.2), {"pose": "phone"}),
                               ("glow", 1110, 600, 200, "#ffffff", 0.35)],
         tint=WARM, cam=(1.0, 1.08, 0.5, 0.45), chips=[("MAUSI KI SHAADI · SHAAM 7:40", "white", "#111", 0)],
         title=[("SHAAM 7:40", "white", 110), ("SHAADI KI SELFIE...", YEL, 100)],
         lines=[("beti", "Gudiya", "दादी, स्माइल! चीज़!", ["Dadi, SMILE! CHEESE!"], "little girl, excited, holding up a phone"),
                ("beti", "Gudiya", "दादी, फ़ोटो में आपकी मुस्कान टेढ़ी क्यों आ रही है? एक तरफ़ लटकी हुई...", ["Dadi, photo mein aapki MUSKAAN", "TEDHI kyun aa rahi hai?", "Ek taraf LATKI hui..."], "little girl, puzzled, looking at the screen")]),
    # 2 - she tries to speak; the words come out slurred and the glass slips
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               *dadi(860, 520, 0.66, mood="sad", talk=True),
                               ("actor", "beti", 1220, 600, 0.5, "shock", (-1, 0.2)),
                               ("actor", "aurat", 520, 560, 0.62, "worried", (1, 0.2))],
         tint=WARM, cam=(1.1, 1.32, 0.48, 0.36), chips=[("ZUBAAN LADKHADA RAHI HAI", RED, "white", 1.0)], fx=[("glass", 2.4)],
         lines=[("dadi", "Dadi", "गु... गुड़िया... मुझे... अजीब... लग... रहा...", ["Gu... Gudiya... mujhe...", "AJEEB... lag... raha..."], "old woman, words slurred and slow, struggling"),
                ("aurat", "Bua", "अरे अम्मा का गिलास गिर गया! थक गई हैं, गर्मी है बहुत।", ["Arre Amma ka GILAAS gir gaya!", "THAK gayi hain, GARMI hai bahut."], "woman, flustered but casual")]),
    # 3 - the family's plan: water and a nap
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "aurat", 560, 600, 0.6, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "kaka", 860, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1180, 600, 0.6, "worried", (-1, 0.2)),
                               ("actor", "beti", 1420, 680, 0.48, "worried", (-1, 0.2))],
         tint=WARM, cam=(1.0, 1.06, 0.45, 0.5), chips=[("RISHTEDAAR KI SALAH", "white", "#111", 0)],
         lines=[("aurat", "Bua", "थोड़ा ठंडा पानी पिलाओ, और अंदर कमरे में लिटा दो। सो जाएँगी तो ठीक।", ["Thoda THANDA PAANI pilao,", "aur andar kamre mein LITA do.", "SO jaayengi to theek."], "woman, confident, matter-of-fact"),
                ("kaka", "Mama Ji", "हाँ, एक घंटा आराम। सुबह तक एकदम चंगी!", ["Haan, ek GHANTA aaram.", "SUBAH tak ekdam CHANGI!"], "old man, cheerful, waving it off")]),
    # 4 - Rahul notices and tests: both arms up
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               *dadi(700, 540, 0.62, mood="worried", pose="open"),
                               ("actor", "beta", 1080, 560, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1360, 640, 0.48, "shock", (-1, 0.2))],
         tint=WARM, cam=(1.06, 1.18, 0.42, 0.45), chips=[("EK HAATH NEECHE GIR RAHA HAI", RED, "white", 2.0)],
         lines=[("beta", "Rahul", "दादी, मेरी तरह दोनों हाथ ऊपर उठाओ... और दस तक ऐसे ही रखो।", ["Dadi, meri tarah DONO haath upar uthao...", "aur DAS tak aise hi rakho."], "young man, calm but urgent"),
                ("beti", "Gudiya", "भैया! दादी का एक हाथ अपने आप नीचे गिर रहा है!", ["Bhaiya! Dadi ka EK haath", "apne aap NEECHE gir raha hai!"], "little girl, frightened")]),
    # 5 - he names it
    dict(kind="story", layers=[("bg", "a-shaadi-hall:blur"),
                               ("actor", "beta", 960, 470, 0.8, "shock", (1, 0.2), {"pose": "stop"})],
         tint=WARM, cam=(1.0, 1.1, 0.5, 0.42), chips=[("CHEHRA · HAATH · ZUBAAN", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "चेहरा टेढ़ा, हाथ कमज़ोर, ज़ुबान लड़खड़ा रही... ये थकान नहीं है।", ["Chehra TEDHA, haath KAMZOR,", "zubaan LADKHADA rahi...", "ye THAKAAN nahi hai."], "young man, realising, voice tight"),
                ("beta", "Rahul", "ये स्ट्रोक है! लकवे का अटैक!", ["Ye STROKE hai!", "LAKWE ka attack!"], "young man, sharp, almost shouting")]),
    dict(kind="choice", hold=2.8, a=("PAANI PILAO, SULA DO", "thak gayi hain, aaram se theek"), b=("TIME NOTE KARO, 108", "abhi, isi minute"),
         lines=[("narr", "", "आप क्या करते? दादी को पानी पिलाकर सुला देते... या घड़ी देखकर तुरंत एक सौ आठ?",
                 ["Aap kya karte?", "Dadi ko PAANI pilakar SULA dete...", "ya GHADI dekhkar turant 108?"], ASK)]),
    # 7 - the glass of water: Rahul stops it
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               *dadi(820, 540, 0.62, mood="sad"),
                               ("actor", "aurat", 520, 580, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("prop", "bottle", 722, 640, 0.9, {}),
                               ("actor", "beta", 1160, 560, 0.62, "angry", (-1, 0.2), {"pose": "stop"})],
         tint=WARM, red=True, cam=(1.0, 1.14, 0.45, 0.45), chips=[("MUH SE KUCH NAHI", RED, "white", 0.4)], fx=[("cough", 3.2)],
         lines=[("beta", "Rahul", "बुआ, रुको! पानी नहीं! निगलने वाली नस भी कमज़ोर हो सकती है।", ["Bua, RUKO! PAANI nahi!", "NIGALNE wali nas bhi kamzor ho sakti hai."], "young man, firm, stepping in"),
                ("beta", "Rahul", "पानी साँस की नली में चला गया, तो दम घुट जाएगा। न पानी, न दवाई, न खाना।", ["Paani SAANS ki nali mein gaya,", "to dum GHUT jaayega.", "Na paani, na DAWAI, na KHAANA."], "young man, clear and serious")]),
    # 8 - reveal: what sleeping it off would cost
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "kaka", 520, 600, 0.6, "shock", (1, 0.2)),
                               ("actor", "beta", 860, 560, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               *dadi(1240, 560, 0.6, mood="sad")],
         tint=(30, 10, 10, 0.3), cam=(1.15, 1.0, 0.25, 0.45), chips=[("HAR MINUTE KEEMTI", RED, "white", 0)],
         lines=[("beta", "Rahul", "और सुला दिया, तो? स्ट्रोक में हर मिनट दिमाग़ के लाखों सेल मरते हैं।", ["Aur SULA diya, to?", "Stroke mein har MINUTE", "dimaag ke LAAKHON cell marte hain."], "young man, intense"),
                ("kaka", "Mama Ji", "मतलब... सुबह तक बहुत देर हो जाती?", ["Matlab... SUBAH tak", "bahut DER ho jaati?"], "old man, shaken, quiet")]),
    # 9 - the time: when was she last fine?
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "mummy", 760, 560, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1100, 560, 0.62, "worried", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "beti", 1340, 640, 0.48, "worried", (-1, 0.2))],
         tint=WARM, cam=(1.0, 1.1, 0.6, 0.45), chips=[("AAKHRI BAAR THEEK: 7:35", YEL, "#111", 3.0)],
         lines=[("beta", "Rahul", "मम्मी, दादी आख़िरी बार बिल्कुल ठीक कब थीं? ये टाइम डॉक्टर सबसे पहले पूछेंगे।", ["Mummy, Dadi aakhri baar THEEK kab thi?", "Ye TIME doctor sabse pehle poochenge."], "young man, focused"),
                ("mummy", "Mummy", "सात पैंतीस पे तो संगीत में गाना गा रही थीं! फ़ोन में वीडियो है।", ["SAAT PAINTEES pe to", "sangeet mein GAANA ga rahi thi!", "Phone mein VIDEO hai."], "mother, checking her phone, breathless")]),
    # 10 - Papa calls 108 (outside the din of the hall)
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "papa", 900, 620, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("glow", 1000, 640, 200, "#7fb7ff", 0.3)],
         tint=NIGHT, cam=(1.0, 1.12, 0.48, 0.5), chips=[("108 · AMBULANCE", "white", "#d32f2f", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("papa", "Papa", "हाँ, एक सौ आठ? मेरी माँ, बहत्तर साल। चेहरा टेढ़ा, एक हाथ कमज़ोर, बोल नहीं पा रहीं।", ["Haan, 108? Meri MAA, bahattar saal.", "Chehra TEDHA, ek haath KAMZOR,", "BOL nahi pa rahi."], "father, fast and shaky on the phone"),
                ("papa", "Papa", "सात पैंतीस से। गुलमोहर मैरिज हॉल, सेक्टर बारह। जल्दी भेजिए!", ["SAAT PAINTEES se.", "Gulmohar Marriage Hall, Sector 12.", "JALDI bhejiye!"], "father, urgent, clear")]),
    # 11 - light beat inside the tension: the nazar remedy
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "aurat", 640, 580, 0.6, "worried", (1, 0.2), {"pose": "pray"}),
                               ("actor", "beti", 960, 650, 0.48, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               *dadi(1280, 560, 0.6, mood="sad")],
         tint=WARM, cam=(1.0, 1.08, 0.5, 0.5), chips=[("NAZAR NAHI · STROKE", "white", "#111", 0)],
         lines=[("aurat", "Bua", "किसी की नज़र लग गई अम्मा को! नींबू-मिर्ची लाओ, उतारती हूँ।", ["Kisi ki NAZAR lag gayi Amma ko!", "NIMBU-MIRCHI laao, utaarti hoon."], "woman, superstitious, fussing"),
                ("beti", "Gudiya", "बुआ! नींबू-मिर्ची नहीं, एम्बुलेंस! और डीजे अंकल, गाना बंद करो प्लीज़!", ["Bua! NIMBU-MIRCHI nahi, AMBULANCE!", "Aur DJ uncle, gaana BAND karo please!"], "little girl, bossy and brave, comic")]),
    # 12 - BE FAST: Rahul runs the checklist so nobody forgets
    dict(kind="story", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "beta", 760, 560, 0.62, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "beti", 1080, 640, 0.48, "worried", (-1, 0.2)),
                               ("actor", "mummy", 1360, 560, 0.62, "worried", (-1, 0.2))],
         tint=WARM, cam=(1.06, 1.14, 0.45, 0.45),
         chips=[("B: BALANCE  E: AANKHEN  F: CHEHRA", YEL, "#111", 0), ("A: HAATH  S: ZUBAAN  T: TIME", YEL, "#111", 4.0)],
         lines=[("beti", "Gudiya", "भैया, आपको कैसे पता चला कि स्ट्रोक है?", ["Bhaiya, aapko KAISE pata chala", "ki STROKE hai?"], "little girl, scared, curious"),
                ("beta", "Rahul", "बी फ़ास्ट। बैलेंस बिगड़े, आँखों से धुंधला दिखे, चेहरा टेढ़ा, हाथ कमज़ोर, ज़ुबान लड़खड़ाए।", ["BE FAST. BALANCE bigde, AANKHON se dhundhla,", "CHEHRA tedha, HAATH kamzor, ZUBAAN ladkhadaaye."], "young man, counting on his fingers"),
                ("beta", "Rahul", "और टी मतलब टाइम। एक भी दिखे, तो तुरंत एक सौ आठ।", ["Aur T matlab TIME.", "EK bhi dikhe, to TURANT 108."], "young man, firm")]),
    # 13 - the ambulance arrives; the driver offers the nearest clinic
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("prop", "a-ambulance", 1300, 1010, 0.95, {"flip": True}),
                               ("actor", "driver", 820, 620, 0.62, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 520, 620, 0.62, "worried", (1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.06, 0.55, 0.55), chips=[("AMBULANCE AA GAYI", "white", "#d32f2f", 0)], fx=[("siren", 0.0, -8)],
         lines=[("driver", "Ambulance Driver", "पास में शर्मा क्लिनिक है, दो मिनट पे। वहीं ले चलें? जल्दी पहुँच जाएँगे।", ["PAAS mein Sharma Clinic hai, DO minute pe.", "Wahin le chalein?", "JALDI pahunch jaayenge."], "driver, gruff, practical"),
                ("papa", "Papa", "हाँ हाँ, जो पास हो! जल्दी!", ["Haan haan, jo PAAS ho! JALDI!"], "father, panicked")]),
    dict(kind="choice", hold=2.6, a=("PAAS KA CLINIC", "do minute, jaldi"), b=("CT SCAN WALA HOSPITAL", "pandrah minute, par sahi jagah"),
         lines=[("narr", "", "आप कहाँ जाते? दो मिनट वाला क्लिनिक... या पंद्रह मिनट दूर, सी टी स्कैन वाला बड़ा अस्पताल?",
                 ["Aap kahaan jaate?", "Do minute wala CLINIC...", "ya pandrah minute door, CT SCAN wala hospital?"], ASK)]),
    # 15 - reveal: the clinic has no CT; it would have sent them on, an hour lost
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("prop", "a-ambulance", 1300, 1010, 0.95, {"flip": True}),
                               ("actor", "beta", 560, 620, 0.62, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "driver", 860, 620, 0.62, "shock", (-1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.12, 0.4, 0.5), chips=[("CLINIC MEIN CT NAHI · 1 GHANTA BARBAAD", RED, "white", 0.5)],
         lines=[("beta", "Rahul", "उस क्लिनिक में सी टी स्कैन है? स्ट्रोक का इलाज स्कैन के बिना शुरू ही नहीं होता।", ["Us clinic mein CT SCAN hai?", "Stroke ka ilaaj SCAN ke bina", "shuru hi nahi hota."], "young man, quick, firm"),
                ("driver", "Ambulance Driver", "सही बोले बेटा। वहाँ से फिर बड़े अस्पताल भेजते, घंटा निकल जाता। सिटी हॉस्पिटल चलो!", ["SAHI bole beta. Wahan se phir BADE hospital bhejte,", "GHANTA nikal jaata.", "CITY HOSPITAL chalo!"], "driver, nodding, already moving")]),
    # 16 - in the ambulance lane: Mama Ji's tablet
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "a-ambulance", 960, 1000, 1.1, {"moving": True, "flip": True}),
                               ("glow", 900, 560, 300, "#ff4040", 0.25, 1.0)],
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.6), chips=[("CITY HOSPITAL · STROKE TEAM KO KHABAR", "white", "#111", 0)], fx=[("siren", 0.0, -6)],
         lines=[("kaka", "Mama Ji", "मेरे पास बी पी की गोली है, अम्मा की जीभ के नीचे रख दूँ?", ["Mere paas BP ki GOLI hai,", "Amma ki JEEBH ke neeche rakh doon?"], "old man, anxious, from inside the ambulance"),
                ("beta", "Rahul", "नहीं मामा जी! स्ट्रोक दो तरह का होता है, नस बंद या नस फटी। स्कैन से पहले कोई दवाई नहीं।", ["NAHI Mama Ji! Stroke do tarah ka:", "nas BAND ya nas PHATI.", "SCAN se pehle koi DAWAI nahi."], "young man, firm over the siren")]),
    # 17 - hospital: the doctor confirms everything that was right
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1000, 600, 0.62, "relief", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 600, 610, 0.62, "worried", (1, 0.2)),
                               ("actor", "beta", 330, 610, 0.6, "worried", (1, 0.2))],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("CITY HOSPITAL · RAAT 8:30", "white", "#111", 0)],
         lines=[("doctor", "Dr. Mehta", "आप सात पैंतीस का टाइम लेकर आए, और एक घंटे के अंदर यहाँ। सी टी हो गया, नस में थक्का था।", ["Aap 7:35 ka TIME lekar aaye,", "aur ek GHANTE ke andar yahan.", "CT ho gaya, nas mein THAKKA tha."], "doctor, calm, kind"),
                ("doctor", "Dr. Mehta", "इलाज समय पर शुरू हो गया। स्ट्रोक में पहला घंटा गोल्डन आवर है, आपने उसे बचा लिया।", ["ILAAJ samay par shuru ho gaya.", "Pehla ghanta GOLDEN HOUR hai,", "aapne use BACHA liya."], "doctor, warm, reassuring")]),
    # 18 - emotional close with a laugh: the smile comes back straight
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "dadi", 1480, 600, 0.6, "happy", (-1, 0.2), {"sit": True}),
                               ("actor", "beti", 1180, 650, 0.48, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 900, 600, 0.6, "relief", (1, 0.2)),
                               ("actor", "aurat", 620, 600, 0.6, "sad", (1, 0.2), {"pose": "clasp"})],
         cam=(1.04, 1.12, 0.65, 0.5), chips=[("AGLE DIN · SUBAH", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "राहुल... तूने... बचा लिया बेटा।", ["Rahul... tune...", "BACHA liya beta."], "old woman, slow, soft, emotional"),
                ("aurat", "Bua", "और मैं पानी पिलाकर सुला रही थी... माफ़ करना अम्मा।", ["Aur main PAANI pilakar SULA rahi thi...", "MAAF karna Amma."], "woman, teary, ashamed"),
                ("beti", "Gudiya", "दादी, स्माइल! देखो, अब सेल्फ़ी एकदम सीधी आई!", ["Dadi, SMILE!", "Dekho, ab SELFIE ekdam SEEDHI aayi!"], "little girl, delighted, everyone laughs")]),
    dict(kind="steps", steps_title="STROKE: BE FAST",
         steps=["B·E·F·A·S·T PEHCHANO", "BALANCE · AANKHEN · CHEHRA", "HAATH · ZUBAAN · TIME", "KAB SHURU HUA? TIME LIKHO",
                "TURANT 108", "MUH SE KUCH NAHI: PAANI, DAWAI", "CT SCAN WALA HOSPITAL", "PEHLA GHANTA = GOLDEN HOUR"],
         lines=[("narr", "", "स्ट्रोक को बी फ़ास्ट से पहचानो: बैलेंस बिगड़े, आँखों से धुंधला दिखे, चेहरा टेढ़ा हो, एक हाथ कमज़ोर हो, ज़ुबान लड़खड़ाए, तो टाइम बर्बाद मत करो। लिखो कि आख़िरी बार कब ठीक थे। तुरंत एक सौ आठ पर कॉल करो। मरीज़ को पानी, खाना या कोई दवाई मुँह से मत दो, और सुलाओ मत। सीधे उस अस्पताल जाओ जहाँ सी टी स्कैन और स्ट्रोक का इलाज हो। पहला घंटा सबसे कीमती है।",
                 ["B-E-F-A-S-T se PEHCHANO.", "BALANCE, AANKHEN, CHEHRA.", "HAATH, ZUBAAN, TIME.", "Aakhri baar THEEK kab the? LIKHO.",
                  "Turant 108.", "Muh se KUCH nahi, SULAO mat.", "CT SCAN wala hospital.", "Pehla ghanta GOLDEN HOUR."], None)]),
    dict(kind="outro", layers=[("bg", "a-shaadi-hall"),
                               ("actor", "kaka", 420, 600, 0.58, "happy", (1, 0.2)),
                               ("actor", "papa", 660, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 900, 600, 0.58, "happy", (1, 0.2)),
                               ("actor", "beta", 1130, 600, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1340, 660, 0.48, "happy", (-1, 0.2))],
         tint=WARM, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("PAANI PILAATE YA 108?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपको बी फ़ास्ट के छह अक्षर याद हैं? कमेंट में लिखो, और ये वीडियो घर के बड़ों को ज़रूर दिखाओ।",
                 ["BE FAST ke chhah akshar yaad hain?", "COMMENT mein likho, aur ye video", "ghar ke BADON ko zaroor dikhao."], None)]),
], seo=dict(
    title="Shaadi Mein Dadi Ki Muskaan Tedhi! Paani Pilaoge Ya 108? 😨🧠 | Raat Ki Kahaani",
    description=("मौसी की शादी में गुड़िया ने दादी के साथ सेल्फ़ी ली, और दादी की मुस्कान टेढ़ी आई। ज़ुबान लड़खड़ाई, गिलास गिरा। "
                 "रिश्तेदार बोले 'पानी पिलाओ, सुला दो, सुबह तक ठीक।' आप क्या करते?\n\n"
                 "✅ स्ट्रोक (लकवा) में, BE FAST:\n"
                 "1. B बैलेंस, E आँखें, F चेहरा टेढ़ा, A हाथ कमज़ोर, S ज़ुबान लड़खड़ाए, T टाइम\n"
                 "2. आख़िरी बार कब ठीक थे, वो टाइम लिखो\n"
                 "3. तुरंत 108 पर कॉल करो\n"
                 "4. मुँह से कुछ नहीं: पानी, खाना, कोई दवाई नहीं; सुलाओ मत\n"
                 "5. सीधे सी टी स्कैन और स्ट्रोक इलाज वाले अस्पताल\n"
                 "6. पहला घंटा (गोल्डन आवर) सबसे कीमती है\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #stroke #befast #2danimation"),
    tags=["stroke symptoms", "raat ki kahani", "hindi animated story", "be fast stroke", "lakwa ke lakshan",
          "golden hour stroke", "108 ambulance", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = TEDHI
