"""
Long-form "Raat Ki Kahaani" stories (16:9) for KESHAV ANIM FF. Rendered by longform.py; posted at 21:00 IST.
Dialogue only; narrator only in the final lesson card and outro.  Voices only (no generated sound effects).
"""
YEL, RED = "#ffd23f", "#ff3b30"
DARK = (8, 12, 35, 0.35)


def car(papa="worried", mummy="worried", beta="worried", beti="worried", water=None, popts=None, bopts=None, gopts=None):
    """Inside the car, camera on the dashboard: Rahul + Gudiya behind, Papa (driver) + Mummy in front."""
    layers = [("bg", "cabin"),
              ("actor", "beta", 820, 440, 0.5, beta, (1, 0.2), bopts or {}),
              ("actor", "beti", 1110, 470, 0.44, beti, (-1, 0.2), gopts or {}),
              ("fg", "front-seats"),
              ("actor", "papa", 620, 560, 0.7, papa, (1, 0.3), {"pose": "wheel", **(popts or {})}),
              ("actor", "mummy", 1300, 560, 0.7, mummy, (-1, 0.3)),
              ("fg", "belts"),
              ("fg", "dash")]
    if water:
        layers.append(("water", *water))
    return layers


def close(style, mood, bg="cabin:blur", opts=None, look=(1, 0.3)):
    return [("bg", bg), ("actor", style, 960, 560, 1.45, mood, look, opts or {})]


def hindi(*chunks):
    return list(chunks)


FLOOD = dict(slug="rk01_gps_shortcut_underpass", thumb=dict(scene=10, face=("papa", "shock", 1660, 600, 1.0), text=[("GPS NE", "white", 150), ("DUBO DIYA?", YEL, 170)]),
             scenes=[
    dict(kind="story", layers=car("happy", "happy", "worried", "sad"), rain="windows", cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("RAAT 11:40 · NANI KE GHAR SE WAPSI", "white", "#111", 0)],
         title=[("RAAT 11:40", "white", 110), ("GPS NE SHORTCUT DIKHAYA...", YEL, 90)],
         lines=[("beti", "Gudiya", "पापा, घर कब आएगा? मुझे नींद आ रही है।", ["Papa, ghar KAB aayega?", "Mujhe NEEND aa rahi hai."],
                 "sleepy little girl, yawning, soft"),
                ("papa", "Papa", "बस बेटा, एक घंटा और। फिर अपना बिस्तर।", ["Bas beta, ek GHANTA aur.", "Phir apna BISTAR."],
                 "warm relaxed father driving at night"),
                ("beta", "Rahul", "एक घंटा नहीं पापा... हाईवे पर चालीस मिनट का जाम है।", ["Ek ghanta NAHI Papa...", "...highway pe 40 MINUTE ka JAM hai."],
                 "teenage son looking at his phone, annoyed")]),
    dict(kind="story", layers=[("bg", "cabin:blur"), ("prop", "gps", 960, 520, 0.95, {})], cam=(1.0, 1.08, 0.5, 0.48),
         lines=[("beta", "Rahul", "पर ये देखो, मैप एक शॉर्टकट दिखा रहा है। गाँव वाले रास्ते से... पंद्रह मिनट बचेंगे!",
                 ["Par ye dekho, MAP ek SHORTCUT dikha raha hai.", "Gaon wale raaste se... 15 MINUTE bachenge!"],
                 "excited teenager, pleased with himself")]),
    dict(kind="story", layers=car("happy", "worried", "happy", "sad"), rain="windows", cam=(1.02, 1.08, 0.5, 0.5),
         chips=[("MUMMY KA DAR", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "इतनी बारिश में अनजान रास्ता? रहने दो जी, हाईवे ही ठीक है।",
                 ["Itni BAARISH mein ANJAAN raasta?", "Rehne do ji, HIGHWAY hi theek hai."], "cautious worried wife"),
                ("papa", "Papa", "अरे भाग्यवान, पैंतीस साल से गाड़ी चला रहा हूँ। और कल सुबह नौ बजे मेरी मीटिंग है।",
                 ["Arey bhagyawaan, 35 SAAL se gaadi chala raha hoon.", "Aur kal subah 9 baje meri MEETING hai."],
                 "confident proud father, chuckling"),
                ("papa", "Papa", "राहुल, लगा शॉर्टकट।", ["Rahul, laga SHORTCUT."], "decisive, cheerful")]),
    dict(kind="story", layers=[("bg", "road-night"), ("prop", "car", 560, 900, 1.0, {"moving": True, "move": (760, 0)})], rain="all",
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("HIGHWAY CHHOD DIYA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "अगले मोड़ से लेफ़्ट, पापा। बस सीधा।", ["Agle mod se LEFT, Papa.", "Bas SEEDHA."], "navigating, casual")]),
    dict(kind="story", layers=[("bg", "village-night"), ("prop", "car", 760, 940, 0.62, {"moving": True, "move": (420, 0)})], rain="all",
         cam=(1.0, 1.05, 0.55, 0.65), chips=[("GAON KA KACHCHA RAASTA", "white", "#111", 0), ("NETWORK: 1 DANDA", RED, "white", 1.5)],
         lines=[("beti", "Gudiya", "पापा... बाहर तो बिलकुल अँधेरा है। एक भी लाइट नहीं।", ["Papa... baahar to bilkul ANDHERA hai.", "Ek bhi LIGHT nahi."],
                 "scared little girl whispering"),
                ("beta", "Rahul", "नेटवर्क भी जा रहा है... एक डंडा बचा है।", ["NETWORK bhi ja raha hai...", "...ek DANDA bacha hai."], "uneasy teenager"),
                ("papa", "Papa", "अरे सीधा रास्ता है। मैप ने दिखाया है तो सही ही होगा।", ["Arey seedha raasta hai.", "MAP ne dikhaya hai to SAHI hi hoga."],
                 "dismissive father, a slightly nervous laugh")]),
    dict(kind="story", layers=[("bg", "underpass"), ("water", 765, 765, (520, 1400)), ("prop", "car", 120, 650, 0.5, {"move": (180, 50, 0.0, 0.5)})],
         rain="all", cam=(1.05, 1.12, 0.4, 0.62), shake=(8, 0.6), chips=[("AAGE RAILWAY UNDERPASS", RED, "white", 0)], fx=[("thunder", 0.4)],
         lines=[("mummy", "Mummy", "रुको! रुको जी! आगे देखो... पूरा पानी भरा है!", ["RUKO! Ruko ji!", "Aage dekho... poora PAANI bhara hai!"],
                 "wife suddenly shouting in fear")]),
    dict(kind="story", layers=car("worried", "shock", "worried", "sad"), rain="windows", cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("papa", "Papa", "हम्म... ज़्यादा नहीं है। घुटनों तक होगा बस। अपनी गाड़ी ऊँची है, निकल जाएगी।",
                 ["Hmm... zyada nahi hai. GHUTNON tak hoga bas.", "Apni gaadi oonchi hai, NIKAL jaayegi."], "overconfident father squinting ahead"),
                ("beta", "Rahul", "पापा, पानी कितना गहरा है... ये तो दिख ही नहीं रहा।", ["Papa, paani kitna GEHRA hai...", "...ye to DIKH hi nahi raha."],
                 "worried teenager"),
                ("mummy", "Mummy", "वापस चलो। प्लीज़।", ["WAAPAS chalo. Please."], "pleading wife, quiet"),
                ("papa", "Papa", "वापस? बीस किलोमीटर वापस? फिर वही जाम? नहीं।", ["Waapas? 20 KILOMETER waapas?", "Phir wahi JAM? NAHI."],
                 "stubborn irritated father")]),
    dict(kind="story", layers=close("kaka", "worried", "underpass:blur", look=(1, 0.2), opts={"pose": "stop"}) + [("prop", "torch", 1300, 780, 1.1, {"aim": 1})],
         rain="all", cam=(1.0, 1.06, 0.5, 0.5), chips=[("ACHANAK EK BOODHE KAKA", YEL, "#111", 0)],
         lines=[("kaka", "Kaka", "रुको बेटा! गाड़ी मत उतारो! परसों यहीं एक टेम्पो बह गया था... दो लोग अब तक नहीं मिले।",
                 ["RUKO beta! Gaadi mat UTAARO!", "Parson yahin ek TEMPO beh gaya tha...", "...do log ab tak NAHI mile."],
                 "old villager shouting over heavy rain, urgent and worried")]),
    dict(kind="story", layers=close("papa", "worried", opts={"sweat": True}), rain="windows", cam=(1.0, 1.05, 0.5, 0.5),
         lines=[("papa", "Papa", "शुक्रिया काका, पर मैं संभाल लूँगा। तेज़ निकालूँगा तो निकल जाएगी।",
                 ["Shukriya Kaka, par main SAMBHAL lunga.", "TEZ nikaalunga to nikal jaayegi."], "polite but proud, dismissive"),
                ("beti", "Gudiya", "पापा... मुझे डर लग रहा है।", ["Papa... mujhe DAR lag raha hai."], "little girl crying softly")]),
    dict(kind="choice", hold=2.8, a=("GAADI NIKAALO", "tez chalao, nikal jaayegi"), b=("WAAPAS MUDO", "20 km ghoom lo"),
         lines=[("mummy", "Mummy", "राहुल के पापा... एक बार फिर सोच लो।", ["Rahul ke papa... ek baar phir SOCH lo."], "trembling wife, whispering"),
                ("narr", "", "आप क्या करते? गाड़ी पानी में उतारते... या वापस मुड़ते?", ["Aap kya karte?", "Gaadi PAANI mein utaarte... ya WAAPAS mudte?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "underpass"), ("prop", "car", 820, 860, 0.8, {"moving": True, "move": (200, 0)}), ("water", 830, 772, (480, 1440))],
         rain="all", cam=(1.0, 1.08, 0.5, 0.65), shake=(5, None), chips=[("PAPA NE GAADI UTAAR DI", RED, "white", 0)],
         lines=[("papa", "Papa", "देखा? निकल रहे हैं... बस थोड़ा सा और...", ["Dekha? NIKAL rahe hain...", "...bas thoda sa aur..."],
                 "father gripping the wheel, tense forced confidence")]),
    dict(kind="story", layers=car("shock", "shock", "shock", "sad", water=(1090, 985), gopts={"tear": True}), rain="windows", red=True,
         cam=(1.04, 1.1, 0.5, 0.5), shake=(8, None), chips=[("ENGINE BAND!", RED, "white", 0)],
         lines=[("beta", "Rahul", "पापा! इंजन बंद हो गया!", ["Papa! ENGINE band ho gaya!"], "panicking teenager"),
                ("mummy", "Mummy", "पैरों में पानी आ रहा है! हे भगवान!", ["PAIRON mein paani aa raha hai!", "He bhagwan!"], "mother screaming"),
                ("beti", "Gudiya", "मम्मी!", ["MUMMY!"], "little girl screaming")]),
    dict(kind="story", layers=close("papa", "shock", opts={"sweat": True, "pose": "reach"}), red=True, cam=(1.04, 1.1, 0.5, 0.5), shake=(10, None),
         lines=[("papa", "Papa", "दरवाज़ा... दरवाज़ा नहीं खुल रहा! बाहर से पानी दबा रहा है!",
                 ["Darwaza... DARWAZA nahi khul raha!", "Baahar se PAANI daba raha hai!"], "father straining against a door, panicking")]),
    dict(kind="story", layers=close("beta", "worried"), cam=(1.0, 1.08, 0.5, 0.5),
         lines=[("beta", "Rahul", "पापा, दरवाज़ा छोड़ो! खिड़की! बिजली जाने से पहले खिड़की नीचे करो!",
                 ["Papa, darwaza CHHODO! KHIDKI!", "Bijli jaane se PEHLE khidki neeche karo!"], "teenager thinking fast, shouting clearly")]),
    dict(kind="choice", hold=2.6, a=("DARWAZA DHAKELO", "zor lagao"), b=("KHIDKI SE NIKLO", "bijli jaane se pehle"),
         lines=[("mummy", "Mummy", "जल्दी करो जी, पानी बढ़ रहा है!", ["JALDI karo ji, paani badh raha hai!"], "frantic mother"),
                ("narr", "", "आप क्या करते? दरवाज़ा धकेलते... या खिड़की से निकलते?", ["Aap kya karte?", "DARWAZA dhakelte... ya KHIDKI se nikalte?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=car("worried", "sad", "worried", "sad", water=(985, 880), gopts={"tear": True}), rain="windows",
         cam=(1.0, 1.05, 0.5, 0.5), chips=[("BELT KHOLO · KHIDKI NEECHE", YEL, "#111", 0)],
         lines=[("papa", "Papa", "खिड़की खुल गई! सब बेल्ट खोलो! पहले गुड़िया!", ["Khidki KHUL gayi!", "Sab BELT kholo! Pehle GUDIYA!"],
                 "father now in control, commanding"),
                ("mummy", "Mummy", "गुड़िया, भैया का हाथ पकड़... छत पर चढ़ जा!", ["Gudiya, bhaiya ka HAATH pakad...", "...CHHAT pe chadh ja!"],
                 "mother crying but steady"),
                ("beti", "Gudiya", "पापा, आप भी आओ ना!", ["Papa, aap bhi AAO na!"], "little girl sobbing"),
                ("papa", "Papa", "आ रहा हूँ बेटा... पहले तुम सब।", ["Aa raha hoon beta...", "...pehle tum SAB."], "father emotional but steady")]),
    dict(kind="story", layers=[("bg", "underpass"),
                               ("actor", "kaka", 250, 400, 0.4, "worried", (1, 0.3), {"pose": "open"}), ("actor", "dost", 400, 420, 0.38, "worried", (1, 0.3), {"pose": "reach"}),
                               ("prop", "torch", 300, 520, 0.6, {"aim": 1}),
                               ("prop", "car", 1000, 900, 0.8, {"lights": False}),
                               ("actor", "beta", 930, 610, 0.28, "worried", (-1, 0.2)), ("actor", "beti", 1010, 630, 0.24, "sad", (-1, 0.2)),
                               ("actor", "mummy", 1090, 610, 0.28, "worried", (-1, 0.2)),
                               ("prop", "rope", 330, 560, 1.0, {"x1": 930, "y1": 700}),
                               ("water", 790, 770, (480, 1440))],
         rain="all", cam=(1.0, 1.05, 0.5, 0.55), chips=[("GAON WALE AA GAYE", YEL, "#111", 0)],
         lines=[("kaka", "Kaka", "रस्सी पकड़ो! एक-एक करके! बच्चे पहले!", ["RASSI pakdo! Ek-ek karke!", "BACHCHE pehle!"],
                 "old villager shouting, commanding"),
                ("dost", "Gaonwala", "काका, बच्ची आ गई! अगला!", ["Kaka, BACHCHI aa gayi! Agla!"], "young villager shouting, straining")]),
    dict(kind="story", layers=[("bg", "underpass"), ("actor", "kaka", 250, 400, 0.4, "shock", (1, 0.3)),
                               ("prop", "car", 1000, 900, 0.8, {"lights": False}),
                               ("actor", "papa", 860, 720, 0.3, "pain", (-1, 0.2), {"rot": 25}),
                               ("actor", "beta", 760, 600, 0.3, "shock", (1, 0.4)),
                               ("prop", "rope", 330, 560, 1.0, {"x1": 780, "y1": 690}),
                               ("water", 780, 770, (480, 1440))],
         rain="all", red=True, cam=(1.06, 1.12, 0.45, 0.6), shake=(6, None), chips=[("PAPA FISAL GAYE!", RED, "white", 0)],
         lines=[("papa", "Papa", "मेरा पैर फिसल रहा है... पानी खींच रहा है!", ["Mera pair FISAL raha hai...", "PAANI kheench raha hai!"],
                 "father struggling in water, gasping"),
                ("beta", "Rahul", "पापा, मेरा हाथ पकड़ो! मैं आपको नहीं जाने दूँगा!", ["Papa, mera HAATH pakdo!", "Main aapko NAHI jaane doonga!"],
                 "son screaming and crying, determined")]),
    dict(kind="story", layers=[("bg", "underpass"),
                               ("actor", "papa", 160, 400, 0.4, "sad", (1, 0.2), {"tear": True}),
                               ("actor", "mummy", 280, 400, 0.4, "sad", (1, 0.2)),
                               ("actor", "beti", 380, 440, 0.32, "sad", (1, 0.2), {"tear": True}),
                               ("actor", "police", 1820, 400, 0.42, "worried", (-1, 0.2), {"move": (-180, 0, 0.0, 0.4), "walk": True}),
                               ("prop", "car", 1000, 900, 0.8, {"lights": False}), ("water", 752, 752, (480, 1440))],
         police=True, cam=(1.0, 1.04, 0.5, 0.5), chips=[("POLICE PAHUNCHI", YEL, "#111", 0)],
         lines=[("police", "Inspector", "पिछले साल इसी अंडरपास में तीन गाड़ियाँ गई थीं। आप लोग बहुत किस्मत वाले हो।",
                 ["Pichhle saal isi UNDERPASS mein teen gaadiyaan gayi thi.", "Aap log bahut KISMAT wale ho."], "calm serious police inspector"),
                ("papa", "Papa", "किस्मत नहीं साहब... मेरे बेटे की समझ और काका की रस्सी।", ["KISMAT nahi saahab...", "...mere BETE ki samajh aur KAKA ki rassi."],
                 "humbled father, shivering, emotional")]),
    dict(kind="story", layers=[("bg", "underpass:blur"), ("actor", "papa", 640, 600, 1.15, "sad", (1, 0.3), {"tear": True}),
                               ("actor", "kaka", 1280, 600, 1.15, "happy", (-1, 0.3))], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("papa", "Papa", "काका, आपने मना किया था... और मैंने अपनी अकड़ में सबकी जान दाँव पर लगा दी।",
                 ["Kaka, aapne MANA kiya tha...", "...aur maine apni AKAD mein sabki jaan daav pe laga di."], "ashamed father, voice breaking"),
                ("kaka", "Kaka", "गाड़ी फिर आ जाएगी बेटा। पानी को कभी कम मत समझना... ये रास्ता नहीं देखता।",
                 ["GAADI phir aa jaayegi beta.", "PAANI ko kabhi kam mat samajhna...", "...ye raasta nahi dekhta."], "wise gentle old villager")]),
    dict(kind="story", layers=[("bg", "underpass-dawn"),
                               ("actor", "papa", 160, 400, 0.4, "sad", (1, 0.2)), ("actor", "mummy", 280, 400, 0.4, "happy", (1, 0.2)),
                               ("actor", "beta", 400, 405, 0.38, "happy", (1, 0.2)), ("actor", "beti", 500, 440, 0.32, "sad", (1, 0.2)),
                               ("prop", "car", 1000, 900, 0.8, {"lights": False}), ("water", 742, 742, (480, 1440))],
         cam=(1.0, 1.05, 0.35, 0.5), chips=[("SUBAH 6:10", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पापा... हमारी गाड़ी डूब गई।", ["Papa... hamari GAADI doob gayi."], "sad little girl, quiet"),
                ("papa", "Papa", "गाड़ी गई बेटा... पर तुम तीनों मेरे पास हो। मुझे और कुछ नहीं चाहिए।",
                 ["Gaadi gayi beta...", "...par tum TEENON mere paas ho.", "Mujhe aur kuch NAHI chahiye."], "father hugging his family, tearful, grateful"),
                ("beta", "Rahul", "मैंने मैप पर रिपोर्ट कर दी है पापा... अंडरपास में पानी। अब कोई और यहाँ नहीं फँसेगा।",
                 ["Maine MAP pe report kar di hai Papa...", "...underpass mein PAANI.", "Ab koi aur yahan NAHI phansega."], "quiet responsible teenager"),
                ("papa", "Papa", "आज तू मुझसे बड़ा निकला, राहुल।", ["Aaj tu mujhse BADA nikla, Rahul."], "proud father, emotional smile")]),
    dict(kind="steps", steps_title="BAADH MEIN GAADI: YAAD RAKHO",
         steps=["PAANI BHARI SADAK PE MAT UTAARO", "1 FOOT BEHTA PAANI = GAADI BEHEGI", "BELT KHOLO, KHIDKI TURANT NEECHE",
                "BACHCHE PEHLE, PHIR CHHAT PAR", "DARWAZA MAT DHAKELO · 112", "GPS SE ZYADA LOCAL LOGON KI SUNO"],
         lines=[("narr", "", "पानी से भरी सड़क या अंडरपास में गाड़ी कभी मत उतारो, घूमकर दूसरा रास्ता लो। सिर्फ़ एक फ़ुट बहता पानी गाड़ी को बहा सकता है। फँस जाओ तो तुरंत सीट बेल्ट खोलो और बिजली जाने से पहले खिड़की नीचे करो। बच्चों को पहले बाहर निकालो, फिर गाड़ी की छत पर चढ़ो। पानी के दबाव में दरवाज़ा मत धकेलो, और एक सौ बारह पर कॉल करो। और मैप से ज़्यादा भरोसा उन लोगों पर करो, जो उस रास्ते को जानते हैं।",
                 ["Paani bhari sadak pe gaadi KABHI mat utaaro.", "Sirf 1 FOOT behta paani gaadi ko baha sakta hai.",
                  "Phanse to BELT kholo, KHIDKI turant neeche.", "BACHCHE pehle baahar, phir gaadi ki CHHAT par.",
                  "DARWAZA mat dhakelo, 112 pe CALL karo.", "MAP se zyada LOCAL logon ki suno."], None)]),
    dict(kind="outro", layers=[("bg", "underpass-dawn"),
                               ("actor", "papa", 160, 400, 0.4, "happy", (1, 0.2)), ("actor", "mummy", 280, 400, 0.4, "happy", (1, 0.2)),
                               ("actor", "beta", 400, 405, 0.38, "happy", (1, 0.2)), ("actor", "beti", 500, 440, 0.32, "happy", (1, 0.2)),
                               ("actor", "kaka", 640, 400, 0.4, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.3, 0.5), outro_title=[("AAP US RAAT", "white", 100), ("KYA KARTE?", YEL, 130)],
         lines=[("narr", "", "आप उस रात क्या करते, शॉर्टकट या वापस? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us raat kya karte, SHORTCUT ya WAAPAS?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Raat 11:40, GPS Ne Paani Bhare Underpass Ka Shortcut Dikhaya: Gaadi Nikaloge Ya Waapas Mudoge? 😱",
    description=("नानी के घर से लौटते हुए, बारिश की रात, हाईवे पर 40 मिनट का जाम… और मैप ने एक शॉर्टकट दिखाया। "
                 "आगे रेलवे अंडरपास में पानी भरा था, एक बूढ़े काका ने मना भी किया — पर पापा को अपनी 35 साल की ड्राइविंग पर भरोसा था। "
                 "उस रात क्या हुआ, और आप क्या करते?\n\n"
                 "✅ बाढ़ / पानी भरी सड़क पर याद रखो:\n"
                 "1. पानी से भरी सड़क या अंडरपास में गाड़ी कभी मत उतारो — घूमकर दूसरा रास्ता लो\n"
                 "2. सिर्फ़ एक फ़ुट बहता पानी गाड़ी को बहा सकता है, आधा फ़ुट में इंजन बंद हो सकता है\n"
                 "3. फँस जाओ तो: सीट बेल्ट खोलो → बिजली जाने से पहले खिड़की नीचे करो → बच्चे पहले बाहर\n"
                 "4. पानी के दबाव में दरवाज़ा मत धकेलो; गाड़ी की छत पर चढ़ो और 112 पर कॉल करो\n"
                 "5. मैप से ज़्यादा भरोसा उन लोगों पर करो जो उस रास्ते को जानते हैं\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #flood #roadsafety #hindikahaniya #2danimation"),
    tags=["gps shortcut story", "raat ki kahani", "hindi animated story", "flood car safety hindi", "underpass flood",
          "baadh mein gaadi", "family story hindi", "thriller story hindi", "moral story hindi", "kaagaz style story"]))

STORIES = [FLOOD]


# --------------------------------------------------------------------------- RK-02  high-rise fire (storyboard: storyboards/rk02_aag_9th_floor.md)
NIGHT = (10, 20, 60, 0.30)
SMOKY = (40, 40, 45, 0.25)
FLAMES_6 = [("prop", "flames", 670 + 190 * k, 520, 0.6, {}) for k in range(4)]
FAM_FLAT = lambda m="worried", opts=None: [  # noqa: E731
    ("actor", "papa", 760, 590, 0.62, m, (1, 0.2), (opts or {}).get("papa", {})),
    ("actor", "mummy", 980, 590, 0.62, m, (1, 0.2), (opts or {}).get("mummy", {})),
    ("actor", "beta", 1180, 600, 0.6, m, (-1, 0.2), (opts or {}).get("beta", {})),
    ("actor", "beti", 1330, 680, 0.48, m, (-1, 0.2), (opts or {}).get("beti", {}))]

FIRE = dict(slug="rk02_aag_9th_floor", thumb=dict(scene=10, zoom=1.35, focus=(0.5, 0.33), face=("papa", "shock", 1660, 600, 1.0),
                                                  text=[("LIFT YA", "white", 150), ("SEEDHI?", YEL, 180)]),
            scenes=[
    dict(kind="story", layers=[("bg", "flat-night"), ("smoke", 700, 830, 0.35),
                               ("actor", "beti", 580, 560, 0.5, "worried", (1, 0.2), {"pose": "clutch"}),
                               ("actor", "mummy", -150, 590, 0.62, "worried", (1, 0.2), {"move": (450, 0, 0.35, 0.7), "walk": True})],
         tint=NIGHT, cam=(1.0, 1.05, 0.5, 0.5), chips=[("RAAT 2:15 · SUNRISE APARTMENTS, 9TH FLOOR", "white", "#111", 0)],
         title=[("RAAT 2:15", "white", 110), ("9TH FLOOR PE DHUAAN...", RED, 100)],
         lines=[("beti", "Gudiya", "मम्मी... मम्मी उठो! जलने की बदबू आ रही है... खाँसी आ रही है।",
                 ["Mummy... mummy utho!", "JALNE ki smell aa rahi hai... khaansi aa rahi hai."], "scared little girl coughing, whispering loudly"),
                ("mummy", "Mummy", "क्या हुआ बेटा?... हे भगवान, दरवाज़े के नीचे से धुआँ!",
                 ["Kya hua beta?...", "He bhagwan, darwaze ke neeche se DHUAAN!"], "sleepy mother suddenly terrified")]),
    dict(kind="story", layers=[("bg", "flat-night"), ("smoke", 700, 830, 0.45),
                               ("actor", "mummy", 300, 590, 0.62, "shock", (1, 0.2)),
                               ("actor", "beta", 700, 600, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 900, 590, 0.62, "worried", (1, 0.2), {"pose": "point", "move": (330, 0, 0.0, 0.4), "walk": True})],
         tint=NIGHT, cam=(1.0, 1.04, 0.55, 0.5),
         lines=[("papa", "Papa", "हटो, मैं देखता हूँ क्या हुआ!", ["Hato, main DEKHTA hoon kya hua!"], "father rushing, alarmed"),
                ("beta", "Rahul", "पापा रुको! पहले हाथ के उल्टे तरफ़ से दरवाज़ा छुओ... गरम हुआ तो मत खोलना!",
                 ["Papa RUKO! Pehle haath ke ULTE taraf se darwaza chhuo...", "...GARAM hua to mat kholna!"], "teenage son, quick and firm")]),
    dict(kind="story", layers=[("bg", "flat-night:blur"), ("actor", "papa", 960, 560, 1.45, "worried", (1, 0.2), {"pose": "stop", "sweat": True})],
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5), chips=[("ULTE HAATH SE CHHUA", YEL, "#111", 0)],
         lines=[("papa", "Papa", "गरम नहीं है... थोड़ा सा खोलकर देखता हूँ।", ["GARAM nahi hai...", "...thoda sa khol ke dekhta hoon."],
                 "father careful, holding breath")]),
    dict(kind="story", layers=[("bg", "corridor"), ("smoke", 40, 420, 1.3),
                               ("actor", "mummy", 1000, 640, 0.6, "shock", (1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beti", 1180, 720, 0.46, "worried", (-1, 0.2)),
                               ("actor", "beta", 1360, 650, 0.58, "worried", (-1, 0.2)),
                               ("actor", "papa", 820, 640, 0.6, "shock", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=SMOKY, cam=(1.0, 1.05, 0.45, 0.5), shake=(4, 1.0), chips=[("CHHATHI MANZIL PE AAG", RED, "white", 0)],
         lines=[("dost", "Neeche se", "छठी मंज़िल पर आग लगी है! भागो!", ["Chhathi manzil pe AAG lagi hai! Bhaago!"],
                 "distant man shouting up a stairwell, panicked"),
                ("papa", "Papa", "लिफ़्ट! लिफ़्ट अभी चल रही है, जल्दी सब अंदर चलो!", ["LIFT! Lift abhi chal rahi hai...", "...jaldi sab ANDAR chalo!"],
                 "panicked father, urgent"),
                ("mummy", "Mummy", "गुड़िया, मेरा हाथ पकड़!", ["Gudiya, mera HAATH pakad!"], "frightened mother")]),
    dict(kind="story", layers=[("bg", "corridor:blur"), ("smoke", 0, 300, 0.8),
                               ("actor", "beta", 960, 560, 1.45, "worried", (-1, 0.2), {"pose": "stop"})],
         tint=SMOKY, cam=(1.0, 1.07, 0.5, 0.5),
         lines=[("beta", "Rahul", "पापा नहीं! आग में बिजली कभी भी जा सकती है... लिफ़्ट बीच में रुकी तो हम धुएँ में बंद हो जाएँगे!",
                 ["Papa NAHI! Aag mein BIJLI kabhi bhi ja sakti hai...", "...lift beech mein ruki to hum dhuen mein BAND ho jayenge!"],
                 "teenager grabbing his father's arm, shouting clearly")]),
    dict(kind="choice", hold=2.8, a=("LIFT SE NEECHE", "jaldi pahunchenge"), b=("SEEDHI SE", "dhuaan dekh ke"),
         lines=[("papa", "Papa", "नौ मंज़िल सीढ़ी? गुड़िया कैसे उतरेगी?", ["Nau manzil SEEDHI? Gudiya kaise utregi?"], "torn, worried father"),
                ("narr", "", "आप क्या करते? लिफ़्ट लेते... या सीढ़ी?", ["Aap kya karte?", "LIFT lete... ya SEEDHI?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "stairwell"),
                               ("actor", "papa", 120, 300, 0.42, "worried", (1, 0.4), {"pose": "clutch"}),
                               ("actor", "mummy", 230, 310, 0.42, "pain", (1, 0.4), {"pose": "clutch"}),
                               ("actor", "beta", 330, 300, 0.4, "shock", (1, 0.5), {"pose": "point"}),
                               ("smoke", 250, 1080, 1.5, True)],
         tint=SMOKY, cam=(1.04, 1.1, 0.3, 0.45), chips=[("SEEDHI MEIN DHUAAN", RED, "white", 0)],
         lines=[("beta", "Rahul", "नीचे से धुआँ ऊपर आ रहा है... कुछ दिख नहीं रहा!", ["Neeche se DHUAAN upar aa raha hai...", "...kuch DIKH nahi raha!"],
                 "teenager coughing, scared"),
                ("mummy", "Mummy", "साँस नहीं आ रही...", ["SAANS nahi aa rahi..."], "mother coughing, weak")]),
    dict(kind="story", layers=[("bg", "corridor"), ("smoke", 40, 460, 1.5),
                               ("actor", "papa", 800, 640, 0.6, "worried", (1, 0.2)),
                               ("actor", "mummy", 640, 640, 0.6, "worried", (1, 0.2)),
                               ("actor", "kaka", 1900, 640, 0.6, "sad", (-1, 0.2), {"move": (-200, 0, 0.0, 0.35), "walk": True})],
         tint=SMOKY, cam=(1.0, 1.05, 0.6, 0.5), chips=[("903 · VERMA JI", "white", "#111", 0)],
         lines=[("kaka", "Verma ji", "सुरेश बेटा... मैं नौ मंज़िल नहीं उतर पाऊँगा। तुम लोग जाओ, बच्चों को बचाओ।",
                 ["Suresh beta... main nau manzil nahi utar paunga.", "Tum log jao, BACHCHON ko bachao."], "frail old man, breathless, resigned"),
                ("papa", "Papa", "आपको छोड़कर? कभी नहीं, वर्मा जी।", ["Aapko chhod ke? KABHI nahi, Verma ji."], "father firm and emotional")]),
    dict(kind="choice", hold=2.8, a=("DHUEN MEIN NEECHE", "shayad nikal jaayein"), b=("GHAR MEIN BAND", "madad bulao"),
         lines=[("beti", "Gudiya", "पापा... मुझे डर लग रहा है।", ["Papa... mujhe DAR lag raha hai."], "little girl crying softly"),
                ("narr", "", "आप क्या करते? धुएँ में नीचे भागते... या घर में बंद होकर मदद बुलाते?",
                 ["Aap kya karte?", "Dhuen mein neeche BHAAGTE... ya ghar mein BAND hokar madad bulaate?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "flat-night"), ("prop", "towels", 1380, 800, 1.0, {"x1": 1720}),
                               ("actor", "kaka", 420, 600, 0.6, "sad", (1, 0.2), {"pose": "pray"}),
                               ("actor", "mummy", 1300, 640, 0.6, "worried", (1, 0.4), {"pose": "clasp"}),
                               ("actor", "beta", 1100, 600, 0.58, "worried", (1, 0.2)),
                               ("actor", "papa", 760, 590, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 580, 680, 0.46, "sad", (1, 0.2), {"tear": True})],
         tint=NIGHT, cam=(1.0, 1.04, 0.5, 0.5), chips=[("DARWAZA BAND · GEELE TAULIYE", YEL, "#111", 0), ("101 PE CALL", "white", "#111", 2.0)],
         lines=[("beta", "Rahul", "मम्मी, गीले तौलिये दरवाज़े के नीचे लगाओ, धुआँ अंदर नहीं आएगा!",
                 ["Mummy, GEELE tauliye darwaze ke neeche lagao...", "...dhuaan ANDAR nahi aayega!"], "teenager, fast and focused"),
                ("papa", "Papa", "हैलो, एक सौ एक? सनराइज़ अपार्टमेंट, टावर बी, नौवीं मंज़िल, फ़्लैट नौ सौ चार। छह लोग हैं, एक बुज़ुर्ग भी।",
                 ["Hello, 101? Sunrise Apartments, Tower B...", "...NAUVI manzil, flat 904.", "Chhe log hain, ek BUZURG bhi."],
                 "father on the phone, shaky but clear"),
                ("caller", "101 Control", "दरवाज़ा बंद रखिए, बालकनी पर आइए। गाड़ी पाँच मिनट में पहुँच रही है।",
                 ["Darwaza BAND rakhiye, BALCONY pe aaiye.", "Gaadi 5 MINUTE mein pahunch rahi hai."], "calm professional emergency operator")]),
    dict(kind="story", layers=[("bg", "building-ext"), *FLAMES_6, ("smoke", 0, 470, 0.9, True),
                               ("actor", "papa", 1040, 158, 0.12, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1100, 158, 0.12, "worried", (1, 0.2)),
                               ("actor", "beta", 1160, 160, 0.115, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1210, 170, 0.1, "worried", (1, 0.2)),
                               ("prop", "dupatta", 1070, 150, 0.22, {}), ("prop", "phonelight", 1175, 150, 0.4, {}),
                               ("fg", "front-seats")][:-1],
         cam=(1.0, 1.25, 0.58, 0.25), chips=[("BALCONY SE SIGNAL", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "पापा वो देखो! लाल गाड़ी! फ़ायर ब्रिगेड आ गई!", ["Papa wo dekho! LAAL gaadi!", "FIRE BRIGADE aa gayi!"],
                 "little girl, hope breaking through tears"),
                ("mummy", "Mummy", "दुपट्टा हिलाते रहो... उन्हें पता चले हम यहाँ हैं!", ["Dupatta HILAATE raho...", "...unhe pata chale hum YAHAN hain!"],
                 "mother shouting, desperate hope")]),
    dict(kind="story", layers=[("bg", "street-fire"), ("prop", "flames", 1390, 430, 0.7, {}), ("prop", "flames", 1555, 430, 0.7, {}),
                               ("smoke", 0, 500, 0.8, True),
                               ("prop", "truck", 620, 1010, 1.1, {"ext": (0.0, 1.0), "ladder_to": (1460, 40)}),
                               ("actor", "fireman", 140, 650, 0.5, "worried", (1, 0.3), {"pose": "point", "helmet": True})],
         police=True, cam=(1.0, 1.05, 0.5, 0.55), chips=[("FIRE BRIGADE", RED, "white", 0)],
         lines=[("fireman", "Officer Yadav", "घबराइए मत! एक-एक करके... पहले बच्चे और बुज़ुर्ग!",
                 ["Ghabraiye MAT! Ek-ek karke...", "...pehle BACHCHE aur buzurg!"], "fire officer shouting upward through a loudhailer, calm")]),
    dict(kind="story", layers=[("bg", "balcony"), ("smoke", 0, 600, 0.6, True),
                               ("actor", "papa", 820, 520, 0.85, "sad", (1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "kaka", 1240, 540, 0.85, "sad", (-1, 0.2), {"pose": "pray", "tear": True}),
                               ("fg", "balcony-rail")],
         cam=(1.0, 1.05, 0.55, 0.5),
         lines=[("kaka", "Verma ji", "सुरेश... तुम मुझे छोड़कर जा सकते थे।", ["Suresh... tum mujhe chhod ke ja sakte the."],
                 "old man, voice breaking, grateful"),
                ("papa", "Papa", "आप भी तो हमारे परिवार हो, वर्मा जी।", ["Aap bhi to humare PARIVAAR ho, Verma ji."], "father, warm, tearful")]),
    dict(kind="story", layers=[("bg", "street-fire"), ("smoke", 0, 500, 0.6, True),
                               ("prop", "truck", 300, 1010, 0.8, {}),
                               ("actor", "papa", 960, 660, 0.5, "sad", (1, 0.2)),
                               ("actor", "mummy", 1090, 660, 0.5, "sad", (1, 0.2)),
                               ("actor", "beta", 1220, 665, 0.48, "worried", (1, 0.2)),
                               ("actor", "beti", 1330, 720, 0.4, "sad", (1, 0.2)),
                               ("actor", "kaka", 1450, 660, 0.5, "happy", (-1, 0.2)),
                               ("actor", "fireman", 1900, 650, 0.5, "worried", (-1, 0.3), {"helmet": True, "move": (-150, 0, 0.0, 0.3), "walk": True})],
         police=True, cam=(1.0, 1.04, 0.6, 0.55), chips=[("SAB SAFE", YEL, "#111", 0)],
         lines=[("fireman", "Officer Yadav", "सीढ़ियों में दो लोग धुएँ से बेहोश मिले... अभी अस्पताल में हैं। आप लोगों ने दरवाज़ा बंद करके सबसे सही किया।",
                 ["Seedhiyon mein do log dhuen se BEHOSH mile...", "...abhi hospital mein hain.", "Aap logon ne darwaza band karke SABSE sahi kiya."],
                 "fire officer, serious, tired, approving"),
                ("papa", "Papa", "आज मेरा बेटा मुझसे ज़्यादा समझदार निकला।", ["Aaj mera beta mujhse zyada SAMAJHDAAR nikla."], "proud, emotional father"),
                ("beta", "Rahul", "स्कूल की फ़ायर ड्रिल में सिखाया था, पापा।", ["School ki FIRE DRILL mein sikhaya tha, Papa."], "shy teenager, quiet smile")]),
    dict(kind="story", layers=[("bg", "street-dawn"), ("smoke", 0, 420, 0.35, True),
                               ("actor", "papa", 860, 660, 0.52, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 990, 660, 0.52, "happy", (1, 0.2)),
                               ("actor", "beta", 1120, 665, 0.5, "happy", (-1, 0.2)),
                               ("actor", "beti", 1000, 730, 0.42, "sad", (-1, 0.2))],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("SUBAH 5:50", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पापा, हमारा घर...?", ["Papa, humara GHAR...?"], "little girl, small worried voice"),
                ("papa", "Papa", "घर फिर सजा लेंगे बेटा... तुम सब साथ हो, बस।", ["Ghar phir saja lenge beta...", "...tum sab SAATH ho, bas."],
                 "father hugging his family, tearful, grateful")]),
    dict(kind="steps", steps_title="AAG LAGE TO: YAAD RAKHO",
         steps=["AAG MEIN LIFT KABHI NAHI", "DARWAZA ULTE HAATH SE CHHUO", "DHUAAN? NEECHE JHUK KE CHALO",
                "SEEDHI MEIN DHUAAN? GHAR MEIN BAND", "GEELA KAPDA DARWAZE KE NEECHE", "101 / 112 · BALCONY SE SIGNAL"],
         lines=[("narr", "", "आग लगे तो लिफ़्ट कभी मत लो। दरवाज़ा खोलने से पहले हाथ के उल्टे तरफ़ से छूकर देखो, गरम हो तो मत खोलो। धुआँ हो तो नीचे झुककर चलो, साफ़ हवा नीचे रहती है। सीढ़ी में धुआँ भरा हो तो घर में ही रहो और दरवाज़ा बंद करो। दरवाज़े के नीचे गीला कपड़ा लगाओ। एक सौ एक या एक सौ बारह पर अपनी मंज़िल और फ़्लैट बताओ, और बालकनी या खिड़की से कपड़ा या टॉर्च हिलाकर इशारा करो।",
                 ["Aag mein LIFT kabhi mat lo.", "Darwaza ULTE haath se chhuo, garam ho to mat kholo.",
                  "DHUAAN ho to neeche jhuk ke chalo.", "Seedhi mein dhuaan? Ghar mein raho, darwaza BAND.",
                  "Darwaze ke neeche GEELA kapda lagao.", "101 / 112 pe flat batao, BALCONY se signal do."], None)]),
    dict(kind="outro", layers=[("bg", "street-dawn"),
                               ("actor", "papa", 760, 660, 0.52, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 890, 660, 0.52, "happy", (1, 0.2)),
                               ("actor", "beta", 1020, 665, 0.5, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1130, 720, 0.42, "happy", (-1, 0.2)),
                               ("actor", "kaka", 1260, 660, 0.52, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("LIFT YA SEEDHI?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस रात क्या करते, लिफ़्ट या सीढ़ी? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us raat kya karte, LIFT ya SEEDHI?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Raat 2:15, 9th Floor Pe Aag: Lift Loge Ya Seedhi? 😱🔥 | Raat Ki Kahaani",
    description=("रात 2:15 बजे, नौवीं मंज़िल के फ़्लैट में दरवाज़े के नीचे से धुआँ… छठी मंज़िल पर आग लगी है। "
                 "पापा कहते हैं लिफ़्ट से भागो, सीढ़ी धुएँ से भरी है, और बगल के फ़्लैट में 72 साल के वर्मा जी अकेले हैं। आप क्या करते?\n\n"
                 "✅ ऊँची बिल्डिंग में आग लगे तो:\n"
                 "1. लिफ़्ट कभी मत लो — बिजली जा सकती है और लिफ़्ट धुएँ में फँस सकती है\n"
                 "2. दरवाज़ा खोलने से पहले हाथ के उल्टे तरफ़ से छुओ — गरम हो तो मत खोलो\n"
                 "3. धुआँ हो तो नीचे झुककर चलो, साफ़ हवा नीचे रहती है\n"
                 "4. सीढ़ी धुएँ से भरी हो तो घर में रहो, दरवाज़ा बंद करो, नीचे गीला कपड़ा लगाओ\n"
                 "5. 101 या 112 पर टावर, मंज़िल और फ़्लैट नंबर बताओ\n"
                 "6. बालकनी/खिड़की से कपड़ा या टॉर्च हिलाकर इशारा करो; बच्चों और बुज़ुर्गों को साथ रखो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #firesafety #hindikahaniya #2danimation"),
    tags=["building fire story", "raat ki kahani", "hindi animated story", "fire safety hindi", "lift ya seedhi",
          "aag lage to kya kare", "apartment fire", "thriller story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(FIRE)


# --------------------------------------------------------------------------- RK-03  highway loot trap (storyboard: storyboards/rk03_highway_pe_madad.md)
def car_glare(**kw):
    layers = car(**kw)
    layers.insert(1, ("prop", "glare", 960, 300, 1.0, {}))
    return layers


HIGHWAY = dict(slug="rk03_highway_pe_madad", thumb=dict(scene=1, zoom=1.2, focus=(0.55, 0.6), face=("papa", "shock", 1660, 600, 1.0),
                                                         text=[("RUKOGE", "white", 150), ("YA NAHI?", YEL, 180)]),
               scenes=[
    dict(kind="story", layers=car("happy", "happy", "happy", "sad", gopts={"pose": "clasp"}), cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("RAAT 1:10 · NH-48", "white", "#111", 0)],
         title=[("RAAT 1:10", "white", 110), ("HIGHWAY PE KOI MADAD MAANG RAHA HAI...", YEL, 76)],
         lines=[("mummy", "Mummy", "शादी में बहुत देर हो गई... गुड़िया तो सो ही गई।", ["Shaadi mein bahut DER ho gayi...", "...Gudiya to so hi gayi."],
                 "tired happy mother, soft"),
                ("papa", "Papa", "बस दो घंटे और। हाईवे बिलकुल ख़ाली है।", ["Bas do GHANTE aur.", "Highway bilkul KHAALI hai."], "relaxed father driving")]),
    dict(kind="story", layers=[("bg", "highway-dark"),
                               ("prop", "car", 1300, 900, 0.75, {"lights": False, "hazard": True, "colour": "#cfcfcf"}),
                               ("actor", "aurat", 900, 640, 0.5, "worried", (-1, 0.2), {"pose": "stop"}),
                               ("prop", "torch", 995, 640, 0.5, {"aim": -1}),
                               ("prop", "car", -300, 920, 0.9, {"moving": True, "move": (620, 0, 0.0, 0.8)})],
         cam=(1.0, 1.05, 0.55, 0.6), chips=[("AAGE KOI HAATH HILA RAHA HAI", YEL, "#111", 0)],
         lines=[("aurat", "Aurat", "भैया रुकिए! मेरी बच्ची की तबियत ख़राब है!", ["Bhaiya RUKIYE!", "Meri BACHCHI ki tabiyat kharab hai!"],
                 "desperate woman shouting on a dark highway, crying")]),
    dict(kind="story", layers=[("bg", "highway-dark:blur"), ("actor", "aurat", 960, 560, 1.45, "sad", (-1, 0.2), {"pose": "pray", "tear": True})],
         cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("aurat", "Aurat", "गाड़ी बंद हो गई... कोई नहीं रुक रहा... प्लीज़!", ["Gaadi BAND ho gayi...", "...koi nahi ruk raha... PLEASE!"],
                 "woman sobbing, pleading")]),
    dict(kind="story", layers=car("worried", "worried", "worried", "sad", bopts={"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("papa", "Papa", "अकेली औरत है... बच्ची बीमार है, रुकना चाहिए।", ["Akeli aurat hai...", "...bachchi bimaar hai, RUKNA chahiye."],
                 "kind-hearted father slowing down"),
                ("mummy", "Mummy", "इतनी रात को सुनसान हाईवे पर?", ["Itni raat ko SUNSAAN highway pe?"], "uneasy wife"),
                ("beta", "Rahul", "पापा, न्यूज़ में पढ़ा था... इसी हाईवे पर ऐसे लूट होती है।", ["Papa, NEWS mein padha tha...", "...isi highway pe aise LOOT hoti hai."],
                 "teenager reading his phone, worried")]),
    dict(kind="choice", hold=2.8, a=("GAADI ROKO", "madad karo"), b=("MAT RUKO", "112 bulao"),
         lines=[("papa", "Papa", "अगर सच में बच्ची बीमार हुई तो?", ["Agar SACH mein bachchi bimaar hui to?"], "torn father"),
                ("narr", "", "आप क्या करते? गाड़ी रोकते... या बिना रुके एक सौ बारह बुलाते?",
                 ["Aap kya karte?", "Gaadi ROKTE... ya bina ruke 112 bulaate?"], "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "highway-dark"),
                               ("actor", "ajnabi", 300, 640, 0.55, "worried", (1, 0.2), {"pose": "clasp"}), ("prop", "stick", 330, 840, 0.9, {}),
                               ("actor", "ajnabi", 620, 660, 0.55, "happy", (1, 0.2), {"pose": "point"}),
                               ("fg", "bushes")],
         tint=(5, 10, 20, 0.12), cam=(1.08, 1.16, 0.3, 0.68), chips=[("JHAADIYON MEIN...", RED, "white", 0)],
         lines=[("ajnabi", "Kallu", "गाड़ी धीमी हो रही है... तैयार रहो।", ["Gaadi DHEEMI ho rahi hai...", "...taiyaar raho."],
                 "criminal whispering, menacing and low")]),
    dict(kind="story", layers=car("shock", "shock", "shock", "shock", gopts={"pose": "point"}), red=True, cam=(1.04, 1.1, 0.5, 0.5),
         shake=(6, 1.0), chips=[("GUDIYA NE DEKH LIYA", RED, "white", 0)],
         lines=[("beti", "Gudiya", "पापा! झाड़ी में कोई है! डंडे लेकर!", ["Papa! JHAADI mein koi hai!", "DANDE lekar!"], "little girl screaming, pointing"),
                ("papa", "Papa", "सब दरवाज़े लॉक करो! खिड़की मत खोलना!", ["Sab DARWAZE lock karo!", "KHIDKI mat kholna!"], "father shouting, speeding up")]),
    dict(kind="story", layers=close("beta", "worried", opts={"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5), chips=[("112", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "हैलो, एक सौ बारह? एन एच अड़तालीस, किलोमीटर एक सौ बारह के पास... एक औरत मदद माँग रही है, पीछे आदमी छुपे हैं।",
                 ["Hello 112? NH-48, KILOMETER 112 ke paas...", "...ek aurat madad maang rahi hai, peeche AADMI chhupe hain."],
                 "teenager on the phone, fast, clear, breathless")]),
    dict(kind="story", layers=[("bg", "highway-dark"),
                               ("prop", "car", 1300, 900, 0.75, {"lights": False, "hazard": True, "colour": "#cfcfcf"}),
                               ("actor", "aurat", 900, 640, 0.5, "pain", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "ajnabi", 420, 640, 0.5, "shock", (1, 0.2), {"pose": "open", "move": (120, 0, 0.3, 0.7), "walk": True}),
                               ("prop", "car", 100, 920, 0.9, {"moving": True, "move": (1900, 0, 0.0, 0.7)})],
         cam=(1.0, 1.03, 0.5, 0.6), shake=(5, 1.5), chips=[("PAPA NE GAADI NAHI ROKI", YEL, "#111", 0)],
         lines=[("ajnabi", "Kallu", "अरे! निकल गए!", ["Arre! NIKAL gaye!"], "criminal shouting angrily")]),
    dict(kind="story", layers=car_glare(papa="worried", mummy="shock", beta="worried", beti="sad"), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("PEECHE SE BIKE...", RED, "white", 0)],
         lines=[("mummy", "Mummy", "पीछे कोई बाइक आ रही है... कब से!", ["Peeche koi BIKE aa rahi hai...", "...kab se!"], "frightened wife, looking back"),
                ("papa", "Papa", "साइड में रोककर देखता हूँ कौन है...", ["SIDE mein rok ke dekhta hoon kaun hai..."], "angry father"),
                ("beta", "Rahul", "नहीं पापा! आगे पुलिस चौकी है, वहीं तक चलो!", ["NAHI Papa!", "Aage POLICE CHOWKI hai, wahin tak chalo!"], "teenager, urgent")]),
    dict(kind="choice", hold=2.8, a=("SIDE MEIN ROKO", "dekho kaun hai"), b=("CHOWKI TAK CHALO", "roshni wali jagah"),
         lines=[("narr", "", "आप क्या करते? साइड में रोककर देखते... या रोशनी वाली जगह तक चलते?",
                 ["Aap kya karte?", "Side mein rok ke DEKHTE... ya ROSHNI wali jagah tak chalte?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "chowki"), ("prop", "barrier", 760, 820, 0.9, {"up": (0.0, 1.0)}),
                               ("actor", "police", 1080, 600, 0.52, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("prop", "car", -200, 940, 0.85, {"moving": True, "move": (560, 0, 0.0, 0.6)})],
         police=True, cam=(1.0, 1.04, 0.5, 0.55), chips=[("POLICE CHOWKI", YEL, "#111", 0)], fx=[("siren", 0.0, -8)],
         lines=[("police", "Inspector", "आइए आइए, एक सौ बारह से मैसेज आ गया था। आप रुके नहीं, बहुत अच्छा किया।",
                 ["Aaiye aaiye, 112 se MESSAGE aa gaya tha.", "Aap ruke NAHI, bahut achha kiya."], "calm reassuring police inspector")]),
    dict(kind="story", layers=[("bg", "chowki"),
                               ("actor", "papa", 300, 620, 0.5, "worried", (1, 0.2)), ("actor", "mummy", 430, 620, 0.5, "worried", (1, 0.2)),
                               ("actor", "beta", 560, 625, 0.48, "worried", (1, 0.2)), ("actor", "beti", 670, 680, 0.4, "sad", (1, 0.2)),
                               ("actor", "police", 900, 620, 0.52, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.04, 0.35, 0.55),
         lines=[("police", "Inspector", "ये गैंग तीन महीने से यही कर रहा है... औरत को आगे करते हैं, गाड़ी रुकते ही लूट।",
                 ["Ye gang TEEN MAHINE se yahi kar raha hai...", "...aurat ko aage karte hain, gaadi rukte hi LOOT."], "serious inspector"),
                ("caller", "Wireless", "सर, टीम पहुँच गई... तीन पकड़े गए।", ["Sir, team pahunch gayi... TEEN pakde gaye."],
                 "police radio voice, crackly and official")]),
    dict(kind="story", layers=[("bg", "chowki:blur"), ("actor", "papa", 680, 600, 1.15, "sad", (1, 0.3), {"pose": "open", "tear": True}),
                               ("actor", "beti", 1260, 700, 0.95, "happy", (-1, 0.3))], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("papa", "Papa", "मैं तो रुकने वाला था... आज गुड़िया की आँखों ने बचाया।", ["Main to RUKNE wala tha...", "...aaj Gudiya ki AANKHON ne bachaya."],
                 "father, emotional, holding his daughter"),
                ("beti", "Gudiya", "और भैया के फ़ोन ने!", ["Aur BHAIYA ke phone ne!"], "little girl, proud and happy")]),
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               ("actor", "papa", 300, 620, 0.5, "happy", (1, 0.2)), ("actor", "mummy", 430, 620, 0.5, "worried", (1, 0.2)),
                               ("actor", "beta", 560, 625, 0.48, "happy", (1, 0.2)), ("actor", "beti", 670, 680, 0.4, "happy", (1, 0.2)),
                               ("actor", "police", 900, 620, 0.52, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.35, 0.55), chips=[("SUBAH 5:30", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "और वो बच्ची?", ["Aur wo BACHCHI?"], "worried mother, quiet"),
                ("police", "Inspector", "कोई बच्ची नहीं थी, बहनजी। बस एक कहानी।", ["Koi bachchi NAHI thi, behenji.", "Bas ek KAHAANI."], "inspector, gentle"),
                ("papa", "Papa", "मदद ज़रूर करेंगे... पर सही तरीक़े से।", ["MADAD zaroor karenge...", "...par SAHI tareeke se."], "father, wiser, calm")]),
    dict(kind="steps", steps_title="RAAT KO HIGHWAY: YAAD RAKHO",
         steps=["SUNSAAN JAGAH GAADI MAT ROKO", "DARWAZE LOCK, KHIDKI BAND", "MADAD? 112 PE LOCATION BATAO",
                "KM PATTHAR / LANDMARK NOTE KARO", "PEECHHA HO TO CHOWKI TAK", "LIVE LOCATION SHARE KARO"],
         lines=[("narr", "", "रात को सुनसान जगह पर किसी के हाथ दिखाने पर गाड़ी मत रोको। दरवाज़े लॉक और खिड़की बंद रखो। मदद करनी है तो एक सौ बारह पर कॉल करके सही जगह बताओ। सड़क का नंबर और किलोमीटर का पत्थर देखो। कोई पीछा करे तो रोको मत, रोशनी वाली जगह या पुलिस चौकी तक चलो। और घर वालों को अपनी लाइव लोकेशन भेजो।",
                 ["Sunsaan jagah gaadi mat ROKO.", "DARWAZE lock, khidki band.", "Madad karni hai? 112 pe LOCATION batao.",
                  "Sadak ka number aur KM PATTHAR dekho.", "Peechha ho to CHOWKI tak chalo.", "Ghar walon ko LIVE LOCATION bhejo."], None)]),
    dict(kind="outro", layers=[("bg", "chowki-dawn"),
                               ("actor", "papa", 300, 620, 0.5, "happy", (1, 0.2), {"pose": "open"}), ("actor", "mummy", 430, 620, 0.5, "happy", (1, 0.2)),
                               ("actor", "beta", 560, 625, 0.48, "happy", (1, 0.2), {"pose": "stop"}), ("actor", "beti", 670, 680, 0.4, "happy", (1, 0.2)),
                               ("actor", "police", 900, 620, 0.52, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.35, 0.55), outro_title=[("AAP RUKTE?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस रात रुकते या नहीं? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us raat RUKTE ya nahi?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Raat 1:10, Highway Pe Aurat Madad Maang Rahi Hai: Rukoge Ya Nahi? 😨🚗 | Raat Ki Kahaani",
    description=("शादी से लौटते हुए रात 1:10, सुनसान NH-48 पर एक औरत टॉर्च हिलाकर रोक रही है — 'मेरी बच्ची बीमार है!' "
                 "पापा का दिल कहता है रुको… पर झाड़ियों में कोई और भी छुपा है। आप क्या करते?\n\n"
                 "✅ रात को हाईवे पर याद रखो:\n"
                 "1. सुनसान जगह पर किसी के हाथ दिखाने पर गाड़ी मत रोको\n"
                 "2. दरवाज़े लॉक, खिड़कियाँ बंद रखो\n"
                 "3. मदद करनी है तो 112 पर कॉल करके सही जगह बताओ — पुलिस पहुँचेगी\n"
                 "4. सड़क का नंबर और किलोमीटर का पत्थर / लैंडमार्क नोट करो\n"
                 "5. कोई पीछा करे तो रुको मत — रोशनी वाली जगह, पेट्रोल पंप या पुलिस चौकी तक चलो\n"
                 "6. घर वालों को लाइव लोकेशन भेजो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #highwaysafety #hindikahaniya #2danimation"),
    tags=["highway loot story", "raat ki kahani", "hindi animated story", "highway safety hindi", "raat ko gaadi mat roko",
          "112 emergency", "thriller story hindi", "suspense story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(HIGHWAY)


# --------------------------------------------------------------------------- RK-04  fake "bijli wala" at midnight (storyboard: storyboards/rk04_darwaze_pe_dastak.md)
def sofa(mummy="worried", beta="worried", beti="worried", mopts=None, bopts=None, gopts=None):
    return [("bg", "flat-midnight"),
            ("actor", "mummy", 420, 590, 0.62, mummy, (1, 0.2), mopts or {}),
            ("actor", "beta", 680, 600, 0.6, beta, (1, 0.2), bopts or {}),
            ("actor", "beti", 900, 660, 0.48, beti, (1, 0.2), gopts or {})]


PEEP = (960, 540, 420)
DOOR = dict(kind="story", tint=NIGHT, cam=(1.25, 1.3, 0.8, 0.45))

DASTAK = dict(slug="rk04_darwaze_pe_dastak", thumb=dict(scene=4, face=("mummy", "shock", 1660, 600, 1.0),
                                                        text=[("DARWAZA", "white", 150), ("KHOLOGE?", YEL, 180)]),
              scenes=[
    dict(kind="story", layers=sofa("happy", "happy", "sad", bopts={"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.05, 0.4, 0.5),
         chips=[("RAAT 12:20 · FLAT 504", "white", "#111", 0)],
         title=[("RAAT 12:20", "white", 110), ("DARWAZE PE KOI HAI...", RED, 100)],
         lines=[("beti", "Gudiya", "मम्मी, पापा कब आएँगे?", ["Mummy, Papa KAB aayenge?"], "sleepy little girl"),
                ("mummy", "Mummy", "सुबह बेटा। आज पापा की नाइट शिफ़्ट है।", ["SUBAH, beta.", "Aaj Papa ki NIGHT SHIFT hai."], "gentle mother"),
                ("beta", "Rahul", "मैंने इंस्टा पे डाल दिया... पापा बाहर, घर पे हम तीन, मूवी नाइट!",
                 ["Maine INSTA pe daal diya...", "...'Papa bahar, ghar pe hum TEEN, movie night!'"], "cheerful teenager typing on phone")]),
    dict(DOOR, layers=sofa("shock", "shock", "shock"), shake=(9, None), chips=[("DHAK DHAK DHAK", RED, "white", 0)], fx=[("knock", 0.0), ("knock", 1.4)],
         lines=[("nakli", "Bijli wala", "बिजली विभाग से हैं! मीटर में शॉर्ट सर्किट है, अभी चेक करना पड़ेगा!",
                 ["BIJLI VIBHAAG se hain!", "Meter mein SHORT CIRCUIT hai, abhi check karna padega!"],
                 "man shouting through a closed door, urgent and official-sounding")]),
    dict(kind="story", layers=sofa("worried", "worried", "worried", mopts={"pose": "clasp"}), tint=NIGHT, cam=(1.0, 1.06, 0.4, 0.5),
         lines=[("mummy", "Mummy", "इतनी रात को बिजली वाले?", ["Itni RAAT ko bijli wale?"], "suspicious mother, quiet"),
                ("beta", "Rahul", "मम्मी, शॉर्ट सर्किट से आग भी लग सकती है...", ["Mummy, short circuit se AAG bhi lag sakti hai..."],
                 "worried teenager")]),
    dict(kind="choice", hold=2.8, a=("DARWAZA KHOLO", "bijli check hone do"), b=("PEHLE DEKHO", "poochho, phone karo"),
         lines=[("narr", "", "आप क्या करते? दरवाज़ा खोलते... या पहले देखते और पूछते?",
                 ["Aap kya karte?", "Darwaza KHOLTE... ya pehle DEKHTE aur poochhte?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "corridor5"), ("actor", "nakli", 960, 600, 1.1, "happy", (-1, 0.2), {"pose": "open"})],
         iris=PEEP, tint=(10, 20, 40, 0.15), cam=(1.0, 1.04, 0.5, 0.5), chips=[("DARWAZE KI JAALI SE", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "एक अंकल हैं... नीली शर्ट में। मुस्कुरा रहे हैं।", ["Ek UNCLE hain... neeli shirt mein.", "MUSKURA rahe hain."],
                 "little girl whispering, peeking through the door hole")]),
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "nakli", 1480, 640, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "ajnabi", 1060, 640, 0.6, "worried", (1, 0.2), {"pose": "clasp", "move": (180, 0, 0.0, 0.6), "walk": True})],
         tint=(10, 20, 40, 0.2), cam=(1.04, 1.12, 0.7, 0.55), chips=[("DARWAZE KE BAGAL MEIN...", RED, "white", 0)],
         lines=[("ajnabi", "Kallu", "दरवाज़ा खुले, सीधा अंदर।", ["Darwaza KHULE...", "...seedha ANDAR."], "criminal whispering, menacing and low")]),
    dict(DOOR, layers=sofa("worried", "worried", "worried", gopts={"pose": "clutch"}), shake=(6, None), fx=[("knock", 0.0)],
         lines=[("nakli", "Bijli wala", "मैडम, सुरेश जी ने ही भेजा है। उनका फ़ोन नहीं लग रहा।",
                 ["Madam, SURESH JI ne hi bheja hai.", "Unka phone nahi lag raha."], "man behind a door, sweet, persuasive")]),
    dict(kind="story", layers=sofa("shock", "shock", "worried", bopts={"pose": "cheeks"}), tint=NIGHT, red=True, cam=(1.02, 1.1, 0.4, 0.5),
         lines=[("beta", "Rahul", "मम्मी... पापा का नाम तो मैंने ही इंस्टा पे...", ["Mummy... Papa ka NAAM to maine hi INSTA pe..."],
                 "teenager realising his mistake, scared"),
                ("mummy", "Mummy", "पापा को फ़ोन लगाओ! अभी!", ["PAPA ko phone lagao!", "ABHI!"], "mother whispering urgently")]),
    dict(kind="story", layers=close("papa", "shock", "office-night", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("PAPA · OFFICE", "white", "#111", 0)],
         lines=[("papa", "Papa", "मैंने किसी को नहीं भेजा! दरवाज़ा मत खोलना। गार्ड को बुलाओ!",
                 ["Maine KISI ko nahi bheja!", "Darwaza MAT kholna. GUARD ko bulao!"], "father on the phone, alarmed, firm")]),
    dict(kind="choice", hold=2.8, a=("CHAIN LAGA KE KHOLO", "thoda sa"), b=("BILKUL MAT KHOLO", "guard + 112"),
         lines=[("nakli", "Bijli wala", "बस दो मिनट मैडम, चेन लगाकर ही खोल लीजिए।", ["Bas DO MINUTE madam...", "...CHAIN laga ke hi khol lijiye."],
                 "man behind a door, sugary and impatient"),
                ("narr", "", "आप क्या करते? चेन लगाकर थोड़ा खोलते... या बिलकुल नहीं?",
                 ["Aap kya karte?", "CHAIN laga ke thoda kholte... ya BILKUL nahi?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=sofa("worried", "worried", "sad", mopts={"pose": "phone"}, bopts={"pose": "phone"}, gopts={"pose": "clasp"}),
         tint=NIGHT, cam=(1.0, 1.06, 0.4, 0.5), chips=[("GUARD + 112", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "बहादुर काका, पाँच सौ चार के बाहर दो आदमी हैं... जल्दी आइए!",
                 ["Bahadur kaka, 504 ke BAHAR do aadmi hain...", "...jaldi aaiye!"], "mother on the phone, whispering, urgent"),
                ("beta", "Rahul", "हैलो, एक सौ बारह? सेक्टर नौ, टावर बी, फ़्लैट पाँच सौ चार। दो आदमी दरवाज़ा खुलवा रहे हैं।",
                 ["Hello 112? SECTOR 9, TOWER B, FLAT 504.", "Do aadmi darwaza KHULWA rahe hain."], "teenager on the phone, fast and clear")]),
    dict(kind="story", layers=[("bg", "corridor5"), ("actor", "ajnabi", 960, 600, 1.15, "pain", (-1, 0.2), {"pose": "reach"})],
         iris=PEEP, tint=(30, 0, 0, 0.18), shake=(7, None), cam=(1.0, 1.1, 0.5, 0.5), fx=[("knock", 0.0, 3), ("knock", 1.0, 3)],
         lines=[("ajnabi", "Kallu", "खोलो! वरना तोड़ देंगे!", ["KHOLO!", "Varna TOD denge!"], "criminal shouting angrily at a door")]),
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "kaka", 500, 640, 0.6, "shock", (1, 0.2), {"pose": "point", "move": (160, 0, 0.0, 0.4), "walk": True}),
                               ("prop", "torch", 610, 640, 0.6, {"aim": 1}),
                               ("actor", "nakli", 1480, 640, 0.6, "shock", (-1, 0.2), {"pose": "open", "move": (-260, 0, 0.3, 0.9), "walk": True}),
                               ("actor", "ajnabi", 1600, 640, 0.6, "shock", (-1, 0.2), {"pose": "open", "move": (-300, 0, 0.3, 0.9), "walk": True})],
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("LIFT KHULI · GUARD AAYA", YEL, "#111", 0)],
         lines=[("kaka", "Bahadur kaka", "कौन हो तुम? रुको वहीं!", ["KAUN ho tum?", "RUKO wahin!"], "old guard shouting bravely")]),
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "kaka", 600, 640, 0.6, "happy", (1, 0.2)),
                               ("actor", "police", 860, 640, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1500, 650, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 1660, 720, 0.46, "sad", (-1, 0.2))],
         police=True, cam=(1.0, 1.04, 0.5, 0.55),
         lines=[("police", "Inspector", "दोनों नीचे गेट पर पकड़े गए। इसी तरह तीन घर लूटे थे इन्होंने।",
                 ["Dono neeche GATE pe pakde gaye.", "Isi tarah TEEN ghar loote the inhone."], "calm police inspector"),
                ("police", "Inspector", "सोशल मीडिया से पता करते हैं कि घर में कौन अकेला है।",
                 ["SOCIAL MEDIA se pata karte hain...", "...ki ghar mein kaun AKELA hai."], "inspector, serious")]),
    dict(kind="story", layers=[("bg", "flat-midnight:blur"),
                               ("actor", "papa", 640, 600, 1.1, "sad", (1, 0.3), {"pose": "open"}),
                               ("actor", "beta", 1240, 620, 1.05, "sad", (-1, 0.3), {"pose": "phone", "tear": True})],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SUBAH 6:00 · PAPA GHAR AAYE", "white", "#111", 0)],
         lines=[("beta", "Rahul", "सॉरी पापा... पोस्ट डिलीट कर दी।", ["SORRY Papa...", "...post DELETE kar di."], "ashamed teenager, crying softly"),
                ("papa", "Papa", "घर की बातें, घर में बेटा। और तुम्हारी मम्मी ने आज सही किया।",
                 ["Ghar ki baatein, GHAR mein, beta.", "Aur tumhari Mummy ne aaj SAHI kiya."], "father hugging his son, warm")]),
    dict(kind="steps", steps_title="RAAT KO DASTAK: YAAD RAKHO",
         steps=["RAAT KO ANJAAN KE LIYE DARWAZA NAHI", "PEHLE JAALI / CAMERA SE DEKHO", "COMPANY / SOCIETY KO PHONE KARKE POOCHHO",
                "CHAIN PE BHAROSA MAT KARO", "GUARD + 112 · PURA PATA BATAO", "'GHAR PE AKELE' ONLINE MAT LIKHO"],
         lines=[("narr", "", "रात को किसी अनजान के लिए दरवाज़ा मत खोलो, चाहे वो बिजली वाला, कूरियर या पुलिस बताए। पहले दरवाज़े की जाली या कैमरे से देखो। कंपनी या सोसाइटी ऑफ़िस को ख़ुद फ़ोन करके पूछो। चेन लगाकर भी मत खोलो, चेन तोड़ी जा सकती है। गार्ड को और एक सौ बारह पर पूरा पता बताओ। और सोशल मीडिया पर कभी मत लिखो कि घर पर कौन अकेला है।",
                 ["Raat ko ANJAAN ke liye darwaza mat kholo.", "Pehle JAALI ya camera se dekho.", "Company ya society ko KHUD phone karo.",
                  "CHAIN laga ke bhi mat kholo.", "Guard aur 112 ko PURA pata batao.", "'Ghar pe AKELE' online kabhi mat likho."], None)]),
    dict(kind="outro", layers=[("bg", "flat-midnight"),
                               ("actor", "papa", 360, 590, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 560, 590, 0.62, "happy", (1, 0.2)),
                               ("actor", "beta", 760, 600, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 940, 660, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.4, 0.55), outro_title=[("AAP KHOLTE?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस रात दरवाज़ा खोलते या नहीं? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us raat darwaza KHOLTE ya nahi?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Raat 12:20, Darwaze Pe 'Bijli Wala': Khologe Ya Nahi? 😱🚪 | Raat Ki Kahaani",
    description=("रात 12:20, पापा नाइट शिफ़्ट पर हैं। दरवाज़े पर ज़ोर-ज़ोर से दस्तक — 'बिजली विभाग से हैं, शॉर्ट सर्किट है!' "
                 "जाली से एक मुस्कुराता आदमी दिखता है… पर दरवाज़े के बगल में कोई और भी छुपा है। और उन्हें पापा का नाम कैसे पता? आप क्या करते?\n\n"
                 "✅ रात को कोई दरवाज़ा खटखटाए तो:\n"
                 "1. अनजान के लिए दरवाज़ा मत खोलो — चाहे वो बिजली वाला, कूरियर या पुलिस बताए\n"
                 "2. पहले जाली (पीपहोल) या कैमरे से देखो\n"
                 "3. कंपनी / सोसाइटी ऑफ़िस को ख़ुद फ़ोन करके पूछो\n"
                 "4. चेन लगाकर भी मत खोलो — चेन तोड़ी जा सकती है\n"
                 "5. गार्ड को बुलाओ और 112 पर पूरा पता बताओ\n"
                 "6. सोशल मीडिया पर कभी मत लिखो कि घर पर कौन अकेला है\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #homesafety #hindikahaniya #2danimation"),
    tags=["darwaze pe dastak story", "raat ki kahani", "hindi animated story", "home safety hindi", "fake electrician scam",
          "ghar mein akele", "horror story hindi", "suspense story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(DASTAK)


# --------------------------------------------------------------------------- RK-05  friend drowning in the river (storyboard: storyboards/rk05_nadi_mein_dost.md)
def ghat(bg="river-dusk", rahul="worried", sunny="worried", ropts=None, sopts=None, extra=()):
    return [("bg", bg),
            ("actor", "beta", 360, 560, 0.55, rahul, (1, 0.2), ropts or {}),
            ("actor", "sunny", 560, 580, 0.55, sunny, (1, 0.2), sopts or {}), *extra]


def monu_in_water(x=1340, mood="shock", level=690, opts=None):
    return [("actor", "dost", x, 640, 0.5, mood, (-1, 0.2), {"pose": "reach", "rot": 8, **(opts or {})}),
            ("water", level, level, (900, 1920), 245)]


NADI = dict(slug="rk05_nadi_mein_dost", thumb=dict(scene=3, face=("beta", "shock", 1660, 600, 1.0),
                                                   text=[("KOOD KE", "white", 150), ("BACHAOGE?", YEL, 170)]),
            scenes=[
    dict(kind="story", layers=[("bg", "river-dusk"),
                               ("actor", "beta", 360, 560, 0.55, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "sunny", 560, 580, 0.55, "happy", (1, 0.2)),
                               ("actor", "dost", 760, 600, 0.55, "happy", (1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.05, 0.35, 0.55), chips=[("SHAAM 6:00 · TUITION BUNK", "white", "#111", 0)],
         title=[("SHAAM 6:00", "white", 110), ("DOSTON KE SAATH NADI PE...", YEL, 90)],
         lines=[("dost", "Monu", "ट्यूशन गया तेल लेने! चलो नहाते हैं!", ["Tuition gaya TEL lene!", "Chalo NAHATE hain!"], "loud careless teenage boy, laughing"),
                ("beta", "Rahul", "बोर्ड पे लिखा है ख़तरा, गहरा पानी।", ["Board pe likha hai KHATRA...", "...GEHRA paani."], "cautious teenager"),
                ("sunny", "Sunny", "अरे किनारे किनारे, बस थोड़ा सा।", ["Arre KINARE-kinare...", "...bas thoda sa."], "easy-going teenager")]),
    dict(kind="story", layers=ghat("river-dusk", "shock", "happy", extra=monu_in_water(1180, "happy", 700, {"move": (160, 10, 0.2, 1.0)})),
         cam=(1.0, 1.04, 0.55, 0.6), chips=[("NEECHE BAHAAV TEZ HAI", RED, "white", 1.5)], fx=[("splash", 0.6)],
         lines=[("dost", "Monu", "देखो, कुछ नहीं होता... अरे... पैर नहीं लग रहा!", ["Dekho, kuchh NAHI hota...", "...arre... PAIR nahi lag raha!"],
                 "teenage boy in water, laughing then suddenly panicking")]),
    dict(kind="story", layers=[("bg", "river-dusk"), *monu_in_water(1000, "shock", 660)], cam=(1.25, 1.35, 0.52, 0.62), shake=(4, None),
         lines=[("dost", "Monu", "राहुल! बचाओ!", ["RAHUL!", "BACHAO!"], "drowning boy gasping and shouting, water in mouth")]),
    dict(kind="story", layers=[("bg", "river-dusk:blur"),
                               ("actor", "sunny", 700, 600, 1.1, "shock", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beta", 1250, 600, 1.1, "shock", (-1, 0.2), {"pose": "reach"})],
         red=True, cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("sunny", "Sunny", "मैं कूद रहा हूँ!", ["Main KOOD raha hoon!"], "panicking teenager pulling off shoes"),
                ("beta", "Rahul", "रुक! तुझे तैरना आता है?", ["RUK!", "Tujhe TAIRNA aata hai?"], "teenager shouting, grabbing his friend")]),
    dict(kind="choice", hold=2.8, a=("KOOD KE BACHAO", "dost hai, jaldi!"), b=("KINARE SE PHENKO", "bottle, rassi, danda"),
         lines=[("narr", "", "आप क्या करते? कूदकर बचाते... या किनारे से कुछ फेंकते?",
                 ["Aap kya karte?", "KOOD ke bachaate... ya kinare se kuchh PHENKTE?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=[("bg", "river-dusk"),
                               ("actor", "beta", 560, 580, 0.6, "worried", (1, 0.2), {"pose": "point"}),
                               ("prop", "bottle", 640, 520, 0.8, {"move": (560, 120, 0.4, 0.9)}),
                               ("actor", "sunny", 360, 580, 0.58, "shock", (1, 0.2), {"pose": "cheeks"}),
                               *monu_in_water(1320, "shock", 690)],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("KHAALI BOTTLE TAIRTI HAI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "कूद मत! दोनों डूब जाओगे। बोतल ख़ाली कर, ढक्कन बंद!",
                 ["Kood MAT! Dono DOOB jaoge.", "Bottle KHAALI kar, dhakkan BAND!"], "teenager shouting, quick thinking")]),
    dict(kind="story", layers=[("bg", "river-dusk"), ("prop", "bottle", 1180, 640, 0.8, {}), *monu_in_water(1240, "worried", 680)],
         cam=(1.2, 1.25, 0.6, 0.6),
         lines=[("beta", "Rahul", "मोनू, बोतल पकड़! हाथ पैर मत मार, पीठ के बल लेट जा!",
                 ["Monu, bottle PAKAD!", "Haath-pair mat maar, PEETH ke bal let!"], "teenager shouting from the bank, clear and firm")]),
    dict(kind="story", layers=ghat("river-dusk", "worried", "shock", sopts={"pose": "stop"},
                                   extra=[("actor", "kaka", -120, 580, 0.6, "shock", (1, 0.2), {"pose": "point", "move": (300, 0, 0.0, 0.5), "walk": True}),
                                          *monu_in_water(1320, "worried", 690)]),
         cam=(1.0, 1.04, 0.4, 0.6), chips=[("SHOR MACHAO · MADAD BULAO", YEL, "#111", 0)],
         lines=[("sunny", "Sunny", "मदद! कोई है? बचाओ!", ["MADAD! Koi hai?", "BACHAO!"], "teenager screaming for help"),
                ("kaka", "Ramdeen kaka", "हटो! रस्सी पकड़ो, किनारे पे ही रहना!", ["Hato! RASSI pakdo...", "...KINARE pe hi rehna!"],
                 "old fisherman running, commanding")]),
    dict(kind="story", layers=[("bg", "river-dusk"),
                               ("actor", "kaka", 420, 570, 0.6, "worried", (1, 0.2), {"pose": "reach"}),
                               ("actor", "beta", 580, 580, 0.58, "worried", (1, 0.2), {"pose": "reach"}),
                               ("actor", "sunny", 260, 580, 0.56, "worried", (1, 0.2), {"pose": "reach"}),
                               ("prop", "rope", 470, 560, 1.0, {"x1": 1240, "y1": 610}),
                               *monu_in_water(1240, "worried", 690, {"move": (-300, 0, 0.2, 1.0)})],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("PAHUNCHO, PHENKO · KOODO MAT", YEL, "#111", 0)],
         lines=[("kaka", "Ramdeen kaka", "खींचो... धीरे... पानी में मत उतरना!", ["KHEENCHO... dheere...", "...paani mein mat UTARNA!"], "fisherman pulling a rope, strained")]),
    dict(kind="story", layers=[("bg", "river-dusk"),
                               ("actor", "dost", 600, 820, 0.55, "sad", (1, 0.2), {"rot": 90, "still": True}),
                               ("actor", "kaka", 860, 600, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "sunny", 320, 600, 0.56, "shock", (1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 1060, 610, 0.58, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.05, 0.4, 0.6), red=True,
         lines=[("sunny", "Sunny", "ये बोल क्यों नहीं रहा!", ["Ye BOL kyon nahi raha!"], "teenager crying in panic"),
                ("kaka", "Ramdeen kaka", "उल्टा लटकाओ! पेट दबाओ, पानी निकलेगा!", ["ULTA latkao!", "Pet dabao, PAANI niklega!"], "old man, urgent, sure of himself")]),
    dict(kind="choice", hold=2.8, a=("ULTA LATKAO", "pet dabao"), b=("SAANS DEKHO", "karwat pe litao, 108"),
         lines=[("narr", "", "आप क्या करते? उल्टा लटकाते... या पहले साँस देखते?",
                 ["Aap kya karte?", "ULTA latkaate... ya pehle SAANS dekhte?"],
                 "suspenseful storyteller asking the audience directly, slow and tense")]),
    dict(kind="story", layers=close("beta", "worried", "river-dusk:blur", {"pose": "stop"}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("SAANS CHAL RAHI HAI?", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं काका! स्कूल में सिखाया था, पहले साँस देखो... चल रही है! करवट पे लिटाओ।",
                 ["Nahi kaka! School mein sikhaya tha, pehle SAANS dekho...", "...chal rahi hai! KARWAT pe litao."], "teenager firm and calm, kneeling"),
                ("sunny", "Sunny", "एक सौ आठ लगा दिया! एम्बुलेंस आ रही है!", ["108 laga diya!", "AMBULANCE aa rahi hai!"], "teenager on the phone, breathless")]),
    dict(kind="story", layers=[("bg", "river-dusk"),
                               ("actor", "dost", 640, 820, 0.55, "pain", (1, 0.2), {"rot": 70}),
                               ("actor", "beta", 900, 610, 0.58, "sad", (-1, 0.2), {"pose": "clasp", "tear": True}),
                               ("actor", "kaka", 380, 600, 0.6, "worried", (1, 0.2), {"pose": "pray"})],
         cam=(1.0, 1.06, 0.45, 0.6), chips=[("KARWAT PE · GARAM RAKHO", YEL, "#111", 0)],
         lines=[("dost", "Monu", "राहुल... सॉरी यार।", ["Rahul...", "...SORRY yaar."], "weak boy coughing water, faint voice"),
                ("beta", "Rahul", "चुप। बस साँस ले।", ["Chup.", "Bas SAANS le."], "teenager crying with relief")]),
    dict(kind="story", layers=[("bg", "river-evening"),
                               ("actor", "aurat", 520, 600, 0.6, "sad", (1, 0.2), {"pose": "clutch", "tear": True}),
                               ("actor", "dost", 680, 620, 0.55, "sad", (-1, 0.2)),
                               ("actor", "papa", 960, 590, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 1120, 600, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 820, 620, 0.56, "sad", (1, 0.2))],
         cam=(1.0, 1.04, 0.45, 0.6), chips=[("SHAAM 7:10", "white", "#111", 0)],
         lines=[("aurat", "Monu ki Mummy", "मेरा बच्चा... आज तुम ना होते तो...", ["Mera BACHCHA...", "...aaj tum na hote to..."], "mother crying, hugging her son"),
                ("papa", "Papa", "ट्यूशन बंक किया, नदी में उतरे, ग़लत किया। पर आज तुमने दिमाग़ से काम लिया।",
                 ["Tuition bunk kiya, nadi mein utre, GALAT kiya.", "Par aaj tumne DIMAAG se kaam liya."], "father, stern then proud")]),
    dict(kind="story", layers=[("bg", "river-evening"),
                               ("actor", "kaka", 420, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 640, 610, 0.56, "happy", (1, 0.2)),
                               ("actor", "beta", 820, 610, 0.56, "happy", (-1, 0.2)),
                               ("actor", "dost", 1000, 620, 0.55, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.4, 0.6),
         lines=[("kaka", "Ramdeen kaka", "मैं भी ग़लत था बेटा। पहले साँस, उल्टा लटकाना नहीं।", ["Main bhi GALAT tha beta.", "Pehle SAANS, ulta latkana nahi."],
                 "old fisherman, humble, smiling"),
                ("beta", "Rahul", "और नदी में नहाना भी नहीं!", ["Aur nadi mein NAHANA bhi nahi!"], "teenager smiling"),
                ("dost", "Monu", "कभी नहीं!", ["KABHI nahi!"], "boy laughing weakly")]),
    dict(kind="steps", steps_title="DOOBTE KO KAISE BACHAYEIN",
         steps=["ANJAAN NADI / NAHAR MEIN MAT UTRO", "TAIRNA NAHI AATA? KOODO MAT", "LAMBI CHEEZ BADHAO: DANDA, RASSI",
                "TAIRNE WALI CHEEZ PHENKO: BOTTLE", "SHOR MACHAO · 108 / 112", "ULTA MAT LATKAO · SAANS DEKHO"],
         lines=[("narr", "", "अनजान नदी या नहर में मत उतरो, ऊपर से शांत पानी नीचे तेज़ बहता है। डूबते को बचाने के लिए कभी मत कूदो, जब तक तुम ट्रेंड न हो। किनारे से लंबी चीज़ बढ़ाओ, जैसे डंडा, रस्सी या दुपट्टा। या तैरने वाली चीज़ फेंको, जैसे बंद ख़ाली बोतल। शोर मचाओ और एक सौ आठ या एक सौ बारह पर कॉल करो। बाहर निकालने के बाद उल्टा मत लटकाओ, पेट मत दबाओ। साँस देखो। साँस न हो तो सी पी आर करो, साँस हो तो करवट पर लिटाकर गरम रखो।",
                 ["Anjaan nadi ya nahar mein mat UTRO.", "Tairna nahi aata? Bachane ke liye KOODO mat.", "LAMBI cheez badhao: danda, rassi, dupatta.",
                  "TAIRNE wali cheez phenko: band khaali bottle.", "SHOR machao, 108 ya 112 pe call karo.",
                  "ULTA mat latkao. SAANS dekho: nahi to CPR, hai to karwat."], None)]),
    dict(kind="outro", layers=[("bg", "river-evening"),
                               ("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 600, 610, 0.56, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "sunny", 760, 610, 0.56, "happy", (1, 0.2)),
                               ("actor", "dost", 920, 620, 0.55, "happy", (-1, 0.2)),
                               ("actor", "aurat", 1080, 600, 0.6, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.4, 0.6), outro_title=[("KOODTE YA PHENKTE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस शाम कूदते या फेंकते? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us shaam KOODTE ya PHENKTE?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Shaam 6 Baje, Dost Nadi Mein Doob Raha Hai: Kood Ke Bachaoge? 😢🌊 | Raat Ki Kahaani",
    description=("ट्यूशन बंक करके तीन दोस्त नदी किनारे… 'ख़तरा, गहरा पानी' का बोर्ड लगा है, फिर भी मोनू कूद जाता है। "
                 "बहाव उसे खींच ले जाता है। सनी कूदकर बचाना चाहता है… आप क्या करते?\n\n"
                 "✅ कोई डूब रहा हो तो:\n"
                 "1. अनजान नदी / नहर / तालाब में मत उतरो — ऊपर से शांत पानी नीचे तेज़ बहता है\n"
                 "2. तैरना और बचाना नहीं सीखा तो कूदो मत — दोनों डूब सकते हो\n"
                 "3. किनारे से लंबी चीज़ बढ़ाओ: डंडा, रस्सी, दुपट्टा\n"
                 "4. तैरने वाली चीज़ फेंको: बंद ख़ाली बोतल, कैन, ट्यूब\n"
                 "5. शोर मचाकर बड़ों को बुलाओ, 108 / 112 पर कॉल करो\n"
                 "6. बाहर निकालकर उल्टा मत लटकाओ, पेट मत दबाओ — साँस देखो; साँस न हो तो CPR, हो तो करवट पर लिटाकर गरम रखो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #watersafety #hindikahaniya #2danimation"),
    tags=["drowning rescue story", "raat ki kahani", "hindi animated story", "water safety hindi", "doobte ko kaise bachaye",
          "nadi mein mat nahao", "emotional story hindi", "friendship story hindi", "first aid hindi", "moral story hindi"]))

STORIES.append(NADI)


# --------------------------------------------------------------------------- RK-06  stuck in a lift (storyboard: storyboards/rk06_lift_mein_band.md)
def lift(bg="lift-dark", mummy="worried", beti="worried", verma="worried", mopts=None, gopts=None, vopts=None, dy=0):
    return [("bg", bg),
            ("actor", "mummy", 700, 600 + dy, 0.78, mummy, (1, 0.2), mopts or {}),
            ("actor", "beti", 960, 690 + dy, 0.6, beti, (1, 0.2), gopts or {}),
            ("actor", "kaka", 1230, 600 + dy, 0.78, verma, (-1, 0.2), vopts or {})]


ASK = "suspenseful storyteller asking the audience directly, slow and tense"

LIFT = dict(slug="rk06_lift_mein_band", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                   text=[("LIFT MEIN", "white", 150), ("BAND!", RED, 190)]),
            scenes=[
    dict(kind="story", layers=lift("lift-lit", "happy", "happy", "happy", gopts={"pose": "point"}), cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("RAAT 10:40 · TOWER B LIFT", "white", "#111", 0)],
         title=[("RAAT 10:40", "white", 110), ("LIFT BEECH MEIN ATAK GAYI...", RED, 90)],
         lines=[("beti", "Gudiya", "नौ नंबर मैं दबाऊँगी!", ["NAU number main dabaungi!"], "excited little girl"),
                ("kaka", "Verma ji", "आज बहुत ठंड है, जल्दी घर पहुँचें।", ["Aaj bahut THAND hai...", "...jaldi ghar pahunchein."], "old man, tired, warm")]),
    dict(kind="story", layers=lift("lift-dark", "shock", "shock", "shock", gopts={"pose": "cheeks"}), shake=(10, 1.0), cam=(1.04, 1.1, 0.5, 0.5),
         chips=[("LIFT RUK GAYI · 7 AUR 8 KE BEECH", RED, "white", 0)],
         lines=[("beti", "Gudiya", "मम्मी! अँधेरा!", ["MUMMY!", "ANDHERA!"], "little girl screaming, frightened"),
                ("mummy", "Mummy", "लाइट चली गई... लिफ़्ट रुक गई।", ["LIGHT chali gayi...", "...lift RUK gayi."], "mother, shaken, trying to stay calm")]),
    dict(kind="story", layers=close("kaka", "worried", "lift-dark:blur", {"pose": "stop"}), cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("kaka", "Verma ji", "दरवाज़ा खोलकर निकल जाते हैं। आधा फ़्लोर ही तो है।", ["Darwaza KHOL ke nikal jaate hain.", "AADHA floor hi to hai."],
                 "old man, impatient, pulling at the doors")]),
    dict(kind="choice", hold=2.8, a=("DARWAZA KHOLO", "aadha floor, kood jao"), b=("ALARM DABAO", "ruko, madad bulao"),
         lines=[("narr", "", "आप क्या करते? दरवाज़ा खोलकर कूदते... या अलार्म दबाकर रुकते?",
                 ["Aap kya karte?", "Darwaza khol ke KOODTE... ya ALARM daba ke rukte?"], ASK)]),
    dict(kind="story", layers=lift("lift-dark", "worried", "worried", "shock", mopts={"pose": "stop"}), cam=(1.0, 1.06, 0.6, 0.5),
         chips=[("PEELA ALARM BATAN", YEL, "#111", 1.5)], fx=[("alarm_bell", 1.5)],
         lines=[("mummy", "Mummy", "नहीं वर्मा जी! बीच में से गिरे तो सीधा नीचे। मैं अलार्म दबाती हूँ।",
                 ["NAHI Verma ji! Beech mein se gire to SEEDHA neeche.", "Main ALARM dabati hoon."], "mother firm, stopping the old man")]),
    dict(kind="story", layers=close("mummy", "worried", "lift-dark:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("NETWORK: 1 DANDA", RED, "white", 0)],
         lines=[("mummy", "Mummy", "राहुल, टावर बी की लिफ़्ट सात और आठ के बीच अटकी है। गार्ड को बोलो, और एक सौ बारह भी।",
                 ["Rahul, TOWER B ki lift 7 aur 8 ke BEECH atki hai.", "GUARD ko bolo, aur 112 bhi."], "mother on the phone, clear, controlled")]),
    dict(kind="story", layers=[("bg", "corridor7"), ("actor", "beta", 900, 640, 0.6, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.04, 0.4, 0.55), chips=[("7TH FLOOR · BAHAR", "white", "#111", 0)],
         lines=[("beta", "Rahul", "मम्मी, गार्ड काका ने लिफ़्ट कंपनी को फ़ोन किया। फ़ायर ब्रिगेड भी आ रही है!",
                 ["Mummy, guard kaka ne LIFT COMPANY ko phone kiya.", "FIRE BRIGADE bhi aa rahi hai!"], "teenager on the phone, breathless, reassuring")]),
    dict(kind="story", layers=lift("lift-dark", "worried", "sad", "pain", vopts={"pose": "clutch", "sweat": True}), cam=(1.02, 1.12, 0.62, 0.5),
         red=True,
         lines=[("kaka", "Verma ji", "साँस... साँस नहीं आ रही... हवा ख़त्म हो जाएगी!", ["SAANS... saans nahi aa rahi...", "...HAWA khatam ho jayegi!"],
                 "old man panicking, breathless, gasping")]),
    dict(kind="story", layers=lift("lift-dark", "shock", "happy", "pain", gopts={"pose": "open", "move": (0, -30, 0.2, 0.5)}), shake=(5, None),
         cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("beti", "Gudiya", "मैं कूदती हूँ, लिफ़्ट चल पड़ेगी!", ["Main KOODTI hoon...", "...lift CHAL padegi!"], "little girl, innocent, bouncing")]),
    dict(kind="choice", hold=2.8, a=("KOODO, HILAO", "shayad chal pade"), b=("NEECHE BAITHO", "dheere saans lo"),
         lines=[("narr", "", "आप क्या करते? कूदकर लिफ़्ट हिलाते... या नीचे बैठकर धीरे साँस लेते?",
                 ["Aap kya karte?", "Kood ke lift HILAATE... ya neeche baith ke DHEERE saans lete?"], ASK)]),
    dict(kind="story", layers=lift("lift-dark", "worried", "worried", "sad", mopts={"pose": "open"}, dy=120), cam=(1.0, 1.06, 0.5, 0.55),
         chips=[("4 TAK ANDAR · 4 TAK BAHAR", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "लिफ़्ट बंद डिब्बा नहीं है, हवा आती रहती है। नीचे बैठो... चार तक साँस अंदर, चार तक बाहर।",
                 ["Lift BAND dibba nahi hai, HAWA aati rehti hai.", "Neeche baitho... CHAAR tak saans andar, chaar tak bahar."],
                 "mother very calm and slow, soothing")]),
    dict(kind="story", layers=[("bg", "lift-dark:blur"),
                               ("actor", "kaka", 700, 600, 1.1, "sad", (1, 0.3), {"pose": "clasp"}),
                               ("actor", "beti", 1220, 690, 0.95, "happy", (-1, 0.3), {"pose": "open"})], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("kaka", "Verma ji", "हाँ... अब ठीक है।", ["Haan...", "...ab THEEK hai."], "old man, calmer, breathing slowly"),
                ("beti", "Gudiya", "दादू, मैं हूँ ना।", ["Dadu, main HOON na."], "little girl, sweet, holding his hand")]),
    dict(kind="story", layers=[("bg", "corridor7"),
                               ("actor", "fireman", 540, 640, 0.62, "worried", (1, 0.2), {"pose": "point"}),
                               ("actor", "beta", 900, 650, 0.58, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.04, 0.35, 0.55), chips=[("FIRE BRIGADE · LIFT CHAABI", YEL, "#111", 0)], fx=[("lift_ding", 2.0)],
         lines=[("fireman", "Fire officer", "लिफ़्ट फ़्लोर के बराबर है। अब दरवाज़ा खोलते हैं। एक एक करके बाहर।",
                 ["Lift FLOOR ke barabar hai.", "Ab darwaza kholte hain. EK-EK karke bahar."], "fire officer, calm and commanding")]),
    dict(kind="story", layers=[("bg", "corridor7"),
                               ("actor", "fireman", 300, 640, 0.62, "happy", (1, 0.2)),
                               ("actor", "mummy", 620, 650, 0.6, "sad", (1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "beta", 800, 655, 0.58, "sad", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1000, 720, 0.46, "happy", (-1, 0.2)),
                               ("actor", "kaka", 1180, 650, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.45, 0.55),
         lines=[("fireman", "Fire officer", "आप लोग अंदर शांत रहे, इसलिए सब आसान रहा।", ["Aap log andar SHAANT rahe...", "...isliye sab AASAAN raha."], "fire officer, warm"),
                ("beta", "Rahul", "मम्मी!", ["MUMMY!"], "teenager hugging his mother, relieved")]),
    dict(kind="story", layers=[("bg", "corridor7:blur"),
                               ("actor", "kaka", 700, 600, 1.1, "happy", (1, 0.3), {"pose": "open", "tear": True}),
                               ("actor", "beti", 1220, 690, 0.95, "happy", (-1, 0.3))], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("kaka", "Verma ji", "आज मेरी साँस तुमने सँभाली, बेटा।", ["Aaj meri SAANS tumne sambhaali, beta."], "old man, emotional, grateful")]),
    dict(kind="steps", steps_title="LIFT ATKE TO: YAAD RAKHO",
         steps=["ALARM / INTERCOM BATAN DABAO", "GUARD / 112: TOWER, LIFT, FLOOR", "DARWAZA ZABARDASTI MAT KHOLO",
                "BEECH MEIN SE KABHI MAT NIKLO", "KOODO MAT · NEECHE BAITHO", "LIFT AIRTIGHT NAHI · DHEERE SAANS"],
         lines=[("narr", "", "लिफ़्ट अटक जाए तो अलार्म या इंटरकॉम का बटन दबाओ। गार्ड या एक सौ बारह को टावर, लिफ़्ट और फ़्लोर बताओ। दरवाज़ा ज़बरदस्ती मत खोलो, और दो फ़्लोर के बीच से कभी बाहर मत निकलो, नीचे गिर सकते हो। कूदो या हिलाओ मत, नीचे बैठ जाओ। लिफ़्ट हवा-बंद नहीं होती, धीरे धीरे साँस लो और ट्रेंड आदमी का इंतज़ार करो। और छोटे बच्चों को लिफ़्ट में अकेले मत भेजो।",
                 ["ALARM ya intercom ka batan dabao.", "Guard / 112: TOWER, lift, floor batao.", "Darwaza ZABARDASTI mat kholo.",
                  "Do floor ke BEECH se kabhi mat niklo.", "Koodo mat, NEECHE baith jao.", "Lift hawa-band nahi, DHEERE saans lo."], None)]),
    dict(kind="outro", layers=[("bg", "corridor7"),
                               ("actor", "mummy", 520, 650, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 700, 655, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 880, 720, 0.46, "happy", (1, 0.2)),
                               ("actor", "kaka", 1060, 650, 0.6, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("KOODTE YA RUKTE?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस लिफ़्ट में क्या करते? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us lift mein kya karte?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Raat 10:40, Lift Beech Mein Atak Gayi: Darwaza Kholke Koodoge? 😰🛗 | Raat Ki Kahaani",
    description=("रात 10:40, बिजली गई और लिफ़्ट सातवीं और आठवीं मंज़िल के बीच अटक गई। अंदर मम्मी, नन्ही गुड़िया और 72 साल के वर्मा जी। "
                 "वर्मा जी कहते हैं दरवाज़ा खोलकर कूद जाओ… फिर उनकी साँस फूलने लगती है। आप क्या करते?\n\n"
                 "✅ लिफ़्ट अटक जाए तो:\n"
                 "1. अलार्म या इंटरकॉम बटन दबाओ\n"
                 "2. गार्ड / 112 को टावर, लिफ़्ट और फ़्लोर बताओ\n"
                 "3. दरवाज़ा ज़बरदस्ती मत खोलो\n"
                 "4. दो फ़्लोर के बीच से कभी बाहर मत निकलो — शाफ़्ट में गिर सकते हो\n"
                 "5. कूदो या हिलाओ मत, नीचे बैठ जाओ\n"
                 "6. लिफ़्ट हवा-बंद नहीं होती — धीरे साँस लो और ट्रेंड टेक्नीशियन / फ़ायर ब्रिगेड का इंतज़ार करो\n"
                 "छोटे बच्चों को लिफ़्ट में अकेले मत भेजो।\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #liftsafety #hindikahaniya #2danimation"),
    tags=["lift stuck story", "raat ki kahani", "hindi animated story", "lift safety hindi", "lift mein phans gaye to kya kare",
          "elevator stuck", "suspense story hindi", "thriller story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(LIFT)


# --------------------------------------------------------------------------- RK-07  lost child at the fair (storyboard: storyboards/rk07_mele_mein_gudiya.md)
MELA = dict(slug="rk07_mele_mein_gudiya", thumb=dict(scene=3, face=("beti", "shock", 1660, 620, 1.1),
                                                     text=[("ANJAAN", "white", 160), ("UNCLE!", RED, 190)]),
            scenes=[
    dict(kind="story", layers=[("bg", "mela"),
                               ("actor", "papa", 560, 600, 0.62, "happy", (1, 0.2), {"pose": "point"}),
                               ("actor", "beti", 760, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 960, 600, 0.62, "happy", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1160, 610, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("RAAT 8:30 · DUSSEHRA MELA", "white", "#111", 0)],
         title=[("RAAT 8:30", "white", 110), ("MELE MEIN BHEED...", YEL, 100)],
         lines=[("papa", "Papa", "हाथ आगे करो... ये पापा का नंबर।", ["Haath aage karo...", "...ye PAPA ka NUMBER."], "father writing on his daughter's hand, smiling"),
                ("mummy", "Mummy", "और आज की एक फ़ोटो। खो गए तो बड़े झूले के नीचे मिलना।",
                 ["Aur aaj ki ek PHOTO.", "Kho gaye to BADE JHOOLE ke neeche milna."], "mother, cheerful but careful"),
                ("beti", "Gudiya", "मैं नहीं खोऊँगी!", ["Main NAHI khoungi!"], "little girl, laughing")]),
    dict(kind="story", layers=[("bg", "mela"), ("prop", "balloons", 760, 760, 1.0, {}),
                               ("actor", "beti", 1100, 680, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1, "move": (-220, 0, 0.2, 0.9), "walk": True})],
         cam=(1.0, 1.06, 0.45, 0.6), chips=[("GUBBARE WALA", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "वाह! गुब्बारे! लाल वाला!", ["Waah! GUBBARE!", "LAAL wala!"], "excited little girl running")]),
    dict(kind="story", layers=[("bg", "mela"), ("actor", "beti", 960, 640, 0.9, "sad", (1, 0.2), {"pose": "clasp", "tear": True})],
         cam=(1.0, 1.1, 0.5, 0.5), tint=(20, 10, 40, 0.2),
         lines=[("beti", "Gudiya", "मम्मी? पापा?... भैया?", ["MUMMY? Papa?...", "...BHAIYA?"], "lost little girl, frightened, starting to cry")]),
    dict(kind="story", layers=[("bg", "mela"),
                               ("actor", "ajnabi", 760, 620, 0.72, "happy", (1, 0.2), {"pose": "open"}),
                               ("prop", "balloons", 660, 660, 0.8, {}),
                               ("actor", "beti", 1060, 690, 0.56, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.5, 0.55), tint=(20, 10, 40, 0.15),
         lines=[("ajnabi", "Uncle", "खो गई? चलो, मैं तुम्हारे पापा के पास ले चलता हूँ। गुब्बारा भी दिलाऊँगा।",
                 ["Kho gayi? Chalo, main tumhare PAPA ke paas le chalta hoon.", "GUBBARA bhi dilaunga."], "stranger, very sweet, too friendly")]),
    dict(kind="choice", hold=2.8, a=("UNCLE KE SAATH", "papa ke paas le jayenge"), b=("WAHIN RUKO", "police / aunty se bolo"),
         lines=[("narr", "", "आप गुड़िया होते तो क्या करते? अंकल के साथ जाते... या वहीं रुककर पुलिस या किसी आंटी से बोलते?",
                 ["Aap Gudiya hote to?", "UNCLE ke saath jaate... ya wahin ruk ke POLICE ya aunty se bolte?"], ASK)]),
    dict(kind="story", layers=close("beti", "worried", "mela:blur", {"pose": "stop"}), cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("beti", "Gudiya", "मम्मी ने कहा था... अनजान के साथ नहीं जाना। नहीं! मैं यहीं रुकूँगी।",
                 ["Mummy ne kaha tha... ANJAAN ke saath nahi jaana.", "NAHI! Main YAHIN rukungi."], "little girl, scared but brave, firm")]),
    dict(kind="story", layers=[("bg", "mela"),
                               ("actor", "aurat", 520, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 720, 690, 0.5, "sad", (-1, 0.2), {"pose": "open"}),
                               ("actor", "ajnabi", 1200, 620, 0.62, "worried", (-1, 0.2), {"move": (500, 0, 0.5, 1.0), "walk": True})],
         cam=(1.0, 1.04, 0.45, 0.55), chips=[("BACHCHON WALI AUNTY", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "आंटी, मैं खो गई हूँ। मेरे हाथ पे पापा का नंबर है।",
                 ["Aunty, main KHO gayi hoon.", "Mere HAATH pe Papa ka number hai."], "little girl crying, holding out her hand"),
                ("aurat", "Aunty", "आओ बेटा, पहले पापा को फ़ोन करते हैं, फिर पुलिस वाले अंकल के पास।",
                 ["Aao beta, pehle Papa ko PHONE karte hain...", "...phir POLICE wale uncle ke paas."], "kind mother, gentle and calm")]),
    dict(kind="story", layers=[("bg", "mela"),
                               ("actor", "papa", 700, 600, 0.62, "shock", (1, 0.2), {"pose": "point"}),
                               ("actor", "mummy", 900, 600, 0.62, "sad", (-1, 0.2), {"pose": "clutch", "tear": True}),
                               ("actor", "beta", 1100, 610, 0.6, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.06, 0.5, 0.55), red=True, chips=[("GUDIYA KAHAN HAI?", RED, "white", 0)],
         lines=[("papa", "Papa", "मैं उस तरफ़ ढूँढता हूँ, तुम इस तरफ़!", ["Main US taraf dhundhta hoon, tum IS taraf!"], "father frantic, shouting"),
                ("beta", "Rahul", "पापा रुको! सब अलग हो गए तो?", ["Papa RUKO!", "Sab ALAG ho gaye to?"], "teenager, urgent")]),
    dict(kind="choice", hold=2.8, a=("BHAAG KE DHUNDHO", "har taraf"), b=("HELP DESK JAO", "photo dikhao, announce karao"),
         lines=[("narr", "", "आप क्या करते? भीड़ में भागकर ढूँढते... या फ़ोटो लेकर पुलिस हेल्प डेस्क जाते?",
                 ["Aap kya karte?", "Bheed mein BHAAG ke dhundhte... ya PHOTO lekar help desk jaate?"], ASK)]),
    dict(kind="story", layers=close("mummy", "worried", "mela:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("AAJ KI PHOTO", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "भागने से नहीं मिलेगी। पुलिस हेल्प डेस्क चलो, फ़ोटो है ना।",
                 ["BHAAGNE se nahi milegi.", "POLICE HELP DESK chalo, PHOTO hai na."], "mother, tearful but thinking clearly")]),
    dict(kind="story", layers=[("bg", "mela-desk"),
                               ("actor", "police", 1000, 560, 0.62, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 1350, 600, 0.62, "worried", (-1, 0.2)),
                               ("actor", "mummy", 1520, 600, 0.62, "sad", (-1, 0.2), {"pose": "phone"})],
         police=True, cam=(1.0, 1.04, 0.5, 0.5), chips=[("ANNOUNCEMENT", YEL, "#111", 0)],
         lines=[("police", "Inspector", "गुलाबी फ़्रॉक, दो चोटी, नाम गुड़िया। जिसने भी देखा हो, हेल्प डेस्क पर लाएँ।",
                 ["GULABI frock, do choti, naam GUDIYA.", "Jisne bhi dekha ho, HELP DESK pe laayein."], "police inspector announcing on a loudspeaker mic")]),
    dict(kind="story", layers=close("papa", "shock", "mela-desk:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("aurat", "Aunty (phone)", "हैलो? आपकी बेटी गुड़िया मेरे पास है। हाथ पे आपका नंबर था। हम हेल्प डेस्क आ रहे हैं।",
                 ["Hello? Aapki beti GUDIYA mere paas hai.", "Haath pe aapka NUMBER tha. Hum help desk aa rahe hain."], "kind woman on the phone, calm"),
                ("papa", "Papa", "भगवान का शुक्र है!", ["BHAGWAAN ka shukar hai!"], "father, breaking down with relief")]),
    dict(kind="story", layers=[("bg", "mela-desk"),
                               ("actor", "aurat", 400, 600, 0.62, "happy", (1, 0.2)),
                               ("actor", "beti", 640, 690, 0.5, "happy", (1, 0.2), {"pose": "open", "move": (260, 0, 0.0, 0.5), "walk": True}),
                               ("actor", "mummy", 1150, 600, 0.62, "sad", (-1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "papa", 1350, 600, 0.62, "sad", (-1, 0.2), {"pose": "open", "tear": True})],
         cam=(1.0, 1.05, 0.5, 0.55),
         lines=[("mummy", "Mummy", "गुड़िया!", ["GUDIYA!"], "mother crying, running to hug"),
                ("beti", "Gudiya", "मैं अनजान अंकल के साथ नहीं गई!", ["Main ANJAAN uncle ke saath NAHI gayi!"], "little girl proud, crying"),
                ("papa", "Papa", "मेरी बहादुर बेटी...", ["Meri BAHADUR beti..."], "father, tearful, hugging")]),
    dict(kind="story", layers=[("bg", "mela-desk"),
                               ("actor", "police", 1000, 560, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 1350, 600, 0.62, "happy", (-1, 0.2)),
                               ("actor", "beti", 1480, 690, 0.5, "happy", (-1, 0.2)),
                               ("actor", "mummy", 1620, 600, 0.62, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.55, 0.5),
         lines=[("police", "Inspector", "वो आदमी भी पकड़ा गया। मेले में बच्चों को ऐसे ही गुब्बारे का लालच देकर ले जाते हैं।",
                 ["Wo AADMI bhi pakda gaya.", "Mele mein bachchon ko aise hi GUBBARE ka laalach dekar le jaate hain."], "inspector, serious, then kind")]),
    dict(kind="steps", steps_title="MELE / BHEED MEIN: YAAD RAKHO",
         steps=["BACHCHE KE HAATH PE APNA NUMBER", "US DIN KI PHOTO KHEENCHO", "MILNE KI JAGAH PEHLE TAY KARO",
                "KHO JAO? WAHIN RUKO", "POLICE / DUKAAN / BACHCHON WALI AUNTY", "ANJAAN KE SAATH KABHI NAHI"],
         lines=[("narr", "", "मेले या भीड़ में जाओ तो बच्चे के हाथ या बैंड पर अपना फ़ोन नंबर लिखो। उस दिन की उसकी फ़ोटो खींच लो। पहले से मिलने की जगह तय करो। बच्चों को सिखाओ, खो जाओ तो वहीं रुको, और पुलिस, किसी दुकान वाले या बच्चों वाली आंटी को बताओ। किसी अनजान के साथ कभी मत जाओ, चाहे वो पापा के पास ले जाने की बात करे। और माता पिता, भागने की बजाय सीधे पुलिस हेल्प डेस्क जाओ।",
                 ["Bachche ke HAATH pe apna number likho.", "Us din ki PHOTO kheencho.", "Milne ki JAGAH pehle tay karo.",
                  "Kho jao to WAHIN ruko.", "POLICE, dukaan ya bachchon wali AUNTY ko batao.", "ANJAAN ke saath kabhi mat jao."], None)]),
    dict(kind="outro", layers=[("bg", "mela"),
                               ("actor", "papa", 560, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 760, 680, 0.5, "happy", (-1, 0.2)),
                               ("prop", "balloons", 800, 700, 0.7, {}),
                               ("actor", "mummy", 960, 600, 0.62, "happy", (-1, 0.2)),
                               ("actor", "beta", 1160, 610, 0.6, "happy", (-1, 0.2), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("NUMBER YAAD HAI?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपके बच्चे को आपका फ़ोन नंबर याद है? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Kya aapke bachche ko aapka NUMBER yaad hai?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Mele Mein Gudiya Kho Gayi: Anjaan Uncle Ke Saath Jaayegi? 😢🎡 | Raat Ki Kahaani",
    description=("दशहरे का मेला, रात 8:30। गुब्बारे देखकर नन्ही गुड़िया भीड़ में खो जाती है। "
                 "एक अनजान अंकल मुस्कुराकर कहते हैं — 'चलो, पापा के पास ले चलता हूँ, गुब्बारा भी दिलाऊँगा।' उधर पापा पागलों की तरह भाग रहे हैं। आप क्या करते?\n\n"
                 "✅ मेले या भीड़ में बच्चों के लिए:\n"
                 "1. बच्चे के हाथ / बैंड पर अपना फ़ोन नंबर लिखो\n"
                 "2. उस दिन की बच्चे की फ़ोटो खींच लो (कपड़े पहचानने के लिए)\n"
                 "3. खो जाने पर मिलने की जगह पहले से तय करो\n"
                 "4. बच्चा खो जाए तो वहीं रुके, और पुलिस, दुकान वाले या बच्चों वाली आंटी को बताए\n"
                 "5. किसी अनजान के साथ कभी न जाए — चाहे वो 'पापा के पास ले चलूँ' कहे\n"
                 "6. माता-पिता भागने की बजाय सीधे पुलिस हेल्प डेस्क / अनाउंसमेंट पर फ़ोटो लेकर जाएँ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #hindikahaniya #2danimation"),
    tags=["lost child story", "raat ki kahani", "hindi animated story", "child safety hindi", "mele mein bachcha kho gaya",
          "stranger danger hindi", "emotional story hindi", "family story hindi", "parenting tips hindi", "moral story hindi"]))

STORIES.append(MELA)


# --------------------------------------------------------------------------- RK-08  coal heater in a closed room (storyboard: storyboards/rk08_angithi_wali_raat.md)
def room(dark=True, papa="worried", mummy="worried", beta="worried", beti="worried", dada="sad", popts=None, mopts=None, bopts=None, gopts=None, dopts=None, lit=True):
    layers = [("bg", "room-winter"),
              ("actor", "kaka", 700, 585, 0.52, dada, (1, 0.2), {"rot": 88, "still": True, "sleep": True, **(dopts or {})}),
              ("prop", "angithi", 960, 940, 0.9, {"lit": lit})]
    if lit:
        layers.append(("glow", 960, 880, 340, "#ff7a20", 0.42, True))
    layers += [("actor", "papa", 440, 600, 0.62, papa, (1, 0.2), popts or {}),
               ("actor", "mummy", 1220, 600, 0.62, mummy, (-1, 0.2), mopts or {}),
               ("actor", "beta", 1420, 610, 0.6, beta, (-1, 0.2), bopts or {}),
               ("actor", "beti", 1640, 680, 0.48, beti, (-1, 0.2), gopts or {})]
    return layers


COLD = (20, 30, 70, 0.32)

ANGITHI = dict(slug="rk08_angithi_wali_raat", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                         text=[("ANGITHI", "white", 150), ("JAAN LE LEGI?", RED, 150)]),
               scenes=[
    dict(kind="story", layers=room(papa="happy", mummy="worried", beta="happy", beti="happy", dada="happy", dopts={"rot": 0, "still": False, "sleep": False}, popts={"pose": "point", "dir": 1}),
         tint=(20, 20, 50, 0.15), cam=(1.0, 1.05, 0.5, 0.5), chips=[("RAAT 11:00 · KADAAKE KI THAND", "white", "#111", 0)],
         title=[("RAAT 11:00", "white", 110), ("BAND KAMRA, JALTI ANGITHI...", RED, 90)],
         lines=[("kaka", "Dadaji", "अंगीठी अंदर ले आओ, आज हड्डियाँ जम रही हैं।", ["ANGITHI andar le aao...", "...aaj haddiyan jam rahi hain."], "old grandfather shivering, warm"),
                ("papa", "Papa", "खिड़की दरवाज़ा सब बंद कर दो, ज़रा भी हवा ना आए।", ["Khidki-darwaza sab BAND kar do...", "...zara bhi HAWA na aaye."], "father, cheerful"),
                ("mummy", "Mummy", "रात भर जलेगी? धुआँ नहीं होगा?", ["Raat bhar JALEGI?", "DHUAAN nahi hoga?"], "wife, a little unsure"),
                ("papa", "Papa", "अरे कोयला लाल है, धुआँ कहाँ है?", ["Arey koyla LAAL hai...", "...dhuaan KAHAN hai?"], "father laughing it off")]),
    dict(kind="story", layers=room(papa="sad", mummy="sad", beta="worried", beti="pain", gopts={"pose": "cheeks"}, mopts={"still": True}),
         tint=COLD, cam=(1.04, 1.1, 0.7, 0.5), chips=[("RAAT 3:10", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "मम्मी... सर बहुत दुख रहा है... उल्टी जैसा लग रहा है।", ["Mummy... SAR bahut dukh raha hai...", "...ULTI jaisa lag raha hai."],
                 "little girl, weak, groggy, whimpering"),
                ("mummy", "Mummy", "सो जा बेटा... ठंड की वजह से है।", ["So ja beta...", "...THAND ki wajah se hai."], "very drowsy mother, slurred and slow")]),
    dict(kind="story", layers=room(papa="sad", mummy="sad", beta="pain", beti="pain", bopts={"pose": "clutch", "rot": 6}),
         tint=COLD, shake=(4, None), cam=(1.02, 1.1, 0.7, 0.5), fx=[("cough", 0.2)],
         lines=[("beta", "Rahul", "मुझे चक्कर आ रहे हैं... दादू! दादू उठ नहीं रहे!", ["Mujhe CHAKKAR aa rahe hain...", "...DADU! Dadu UTH nahi rahe!"],
                 "teenager dizzy and frightened, voice shaky")]),
    dict(kind="choice", hold=2.8, a=("SO JAO", "subah dekhenge"), b=("DARWAZA KHOLO", "sab bahar niklo"),
         lines=[("narr", "", "आप क्या करते? सो जाते, सुबह देखेंगे... या दरवाज़ा खोलकर सबको बाहर निकालते?",
                 ["Aap kya karte?", "SO jaate... ya darwaza khol ke sabko BAHAR nikaalte?"], ASK)]),
    dict(kind="story", layers=[("bg", "room-winter"), ("prop", "angithi", 960, 940, 0.9, {}), ("glow", 960, 880, 340, "#ff7a20", 0.42, True),
                               ("actor", "beta", 560, 610, 0.62, "shock", (-1, 0.2), {"pose": "point", "dir": -1, "move": (-180, 0, 0.0, 0.5), "walk": True})],
         tint=COLD, cam=(1.0, 1.06, 0.3, 0.5), chips=[("CARBON MONOXIDE: NA RANG, NA SMELL", RED, "white", 0)],
         lines=[("beta", "Rahul", "ये कोयले की गैस है, कार्बन मोनोऑक्साइड! इसकी स्मेल नहीं होती! दरवाज़ा खोलो!",
                 ["Ye koyle ki GAS hai, CARBON MONOXIDE!", "Iski SMELL nahi hoti! DARWAZA kholo!"], "teenager shouting, remembering science class")]),
    dict(kind="story", layers=room(dark=True, papa="shock", mummy="worried", beta="worried", beti="sad", dada="sad", popts={"pose": "point"}, mopts={"pose": "clasp"}),
         tint=(20, 30, 70, 0.22), cam=(1.04, 1.1, 0.45, 0.5), red=True,
         lines=[("papa", "Papa", "बाबूजी! बाबूजी उठिए!", ["BABUJI!", "Babuji UTHIYE!"], "father panicking, shaking his old father"),
                ("mummy", "Mummy", "पानी छिड़क के यहीं लिटाते हैं...", ["PAANI chhidak ke...", "...yahin litaate hain..."], "mother, confused, frightened")]),
    dict(kind="choice", hold=2.8, a=("PAANI CHHIDKO", "kamre mein hi"), b=("KHULI HAWA", "bahar le jao, 108"),
         lines=[("narr", "", "आप क्या करते? कमरे में ही पानी छिड़कते... या खुली हवा में ले जाकर एक सौ आठ बुलाते?",
                 ["Aap kya karte?", "Kamre mein PAANI chhidakte... ya KHULI HAWA mein le jaake 108?"], ASK)]),
    dict(kind="story", layers=[("bg", "village-night"),
                               ("actor", "kaka", 820, 860, 0.55, "sad", (1, 0.2), {"rot": 88, "still": True, "sleep": True}),
                               ("actor", "papa", 560, 640, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1100, 650, 0.58, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("KHULI HAWA · 108", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "हैलो, एक सौ आठ? गाँव रामपुर, मंदिर के पीछे। दादाजी बेहोश हैं, अंगीठी वाले बंद कमरे में सोए थे।",
                 ["Hello 108? Gaon RAMPUR, mandir ke peechhe.", "Dadaji BEHOSH hain, angithi wale BAND kamre mein soye the."], "teenager on the phone, fast and clear"),
                ("papa", "Papa", "बाबूजी, साँस लीजिए... लंबी साँस।", ["Babuji, SAANS lijiye...", "...lambi saans."], "father pleading, tearful"),
                ("kaka", "Dadaji", "हूँ... हूँ...", ["Hmm... hmm..."], "old man, coughing weakly, barely conscious")]),
    dict(kind="story", layers=[("bg", "village-night"),
                               ("actor", "mummy", 760, 640, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 960, 700, 0.48, "sad", (-1, 0.2))],
         cam=(1.0, 1.06, 0.5, 0.6),
         lines=[("mummy", "Mummy", "गुड़िया का सर दर्द कम हो रहा है...", ["Gudiya ka SAR DARD kam ho raha hai..."], "mother, relieved, holding her daughter"),
                ("beti", "Gudiya", "ठंड है, पर साँस आ रही है।", ["THAND hai...", "...par SAANS aa rahi hai."], "little girl, shivering, better")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "kaka", 1390, 625, 0.54, "sad", (1, 0.2), {"rot": 88, "still": True, "sleep": True}),
                               ("actor", "doctor", 680, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 920, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 1100, 600, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SUBAH 7:00 · HOSPITAL", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "वक़्त पर ले आए। ऑक्सीजन लगा दी है।", ["WAQT pe le aaye.", "OXYGEN laga di hai."], "calm doctor"),
                ("doctor", "Doctor", "बंद कमरे में अंगीठी से कार्बन मोनोऑक्साइड बनती है। ना रंग, ना स्मेल। नींद में ही आदमी बेहोश हो जाता है।",
                 ["Band kamre mein angithi se CARBON MONOXIDE banti hai.", "Na rang, na smell. NEEND mein hi aadmi behosh ho jaata hai."], "doctor explaining, serious and kind")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "kaka", 1390, 625, 0.54, "sad", (1, 0.2), {"rot": 88, "still": True}),
                               ("actor", "beta", 1040, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 840, 600, 0.62, "happy", (1, 0.2))],
         cam=(1.0, 1.04, 0.6, 0.5),
         lines=[("kaka", "Dadaji", "पचहत्तर साल से अंगीठी जला रहा हूँ... आज समझा।", ["Pachhattar saal se ANGITHI jala raha hoon...", "...aaj SAMJHA."], "old grandfather, weak, emotional"),
                ("beta", "Rahul", "साइंस की क्लास काम आ गई, दादू।", ["SCIENCE ki class kaam aa gayi, Dadu."], "teenager smiling through tears"),
                ("papa", "Papa", "अब सोने से पहले अंगीठी बाहर। हमेशा।", ["Ab SONE se pehle angithi BAHAR.", "Hamesha."], "father, firm and grateful")]),
    dict(kind="steps", steps_title="ANGITHI / HEATER: YAAD RAKHO",
         steps=["BAND KAMRE MEIN ANGITHI MAT JALAO", "SONE SE PEHLE BUJHAO, BAHAR RAKHO", "CO GAS: NA RANG, NA SMELL",
                "SAR DARD, CHAKKAR, ULTI = KHATRA", "TURANT KHIDKI-DARWAZA, BAHAR NIKLO", "108 · GAS GEYSER BHI HAWADAAR JAGAH"],
         lines=[("narr", "", "बंद कमरे में अंगीठी, कोयला, लकड़ी या केरोसिन हीटर मत जलाओ। सोने से पहले उसे बुझाकर बाहर रखो। इससे बनने वाली कार्बन मोनोऑक्साइड गैस का ना रंग होता है, ना स्मेल। सर दर्द, चक्कर, उल्टी या भारी नींद लगे तो ख़तरा समझो। तुरंत खिड़की दरवाज़े खोलो और सबको खुली हवा में ले जाओ। एक सौ आठ पर कॉल करो। और गैस गीज़र भी हवादार बाथरूम में ही लगाओ।",
                 ["Band kamre mein angithi ya heater mat JALAO.", "Sone se pehle BUJHAO, bahar rakho.", "CO gas: na RANG, na SMELL.",
                  "Sar dard, chakkar, ulti = KHATRA.", "Turant khidki-darwaza kholo, BAHAR niklo.", "108 call karo. Gas geyser bhi HAWADAAR jagah."], None)]),
    dict(kind="outro", layers=[("bg", "hospital"),
                               ("actor", "papa", 520, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 700, 600, 0.62, "happy", (1, 0.2)),
                               ("actor", "beta", 880, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1040, 680, 0.48, "happy", (1, 0.2)),
                               ("actor", "kaka", 1390, 625, 0.54, "happy", (-1, 0.2), {"rot": 88, "still": True})],
         cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("ANGITHI KAHAN JALTI HAI?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में अंगीठी कहाँ जलती है? कमेंट में बताओ, और ये वीडियो उन तक पहुँचाओ जो सर्दी में अंगीठी जलाकर सोते हैं।",
                 ["Aapke ghar mein angithi KAHAN jalti hai?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="Band Kamre Mein Angithi: Subah Uthoge? 😨🔥 | Raat Ki Kahaani",
    description=("कड़ाके की ठंड, रात 11 बजे — पापा अंगीठी कमरे में ले आते हैं और खिड़की-दरवाज़े बंद कर देते हैं। 'कोयला लाल है, धुआँ कहाँ है?' "
                 "रात 3 बजे गुड़िया का सर फटने लगता है, राहुल को चक्कर आते हैं… और दादाजी उठ नहीं रहे। आप क्या करते?\n\n"
                 "✅ सर्दी में अंगीठी / हीटर:\n"
                 "1. बंद कमरे में अंगीठी, कोयला, लकड़ी या केरोसिन हीटर मत जलाओ\n"
                 "2. सोने से पहले बुझाकर कमरे से बाहर रखो\n"
                 "3. कार्बन मोनोऑक्साइड का ना रंग होता है, ना गंध — 'धुआँ नहीं' का मतलब सुरक्षित नहीं\n"
                 "4. सर दर्द, चक्कर, उल्टी, भारी नींद = ख़तरे के संकेत\n"
                 "5. तुरंत खिड़की-दरवाज़े खोलो, सबको खुली हवा में ले जाओ, 108 पर कॉल करो\n"
                 "6. गैस गीज़र हवादार बाथरूम में ही लगाओ, बंद बाथरूम में देर तक मत नहाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #wintersafety #carbonmonoxide #2danimation"),
    tags=["angithi story", "raat ki kahani", "hindi animated story", "carbon monoxide hindi", "band kamre mein angithi",
          "winter safety hindi", "suspense story hindi", "horror story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(ANGITHI)


# --------------------------------------------------------------------------- RK-09  dense fog on the expressway (storyboard: storyboards/rk09_kohre_mein_expressway.md)
def road(fog=0.75, extra=()):
    return [("bg", "expressway"), *extra]


KOHRA = dict(slug="rk09_kohre_mein_expressway", thumb=dict(scene=2, face=("papa", "shock", 1660, 600, 1.0),
                                                           text=[("KOHRE MEIN", "white", 140), ("OVERTAKE?", RED, 170)]),
             scenes=[
    dict(kind="story", layers=car("worried", "worried", "happy", "sad"), fog="windows", cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("SUBAH 5:50 · EXPRESSWAY", "white", "#111", 0)],
         title=[("SUBAH 5:50", "white", 110), ("GHANA KOHRA...", YEL, 110)],
         lines=[("papa", "Papa", "फ़्लाइट आठ बजे की है, मिस नहीं होनी चाहिए।", ["FLIGHT 8 baje ki hai...", "...MISS nahi honi chahiye."], "father driving, tense, in a hurry"),
                ("mummy", "Mummy", "बाहर कुछ दिख नहीं रहा जी...", ["Baahar kuchh DIKH nahi raha ji..."], "nervous wife"),
                ("papa", "Papa", "हाई बीम लगा देता हूँ।", ["HIGH BEAM laga deta hoon."], "father, confident")]),
    dict(kind="story", layers=road(extra=[("prop", "car", 300, 960, 0.9, {"moving": True, "move": (500, 0), "high_beam": True}),
                                          ("glow", 1180, 860, 440, "#ffffff", 0.65)]), fog=0.8,
         cam=(1.0, 1.05, 0.4, 0.6), chips=[("HIGH BEAM = SAFED DEEWAAR", RED, "white", 0)],
         lines=[("beta", "Rahul", "पापा, हाई बीम से तो और सफ़ेद हो गया! कोहरा रोशनी वापस मारता है। लो बीम करो, फ़ॉग लाइट जलाओ।",
                 ["Papa, high beam se to aur SAFED ho gaya!", "LOW BEAM karo, FOG LIGHT jalao."], "teenager, quick and sure")]),
    dict(kind="story", layers=road(extra=[("prop", "lorry", 1200, 960, 0.9, {"move": (60, 0)}),
                                          ("prop", "car", 250, 980, 0.8, {"moving": True, "move": (260, 0)})]), fog=0.62,
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("AAGE DHEEMA TRUCK", YEL, "#111", 0)],
         lines=[("papa", "Papa", "ये ट्रक कितना धीरे चल रहा है! ओवरटेक करता हूँ।", ["Ye TRUCK kitna dheere chal raha hai!", "OVERTAKE karta hoon."], "impatient father"),
                ("mummy", "Mummy", "सामने कुछ दिख ही नहीं रहा!", ["SAAMNE kuchh dikh hi nahi raha!"], "wife, frightened")]),
    dict(kind="choice", hold=2.8, a=("OVERTAKE KARO", "time bachao"), b=("PEECHHE CHALO", "lambi doori, dheere"),
         lines=[("narr", "", "आप क्या करते? कोहरे में ओवरटेक करते... या दूरी रखकर पीछे चलते?",
                 ["Aap kya karte?", "Kohre mein OVERTAKE karte... ya DOORI rakh ke peechhe chalte?"], ASK)]),
    dict(kind="story", layers=car("worried", "worried", "worried", "sad", bopts={"pose": "point"}), fog="windows", cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("beta", "Rahul", "ट्रक की लाल लाइट देखकर दूरी से चलो। लेफ़्ट की सफ़ेद लाइन देखो।",
                 ["Truck ki LAAL light dekh ke DOORI se chalo.", "LEFT ki safed line dekho."], "teenager, calm and clear"),
                ("papa", "Papa", "ठीक है बेटा... धीरे।", ["Theek hai beta...", "...DHEERE."], "father, calmer")]),
    dict(kind="story", layers=road(extra=[("prop", "car", 1500, 960, 0.75, {"lights": False, "hazard": True, "colour": "#cfcfcf"}),
                                          ("prop", "car", 1750, 950, 0.7, {"lights": False, "hazard": True, "colour": "#3d6fb3", "flip": True}),
                                          ("prop", "lorry", 1100, 960, 0.9, {}),
                                          ("prop", "car", 100, 980, 0.8, {"moving": True, "move": (340, 0, 0.0, 0.6)})]), fog=0.6,
         shake=(7, 1.2), red=True, cam=(1.0, 1.06, 0.5, 0.6), chips=[("AAGE 8 GAADIYAN TAKRAYI", RED, "white", 0)], fx=[("brakes", 0.0), ("horn", 0.4)],
         lines=[("beti", "Gudiya", "पापा! लाल लाल लाइट! सब रुकी हुई हैं!", ["PAPA! Laal laal LIGHT!", "Sab RUKI hui hain!"], "little girl screaming, pointing"),
                ("papa", "Papa", "पकड़ के बैठो!", ["PAKAD ke baitho!"], "father shouting, braking hard")]),
    dict(kind="story", layers=car("sad", "shock", "shock", "sad"), fog="windows", cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("papa", "Papa", "बच गए... अब गाड़ी में ही बैठे रहते हैं, हैज़र्ड लगाकर।", ["BACH gaye...", "...ab gaadi mein hi baithe rehte hain, HAZARD laga ke."],
                 "father, shaken, breathless"),
                ("beta", "Rahul", "नहीं पापा! पीछे से गाड़ियाँ आ रही हैं, उन्हें भी कुछ नहीं दिख रहा!",
                 ["NAHI Papa! PEECHHE se gaadiyan aa rahi hain...", "...unhe bhi kuchh nahi DIKH raha!"], "teenager, urgent")]),
    dict(kind="choice", hold=2.8, a=("GAADI MEIN RAHO", "hazard laga ke"), b=("BAHAR NIKLO", "barrier ke peechhe"),
         lines=[("narr", "", "आप क्या करते? गाड़ी में बैठे रहते... या सबको निकालकर बैरियर के पीछे खड़े होते?",
                 ["Aap kya karte?", "Gaadi mein BAITHE rehte... ya BARRIER ke peechhe khade hote?"], ASK)]),
    dict(kind="story", layers=road(extra=[("prop", "car", 1250, 960, 0.8, {"lights": False, "hazard": True}),
                                          ("prop", "car", -300, 980, 0.8, {"moving": True, "colour": "#3d6fb3", "move": (1180, 0, 0.0, 0.45)}),
                                          ("fg", "rail-near"),
                                          ("actor", "papa", 360, 760, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                          ("actor", "mummy", 540, 760, 0.6, "shock", (1, 0.2), {"pose": "cheeks"}),
                                          ("actor", "beta", 720, 770, 0.58, "shock", (1, 0.2)),
                                          ("actor", "beti", 880, 830, 0.46, "shock", (1, 0.2), {"pose": "clutch"})]), fog=0.5,
         shake=(10, 1.5), cam=(1.0, 1.04, 0.5, 0.6), chips=[("KHAALI GAADI MEIN TAKKAR", RED, "white", 1.2)], fx=[("brakes", 0.6), ("crash", 1.2)],
         lines=[("mummy", "Mummy", "हम अंदर होते तो...", ["Hum ANDAR hote to..."], "mother, horrified whisper")]),
    dict(kind="story", layers=road(extra=[("prop", "car", 1400, 960, 0.8, {"lights": False, "hazard": True}),
                                          ("fg", "rail-near"),
                                          ("actor", "police", 1080, 760, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                                          ("actor", "papa", 560, 760, 0.6, "worried", (1, 0.2)),
                                          ("actor", "beta", 760, 770, 0.58, "worried", (1, 0.2))]), fog=0.4, police=True,
         cam=(1.0, 1.22, 0.56, 0.55), chips=[("HIGHWAY PATROL", YEL, "#111", 0)], fx=[("siren", 0.0, -6)],
         lines=[("police", "Inspector", "आप बाहर निकल आए, इसीलिए बच गए। कोहरे में रुकी गाड़ी के अंदर बैठना सबसे ख़तरनाक है।",
                 ["Aap BAHAR nikal aaye, isiliye bach gaye.", "Kohre mein RUKI gaadi ke andar baithna sabse KHATARNAAK hai."], "highway police inspector, serious")]),
    dict(kind="story", layers=road(extra=[("fg", "rail-near"),
                                          ("actor", "papa", 760, 740, 1.0, "sad", (1, 0.3), {"pose": "open", "tear": True}),
                                          ("actor", "beti", 1160, 800, 0.8, "happy", (-1, 0.3))]), fog=0.3,
         cam=(1.25, 1.0, 0.5, 0.55), chips=[("SUBAH 7:30 · KOHRA CHHATA", "white", "#111", 0)],
         lines=[("papa", "Papa", "फ़्लाइट छूट जाए, कोई बात नहीं। तुम सब साथ हो।", ["Flight CHHOOT jaaye, koi baat nahi.", "Tum sab SAATH ho."], "father, emotional, hugging"),
                ("beti", "Gudiya", "अगली फ़्लाइट ले लेंगे, पापा!", ["AGLI flight le lenge, Papa!"], "little girl, cheerful")]),
    dict(kind="steps", steps_title="KOHRE MEIN DRIVE: YAAD RAKHO",
         steps=["LOW BEAM + FOG LIGHT, HIGH BEAM NAHI", "DHEERE CHALO, LAMBI DOORI", "KOHRE MEIN OVERTAKE MAT KARO",
                "LEFT KI SAFED LINE DEKHO", "RUKNA HO TO SADAK SE BAHAR", "SAB BAHAR, BARRIER KE PEECHHE"],
         lines=[("narr", "", "कोहरे में लो बीम और फ़ॉग लाइट जलाओ, हाई बीम नहीं, वो रोशनी वापस आँखों में मारता है। धीरे चलो और आगे वाली गाड़ी से लंबी दूरी रखो। कोहरे में ओवरटेक मत करो। सड़क के बाएँ किनारे की सफ़ेद लाइन देखकर चलो। रुकना पड़े तो गाड़ी पूरी तरह सड़क से बाहर करो, और सबको निकालकर बैरियर के पीछे खड़ा करो। और हो सके तो घना कोहरा छँटने तक सफ़र टाल दो।",
                 ["LOW BEAM aur FOG LIGHT, high beam nahi.", "DHEERE chalo, lambi DOORI rakho.", "Kohre mein OVERTAKE mat karo.",
                  "LEFT ki safed line dekh ke chalo.", "Rukna ho to SADAK se bahar.", "Sabko nikaalo, BARRIER ke peechhe."], None)]),
    dict(kind="outro", layers=road(extra=[("fg", "rail-near"),
                                          ("actor", "papa", 560, 760, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                          ("actor", "mummy", 740, 760, 0.6, "happy", (1, 0.2)),
                                          ("actor", "beta", 920, 770, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                          ("actor", "beti", 1080, 830, 0.46, "happy", (1, 0.2))]), fog=0.2,
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAP OVERTAKE KARTE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप उस कोहरे में ओवरटेक करते? कमेंट में बताओ, और ऐसी और कहानियों के लिए चैनल सब्सक्राइब करो।",
                 ["Aap us kohre mein OVERTAKE karte?", "COMMENT mein batao, aur channel SUBSCRIBE karo."], None)]),
], seo=dict(
    title="Subah 5:50, Kohre Mein Expressway: Overtake Karoge? 😱🌫️ | Raat Ki Kahaani",
    description=("सुबह 5:50, घना कोहरा, फ़्लाइट 8 बजे की। पापा हाई बीम जलाकर तेज़ चला रहे हैं, आगे एक धीमा ट्रक… "
                 "और कोहरे के अंदर आठ गाड़ियाँ आपस में टकराकर खड़ी हैं। आप क्या करते?\n\n"
                 "✅ कोहरे में गाड़ी चलाते समय:\n"
                 "1. लो बीम और फ़ॉग लाइट जलाओ — हाई बीम रोशनी वापस आँखों में मारता है\n"
                 "2. धीरे चलो और आगे वाली गाड़ी से लंबी दूरी रखो\n"
                 "3. कोहरे में ओवरटेक मत करो\n"
                 "4. सड़क के बाएँ किनारे की सफ़ेद लाइन देखकर चलो\n"
                 "5. रुकना पड़े तो गाड़ी पूरी तरह सड़क से बाहर करो\n"
                 "6. सबको गाड़ी से निकालकर क्रैश बैरियर के पीछे खड़ा करो; हो सके तो सफ़र टाल दो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #fogdriving #roadsafety #2danimation"),
    tags=["fog driving story", "raat ki kahani", "hindi animated story", "kohre mein gaadi kaise chalaye", "expressway accident",
          "road safety hindi", "thriller story hindi", "winter safety hindi", "family story hindi", "moral story hindi"]))

STORIES.append(KOHRA)


# --------------------------------------------------------------------------- RK-10  loan app blackmail (storyboard: storyboards/rk10_loan_app_ka_jaal.md)
def flat(*actors, bg="flat-midnight"):
    return [("bg", bg), *actors]


LOAN = dict(slug="rk10_loan_app_ka_jaal", thumb=dict(scene=2, face=("beta", "shock", 1660, 600, 1.0),
                                                     text=[("5,000 KA LOAN", "white", 130), ("BLACKMAIL!", RED, 170)]),
            scenes=[
    dict(kind="story", layers=flat(("actor", "beta", 760, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"})), tint=NIGHT, cam=(1.0, 1.06, 0.4, 0.5),
         chips=[("RAAT 1:00 · '5 MINUTE MEIN LOAN'", "white", "#111", 0)],
         title=[("RAAT 1:00", "white", 110), ("5 MINUTE MEIN LOAN...", RED, 100)],
         lines=[("beta", "Rahul", "बस पाँच हज़ार... गेम का पास और फ़ोन की किश्त। पापा को पता भी नहीं चलेगा।",
                 ["Bas PAANCH HAZAAR...", "...game ka pass aur phone ki kisht. Papa ko PATA bhi nahi chalega."], "teenager whispering to himself at night, excited")]),
    dict(kind="story", layers=close("beta", "happy", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("APP: CONTACTS · GALLERY · ALLOW?", RED, "white", 0)],
         lines=[("beta", "Rahul", "कॉन्टैक्ट्स अलाउ... गैलरी अलाउ... हो गया! पैसे आ गए!", ["Contacts ALLOW... gallery ALLOW...", "...ho gaya! PAISE aa gaye!"],
                 "teenager tapping fast on his phone, delighted")]),
    dict(kind="story", layers=flat(("actor", "beta", 760, 600, 0.62, "shock", (1, 0.2), {"pose": "phone"}), bg="flat-day"),
         cam=(1.02, 1.1, 0.4, 0.5), chips=[("7 DIN BAAD", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         lines=[("caller", "Loan agent", "पाँच हज़ार के अब बारह हज़ार दो। कल तक। वरना तुम्हारी फ़ोटो तुम्हारे सारे कॉन्टैक्ट्स को जाएगी।",
                 ["Paanch hazaar ke ab BAARAH HAZAAR do. Kal tak.", "Warna tumhari PHOTO tumhare saare contacts ko jayegi."], "rude threatening loan recovery agent on the phone, cold"),
                ("beta", "Rahul", "मैंने तो पाँच लिए थे!", ["Maine to PAANCH liye the!"], "teenager shocked, voice breaking")]),
    dict(kind="story", layers=close("beta", "sad", "flat-day:blur", {"pose": "phone", "tear": True}), cam=(1.0, 1.06, 0.5, 0.5), red=True,
         chips=[("NAKLI, BIGAADI HUI PHOTO", RED, "white", 0)],
         lines=[("caller", "Loan agent", "ब्याज, लेट फ़ीस... और ये देखो, तुम्हारी फ़ोटो कैसी बनाई है। तुम्हारी मम्मी को भेजूँ?",
                 ["Byaaj, LATE FEE... aur ye dekho, tumhari photo kaisi BANAYI hai.", "Tumhari MUMMY ko bhejun?"], "loan agent, mocking, menacing"),
                ("beta", "Rahul", "नहीं! प्लीज़ नहीं!", ["NAHI!", "Please NAHI!"], "teenager crying, panicking")]),
    dict(kind="choice", hold=2.8, a=("CHUPKE SE PAY KARO", "kisi ko pata na chale"), b=("PAPA KO BATAO", "sach bol do"),
         lines=[("narr", "", "आप राहुल होते तो क्या करते? चुपके से पैसे भरते... या पापा को सब बता देते?",
                 ["Aap Rahul hote to?", "CHUPKE se paise bharte... ya PAPA ko sab bata dete?"], ASK)]),
    dict(kind="story", layers=flat(("actor", "beta", 640, 610, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True}),
                                   ("actor", "beti", 900, 680, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1}), bg="flat-day"),
         cam=(1.0, 1.06, 0.45, 0.5),
         lines=[("beti", "Gudiya", "भैया, तुम रो क्यों रहे हो? दो दिन से खाना भी नहीं खाया।", ["Bhaiya, tum RO kyon rahe ho?", "Do din se KHAANA bhi nahi khaya."], "little sister, worried"),
                ("beta", "Rahul", "कुछ नहीं... जा तू।", ["Kuchh NAHI...", "...ja tu."], "teenager hiding his tears")]),
    dict(kind="story", layers=flat(("actor", "papa", 420, 590, 0.62, "shock", (1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 680, 610, 0.62, "sad", (-1, 0.2), {"pose": "phone", "tear": True}),
                                   ("actor", "mummy", 920, 590, 0.62, "worried", (-1, 0.2), {"pose": "clasp"})), tint=NIGHT,
         cam=(1.0, 1.05, 0.4, 0.5), chips=[("RAAT 9:00 · SACH", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा... मैंने एक लोन ऐप से पैसे लिए थे... अब वो धमकी दे रहे हैं।", ["Papa... maine ek LOAN APP se paise liye the...", "...ab wo DHAMKI de rahe hain."], "teenager confessing, sobbing"),
                ("papa", "Papa", "क्या?! ...गुस्सा बाद में। पहले ये बताओ, कितना माँग रहे हैं?", ["KYA?! ...gussa BAAD mein.", "Pehle ye batao, kitna maang rahe hain?"], "father angry, then controlling himself")]),
    dict(kind="choice", hold=2.8, a=("PAISE DE DO", "baat khatam karo"), b=("1930 PE COMPLAINT", "ek paisa mat do"),
         lines=[("mummy", "Mummy", "बारह हज़ार दे देते हैं जी, बात ख़त्म हो जाएगी।", ["BAARAH HAZAAR de dete hain ji...", "...baat khatam ho jayegi."], "frightened mother"),
                ("narr", "", "आप क्या करते? पैसे देकर बात ख़त्म करते... या उन्नीस तीस पर शिकायत करते?",
                 ["Aap kya karte?", "PAISE de ke baat khatam karte... ya 1930 pe SHIKAYAT?"], ASK)]),
    dict(kind="story", layers=close("papa", "worried", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5), chips=[("1930 · CYBER HELPLINE", YEL, "#111", 0)],
         lines=[("papa", "Papa", "नहीं। आज बारह, कल पच्चीस माँगेंगे।", ["NAHI. Aaj baarah, kal PACHCHEES maangenge."], "father, firm"),
                ("papa", "Papa", "हैलो, उन्नीस तीस? एक लोन ऐप मेरे बेटे को ब्लैकमेल कर रहा है।", ["Hello, 1930?", "Ek LOAN APP mere bete ko BLACKMAIL kar raha hai."], "father on the phone, calm and clear")]),
    dict(kind="story", layers=flat(("actor", "beta", 560, 610, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 820, 590, 0.62, "worried", (-1, 0.2), {"pose": "phone"})), tint=NIGHT,
         cam=(1.0, 1.05, 0.4, 0.5),
         lines=[("beta", "Rahul", "सारे स्क्रीनशॉट और कॉल रिकॉर्डिंग सेव कर लिए हैं।", ["Saare SCREENSHOT aur call recording", "...SAVE kar liye hain."], "teenager, steadier now"),
                ("mummy", "Mummy", "और मैं सब रिश्तेदारों को बता देती हूँ, कोई फ़ोटो आए तो नक़ली है।", ["Aur main sab RISHTEDAARON ko bata deti hoon...", "...koi photo aaye to NAKLI hai."], "mother, determined")]),
    dict(kind="story", layers=[("bg", "office-night"),
                               ("actor", "police", 760, 600, 0.62, "worried", (1, 0.2), {"pose": "point"}),
                               ("actor", "papa", 1100, 600, 0.62, "worried", (-1, 0.2)),
                               ("actor", "beta", 1300, 610, 0.6, "sad", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("CYBER CELL", YEL, "#111", 0)],
         lines=[("police", "Inspector", "ये ऐप किसी बैंक या आर बी आई में रजिस्टर्ड नहीं है। आपने पैसे नहीं दिए, अच्छा किया। देते तो माँग बढ़ती जाती।",
                 ["Ye app kisi BANK ya RBI mein registered nahi hai.", "Aapne paise NAHI diye, achha kiya. Dete to maang BADHTI jaati."], "cyber cell inspector, calm and firm"),
                ("police", "Inspector", "ऐसे पचास ऐप्स का गैंग पकड़ा जा रहा है।", ["Aise PACHAAS apps ka gang pakda ja raha hai."], "inspector, reassuring")]),
    dict(kind="story", layers=[("bg", "flat-day:blur"),
                               ("actor", "papa", 680, 600, 1.1, "sad", (1, 0.3), {"pose": "open"}),
                               ("actor", "beta", 1260, 610, 1.05, "sad", (-1, 0.3), {"pose": "clasp", "tear": True})], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("papa", "Papa", "ग़लती सबसे होती है। छुपाना सबसे बड़ी ग़लती है।", ["GALTI sabse hoti hai.", "CHHUPANA sabse badi galti hai."], "father hugging his son, warm"),
                ("beta", "Rahul", "अब कोई ऐप बिना पूछे नहीं, पापा।", ["Ab koi APP bina pooche nahi, Papa."], "teenager, relieved, crying softly")]),
    dict(kind="steps", steps_title="LOAN APP / BLACKMAIL: YAAD RAKHO",
         steps=["LOAN SIRF BANK / RBI-REGISTERED SE", "CONTACTS, GALLERY PERMISSION MAT DO", "BLACKMAIL PE EK PAISA MAT DO",
                "SCREENSHOT, RECORDING SAVE KARO", "1930 · CYBERCRIME.GOV.IN", "GHAR WALON KO TURANT BATAO"],
         lines=[("narr", "", "लोन सिर्फ़ बैंक या आर बी आई में रजिस्टर्ड कंपनी से लो। कोई ऐप कॉन्टैक्ट्स या गैलरी माँगे तो मत दो। ब्लैकमेल करें तो एक पैसा मत दो, देने से माँग बढ़ती है। स्क्रीनशॉट और रिकॉर्डिंग सेव करो। उन्नीस तीस पर कॉल करो या साइबर क्राइम डॉट जी ओ वी डॉट इन पर शिकायत करो। और घर वालों को तुरंत बताओ, डर ही उनका हथियार है।",
                 ["Loan sirf BANK / RBI-registered se lo.", "Contacts, GALLERY permission mat do.", "Blackmail pe EK PAISA mat do.",
                  "SCREENSHOT, recording save karo.", "1930 pe call ya cybercrime.gov.in.", "Ghar walon ko TURANT batao."], None)]),
    dict(kind="outro", layers=flat(("actor", "papa", 420, 590, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 600, 590, 0.62, "happy", (1, 0.2)),
                                   ("actor", "beta", 780, 600, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 950, 660, 0.48, "happy", (1, 0.2)), bg="flat-day"),
         cam=(1.04, 1.0, 0.4, 0.55), outro_title=[("AAP BATATE YA CHHUPATE?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप राहुल होते तो बताते या छुपाते? कमेंट में बताओ, और ये वीडियो हर उस बच्चे तक पहुँचाओ जिसके हाथ में फ़ोन है।",
                 ["Aap Rahul hote to BATAATE ya CHHUPAATE?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="5,000 Ka Loan, 12,000 Ki Dhamki: Rahul Chhupayega Ya Batayega? 😰📱 | Raat Ki Kahaani",
    description=("रात 1 बजे राहुल ने '5 मिनट में लोन' ऐप से 5,000 रुपये लिए — कॉन्टैक्ट्स और गैलरी 'अलाउ' करके। "
                 "सात दिन बाद धमकी: '12,000 दो, वरना तुम्हारी बिगाड़ी हुई फ़ोटो सबको जाएगी।' आप राहुल होते तो क्या करते?\n\n"
                 "✅ लोन ऐप ब्लैकमेल से कैसे बचें:\n"
                 "1. लोन सिर्फ़ बैंक या RBI में रजिस्टर्ड कंपनी से लो\n"
                 "2. कोई ऐप कॉन्टैक्ट्स / गैलरी की परमिशन माँगे तो मत दो\n"
                 "3. ब्लैकमेल करें तो एक पैसा मत दो — देने से माँग बढ़ती है\n"
                 "4. स्क्रीनशॉट, कॉल रिकॉर्डिंग, नंबर सेव करो\n"
                 "5. 1930 (नेशनल साइबर हेल्पलाइन) पर कॉल करो या cybercrime.gov.in पर शिकायत करो\n"
                 "6. घर वालों और रिश्तेदारों को तुरंत बताओ — कोई फ़ोटो आए तो वो नक़ली है\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #cybersafety #loanapp #2danimation"),
    tags=["loan app blackmail story", "raat ki kahani", "hindi animated story", "cyber safety hindi", "1930 cyber helpline",
          "loan app fraud", "emotional story hindi", "family story hindi", "teenager story hindi", "moral story hindi"]))

STORIES.append(LOAN)


# --------------------------------------------------------------------------- RK-11  immersion rod shock (storyboard: storyboards/rk11_bucket_mein_rod.md)
ROD = dict(slug="rk11_bucket_mein_rod", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                   text=[("BUCKET MEIN", "white", 140), ("CURRENT!", RED, 180)]),
           scenes=[
    dict(kind="story", layers=[("bg", "bathroom"), ("prop", "bucket", 900, 960, 1.0, {}),
                               ("actor", "mummy", 560, 600, 0.65, "happy", (1, 0.2), {"pose": "point"}),
                               ("actor", "beti", 1200, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.05, 0.5, 0.5), chips=[("SUBAH 6:30 · 8°C", "white", "#111", 0)],
         title=[("SUBAH 6:30", "white", 110), ("BUCKET MEIN ROD...", RED, 100)],
         lines=[("mummy", "Mummy", "रॉड लगा दी है, दस मिनट में पानी गरम। तब तक कोई पानी मत छूना।",
                 ["ROD laga di hai, das minute mein paani garam.", "Tab tak koi paani MAT chhoona."], "mother, busy morning"),
                ("beti", "Gudiya", "मैं पहले नहाऊँगी! स्कूल की बस आएगी।", ["Main PEHLE nahaungi!", "School ki BUS aayegi."], "little girl, hurried")]),
    dict(kind="story", layers=[("bg", "bathroom"), ("prop", "bucket", 900, 960, 1.0, {}),
                               ("actor", "beti", 1060, 700, 0.6, "pain", (-1, 0.2), {"pose": "point", "dir": -1, "still": True})],
         red=True, shake=(10, None), cam=(1.08, 1.16, 0.52, 0.6), chips=[("CURRENT!", RED, "white", 0)],
         lines=[("beti", "Gudiya", "गरम हुआ क्या... आह! मम्मी!", ["GARAM hua kya...", "...AAH! MUMMY!"], "little girl checking water then screaming in pain, frozen")]),
    dict(kind="story", layers=[("bg", "bathroom"), ("prop", "bucket", 900, 960, 1.0, {}),
                               ("actor", "beti", 1060, 700, 0.6, "pain", (-1, 0.2), {"pose": "point", "dir": -1, "still": True}),
                               ("actor", "beta", 300, 620, 0.62, "shock", (1, 0.2), {"pose": "point", "move": (300, 0, 0.0, 0.6), "walk": True})],
         red=True, cam=(1.0, 1.06, 0.5, 0.55),
         lines=[("beta", "Rahul", "गुड़िया! रुक, मैं खींचता हूँ!", ["GUDIYA!", "Ruk, main KHEENCHTA hoon!"], "teenager running in, panicking")]),
    dict(kind="choice", hold=2.8, a=("PAKDO, KHEENCHO", "jaldi chhudao"), b=("PEHLE BIJLI BAND", "main switch"),
         lines=[("narr", "", "आप क्या करते? गुड़िया को पकड़कर खींचते... या पहले बिजली बंद करते?",
                 ["Aap kya karte?", "Gudiya ko PAKAD ke kheenchte... ya pehle BIJLI band karte?"], ASK)]),
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "mummy", 1620, 600, 0.65, "shock", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 700, 620, 0.62, "shock", (1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.05, 0.7, 0.45), chips=[("MAIN SWITCH / MCB BAND", YEL, "#111", 1.0)], fx=[("thud", 1.6)],
         lines=[("mummy", "Mummy", "राहुल, छूना मत! तुम्हें भी करंट लगेगा! मैं मेन स्विच बंद करती हूँ!",
                 ["Rahul, CHHOONA mat! Tumhe bhi CURRENT lagega!", "Main MAIN SWITCH band karti hoon!"], "mother screaming, running to the switch box")]),
    dict(kind="story", layers=[("bg", "bathroom"), ("prop", "bucket", 900, 960, 1.0, {"on": False}),
                               ("prop", "stick", 760, 700, 1.3, {}),
                               ("actor", "beta", 600, 620, 0.62, "worried", (1, 0.2), {"pose": "point"})],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("SOOKHI LAKDI SE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बिजली गई! सूखी झाड़ू के डंडे से रॉड हटा दी!", ["Bijli GAYI!", "SOOKHI jhaadu ke dande se rod hata di!"], "teenager, breathless")]),
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "beti", 960, 900, 0.6, "sad", (1, 0.2), {"rot": 90, "still": True}),
                               ("actor", "beta", 640, 620, 0.62, "shock", (1, 0.2), {"pose": "cheeks"}),
                               ("actor", "mummy", 1300, 600, 0.65, "shock", (-1, 0.2), {"pose": "cheeks"})],
         red=True, cam=(1.0, 1.06, 0.5, 0.6),
         lines=[("beta", "Rahul", "गुड़िया! ये साँस नहीं ले रही, मम्मी!", ["GUDIYA!", "Ye SAANS nahi le rahi, Mummy!"], "teenager terrified, crying")]),
    dict(kind="choice", hold=2.8, a=("PAANI CHHIDKO", "hosh mein lao"), b=("108 + CPR", "seena dabao"),
         lines=[("narr", "", "आप क्या करते? पानी छिड़ककर होश में लाते... या एक सौ आठ बुलाकर सी पी आर देते?",
                 ["Aap kya karte?", "PAANI chhidak ke hosh mein laate... ya 108 + CPR?"], ASK)]),
    dict(kind="story", layers=close("mummy", "worried", "bathroom:blur", {"pose": "phone", "tear": True}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("108", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "हैलो, एक सौ आठ? नौ साल की बच्ची को करंट लगा है, साँस नहीं ले रही! सेक्टर नौ, टावर बी, पाँच सौ चार।",
                 ["Hello 108? NAU SAAL ki bachchi ko CURRENT laga hai, saans nahi le rahi!", "Sector 9, Tower B, 504."], "mother on the phone, crying but clear"),
                ("operator", "108", "एम्बुलेंस निकल गई है। सीने के बीच हथेली रखिए, ज़ोर से और तेज़ दबाइए, एक मिनट में सौ से एक सौ बीस बार। रुकिए मत।",
                 ["Ambulance nikal gayi hai. SEENE ke beech hatheli rakhiye...", "...zor se aur tez dabaiye, minute mein 100–120 baar. RUKIYE mat."], None)]),
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "beti", 960, 900, 0.6, "sad", (1, 0.2), {"rot": 90, "still": True}),
                               ("actor", "beta", 820, 720, 0.66, "worried", (1, 0.4), {"pose": "stop", "move": (0, 14, 0.0, 1.0)})],
         cam=(1.04, 1.1, 0.48, 0.65), chips=[("CPR: ZOR SE, TEZ, RUKO MAT", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "एक, दो, तीन, चार... स्कूल में सिखाया था... पाँच, छह, सात...", ["Ek, do, teen, chaar...", "...school mein sikhaya tha... paanch, chhah, saat..."],
                 "teenager counting chest compressions, crying, determined"),
                ("beti", "Gudiya", "खाँ... खाँ... भैया...", ["*khaans*... BHAIYA..."], "little girl coughing weakly, waking up")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 960, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 1140, 600, 0.62, "worried", (-1, 0.2)),
                               ("actor", "beti", 1520, 620, 0.5, "happy", (-1, 0.2), {"rot": 80, "still": True})],
         cam=(1.0, 1.04, 0.55, 0.5), chips=[("HOSPITAL", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "तुरंत बिजली बंद की और सी पी आर दिया, इसलिए बच गई। करंट के बाद दिल की जाँच ज़रूरी है, आज रात यहीं रखेंगे।",
                 ["TURANT bijli band ki aur CPR diya, isliye bach gayi.", "Current ke baad DIL ki jaanch zaroori hai, aaj raat yahin rakhenge."], "doctor, calm and kind")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "papa", 900, 600, 0.62, "sad", (1, 0.2), {"pose": "open", "tear": True}),
                               ("actor", "beta", 1100, 610, 0.6, "sad", (1, 0.2)),
                               ("actor", "beti", 1520, 620, 0.5, "happy", (-1, 0.2), {"rot": 80, "still": True})],
         cam=(1.0, 1.04, 0.6, 0.5),
         lines=[("papa", "Papa", "आज से रॉड चालू हो तो बाथरूम में कोई नहीं जाएगा। और घर में आर सी सी बी लगवा रहा हूँ।",
                 ["Aaj se ROD chalu ho to bathroom mein koi nahi jayega.", "Aur ghar mein RCCB lagwa raha hoon."], "father, emotional and firm"),
                ("beti", "Gudiya", "भैया ने बचाया!", ["BHAIYA ne bachaya!"], "little girl, weak but smiling")]),
    dict(kind="steps", steps_title="ROD / CURRENT: YAAD RAKHO",
         steps=["ROD CHALU? PAANI MAT CHHUO", "PEHLE SWITCH BAND, PLUG NIKALO", "CURRENT LAGE? CHHUO MAT, MAIN BAND",
                "SOOKHI LAKDI / PLASTIC SE ALAG", "SAANS NAHI? 108 + CPR", "RCCB LAGWAO · ISI MARK ROD"],
         lines=[("narr", "", "रॉड चालू हो तो पानी या बाल्टी मत छुओ। पहले स्विच बंद करो, प्लग निकालो, फिर छुओ। किसी को करंट लगे तो उसे छुओ मत, पहले मेन स्विच बंद करो। ज़रूरत हो तो सूखी लकड़ी या प्लास्टिक से अलग करो। साँस न चले तो एक सौ आठ बुलाओ और सी पी आर दो। घर में आर सी सी बी लगवाओ और आई एस आई मार्क वाली रॉड ही लो।",
                 ["Rod chalu? PAANI mat chhuo.", "Pehle SWITCH band, plug nikalo.", "Current lage? CHHUO mat, MAIN band.",
                  "SOOKHI lakdi / plastic se alag karo.", "Saans nahi? 108 + CPR.", "RCCB lagwao, ISI mark rod lo."], None)]),
    dict(kind="outro", layers=[("bg", "hospital"),
                               ("actor", "papa", 560, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 740, 600, 0.62, "happy", (1, 0.2)),
                               ("actor", "beta", 920, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1520, 620, 0.5, "happy", (-1, 0.2), {"rot": 80, "still": True})],
         cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("ROD WALA GHAR?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपके घर में भी रॉड से पानी गरम होता है? कमेंट में बताओ, और ये वीडियो अपने परिवार को भेजो।",
                 ["Aapke ghar mein bhi ROD se paani garam hota hai?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="Subah 6:30, Bucket Mein Rod: Gudiya Ko Current! Pakdoge Ya Switch? 😱⚡ | Raat Ki Kahaani",
    description=("ठंडी सुबह, बाथरूम में बाल्टी में रॉड लगी है। गुड़िया पानी गरम हुआ या नहीं, देखने के लिए हाथ डालती है — करंट! "
                 "राहुल उसे खींचने दौड़ता है… आप क्या करते?\n\n"
                 "✅ इमर्शन रॉड और करंट से बचाव:\n"
                 "1. रॉड चालू हो तो पानी या बाल्टी मत छुओ\n"
                 "2. पहले स्विच बंद करो, प्लग निकालो, फिर छुओ\n"
                 "3. किसी को करंट लगे तो उसे छुओ मत — पहले मेन स्विच / MCB बंद करो\n"
                 "4. ज़रूरत हो तो सूखी लकड़ी या प्लास्टिक से अलग करो\n"
                 "5. साँस न चले तो 108 बुलाओ और CPR दो (सीने के बीच, ज़ोर से, मिनट में 100–120 बार)\n"
                 "6. घर में RCCB लगवाओ और ISI मार्क वाली रॉड ही लो; करंट के बाद डॉक्टर को ज़रूर दिखाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #electricalsafety #wintersafety #2danimation"),
    tags=["immersion rod shock story", "raat ki kahani", "hindi animated story", "electric shock first aid hindi", "rod se current",
          "CPR hindi", "winter safety hindi", "suspense story hindi", "family story hindi", "moral story hindi"]))

STORIES.append(ROD)


# --------------------------------------------------------------------------- RK-12  puppy bite and rabies (storyboard: storyboards/rk12_gali_ka_pilla.md)
PILLA = dict(slug="rk12_gali_ka_pilla", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                   text=[("PILLE NE KAATA", "white", 130), ("HALDI LAGAOGE?", RED, 140)]),
             scenes=[
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "beta", 500, 640, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 760, 700, 0.5, "happy", (1, 0.2), {"pose": "point"}),
                               ("prop", "puppy", 1060, 960, 1.0, {})],
         cam=(1.0, 1.05, 0.45, 0.6), chips=[("DOPAHAR 2:00 · SCHOOL SE WAPSI", "white", "#111", 0)],
         title=[("DOPAHAR 2:00", "white", 110), ("GALI KA PILLA...", YEL, 110)],
         lines=[("beti", "Gudiya", "कितना प्यारा पिल्ला! आजा, आजा!", ["Kitna PYAARA pilla!", "Aaja, AAJA!"], "little girl delighted, cooing"),
                ("beta", "Rahul", "गुड़िया, गली के कुत्ते को मत छेड़। वो खाना खा रहा है।", ["Gudiya, gali ke kutte ko mat CHHED.", "Wo KHAANA kha raha hai."], "older brother, warning")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "beti", 860, 700, 0.5, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("prop", "puppy", 1060, 960, 1.0, {"angry": True, "flip": True})],
         red=True, shake=(8, 1.0), cam=(1.06, 1.14, 0.55, 0.65), chips=[("KAAT LIYA!", RED, "white", 0)], fx=[("dog_bark", 0.0)],
         lines=[("beti", "Gudiya", "आह! भैया! इसने काट लिया!", ["AAH! Bhaiya!", "Isne KAAT liya!"], "little girl crying out in pain")]),
    dict(kind="story", layers=close("beti", "sad", "street-day:blur", {"pose": "clutch", "tear": True}), cam=(1.0, 1.06, 0.5, 0.5),
         lines=[("beti", "Gudiya", "बस थोड़ा सा ख़ून है... छोटा सा पिल्ला था।", ["Bas thoda sa KHOON hai...", "...chhota sa PILLA tha."], "little girl sniffling, brave"),
                ("beta", "Rahul", "चल, जल्दी घर।", ["Chal, JALDI ghar."], "brother, worried")]),
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 420, 590, 0.62, "worried", (1, 0.2), {"pose": "point"}),
                               ("actor", "beti", 640, 660, 0.5, "sad", (-1, 0.2), {"pose": "clutch", "tear": True}),
                               ("actor", "papa", 900, 590, 0.62, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1100, 600, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.05, 0.45, 0.5),
         lines=[("mummy", "Mummy", "हल्दी और मिर्ची लगा देते हैं, ठीक हो जाएगा।", ["HALDI aur MIRCHI laga dete hain...", "...theek ho jayega."], "mother, caring, traditional"),
                ("papa", "Papa", "छोटा पिल्ला था, इंजेक्शन की क्या ज़रूरत? बस खरोंच है।", ["Chhota pilla tha, INJECTION ki kya zaroorat?", "Bas KHAROCH hai."], "father, casual, dismissive")]),
    dict(kind="choice", hold=2.8, a=("HALDI LAGAO", "bas kharoch hai"), b=("SAABUN + PAANI", "15 min, phir doctor"),
         lines=[("narr", "", "आप क्या करते? हल्दी लगाकर छोड़ देते... या साबुन पानी से धोकर डॉक्टर के पास जाते?",
                 ["Aap kya karte?", "HALDI laga ke chhod dete... ya SAABUN-PAANI se dho ke doctor?"], ASK)]),
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "beti", 560, 690, 0.52, "sad", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("prop", "tap_water", 470, 558, 1.0, {}),
                               ("actor", "mummy", 840, 600, 0.64, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1180, 610, 0.62, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.05, 0.45, 0.55), amb="river", chips=[("15 MINUTE · SAABUN + BEHTA PAANI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं मम्मी! टीचर ने बताया था, पहले साबुन और बहते पानी से पंद्रह मिनट धोना है। रेबीज़ छोटे पिल्ले से भी होता है।",
                 ["Nahi Mummy! Pehle SAABUN aur behte paani se 15 MINUTE dhona hai.", "RABIES chhote pille se bhi hota hai."], "teenager firm, urgent"),
                ("mummy", "Mummy", "ठीक है... हाथ नल के नीचे रख बेटा।", ["Theek hai...", "...haath NAL ke neeche rakh beta."], "mother, now careful")]),
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 600, 590, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 860, 600, 0.6, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.06, 0.45, 0.5),
         lines=[("papa", "Papa", "आज इतवार है। कल चलेंगे डॉक्टर के पास।", ["Aaj ITWAAR hai.", "KAL chalenge doctor ke paas."], "father, lazy Sunday tone"),
                ("beta", "Rahul", "पापा, टीका उसी दिन लगना चाहिए! सरकारी अस्पताल में इतवार को भी लगता है।",
                 ["Papa, TEEKA usi din lagna chahiye!", "SARKARI hospital mein itwaar ko bhi lagta hai."], "teenager, pleading")]),
    dict(kind="choice", hold=2.8, a=("KAL DEKHENGE", "itwaar hai"), b=("AAJ HI TEEKA", "anti-rabies"),
         lines=[("narr", "", "आप क्या करते? कल देखते... या आज ही एंटी रेबीज़ टीका लगवाते?",
                 ["Aap kya karte?", "KAL dekhte... ya AAJ hi anti-rabies teeka?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 670, 0.5, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 1140, 600, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SARKARI HOSPITAL · ANTI-RABIES", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "अच्छा किया आज ही आए, और घाव धोया। हल्दी, मिर्ची, तेल कभी मत लगाना।",
                 ["Achha kiya AAJ hi aaye, aur ghaav dhoya.", "HALDI, MIRCHI, TEL kabhi mat lagana."], "doctor, warm and firm"),
                ("doctor", "Doctor", "आज पहली डोज़। बाक़ी डोज़ कार्ड पर लिखी तारीख़ों पर, एक भी छूटनी नहीं चाहिए।",
                 ["Aaj PEHLI dose.", "Baaki doses CARD pe likhi taareekhon pe, ek bhi CHHOOTNI nahi chahiye."], "doctor, clear")]),
    dict(kind="story", layers=[("bg", "hospital:blur"),
                               ("actor", "papa", 680, 600, 1.1, "sad", (1, 0.3), {"pose": "open", "tear": True}),
                               ("actor", "beti", 1260, 700, 0.95, "worried", (-1, 0.3), {"pose": "clutch"})], cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("beti", "Gudiya", "पापा, इंजेक्शन से डर लगता है...", ["Papa, INJECTION se dar lagta hai..."], "little girl, scared"),
                ("papa", "Papa", "रेबीज़ से ज़्यादा नहीं, बेटा। आज मैं ही लापरवाही कर रहा था।", ["RABIES se zyada nahi, beta.", "Aaj main hi LAAPARWAAHI kar raha tha."], "father, emotional, hugging")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "beti", 600, 700, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 800, 640, 0.6, "happy", (1, 0.2)),
                               ("prop", "puppy", 1400, 960, 0.9, {"flip": True})],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("EK HAFTE BAAD", "white", "#111", 0)],
         lines=[("beta", "Rahul", "पापा ने नगर निगम को फ़ोन किया है, इस पिल्ले का भी टीका लगेगा।", ["Papa ne NAGAR NIGAM ko phone kiya hai...", "...is pille ka bhi TEEKA lagega."], "teenager, cheerful"),
                ("beti", "Gudiya", "बाय पिल्ले! दूर से!", ["Bye pille!", "DOOR se!"], "little girl laughing, waving")]),
    dict(kind="steps", steps_title="KUTTA KAATE TO: YAAD RAKHO",
         steps=["GALI KE JAANWAR KO MAT CHHEDO", "15 MIN SAABUN + BEHTA PAANI", "HALDI, MIRCHI, TEL MAT LAGAO",
                "USI DIN ANTI-RABIES TEEKA", "SAARI DOSES TAAREEKH PE", "KHAROCH / CHAATNA BHI: DOCTOR"],
         lines=[("narr", "", "गली के जानवर को मत छेड़ो, ख़ासकर जब वो खा रहा हो या सो रहा हो। कुत्ता या बिल्ली काटे या खरोंचे तो घाव को साबुन और बहते पानी से पंद्रह मिनट धोओ। हल्दी, मिर्ची या तेल मत लगाओ। उसी दिन अस्पताल जाकर एंटी रेबीज़ टीका लगवाओ, सरकारी अस्पताल में ये मुफ़्त मिलता है। सारी डोज़ कार्ड की तारीख़ों पर पूरी करो। छोटी खरोंच हो, तब भी डॉक्टर को दिखाओ।",
                 ["Gali ke jaanwar ko mat CHHEDO.", "15 minute SAABUN aur behte paani se dho.", "HALDI, MIRCHI, TEL mat lagao.",
                  "USI DIN anti-rabies teeka.", "Saari DOSES card ki taareekh pe.", "Chhoti KHAROCH ho to bhi doctor ko dikhao."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "papa", 420, 640, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 600, 640, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 780, 645, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 940, 700, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("AAPKE YAHAN KYA LAGATE?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके यहाँ कुत्ता काटने पर क्या लगाते हैं? कमेंट में बताओ, और ये वीडियो अपने परिवार तक पहुँचाओ।",
                 ["Aapke yahan kutta kaatne pe KYA lagaate hain?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="Gali Ke Pille Ne Kaata: Haldi Lagaoge Ya Teeka? 😢🐶 | Raat Ki Kahaani",
    description=("स्कूल से लौटते हुए गुड़िया ने गली के प्यारे पिल्ले को छेड़ा… और उसने काट लिया। मम्मी कहती हैं हल्दी-मिर्ची लगा दो, "
                 "पापा कहते हैं 'बस खरोंच है, कल देखेंगे।' आप क्या करते?\n\n"
                 "✅ कुत्ता / बिल्ली काटे या खरोंचे तो:\n"
                 "1. गली के जानवर को मत छेड़ो, ख़ासकर खाते या सोते समय\n"
                 "2. घाव को साबुन और बहते पानी से 15 मिनट धोओ\n"
                 "3. हल्दी, मिर्ची, तेल या चूना मत लगाओ, कसकर पट्टी मत बाँधो\n"
                 "4. उसी दिन एंटी-रेबीज़ टीका लगवाओ (सरकारी अस्पताल में मुफ़्त)\n"
                 "5. सारी डोज़ कार्ड पर लिखी तारीख़ों पर पूरी करो\n"
                 "6. छोटी खरोंच या घाव पर चाटना भी हो, तो डॉक्टर को दिखाओ — रेबीज़ के लक्षण आने के बाद इलाज नहीं होता\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #rabies #dogbite #2danimation"),
    tags=["dog bite story", "raat ki kahani", "hindi animated story", "rabies hindi", "kutta kaate to kya kare",
          "anti rabies vaccine", "emotional story hindi", "family story hindi", "health awareness hindi", "moral story hindi"]))

STORIES.append(PILLA)


# --------------------------------------------------------------------------- RK-13  kite on the wire, glass manjha (storyboard: storyboards/rk13_patang_aur_taar.md)
def roof(extra=()):
    return [("bg", "rooftop"), *extra]


PATANG = dict(slug="rk13_patang_aur_taar", thumb=dict(scene=1, face=("beta", "shock", 1660, 600, 1.0),
                                                      text=[("PATANG TAAR MEIN", "white", 120), ("ROD SE NIKAALOGE?", RED, 120)]),
              scenes=[
    dict(kind="story", layers=roof([("prop", "kite", 900, 260, 1.0, {"x1": 640, "y1": 640}),
                                    ("actor", "beta", 600, 640, 0.6, "happy", (1, 0.3), {"pose": "point"}),
                                    ("actor", "dost", 860, 650, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                                    ("actor", "sunny", 1100, 650, 0.6, "happy", (-1, 0.2))]),
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("MAKAR SANKRANTI · DOPAHAR 3:00", "white", "#111", 0)],
         title=[("SANKRANTI", "white", 110), ("CHHAT PE PATANG...", YEL, 100)],
         lines=[("dost", "Monu", "ये देखो चाइनीज़ मांझा! सबकी काट देगा!", ["Ye dekho CHINESE MANJHA!", "Sabki KAAT dega!"], "boastful teenage boy"),
                ("beta", "Rahul", "ये तो बैन है यार, काँच वाला...", ["Ye to BAN hai yaar...", "...KAANCH wala..."], "teenager, uneasy"),
                ("sunny", "Sunny", "अरे कुछ नहीं होता, उड़ा!", ["Arre kuchh NAHI hota, uda!"], "easy-going teenager")]),
    dict(kind="story", layers=roof([("prop", "kite", 960, 300, 1.0, {}),
                                    ("actor", "beta", 600, 640, 0.6, "shock", (1, 0.3), {"pose": "point"}),
                                    ("actor", "dost", 860, 650, 0.6, "worried", (1, 0.3), {"pose": "point", "move": (60, 0), "walk": True}),
                                    ("prop", "iron_rod", 1045, 745, 0.95, {"sparks": True, "move": (60, 0)})]),
         cam=(1.0, 1.06, 0.5, 0.45), chips=[("PATANG TAAR MEIN ATAKI", RED, "white", 0)],
         lines=[("beta", "Rahul", "अरे! मेरी पतंग तार में अटक गई!", ["Arre! Meri PATANG taar mein atak gayi!"], "teenager disappointed"),
                ("dost", "Monu", "रुक, इस लोहे की रॉड से निकाल देता हूँ!", ["Ruk, is LOHE ki rod se nikaal deta hoon!"], "teenager eager, reaching up")]),
    dict(kind="choice", hold=2.8, a=("ROD SE NIKAALO", "bas ek second"), b=("CHHOD DO", "taar ke paas mat jao"),
         lines=[("narr", "", "आप क्या करते? लोहे की रॉड से पतंग निकालते... या पतंग छोड़ देते?",
                 ["Aap kya karte?", "LOHE ki rod se nikaalte... ya patang CHHOD dete?"], ASK)]),
    dict(kind="story", layers=roof([("actor", "beta", 760, 640, 0.62, "shock", (1, 0.3), {"pose": "stop"}),
                                    ("actor", "dost", 1000, 650, 0.6, "worried", (-1, 0.2), {"pose": "clasp"})]),
         cam=(1.04, 1.1, 0.5, 0.6), red=True, chips=[("11,000 VOLT", RED, "white", 0)],
         lines=[("beta", "Rahul", "नहीं मोनू! लोहे की रॉड करंट खींच लेगी! ये हाई वोल्टेज तार है। पतंग छोड़ दे।",
                 ["NAHI Monu! LOHE ki rod CURRENT kheench legi!", "Ye HIGH VOLTAGE taar hai. Patang chhod de."], "teenager shouting, grabbing the rod"),
                ("dost", "Monu", "सौ रुपये की पतंग थी...", ["SAU RUPAYE ki patang thi..."], "teenager sulking"),
                ("beta", "Rahul", "जान सौ रुपये की नहीं है।", ["JAAN sau rupaye ki nahi hai."], "teenager, firm, quiet")]),
    dict(kind="story", layers=roof([("prop", "kite", 300, 380, 0.9, {"colour": "#f2c94c"}),
                                    ("actor", "sunny", 760, 640, 0.6, "happy", (-1, 0.3), {"pose": "point", "dir": -1, "move": (-380, 0, 0.0, 0.7), "walk": True}),
                                    ("actor", "beti", 1300, 700, 0.5, "shock", (-1, 0.2), {"pose": "cheeks"})]),
         shake=(6, 1.5), cam=(1.0, 1.06, 0.35, 0.6), chips=[("CHHAT KI KINAARI!", RED, "white", 1.0)],
         lines=[("sunny", "Sunny", "कटी पतंग! मेरी है! मेरी है!", ["KATI patang!", "Meri hai! MERI hai!"], "teenager running backwards, excited"),
                ("beti", "Gudiya", "सनी भैया! पीछे दीवार नहीं है! रुको!", ["Sunny bhaiya! PEECHHE deewaar nahi hai!", "RUKO!"], "little girl screaming")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "papa", 760, 640, 0.62, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("prop", "manjha_line", 760, 730, 1.0, {"cut": True}),
                               ("actor", "kaka", 1080, 640, 0.6, "shock", (-1, 0.2), {"pose": "stop", "move": (-80, 0, 0.0, 0.5), "walk": True})],
         red=True, shake=(6, 1.0), cam=(1.04, 1.1, 0.5, 0.55), chips=[("NEECHE SADAK PE · MANJHA", RED, "white", 0)], fx=[("brakes", 0.0)],
         lines=[("papa", "Papa", "आह! गले में धागा... कट गया!", ["AAH! Gale mein DHAAGA...", "...KAT gaya!"], "man in pain, shocked, holding his neck")]),
    dict(kind="choice", hold=2.8, a=("JHATKE SE KHEENCHO", "dhaaga hatao"), b=("RUKO, DHEERE NIKAALO", "saaf kapda dabao"),
         lines=[("narr", "", "आप क्या करते? धागा झटके से खींचते... या रुककर धीरे से निकालते और कपड़ा दबाते?",
                 ["Aap kya karte?", "JHATKE se kheenchte... ya DHEERE nikaal ke kapda dabaate?"], ASK)]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "papa", 760, 640, 0.62, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("actor", "kaka", 1000, 640, 0.6, "worried", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beta", 1300, 645, 0.58, "shock", (-1, 0.2), {"move": (-120, 0, 0.0, 0.5), "walk": True})],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("SAAF KAPDA · DABAAO", YEL, "#111", 0)],
         lines=[("kaka", "Kaka", "खींचो मत! रुको... धीरे से उठाओ... ये साफ़ कपड़ा ज़ोर से दबाओ।", ["KHEENCHO mat! Ruko... DHEERE se uthao...", "...ye SAAF kapda zor se dabao."], "old neighbour, calm and quick"),
                ("beta", "Rahul", "पापा! ये मोनू का मांझा है...", ["PAPA!", "Ye Monu ka MANJHA hai..."], "teenager running, horrified")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 960, 600, 0.62, "sad", (-1, 0.2), {"bandage": "neck"}),
                               ("actor", "beta", 1150, 610, 0.6, "sad", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("doctor", "Doctor", "तीन टाँके लगे हैं। आप धीरे चल रहे थे, इसलिए बच गए। हर संक्रांति पर गला कटने के केस आते हैं।",
                 ["TEEN taanke lage hain. Aap DHEERE chal rahe the, isliye bach gaye.", "Har Sankranti pe GALA katne ke case aate hain."], "doctor, serious")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "dost", 700, 610, 0.6, "sad", (1, 0.2), {"pose": "clasp", "tear": True}),
                               ("actor", "papa", 960, 600, 0.62, "happy", (-1, 0.2), {"pose": "open", "bandage": "neck"}),
                               ("actor", "beta", 1150, 610, 0.6, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.04, 0.5, 0.5),
         lines=[("dost", "Monu", "अंकल सॉरी... वो मांझा मेरा था।", ["Uncle SORRY...", "...wo manjha MERA tha."], "teenager crying, ashamed"),
                ("papa", "Papa", "ग़लती मानी, यही बड़ी बात है। आज से सिर्फ़ सूती धागा।", ["Galti MAANI, yahi badi baat hai.", "Aaj se sirf SOOTI dhaaga."], "father, kind"),
                ("beta", "Rahul", "और उन्नीस बारह पर तार वाली पतंग की शिकायत कर दी है।", ["Aur 1912 pe TAAR wali patang ki", "...SHIKAYAT kar di hai."], "teenager, proud")]),
    dict(kind="story", layers=roof([("prop", "kite", 760, 340, 1.0, {"x1": 640, "y1": 640, "colour": "#3fa7e0"}),
                                    ("actor", "beta", 600, 640, 0.6, "happy", (1, 0.3), {"pose": "point"}),
                                    ("actor", "beti", 820, 700, 0.5, "happy", (1, 0.2), {"pose": "open"})]),
         cam=(1.0, 1.04, 0.45, 0.55), chips=[("AGLE DIN · SOOTI DHAAGA", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "भैया, कल मैदान में उड़ाएँगे? वहाँ तार नहीं हैं!", ["Bhaiya, kal MAIDAAN mein udaayenge?", "Wahan TAAR nahi hain!"], "little girl, cheerful"),
                ("beta", "Rahul", "पक्का!", ["PAKKA!"], "teenager smiling")]),
    dict(kind="steps", steps_title="PATANG / MANJHA: YAAD RAKHO",
         steps=["CHINESE / KAANCH MANJHA NAHI", "TAAR MEIN PATANG? CHHOD DO", "LOHE KI ROD, GEELA DHAAGA TAAR SE DOOR",
                "CHHAT KI KINAARI SE DOOR, MAIDAN MEIN", "BIKE PE GALA DHAKO, DHEERE CHALO", "1912 BIJLI · 108 GHAAV"],
         lines=[("narr", "", "चाइनीज़ या काँच वाला मांझा मत लो, ये बैन है और जान ले लेता है, सूती धागा लो। पतंग तार में अटक जाए तो छोड़ दो। लोहे की रॉड, गीला धागा या डंडा तार के पास मत ले जाओ। छत की किनारी से दूर रहो, हो सके तो खुले मैदान में उड़ाओ। बाइक पर गला ढककर और धीरे चलो। तार की शिकायत के लिए उन्नीस बारह, और घाव हो तो साफ़ कपड़ा दबाकर एक सौ आठ।",
                 ["CHINESE / kaanch manjha nahi, SOOTI dhaaga.", "Taar mein patang? CHHOD do.", "LOHE ki rod, geela dhaaga taar se DOOR.",
                  "Chhat ki KINAARI se door, maidan mein udao.", "Bike pe GALA dhako, dheere chalo.", "1912 bijli, ghaav pe kapda dabao, 108."], None)]),
    dict(kind="outro", layers=roof([("prop", "kite", 760, 340, 1.0, {"x1": 640, "y1": 640, "colour": "#3fa7e0"}),
                                    ("actor", "papa", 420, 640, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "beta", 600, 645, 0.58, "happy", (1, 0.2), {"pose": "point"}),
                                    ("actor", "dost", 780, 650, 0.58, "happy", (1, 0.2)),
                                    ("actor", "beti", 940, 700, 0.48, "happy", (1, 0.2))]),
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("SANKRANTI SAFE!", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप संक्रांति पर कौन सा धागा लेते हैं? कमेंट में बताओ, और सबको सूती धागे की याद दिलाओ।",
                 ["Aap Sankranti pe KAUN sa dhaaga lete hain?", "COMMENT karo, aur SOOTI dhaage ki yaad dilao."], None)]),
], seo=dict(
    title="Sankranti Pe Patang Taar Mein Atki: Lohe Ki Rod Se Nikaaloge? 😱🪁 | Raat Ki Kahaani",
    description=("मकर संक्रांति, छत पर पतंगबाज़ी। मोनू चाइनीज़ मांझा लाया है, राहुल की पतंग बिजली के तार में अटक गई, "
                 "और मोनू लोहे की रॉड लेकर दौड़ा… नीचे सड़क पर पापा स्कूटर से आ रहे हैं। आप क्या करते?\n\n"
                 "✅ पतंग उड़ाते समय:\n"
                 "1. चाइनीज़ / काँच वाला मांझा मत लो — ये बैन है और गला काट देता है; सूती धागा लो\n"
                 "2. पतंग तार में अटके तो छोड़ दो\n"
                 "3. लोहे की रॉड, गीला धागा या डंडा बिजली के तार के पास मत ले जाओ\n"
                 "4. छत की किनारी से दूर रहो; हो सके तो खुले मैदान में उड़ाओ\n"
                 "5. संक्रांति के दिनों में बाइक / स्कूटर पर गला ढको और धीरे चलो\n"
                 "6. तार की शिकायत 1912 पर; मांझे से घाव हो तो झटके से मत खींचो, साफ़ कपड़ा दबाओ और 108\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #makarsankranti #kitesafety #2danimation"),
    tags=["makar sankranti story", "raat ki kahani", "hindi animated story", "chinese manjha", "patang safety",
          "kite flying safety hindi", "thriller story hindi", "family story hindi", "electric wire safety", "moral story hindi"]))

STORIES.append(PATANG)


# --------------------------------------------------------------------------- RK-14  "digital arrest" video-call scam (storyboard: storyboards/rk14_digital_arrest.md)
def ghar(*actors, bg="flat-day"):
    return [("bg", bg), *actors]


def call(mood="worried", opts=None):
    return close("nakli", mood, "office-night:blur", {"pose": "point", **(opts or {})})


DIGITAL = dict(slug="rk14_digital_arrest", thumb=dict(scene=1, face=("kaka", "shock", 1660, 600, 1.0),
                                                      text=[("VIDEO CALL PE", "white", 130), ("ARREST?!", RED, 170)]),
               scenes=[
    dict(kind="story", layers=ghar(("actor", "kaka", 760, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.06, 0.4, 0.5), chips=[("DOPAHAR 12:00 · DADAJI AKELE", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         title=[("DOPAHAR 12:00", "white", 110), ("CBI KA VIDEO CALL...", RED, 100)],
         lines=[("kaka", "Dadaji", "हैलो? वीडियो कॉल? कौन बोल रहे हैं?", ["Hello? VIDEO CALL?", "Kaun bol rahe hain?"], "old man answering a phone, puzzled"),
                ("nakli", "Nakli officer", "मैं सीबीआई से इंस्पेक्टर राठौर। आपके आधार से एक पार्सल पकड़ा गया है, उसमें ड्रग्स हैं।",
                 ["Main CBI se Inspector Rathore.", "Aapke AADHAAR se ek parcel pakda gaya hai... usmein DRUGS hain."], "fake officer, stern and official")]),
    dict(kind="story", layers=call("worried"), cam=(1.0, 1.06, 0.5, 0.5), red=True, chips=[("NAKLI 'CBI' · NAKLI THANA", RED, "white", 0)],
         lines=[("nakli", "Nakli officer", "आप डिजिटल अरेस्ट में हैं। कैमरा बंद मत करना, किसी को बताया तो सीधा जेल।",
                 ["Aap DIGITAL ARREST mein hain.", "Camera band mat karna... kisi ko BATAYA to seedha JAIL."], "fake officer, threatening, slow")]),
    dict(kind="story", layers=close("kaka", "shock", "flat-day:blur", {"pose": "phone"}), cam=(1.0, 1.08, 0.5, 0.5), shake=(4, 0.8),
         lines=[("kaka", "Dadaji", "जेल? मैंने तो कभी कोई पार्सल नहीं भेजा... पैंतीस साल मास्टरी की है मैंने!",
                 ["JAIL? Maine to kabhi koi parcel nahi bheja...", "...35 SAAL mastari ki hai maine!"], "retired teacher, frightened, voice shaking")]),
    dict(kind="story", layers=call("happy", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.5), chips=[("'VERIFICATION' KE NAAM PE", RED, "white", 0)],
         lines=[("nakli", "Nakli officer", "घबराइए मत। अपनी एफ़डी के पैसे इस सरकारी खाते में डाल दीजिए, जाँच के बाद वापस मिल जाएँगे।",
                 ["Ghabraaiye mat.", "Apni FD ke paise is SARKARI khaate mein daal dijiye... jaanch ke baad WAPAS mil jaayenge."], "fake officer, suddenly sweet and reassuring")]),
    dict(kind="choice", hold=2.8, a=("PAISE BHEJ DO", "jail se bach jaoge"), b=("CALL KAATO", "ghar walon ko batao"),
         lines=[("narr", "", "आप दादाजी की जगह होते तो क्या करते? पैसे भेजकर बात ख़त्म करते... या कॉल काटकर घर वालों को बताते?",
                 ["Aap Dadaji ki jagah hote to?", "PAISE bhej ke baat khatam... ya CALL kaat ke ghar walon ko batate?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "kaka", 640, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 1000, 610, 0.6, "shock", (-1, 0.2), {"pose": "stop", "move": (-100, 0, 0.0, 0.5), "walk": True})),
         cam=(1.0, 1.06, 0.45, 0.5), chips=[("RAHUL COLLEGE SE LAUTA", "white", "#111", 0)],
         lines=[("beta", "Rahul", "दादाजी, आप पसीने में क्यों हो? किससे बात कर रहे हो?", ["Dadaji, aap PASEENE mein kyon ho?", "Kisse baat kar rahe ho?"], "grandson, worried"),
                ("nakli", "Nakli officer", "कौन आया? फ़ोन मत देना किसी को! वरना वारंट निकल जाएगा!", ["KAUN aaya?", "Phone mat dena kisi ko! Warna WARRANT nikal jayega!"], "fake officer, panicking, shouting")]),
    dict(kind="story", layers=close("beta", "worried", "flat-day:blur", {"pose": "stop"}), cam=(1.0, 1.06, 0.5, 0.5), chips=[("'DIGITAL ARREST' JAISA KUCHH NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "दादाजी, कॉल काटो! पुलिस या सीबीआई कभी वीडियो कॉल पर गिरफ़्तार नहीं करती। डिजिटल अरेस्ट जैसा कुछ होता ही नहीं।",
                 ["Dadaji, CALL KAATO!", "Police ya CBI kabhi video call pe GIRAFTAAR nahi karti. DIGITAL ARREST jaisa kuchh hota hi nahi."], "grandson, firm and fast"),
                ("kaka", "Dadaji", "पर वो वर्दी में था... आईडी कार्ड भी दिखाया...", ["Par wo VARDI mein tha...", "...ID CARD bhi dikhaya..."], "old man, confused")]),
    dict(kind="story", layers=ghar(("actor", "kaka", 640, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp"}),
                                   ("actor", "beta", 900, 610, 0.6, "worried", (-1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.05, 0.45, 0.5), chips=[("1930 · CYBER HELPLINE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "वर्दी और आईडी, सब नक़ली बनते हैं। मैं उन्नीस तीस पर शिकायत कर रहा हूँ।", ["VARDI aur ID, sab NAKLI bante hain.", "Main 1930 pe SHIKAYAT kar raha hoon."], "grandson, calm now"),
                ("kaka", "Dadaji", "मैं तो एफ़डी तुड़वाने वाला था... बेटा, मुझे शर्म आ रही है।", ["Main to FD TUDWAANE wala tha...", "...beta, mujhe SHARAM aa rahi hai."], "old man, ashamed, emotional")]),
    dict(kind="choice", hold=2.8, a=("CHUP RAHO", "sharam ki baat hai"), b=("SABKO BATAO", "doosre bhi bachein"),
         lines=[("narr", "", "आप क्या करते? शर्म के मारे चुप रहते... या सबको बताते ताकि दूसरे भी बचें?",
                 ["Aap kya karte?", "SHARAM ke maare chup... ya SABKO batate taaki doosre bhi bachein?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "papa", 500, 590, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                                   ("actor", "kaka", 760, 600, 0.62, "sad", (1, 0.2)),
                                   ("actor", "mummy", 1020, 590, 0.62, "worried", (-1, 0.2)),
                                   ("actor", "beta", 1240, 610, 0.6, "happy", (-1, 0.2), {"pose": "phone"})), cam=(1.0, 1.04, 0.5, 0.5),
         chips=[("SHAAM · PURA PARIVAAR", "white", "#111", 0)],
         lines=[("papa", "Papa", "पापा, शर्म उनको आनी चाहिए जो बुज़ुर्गों को डराते हैं। आपने पैसे नहीं भेजे, यही जीत है।",
                 ["Papa, SHARAM unko aani chahiye jo buzurgon ko daraate hain.", "Aapne paise NAHI bheje... yahi JEET hai."], "son speaking to his old father, warm"),
                ("kaka", "Dadaji", "कल पार्क में सब बुज़ुर्गों को बताऊँगा। अब कोई मास्टरजी नहीं डरेगा।", ["Kal PARK mein sab buzurgon ko bataunga.", "Ab koi masterji NAHI darega."], "old man, smiling, proud again")]),
    dict(kind="steps", steps_title="'DIGITAL ARREST' CALL: YAAD RAKHO",
         steps=["DIGITAL ARREST JAISA KOI KAANOON NAHI", "VIDEO CALL PE ARREST NAHI HOTA", "'VERIFICATION' KE LIYE PAISA KABHI NAHI",
                "CALL KAATO, GHAR WALON KO BATAO", "AADHAAR, OTP, BANK DETAIL MAT DO", "1930 · cybercrime.gov.in"],
         lines=[("narr", "", "डिजिटल अरेस्ट जैसा कोई क़ानून नहीं है। पुलिस, सीबीआई या कोई भी एजेंसी वीडियो कॉल पर गिरफ़्तार नहीं करती, और जाँच के नाम पर कभी पैसे नहीं माँगती। कोई डराए, चुप रहने को कहे, तो तुरंत कॉल काटो और घर वालों को बताओ। आधार, ओटीपी या बैंक की जानकारी मत दो। शिकायत उन्नीस तीस पर या साइबर क्राइम डॉट जीओवी डॉट इन पर करो।",
                 ["DIGITAL ARREST jaisa koi kaanoon NAHI.", "Police / CBI video call pe arrest NAHI karti.", "Jaanch ke naam pe PAISA kabhi nahi.",
                  "Daraaye to CALL KAATO, ghar walon ko batao.", "AADHAAR, OTP, bank detail mat do.", "Shikayat: 1930 ya cybercrime.gov.in"], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "kaka", 620, 600, 0.6, "happy", (1, 0.2)),
                                   ("actor", "mummy", 820, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 1000, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"})),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("DADA-DADI KO DIKHAO", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "ये वीडियो अपने दादा-दादी और नाना-नानी को ज़रूर दिखाओ। आपके घर किसी को ऐसा कॉल आया है? कमेंट में बताओ।",
                 ["Ye video apne DADA-DADI, NANA-NANI ko zaroor dikhao.", "Aapke ghar aisa CALL aaya hai? COMMENT karo."], None)]),
], seo=dict(
    title="Dadaji Ko Video Call Pe 'Digital Arrest' 😨📱 Paise Bhejoge? | Raat Ki Kahaani",
    description=("दोपहर बारह बजे, दादाजी घर पर अकेले। वीडियो कॉल पर 'सीबीआई इंस्पेक्टर' कहता है कि उनके आधार से ड्रग्स का पार्सल पकड़ा गया है, "
                 "वो 'डिजिटल अरेस्ट' में हैं, और बचना है तो एफ़डी के पैसे 'सरकारी खाते' में भेजो। आप क्या करते?\n\n"
                 "✅ ऐसा कॉल आए तो:\n"
                 "1. 'डिजिटल अरेस्ट' जैसा कोई क़ानून नहीं है\n"
                 "2. पुलिस, सीबीआई, ईडी या कस्टम्स वीडियो कॉल पर गिरफ़्तार नहीं करते\n"
                 "3. जाँच या 'वेरिफ़िकेशन' के नाम पर कोई एजेंसी पैसे नहीं माँगती\n"
                 "4. कोई डराए या चुप रहने को कहे तो कॉल काटो और घर वालों को बताओ\n"
                 "5. आधार, ओटीपी, बैंक या कार्ड की जानकारी मत दो\n"
                 "6. शिकायत: 1930 (साइबर हेल्पलाइन) या cybercrime.gov.in — पैसे चले गए हों तो तुरंत, जितनी जल्दी उतना अच्छा\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #digitalarrest #cyberfraud #2danimation"),
    tags=["digital arrest scam", "raat ki kahani", "hindi animated story", "cyber fraud hindi", "1930 helpline",
          "fake cbi call", "senior citizen fraud", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(DIGITAL)


# --------------------------------------------------------------------------- RK-15  child chokes on a coin (storyboard: storyboards/rk15_sikka_gale_mein.md)
SIKKA = dict(slug="rk15_sikka_gale_mein", thumb=dict(scene=2, face=("mummy", "shock", 1660, 600, 1.0),
                                                     text=[("SIKKA GALE MEIN", "white", 130), ("PAANI PILAOGE?", RED, 140)]),
             scenes=[
    dict(kind="story", layers=ghar(("actor", "beti", 700, 680, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 1100, 590, 0.62, "happy", (-1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("SHAAM 5:00 · GULLAK KHULI", "white", "#111", 0)],
         title=[("SHAAM 5:00", "white", 110), ("EK SIKKA...", YEL, 110)],
         lines=[("beti", "Gudiya", "मम्मी, देखो! गुल्लक में पचास रुपये के सिक्के! मैं जादू दिखाऊँ? सिक्का ग़ायब!",
                 ["Mummy, dekho! GULLAK mein pachaas rupaye ke sikke!", "Main JAADU dikhaun? Sikka GAAYAB!"], "little girl excited, playful"),
                ("mummy", "Mummy", "हाँ हाँ, बस मुँह में मत डालना।", ["Haan haan...", "...bas MUNH mein mat daalna."], "mother distracted, looking at her phone")]),
    dict(kind="story", layers=ghar(("actor", "beti", 760, 680, 0.5, "shock", (1, 0.2), {"pose": "clutch"}),
                                   ("actor", "mummy", 1060, 590, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         red=True, shake=(6, 1.2), cam=(1.06, 1.14, 0.45, 0.6), chips=[("NA KHAANSI · NA AAWAAZ", RED, "white", 0)],
         lines=[("mummy", "Mummy", "गुड़िया? गुड़िया! बोल क्यों नहीं रही? सिक्का निगल लिया?!", ["Gudiya? GUDIYA!", "Bol kyon nahi rahi? Sikka NIGAL liya?!"], "mother screaming in panic")]),
    dict(kind="story", layers=ghar(("actor", "aurat", 500, 600, 0.6, "worried", (1, 0.2), {"pose": "point"}),
                                   ("actor", "beti", 760, 680, 0.5, "shock", (1, 0.2), {"pose": "clutch"}),
                                   ("actor", "mummy", 1060, 590, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         cam=(1.0, 1.06, 0.45, 0.55),
         lines=[("aurat", "Padosan", "पानी पिलाओ! केला खिलाओ, नीचे चला जाएगा! या उँगली डालकर निकालो!",
                 ["PAANI pilao! KELA khilao, neeche chala jayega!", "Ya UNGLI daal ke nikaalo!"], "neighbour woman, panicking, giving bad advice fast")]),
    dict(kind="choice", hold=2.8, a=("PAANI / UNGLI", "jaldi neeche karo"), b=("PEETH PE 5 THAPKI", "phir pet pe dabao"),
         lines=[("narr", "", "आप क्या करते? पानी पिलाते या उँगली डालते... या पीठ पर ज़ोर से पाँच थपकी देते?",
                 ["Aap kya karte?", "PAANI pilaate ya UNGLI daalte... ya PEETH pe zor se paanch thapki?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beta", 640, 610, 0.62, "worried", (1, 0.2), {"pose": "stop", "move": (80, 0, 0.0, 0.4), "walk": True}),
                                   ("actor", "beti", 900, 690, 0.5, "shock", (-1, 0.2), {"pose": "clutch", "rot": 20})),
         cam=(1.04, 1.1, 0.5, 0.55), chips=[("AAGE JHUKAO · PEETH PE 5 THAPKI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पानी नहीं! वो साँस नहीं ले पा रही! आगे झुकाओ... कंधों के बीच ज़ोर से पाँच बार!",
                 ["PAANI NAHI! Wo SAANS nahi le paa rahi!", "Aage JHUKAO... kandhon ke beech zor se PAANCH baar!"], "teenager, urgent, commanding"),
                ("beta", "Rahul", "एक... दो... तीन... चार... पाँच!", ["EK... DO... TEEN... CHAAR... PAANCH!"], "teenager counting hard, out of breath")]),
    dict(kind="story", layers=close("beta", "worried", "flat-day:blur", {"pose": "clasp"}), cam=(1.0, 1.08, 0.5, 0.5),
         chips=[("NAABHI KE UPAR · ANDAR-UPAR DABAO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं निकला... अब पीछे से पकड़कर, नाभि के ऊपर मुट्ठी, अंदर और ऊपर की तरफ़ झटका... मम्मी, एक सौ आठ लगाओ!",
                 ["Nahi nikla... ab PEECHHE se pakad ke, NAABHI ke upar mutthi...", "...ANDAR aur UPAR jhatka... Mummy, 108 lagao!"], "teenager, focused, breathing hard")]),
    dict(kind="story", layers=ghar(("actor", "beti", 760, 690, 0.5, "pain", (1, 0.2), {"pose": "clutch", "tear": True}),
                                   ("actor", "beta", 1000, 610, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 1240, 590, 0.62, "sad", (-1, 0.2), {"pose": "phone", "tear": True})),
         shake=(4, 0.5), cam=(1.0, 1.06, 0.5, 0.55), chips=[("SIKKA BAAHAR!", "white", "#2f9a4f", 0)],
         lines=[("beti", "Gudiya", "*खाँसी* ...भैया... साँस आ गई...", ["*khaansi* ...Bhaiya...", "...SAANS aa gayi..."], "little girl coughing, crying, relieved"),
                ("mummy", "Mummy", "मेरी बच्ची! भगवान का शुक्र है... एक सौ आठ, बच्ची ठीक है, पर हम अस्पताल आ रहे हैं।",
                 ["Meri BACHCHI!", "108... bachchi theek hai, par hum HOSPITAL aa rahe hain."], "mother sobbing, on the phone")]),
    dict(kind="choice", hold=2.8, a=("GHAR PE RAHO", "ab to theek hai"), b=("DOCTOR KO DIKHAO", "andar chot ho sakti hai"),
         lines=[("narr", "", "सिक्का निकल गया। अब आप क्या करते? घर पर रहते... या फिर भी डॉक्टर को दिखाते?",
                 ["Sikka nikal gaya. Ab?", "GHAR pe rehte... ya phir bhi DOCTOR ko dikhaate?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 680, 0.5, "happy", (-1, 0.2)),
                               ("actor", "mummy", 1160, 590, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("JAANCH · SAB THEEK", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "अच्छा किया दिखाने ले आए। गला ठीक है। पानी या केला देते तो सिक्का और अंदर फँस सकता था।",
                 ["Achha kiya DIKHAANE le aaye. Gala theek hai.", "PAANI ya KELA dete to sikka aur ANDAR phans sakta tha."], "doctor, calm and serious"),
                ("doctor", "Doctor", "और बटन वाली छोटी बैटरी तो सिक्के से भी ख़तरनाक है। पाँच साल से छोटे बच्चों से ये सब दूर रखो।",
                 ["Aur BUTTON wali chhoti battery to sikke se bhi KHATARNAAK hai.", "5 saal se chhote bachchon se ye sab DOOR rakho."], "doctor, warning")]),
    dict(kind="story", layers=ghar(("actor", "mummy", 600, 590, 0.62, "happy", (1, 0.2), {"pose": "point"}),
                                   ("actor", "beti", 860, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 1100, 610, 0.6, "happy", (-1, 0.2))),
         cam=(1.0, 1.04, 0.45, 0.5), chips=[("AGLE DIN", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "गुल्लक ऊपर अलमारी में, और मैं भी फ़ोन कम देखूँगी।", ["GULLAK upar almaari mein...", "...aur main bhi PHONE kam dekhungi."], "mother, smiling, a little guilty"),
                ("beti", "Gudiya", "भैया, अब जादू सिर्फ़ ताश से!", ["Bhaiya, ab JAADU sirf TAASH se!"], "little girl giggling")]),
    dict(kind="steps", steps_title="GALE MEIN KUCHH ATKE: YAAD RAKHO",
         steps=["KHAANS RAHA HAI? KHAANSNE DO", "SAANS NAHI? PEETH PE 5 THAPKI", "PHIR 5 BAAR PET PE ANDAR-UPAR",
                "PAANI, KELA, ANDHI UNGLI NAHI", "108 · NIKLE TO BHI DOCTOR", "SIKKE, BATTERY BACHCHON SE DOOR"],
         lines=[("narr", "", "बच्चा ज़ोर से खाँस रहा हो तो खाँसने दो। आवाज़ न निकले, साँस न आए, तो उसे आगे झुकाकर कंधों के बीच पाँच बार ज़ोर से थपकी दो, फिर पीछे से पकड़कर नाभि के ऊपर पाँच बार अंदर और ऊपर की तरफ़ दबाओ, और बारी बारी करते रहो। एक साल से छोटे बच्चे के लिए तरीक़ा अलग है, सीख लो। पानी, केला या बिना देखे उँगली मत डालो। एक सौ आठ बुलाओ, और चीज़ निकल जाए तब भी डॉक्टर को दिखाओ। सिक्के, बटन बैटरी और छोटी चीज़ें बच्चों से दूर रखो।",
                 ["Khaans raha hai? KHAANSNE do.", "Saans / aawaaz nahi? Aage JHUKAO, peeth pe 5 THAPKI.", "Phir 5 baar PET pe andar-upar.",
                  "PAANI, KELA, andhi UNGLI nahi.", "108 bulao. Nikle to bhi DOCTOR.", "Sikke, BATTERY, chhoti cheezen DOOR."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("YE TARIKA SEEKHO", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "ये तरीक़ा हर माँ-बाप को आना चाहिए। वीडियो उन तक पहुँचाओ, और कमेंट में बताओ, आपने ये पहले सीखा था?",
                 ["Ye tarika har MAA-BAAP ko aana chahiye.", "SHARE karo, aur COMMENT mein batao."], None)]),
], seo=dict(
    title="Gudiya Ne Sikka Nigal Liya 😱 Paani Pilaoge Ya Peeth Pe Thapki? | Raat Ki Kahaani",
    description=("गुल्लक खुली, गुड़िया जादू दिखा रही थी… और सिक्का गले में अटक गया। न खाँसी, न आवाज़। पड़ोसन कहती हैं पानी पिलाओ, "
                 "केला खिलाओ, उँगली डालो। आप क्या करते?\n\n"
                 "✅ बच्चे (1 साल से बड़े) के गले में कुछ अटके तो:\n"
                 "1. ज़ोर से खाँस रहा हो तो खाँसने दो, बीच में मत रोको\n"
                 "2. आवाज़ / साँस न आए: आगे झुकाकर कंधों के बीच 5 ज़ोरदार थपकी\n"
                 "3. फिर पीछे से पकड़कर नाभि के ऊपर 5 बार अंदर-ऊपर दबाव; बारी-बारी दोहराओ\n"
                 "4. पानी, केला या बिना देखे उँगली मत डालो — चीज़ और अंदर जा सकती है\n"
                 "5. 108 बुलाओ; बच्चा बेहोश हो तो CPR; चीज़ निकल जाए तब भी डॉक्टर को दिखाओ\n"
                 "6. सिक्के, बटन बैटरी, मैग्नेट और छोटी चीज़ें 5 साल से छोटे बच्चों से दूर रखो\n"
                 "ℹ️ 1 साल से छोटे बच्चे के लिए तरीक़ा अलग है — किसी प्रशिक्षित व्यक्ति या डॉक्टर से सीखें।\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #firstaid #childsafety #2danimation"),
    tags=["child choking first aid", "raat ki kahani", "hindi animated story", "sikka nigal liya", "choking first aid hindi",
          "back blows abdominal thrust", "parenting tips hindi", "family story hindi", "thriller story hindi", "moral story hindi"]))

STORIES.append(SIKKA)


# --------------------------------------------------------------------------- RK-16  hot pan burn, first aid (storyboard: storyboards/rk16_garam_kadhai.md)
KADHAI = dict(slug="rk16_garam_kadhai", thumb=dict(scene=1, face=("beti", "pain", 1660, 620, 1.1),
                                                  text=[("GARAM TEL GIRA!", "white", 130), ("TOOTHPASTE?", RED, 150)]),
              scenes=[
    dict(kind="story", layers=ghar(("actor", "mummy", 560, 590, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 900, 680, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "beta", 1180, 610, 0.6, "happy", (-1, 0.2))),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("SHAAM 6:00 · PAKODE BAN RAHE HAIN", "white", "#111", 0)],
         title=[("SHAAM 6:00", "white", 110), ("GARAM KADHAI...", YEL, 110)],
         lines=[("beti", "Gudiya", "मम्मी, एक पकौड़ा! मैं ख़ुद निकाल लूँ?", ["Mummy, ek PAKODA!", "Main KHUD nikaal loon?"], "little girl excited, hungry"),
                ("mummy", "Mummy", "रुक, फ़ोन आ गया... हाँ दीदी बोलो... गुड़िया, कड़ाही से दूर!", ["Ruk, phone aa gaya... haan Didi bolo...", "...Gudiya, KADHAI se door!"], "mother distracted on a call")]),
    dict(kind="story", layers=ghar(("actor", "beti", 760, 680, 0.5, "pain", (1, 0.2), {"pose": "clutch", "tear": True}),
                                   ("actor", "mummy", 1060, 590, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         red=True, shake=(8, 1.0), cam=(1.06, 1.14, 0.45, 0.6), chips=[("HANDLE BAAHAR THA · TEL GIRA", RED, "white", 0)], fx=[("crash", 0.0)],
         lines=[("beti", "Gudiya", "आआह! मम्मी! जल गया! हाथ जल गया!", ["AAAH! Mummy!", "JAL gaya! Haath JAL gaya!"], "little girl screaming in pain"),
                ("mummy", "Mummy", "हे भगवान! गुड़िया!", ["He BHAGWAAN!", "GUDIYA!"], "mother terrified")]),
    dict(kind="story", layers=ghar(("actor", "aurat", 500, 600, 0.6, "worried", (1, 0.2), {"pose": "point"}),
                                   ("actor", "beti", 760, 680, 0.5, "pain", (1, 0.2), {"pose": "clutch", "tear": True}),
                                   ("actor", "mummy", 1060, 590, 0.62, "shock", (-1, 0.2), {"pose": "clasp"})),
         cam=(1.0, 1.06, 0.45, 0.55),
         lines=[("aurat", "Padosan", "टूथपेस्ट लगाओ! या बर्फ़ रगड़ो! मेरी माँ तो घी लगाती थीं!", ["TOOTHPASTE lagao! Ya BARF ragdo!", "Meri maa to GHEE lagaati thi!"], "neighbour woman, rushing in, confident wrong advice")]),
    dict(kind="choice", hold=2.8, a=("TOOTHPASTE / BARF", "jaldi thanda karo"), b=("BEHTA PAANI 20 MIN", "nal ke neeche"),
         lines=[("narr", "", "आप क्या करते? टूथपेस्ट या बर्फ़ लगाते... या बीस मिनट बहते नल के पानी के नीचे रखते?",
                 ["Aap kya karte?", "TOOTHPASTE ya BARF... ya 20 MINUTE behte nal ke neeche?"], ASK)]),
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "beta", 760, 610, 0.62, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1000, 690, 0.52, "sad", (-1, 0.2), {"pose": "point", "dir": -1, "tear": True})],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("20 MINUTE · SAADA BEHTA PAANI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बर्फ़ नहीं, टूथपेस्ट नहीं! सादा नल का पानी, पूरे बीस मिनट। चूड़ी उतार दे, सूजन आएगी।",
                 ["BARF nahi, TOOTHPASTE nahi!", "Saada NAL ka paani, poore 20 MINUTE. CHOODI utaar de, soojan aayegi."], "teenager, calm and firm"),
                ("beti", "Gudiya", "ठंडा लग रहा है... जलन कम हो रही है।", ["THANDA lag raha hai...", "...JALAN kam ho rahi hai."], "little girl sniffling, calmer")]),
    dict(kind="story", layers=close("beti", "sad", "bathroom:blur", {"pose": "clutch", "tear": True}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("CHHALE MAT PHODO", RED, "white", 0)],
         lines=[("beti", "Gudiya", "भैया, ये फफोला आ गया... फोड़ दूँ?", ["Bhaiya, ye PHAPHOLA aa gaya...", "...PHOD doon?"], "little girl curious, scared"),
                ("beta", "Rahul", "बिल्कुल नहीं! फोड़ेगी तो इन्फ़ेक्शन होगा। साफ़ कपड़े से ढीला ढक देंगे।", ["Bilkul NAHI! Phodegi to INFECTION hoga.", "SAAF kapde se DHEELA dhak denge."], "teenager, gentle")]),
    dict(kind="choice", hold=2.8, a=("GHAR PE THEEK", "chhota sa hai"), b=("DOCTOR KO DIKHAO", "bachchi hai, chhala hai"),
         lines=[("narr", "", "जलन कम हो गई। अब आप क्या करते? घर पर ही छोड़ देते... या डॉक्टर को दिखाते?",
                 ["Jalan kam ho gayi. Ab?", "GHAR pe chhod dete... ya DOCTOR ko dikhaate?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 680, 0.5, "happy", (-1, 0.2)),
                               ("actor", "mummy", 1160, 590, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("CLINIC · DRESSING", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "बीस मिनट पानी डाला, इसलिए जलन गहरी नहीं गई। टूथपेस्ट या घी से गर्मी अंदर बंद हो जाती है।",
                 ["20 minute PAANI daala, isliye jalan GEHRI nahi gayi.", "TOOTHPASTE ya GHEE se garmi ANDAR band ho jaati hai."], "doctor, calm and kind"),
                ("doctor", "Doctor", "बच्चे का जला, चेहरा, या हथेली से बड़ा जला हो, तो हमेशा डॉक्टर के पास आइए।",
                 ["Bachche ka jala, CHEHRA, ya HATHELI se bada jala ho...", "...to hamesha DOCTOR ke paas aaiye."], "doctor, clear")]),
    dict(kind="story", layers=ghar(("actor", "mummy", 600, 590, 0.62, "sad", (1, 0.2), {"pose": "clasp"}),
                                   ("actor", "beti", 860, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 1100, 610, 0.6, "happy", (-1, 0.2), {"pose": "point", "dir": -1})),
         cam=(1.0, 1.04, 0.45, 0.5), chips=[("AGLE DIN", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "आज से कड़ाही का हैंडल हमेशा अंदर की तरफ़, और चूल्हे पर रहूँ तो फ़ोन नहीं।",
                 ["Aaj se kadhai ka HANDLE hamesha ANDAR ki taraf...", "...aur chulhe pe rahoon to PHONE nahi."], "mother, determined"),
                ("beti", "Gudiya", "और मैं रसोई के बाहर से ऑर्डर दूँगी! एक पकौड़ा प्लीज़!", ["Aur main RASOI ke BAAHAR se order doongi!", "Ek pakoda PLEASE!"], "little girl giggling")]),
    dict(kind="steps", steps_title="JAL JAAYE TO: YAAD RAKHO",
         steps=["20 MINUTE SAADA BEHTA PAANI", "BARF, TOOTHPASTE, GHEE NAHI", "CHOODI, ANGOOTHI JALDI UTAARO",
                "CHHALE MAT PHODO, DHEELA DHAKO", "BACHCHA / CHEHRA / BADA JALA: DOCTOR", "HANDLE ANDAR, BACHCHE CHULHE SE DOOR"],
         lines=[("narr", "", "जल जाए तो तुरंत बीस मिनट सादे बहते पानी के नीचे रखो। बर्फ़, टूथपेस्ट, घी या तेल मत लगाओ। चूड़ी या अँगूठी जल्दी उतार दो, सूजन आती है। फफोले मत फोड़ो, साफ़ कपड़े से ढीला ढको। बच्चे का जला हो, चेहरे पर हो, या हथेली से बड़ा हो, तो डॉक्टर के पास जाओ। और कड़ाही का हैंडल हमेशा अंदर, बच्चे चूल्हे से दूर।",
                 ["20 minute saada BEHTA PAANI.", "BARF, TOOTHPASTE, GHEE nahi.", "Choodi, angoothi JALDI utaaro.",
                  "Chhale mat PHODO, dheela dhako.", "Bachcha, chehra, bada jala: DOCTOR.", "Handle ANDAR, bachche chulhe se DOOR."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAPKE GHAR KYA LAGATE?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर जलने पर क्या लगाते हैं? कमेंट में बताओ, और ये वीडियो रसोई वाले हर घर तक पहुँचाओ।",
                 ["Aapke ghar jalne pe KYA lagaate hain?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="Garam Kadhai Ka Tel Gira 😭🔥 Toothpaste Lagaoge Ya Paani? | Raat Ki Kahaani",
    description=("शाम के पकौड़े, मम्मी फ़ोन पर, और कड़ाही का हैंडल बाहर की तरफ़… गुड़िया का हाथ जल गया। पड़ोसन कहती हैं टूथपेस्ट लगाओ, "
                 "बर्फ़ रगड़ो, घी लगाओ। आप क्या करते?\n\n"
                 "✅ जल जाए तो:\n"
                 "1. तुरंत 20 मिनट सादे, बहते नल के पानी के नीचे रखो (बहुत ठंडा या बर्फ़ नहीं)\n"
                 "2. बर्फ़, टूथपेस्ट, घी, तेल, मक्खन या आटा मत लगाओ\n"
                 "3. चूड़ी, अँगूठी, घड़ी जल्दी उतारो — सूजन आती है; चिपका कपड़ा मत खींचो\n"
                 "4. फफोले मत फोड़ो; साफ़ कपड़े या क्लिंग फ़िल्म से ढीला ढको\n"
                 "5. बच्चे का जला, चेहरा / हाथ / जोड़ पर जला, या हथेली से बड़ा जला हो तो डॉक्टर; गंभीर हो तो 108\n"
                 "6. कड़ाही / पतीले का हैंडल अंदर की तरफ़, बच्चे चूल्हे से दूर\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #burnfirstaid #kitchensafety #2danimation"),
    tags=["burn first aid hindi", "raat ki kahani", "hindi animated story", "jal jaye to kya kare", "kitchen safety hindi",
          "toothpaste on burn", "child safety hindi", "family story hindi", "emotional story hindi", "moral story hindi"]))

STORIES.append(KADHAI)


# --------------------------------------------------------------------------- RK-17  online "friend" wants to meet (storyboard: storyboards/rk17_insta_wala_dost.md)
INSTA = dict(slug="rk17_insta_wala_dost", thumb=dict(scene=1, face=("beti", "worried", 1660, 620, 1.1),
                                                    text=[("ONLINE DOST", "white", 140), ("MILNE BULAYA!", RED, 150)]),
             scenes=[
    dict(kind="story", layers=close("beti", "happy", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("RAAT 11:00 · 'AARAV, 13 SAAL'", "white", "#111", 0)],
         title=[("RAAT 11:00", "white", 110), ("NAYA ONLINE DOST...", YEL, 100)],
         lines=[("beti", "Gudiya", "आरव भी मेरी तरह ड्रॉइंग करता है! और उसे भी वही कार्टून पसंद है!", ["Aarav bhi meri tarah DRAWING karta hai!", "Aur use bhi WAHI cartoon pasand hai!"], "girl whispering at night, delighted")]),
    dict(kind="story", layers=call("happy", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5), red=True,
         chips=[("PROFILE PHOTO NAKLI · ASLI KAUN?", RED, "white", 0)],
         lines=[("nakli", "'Aarav'", "तुम बहुत अच्छी हो। अपने स्कूल की ड्रेस वाली फ़ोटो भेजो ना। और मम्मी को मत बताना, ये हमारा सीक्रेट है।",
                 ["Tum bahut achhi ho. Apni SCHOOL DRESS wali photo bhejo na.", "Aur MUMMY ko mat batana... ye hamara SECRET hai."], "adult man faking a sweet teenage voice in chat, creepy and soft")]),
    dict(kind="story", layers=close("beti", "worried", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5),
         lines=[("nakli", "'Aarav'", "कल स्कूल के बाद पार्क के पीछे वाली गली में मिलो। अकेले आना, गिफ़्ट लाया हूँ।",
                 ["Kal school ke baad PARK ke peechhe wali gali mein milo.", "AKELE aana... GIFT laaya hoon."], "creepy soft voice"),
                ("beti", "Gudiya", "अकेले? पर... सीक्रेट क्यों?", ["AKELE?", "Par... SECRET kyon?"], "girl, uneasy")]),
    dict(kind="choice", hold=2.8, a=("CHUPKE SE MILO", "dost hi to hai"), b=("MUMMY KO BATAO", "secret wala dost?"),
         lines=[("narr", "", "आप गुड़िया होते तो क्या करते? चुपके से मिलने जाते... या मम्मी को सब बता देते?",
                 ["Aap Gudiya hote to?", "CHUPKE se milne jaate... ya MUMMY ko sab bata dete?"], ASK)]),
    dict(kind="story", layers=flat(("actor", "beti", 640, 680, 0.5, "sad", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 900, 590, 0.62, "worried", (-1, 0.2), {"pose": "open"})), tint=NIGHT, cam=(1.0, 1.06, 0.45, 0.5),
         lines=[("beti", "Gudiya", "मम्मी... एक बात बतानी है। डाँटोगी तो नहीं?", ["Mummy... ek baat BATAANI hai.", "DAANTOGI to nahi?"], "girl, nervous, small voice"),
                ("mummy", "Mummy", "कभी नहीं। तू बताएगी, यही सबसे बहादुरी की बात है। दिखा।", ["KABHI nahi.", "Tu BATAYEGI, yahi sabse BAHADURI ki baat hai. Dikha."], "mother, warm, calm, hiding her worry")]),
    dict(kind="story", layers=close("mummy", "worried", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("SECRET + PHOTO + AKELE = KHATRA", RED, "white", 0)],
         lines=[("mummy", "Mummy", "जो दोस्त सीक्रेट रखने को कहे, फ़ोटो माँगे, और अकेले बुलाए, वो दोस्त नहीं है बेटा। ये तेरह साल का बच्चा नहीं, कोई बड़ा आदमी है।",
                 ["Jo dost SECRET rakhne ko kahe, PHOTO maange, aur AKELE bulaye...", "...wo dost nahi hai beta. Ye koi BADA aadmi hai."], "mother, serious, protective")]),
    dict(kind="choice", hold=2.8, a=("BLOCK KARKE BHOOL JAO", "khatam baat"), b=("SCREENSHOT + SHIKAYAT", "1930 / police"),
         lines=[("narr", "", "अब आप क्या करते? बस ब्लॉक करके भूल जाते... या सबूत रखकर शिकायत करते?",
                 ["Ab aap kya karte?", "Bas BLOCK karke bhool jaate... ya SABOOT rakh ke SHIKAYAT?"], ASK)]),
    dict(kind="story", layers=flat(("actor", "papa", 560, 590, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 800, 590, 0.62, "worried", (1, 0.2)),
                                   ("actor", "beti", 1060, 680, 0.5, "sad", (-1, 0.2), {"pose": "clasp"}), bg="flat-day"),
         cam=(1.0, 1.05, 0.45, 0.5), chips=[("SUBAH · SCREENSHOT · 1930", YEL, "#111", 0)],
         lines=[("papa", "Papa", "पहले सारे मैसेज के स्क्रीनशॉट, फिर ऐप पर रिपोर्ट, और उन्नीस तीस पर शिकायत। ब्लॉक सबसे आख़िर में।",
                 ["Pehle saare message ke SCREENSHOT, phir app pe REPORT...", "...aur 1930 pe SHIKAYAT. BLOCK sabse aakhir mein."], "father, steady, taking charge"),
                ("beti", "Gudiya", "पापा, वो दूसरे बच्चों को भी ऐसे ही बुलाता होगा ना?", ["Papa, wo DOOSRE bachchon ko bhi", "...aise hi bulaata hoga na?"], "girl, worried for others")]),
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               ("actor", "police", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 680, 0.5, "happy", (-1, 0.2)),
                               ("actor", "papa", 1160, 590, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SUBAH · POLICE CHOWKI · CYBER CELL", "white", "#111", 0)],
         lines=[("police", "Inspector", "बेटा, तुमने बताया, इसलिए हम उसे पकड़ पाएँगे। उसी अकाउंट से और बच्चों को भी मैसेज गए थे।",
                 ["Beta, tumne BATAYA, isliye hum use PAKAD paayenge.", "Usi account se aur BACHCHON ko bhi message gaye the."], "police inspector, warm and proud"),
                ("beti", "Gudiya", "अब मैं सिर्फ़ उन्हीं से बात करूँगी जिन्हें असल में जानती हूँ।", ["Ab main sirf unhi se baat karungi", "...jinhe ASAL mein jaanti hoon."], "girl, confident")]),
    dict(kind="steps", steps_title="ONLINE DOST: YAAD RAKHO",
         steps=["PROFILE PHOTO NAKLI HO SAKTI HAI", "'SECRET RAKHNA' = KHATRE KI GHANTI", "PHOTO, SCHOOL, PATA KISI KO NAHI",
                "AKELE MILNE KABHI MAT JAO", "SCREENSHOT, REPORT, PHIR BLOCK", "GHAR PE BATAO · 1930 / 112"],
         lines=[("narr", "", "ऑनलाइन कोई भी, कुछ भी बनकर बात कर सकता है। जो सीक्रेट रखने को कहे, वो सबसे बड़ा ख़तरा है। अपनी फ़ोटो, स्कूल, या घर का पता किसी अनजान को मत दो। ऑनलाइन दोस्त से अकेले मिलने कभी मत जाओ। कुछ अजीब लगे तो स्क्रीनशॉट लो, रिपोर्ट करो, फिर ब्लॉक करो। और घर पर ज़रूर बताओ, शिकायत उन्नीस तीस या एक सौ बारह पर। माँ-बाप, बच्चे बताएँ तो डाँटो मत, सुनो।",
                 ["Profile PHOTO nakli ho sakti hai.", "'SECRET rakhna' = khatre ki GHANTI.", "PHOTO, SCHOOL, PATA kisi ko nahi.",
                  "AKELE milne kabhi mat jao.", "SCREENSHOT, REPORT, phir BLOCK.", "Ghar pe BATAO. 1930 / 112."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("BACHCHON KE SAATH DEKHO", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "ये वीडियो अपने बच्चों के साथ बैठकर देखो। और बच्चों, कुछ भी अजीब लगे तो घर पर बताओ, कोई नहीं डाँटेगा।",
                 ["Ye video BACHCHON ke saath baith ke dekho.", "Kuchh AJEEB lage to GHAR pe batao."], None)]),
], seo=dict(
    title="Online Dost Ne Akele Milne Bulaya 😨📱 Jaoge Ya Batoge? | Raat Ki Kahaani",
    description=("गुड़िया का नया ऑनलाइन दोस्त 'आरव, 13 साल' — वही ड्रॉइंग, वही कार्टून। फिर वो स्कूल ड्रेस वाली फ़ोटो माँगता है, "
                 "कहता है 'मम्मी को मत बताना', और पार्क के पीछे अकेले मिलने बुलाता है। आप क्या करते?\n\n"
                 "✅ बच्चों के लिए:\n"
                 "1. ऑनलाइन प्रोफ़ाइल फ़ोटो और उम्र नक़ली हो सकती है\n"
                 "2. जो 'सीक्रेट रखो' कहे, वो ख़तरे की घंटी है\n"
                 "3. अपनी फ़ोटो, स्कूल, घर का पता किसी अनजान को मत दो\n"
                 "4. ऑनलाइन दोस्त से अकेले मिलने कभी मत जाओ\n"
                 "5. कुछ अजीब लगे तो स्क्रीनशॉट लो, ऐप पर रिपोर्ट करो, फिर ब्लॉक करो\n"
                 "6. घर पर बताओ; शिकायत 1930 / cybercrime.gov.in, ख़तरा हो तो 112\n"
                 "👪 माता-पिता: बच्चा बताए तो डाँटें नहीं, सुनें — वरना अगली बार वो नहीं बताएगा।\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #onlinesafety #childsafety #2danimation"),
    tags=["online safety for kids", "raat ki kahani", "hindi animated story", "cyber safety hindi", "online friend danger",
          "1930 helpline", "parenting hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(INSTA)


# --------------------------------------------------------------------------- RK-18  balcony railing, 7th floor (storyboard: storyboards/rk18_balcony_ki_railing.md)
def balcony(*items):
    return [("bg", "balcony-day"), *items, ("fg", "balcony-rail")]


SHUTTLE_ON_AC = ("prop", "shuttle", 1610, 800, 1.8, {})

RAILING = dict(slug="rk18_balcony_ki_railing", thumb=dict(scene=1, face=("beta", "shock", 1660, 600, 1.0),
                                                         text=[("7th FLOOR", "white", 140), ("STOOL PE CHADHOGE?", RED, 120)]),
               scenes=[
    dict(kind="story", layers=balcony(SHUTTLE_ON_AC,
                                      ("actor", "beti", 760, 640, 0.5, "sad", (1, 0.2), {"pose": "point"}),
                                      ("actor", "beta", 1060, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"})),
         cam=(1.0, 1.05, 0.55, 0.55), chips=[("DOPAHAR 4:00 · 7th FLOOR", "white", "#111", 0)],
         title=[("DOPAHAR 4:00", "white", 110), ("SHUTTLE AC PE GIRA...", YEL, 100)],
         lines=[("beti", "Gudiya", "भैया! शटल बाहर एसी के ऊपर गिर गया!", ["Bhaiya! SHUTTLE baahar AC ke upar gir gaya!"], "little girl, upset"),
                ("beta", "Rahul", "छोड़, नया ले आएँगे। मैं पानी लेकर आता हूँ।", ["Chhod, NAYA le aayenge.", "Main PAANI le ke aata hoon."], "teenager, casual, walking inside")]),
    dict(kind="story", layers=balcony(SHUTTLE_ON_AC,
                                      ("prop", "stool", 1330, 960, 1.0, {}),
                                      ("actor", "beti", 1330, 560, 0.5, "worried", (1, 0.2), {"pose": "point", "rot": -8})),
         cam=(1.04, 1.12, 0.7, 0.55), red=True, chips=[("RAILING KE PAAS STOOL", RED, "white", 0)],
         lines=[("beti", "Gudiya", "बस थोड़ा सा झुकूँ तो हाथ पहुँच जाएगा... थोड़ा और...", ["Bas THODA sa jhukoon to haath pahunch jayega...", "...thoda AUR..."], "little girl stretching, whispering to herself")]),
    dict(kind="choice", hold=2.8, a=("STOOL PE CHADH JAO", "bas ek second"), b=("CHHOD DO", "badon ko bulao"),
         lines=[("narr", "", "आप गुड़िया की जगह होते तो क्या करते? स्टूल पर चढ़कर शटल निकालते... या छोड़कर बड़ों को बुलाते?",
                 ["Aap Gudiya ki jagah hote to?", "STOOL pe chadh ke nikaalte... ya CHHOD ke badon ko bulaate?"], ASK)]),
    dict(kind="story", layers=balcony(SHUTTLE_ON_AC,
                                      ("prop", "stool", 1330, 960, 1.0, {}),
                                      ("actor", "beti", 1150, 640, 0.5, "shock", (-1, 0.2), {"pose": "cheeks"}),
                                      ("actor", "beta", 960, 600, 0.62, "shock", (1, 0.2), {"pose": "stop", "move": (-200, 0, 0.0, 0.3), "walk": True})),
         shake=(8, 1.0), cam=(1.04, 1.1, 0.55, 0.55), chips=[("RAHUL NE KHEENCH LIYA", RED, "white", 0)],
         lines=[("beta", "Rahul", "गुड़िया! नीचे उतर! सातवीं मंज़िल है!", ["GUDIYA! Neeche UTAR!", "SAATVI manzil hai!"], "teenager shouting, terrified, pulling her back"),
                ("beti", "Gudiya", "बस एक शटल था...", ["Bas ek SHUTTLE tha..."], "little girl, shaken, crying"),
                ("beta", "Rahul", "शटल बीस रुपये का है। तू नहीं।", ["Shuttle BEES rupaye ka hai.", "Tu NAHI."], "teenager, hugging her, voice shaking")]),
    dict(kind="story", layers=balcony(("prop", "stool", 600, 960, 1.0, {}),
                                      ("actor", "mummy", 780, 590, 0.62, "worried", (1, 0.2), {"pose": "point", "dir": -1}),
                                      ("actor", "papa", 1040, 590, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                                      ("actor", "beti", 1260, 650, 0.5, "sad", (-1, 0.2), {"pose": "clasp", "tear": True})),
         cam=(1.0, 1.05, 0.5, 0.55),
         lines=[("mummy", "Mummy", "ये स्टूल यहाँ किसने रखा? रेलिंग के पास कभी कुछ नहीं रखना जिस पर बच्चा चढ़ सके।",
                 ["Ye STOOL yahan kisne rakha?", "RAILING ke paas kabhi kuchh nahi rakhna jis pe bachcha CHADH sake."], "mother, frightened and stern"),
                ("papa", "Papa", "शटल एसी वाला निकालेगा, सेफ़्टी बेल्ट के साथ। हम में से कोई नहीं झुकेगा।",
                 ["Shuttle AC wala nikaalega, SAFETY BELT ke saath.", "Hum mein se koi NAHI jhukega."], "father, calm, firm")]),
    dict(kind="story", layers=balcony(("actor", "beti", 760, 640, 0.5, "shock", (1, 0.2), {"pose": "point"}),
                                      ("actor", "mummy", 1000, 590, 0.62, "shock", (1, 0.2), {"pose": "cheeks"})),
         cam=(1.02, 1.1, 0.75, 0.45), chips=[("SAAMNE WALI KHIDKI · GRILL NAHI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "मम्मी! सामने वाली खिड़की पर छोटू खड़ा है! वहाँ ग्रिल नहीं है!",
                 ["Mummy! SAAMNE wali khidki pe CHHOTU khada hai!", "Wahan GRILL nahi hai!"], "little girl, alarmed, pointing")]),
    dict(kind="choice", hold=2.8, a=("HAMEIN KYA", "unka ghar, unki baat"), b=("TURANT PHONE KARO", "abhi batao"),
         lines=[("narr", "", "आप क्या करते? सोचते कि उनका घर है... या तुरंत उन्हें फ़ोन करते?",
                 ["Aap kya karte?", "Sochte UNKA ghar hai... ya TURANT phone karte?"], ASK)]),
    dict(kind="story", layers=balcony(("actor", "mummy", 900, 590, 0.62, "worried", (1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.06, 0.5, 0.5), chips=[("PHONE PE · SAAMNE WALI AUNTY", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         lines=[("mummy", "Mummy", "शर्मा जी! आपका छोटू खिड़की पर चढ़ा है! जल्दी!", ["Sharma ji! Aapka CHHOTU khidki pe chadha hai!", "JALDI!"], "mother, urgent on the phone"),
                ("aurat", "Sharma aunty", "हाय राम! मैं रसोई में थी... पकड़ लिया! थैंक यू बहन, थैंक यू!",
                 ["Haay RAAM! Main rasoi mein thi...", "...PAKAD liya! Thank you behen, THANK YOU!"], "neighbour woman, panicked then crying with relief, on the phone")]),
    dict(kind="story", layers=balcony(("actor", "papa", 600, 590, 0.62, "happy", (1, 0.2), {"pose": "point"}),
                                      ("actor", "beti", 860, 650, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                      ("actor", "beta", 1080, 600, 0.6, "happy", (-1, 0.2))),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("AGLE HAFTE · SAFETY NET + GRILL", "white", "#111", 0)],
         lines=[("papa", "Papa", "अब बालकनी पर नेट और खिड़कियों पर ग्रिल। और शर्मा जी ने भी लगवा ली।",
                 ["Ab balcony pe NET aur khidkiyon pe GRILL.", "Aur Sharma ji ne bhi LAGWA li."], "father, satisfied"),
                ("beti", "Gudiya", "और अब शटल गिरेगा तो मैं सिर्फ़ आवाज़ लगाऊँगी! भैया!", ["Aur ab shuttle girega to main sirf AAWAAZ lagaungi!", "BHAIYA!"], "little girl giggling")]),
    dict(kind="steps", steps_title="BALCONY / KHIDKI: YAAD RAKHO",
         steps=["RAILING KE PAAS STOOL, KURSI NAHI", "RAILING PE JHUKO MAT, CHADHO MAT", "BAAHAR GIRI CHEEZ? BADON KO BULAO",
                "KHIDKI PE GRILL, BALCONY PE NET", "CHHOTE BACHCHE AKELE NAHI", "KHATRA DIKHE? TURANT BATAO"],
         lines=[("narr", "", "रेलिंग के पास स्टूल, कुर्सी, गमले या डिब्बे मत रखो, बच्चे उन पर चढ़ जाते हैं। रेलिंग पर झुको मत, चढ़ो मत। कुछ बाहर गिर जाए तो छोड़ दो और बड़ों को बुलाओ। खिड़कियों पर ग्रिल और बालकनी पर सेफ़्टी नेट लगवाओ। छोटे बच्चों को बालकनी में अकेले मत छोड़ो। और किसी और के घर में भी ख़तरा दिखे, तो तुरंत बताओ।",
                 ["Railing ke paas STOOL, KURSI nahi.", "Railing pe JHUKO mat, CHADHO mat.", "Baahar giri cheez? BADON ko bulao.",
                  "Khidki pe GRILL, balcony pe NET.", "Chhote bachche AKELE nahi.", "Khatra dikhe? TURANT batao."], None)]),
    dict(kind="outro", layers=balcony(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                      ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                      ("actor", "beta", 820, 600, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                      ("actor", "beti", 1000, 650, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKE GHAR GRILL HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर बालकनी में नेट और खिड़की पर ग्रिल है? कमेंट में बताओ, और ये वीडियो फ़्लैट में रहने वाले हर परिवार तक पहुँचाओ।",
                 ["Aapke ghar NET aur GRILL hai?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="7th Floor Ki Balcony, Shuttle AC Pe Gira: Stool Pe Chadhoge? 😱 | Raat Ki Kahaani",
    description=("दोपहर की बैडमिंटन, सातवीं मंज़िल की बालकनी, और शटल बाहर एसी के ऊपर जा गिरा। गुड़िया स्टूल खींचकर रेलिंग पर झुक गई… "
                 "और फिर सामने वाली खिड़की पर छोटू दिखा, जहाँ ग्रिल ही नहीं है। आप क्या करते?\n\n"
                 "✅ बालकनी और खिड़की पर:\n"
                 "1. रेलिंग के पास स्टूल, कुर्सी, गमले या डिब्बे मत रखो — बच्चे उन पर चढ़ जाते हैं\n"
                 "2. रेलिंग पर झुको मत, चढ़ो मत\n"
                 "3. कुछ बाहर गिर जाए तो छोड़ दो, बड़ों को बुलाओ (एसी वाला सेफ़्टी बेल्ट के साथ निकाले)\n"
                 "4. खिड़कियों पर ग्रिल / लॉक और बालकनी पर सेफ़्टी नेट लगवाओ\n"
                 "5. छोटे बच्चों को बालकनी या खुली खिड़की के पास अकेले मत छोड़ो\n"
                 "6. किसी और के घर में भी ख़तरा दिखे तो तुरंत बताओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #balconysafety #2danimation"),
    tags=["balcony safety", "raat ki kahani", "hindi animated story", "child fall from balcony", "window grill",
          "child safety hindi", "flat safety tips", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(RAILING)


# --------------------------------------------------------------------------- RK-19  grandpa's pills taken as sweets (storyboard: storyboards/rk19_dadaji_ki_meethi_goli.md)
GOLI = dict(slug="rk19_dadaji_ki_meethi_goli", thumb=dict(scene=1, face=("kaka", "shock", 1660, 600, 1.0),
                                                       text=[("DAWAI KO TOFFEE", "white", 130), ("SAMJHA!", RED, 170)]),
            scenes=[
    dict(kind="story", layers=ghar(("prop", "pills", 960, 900, 1.2, {}),
                                   ("actor", "kaka", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 1180, 660, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1})),
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("SHAAM 5:00 · DAWAI KA TIME", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         title=[("SHAAM 5:00", "white", 110), ("GULABI GOLI...", YEL, 110)],
         lines=[("beti", "Gudiya", "दादाजी, ये गुलाबी वाली टॉफ़ी है? आप रोज़ खाते हो!", ["Dadaji, ye GULAABI wali toffee hai?", "Aap ROZ khaate ho!"], "little girl curious, sweet"),
                ("kaka", "Dadaji", "हाँ हाँ, दादाजी की मीठी गोली... अरे फ़ोन आ गया, अभी आया।", ["Haan haan, Dadaji ki MEETHI goli...", "...arre PHONE aa gaya, abhi aaya."], "old man joking, distracted, walking away")]),
    dict(kind="story", layers=close("beti", "happy", "flat-day:blur", {"pose": "point"}), cam=(1.0, 1.08, 0.5, 0.5), red=True,
         chips=[("4 GOLIYAN · BP KI DAWAI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "एक... दो... तीन... चार! मीठी हैं! मैं भी दादाजी जैसी स्ट्रॉन्ग बनूँगी!",
                 ["Ek... do... teen... CHAAR!", "MEETHI hain! Main bhi Dadaji jaisi STRONG banungi!"], "little girl whispering, giggling, eating")]),
    dict(kind="story", layers=ghar(("prop", "pills", 960, 900, 1.2, {"spilled": True}),
                                   ("actor", "beti", 700, 680, 0.5, "sad", (1, 0.2), {"pose": "clutch", "rot": 12}),
                                   ("actor", "mummy", 980, 590, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"}),
                                   ("actor", "kaka", 1240, 600, 0.62, "shock", (-1, 0.2), {"pose": "point", "dir": -1})),
         shake=(5, 0.8), cam=(1.04, 1.1, 0.5, 0.6), chips=[("AADHE GHANTE BAAD · CHAKKAR", RED, "white", 0)],
         lines=[("mummy", "Mummy", "गुड़िया, इतनी सुस्त क्यों है? ये पत्ता खाली कैसे हुआ?", ["Gudiya, itni SUST kyon hai?", "Ye PATTA khaali kaise hua?"], "mother worried, then alarmed"),
                ("kaka", "Dadaji", "हे भगवान! ये मेरी बीपी की दवाई है! चार गोलियाँ कम हैं!", ["He BHAGWAAN! Ye meri BP ki DAWAI hai!", "CHAAR goliyan kam hain!"], "old man horrified")]),
    dict(kind="story", layers=ghar(("actor", "aurat", 520, 600, 0.6, "worried", (1, 0.2), {"pose": "point"}),
                                   ("actor", "beti", 760, 680, 0.5, "sad", (1, 0.2), {"pose": "clutch", "rot": 12}),
                                   ("actor", "mummy", 1040, 590, 0.62, "shock", (-1, 0.2), {"pose": "clasp"})),
         cam=(1.0, 1.06, 0.5, 0.55),
         lines=[("aurat", "Padosan", "नमक का पानी पिलाओ, उल्टी करवा दो! सब निकल जाएगा!", ["NAMAK ka paani pilao, ULTI karwa do!", "Sab nikal jayega!"], "neighbour woman, confident wrong advice")]),
    dict(kind="choice", hold=2.8, a=("ULTI KARWAO", "namak-paani"), b=("108 + DAWAI KA PATTA", "kuchh mat khilao"),
         lines=[("narr", "", "आप क्या करते? नमक पानी से उल्टी करवाते... या एक सौ आठ बुलाकर दवाई का पत्ता साथ ले जाते?",
                 ["Aap kya karte?", "ULTI karwaate... ya 108 bula ke DAWAI ka patta saath?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beta", 700, 610, 0.62, "worried", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "mummy", 980, 590, 0.62, "worried", (-1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("108 · PATTA SAATH", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "उल्टी नहीं! ख़ुद से उल्टी करवाने से और नुक़सान हो सकता है। मम्मी, एक सौ आठ!",
                 ["ULTI nahi! Khud se ulti karwaane se aur NUKSAAN ho sakta hai.", "Mummy, 108!"], "teenager firm and quick"),
                ("operator", "108", "बच्ची जाग रही है? कुछ खिलाना पिलाना मत। कितनी गोलियाँ, कब खाईं, और दवाई का पत्ता साथ लाइए। एम्बुलेंस निकल गई है।",
                 ["Bachchi JAAG rahi hai? Kuchh khilaana-pilaana MAT.", "KITNI goliyan, KAB khaayi... aur dawai ka PATTA saath laaiye."], "ambulance operator on the phone, calm, slow")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 680, 0.5, "sad", (-1, 0.2)),
                               ("actor", "kaka", 1160, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("EMERGENCY · NIGRAANI MEIN", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "अच्छा किया पत्ता ले आए, हमें तुरंत पता चल गया कौन सी दवाई है। बड़ों की बीपी की गोली बच्चे के लिए बहुत ख़तरनाक होती है।",
                 ["Achha kiya PATTA le aaye, turant pata chal gaya kaunsi dawai hai.", "Badon ki BP ki goli BACHCHE ke liye bahut khatarnaak hoti hai."], "doctor, serious and kind"),
                ("doctor", "Doctor", "रात भर निगरानी में रखेंगे। जल्दी आ गए, इसलिए सब ठीक होगा।", ["Raat bhar NIGRAANI mein rakhenge.", "JALDI aa gaye, isliye sab theek hoga."], "doctor, reassuring")]),
    dict(kind="choice", hold=2.8, a=("TABLE PE HI RAKHO", "yaad rahe khaani hai"), b=("UPAR, BAND DABBE MEIN", "bachchon se door"),
         lines=[("narr", "", "घर लौटकर दवाई कहाँ रखनी चाहिए? टेबल पर ताकि याद रहे... या ऊपर बंद डिब्बे में?",
                 ["Ghar lautke dawai KAHAN rakhein?", "TABLE pe taaki yaad rahe... ya UPAR band dabbe mein?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "kaka", 600, 600, 0.62, "sad", (1, 0.2), {"pose": "open"}),
                                   ("actor", "beti", 860, 660, 0.5, "happy", (-1, 0.2), {"pose": "clasp"}),
                                   ("actor", "mummy", 1100, 590, 0.62, "happy", (-1, 0.2))),
         cam=(1.0, 1.04, 0.45, 0.5), chips=[("AGLE DIN · DAWAI KA BAND DABBA", "white", "#111", 0)],
         lines=[("kaka", "Dadaji", "मेरी ग़लती थी। दवाई को टॉफ़ी बोला, और खुला छोड़ा। अब सब ऊपर वाले बंद डिब्बे में, और फ़ोन आए तो पहले दवाई अंदर।",
                 ["Meri GALTI thi. Dawai ko TOFFEE bola, aur khula chhoda.", "Ab sab UPAR wale band dabbe mein."], "old man, emotional, honest"),
                ("beti", "Gudiya", "और मैं बिना पूछे कभी कोई गोली नहीं खाऊँगी, चाहे कितनी भी मीठी लगे।", ["Aur main bina POOCHHE kabhi koi goli nahi khaungi...", "...chahe kitni bhi MEETHI lage."], "little girl, serious, sweet")]),
    dict(kind="steps", steps_title="DAWAI AUR BACHCHE: YAAD RAKHO",
         steps=["DAWAI UPAR, BAND DABBE MEIN", "DAWAI KO TOFFEE MAT BOLO", "KHA LI? ULTI MAT KARWAO",
                "108 BULAO, KUCHH MAT KHILAO", "PATTA / BOTTLE SAATH LE JAO", "KITNI, KAB: DOCTOR KO BATAO"],
         lines=[("narr", "", "दवाइयाँ बच्चों की पहुँच से दूर, ऊपर बंद डिब्बे में रखो, और इस्तेमाल के बाद तुरंत वापस रखो। बच्चों के सामने दवाई को टॉफ़ी मत कहो। बच्चा ग़लती से दवाई खा ले तो ख़ुद उल्टी मत करवाओ और कुछ मत खिलाओ पिलाओ। एक सौ आठ बुलाओ, दवाई का पत्ता या बोतल साथ ले जाओ, और डॉक्टर को बताओ कितनी गोलियाँ, कब खाईं। बच्चा ठीक दिखे, तब भी अस्पताल जाओ।",
                 ["Dawai UPAR, band dabbe mein.", "Dawai ko TOFFEE mat bolo.", "Kha li? ULTI mat karwao.",
                  "108 bulao, kuchh mat khilao.", "PATTA / bottle saath le jao.", "KITNI, KAB: doctor ko batao."], None)]),
    dict(kind="outro", layers=ghar(("actor", "kaka", 420, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("DAWAI KAHAN RAKHTE HO?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर दवाइयाँ कहाँ रखी हैं? आज ही देखो, और ये वीडियो दादा दादी वाले हर घर तक पहुँचाओ।",
                 ["Aapke ghar DAWAI kahan rakhi hai? AAJ hi dekho.", "Ye video SHARE karo."], None)]),
], seo=dict(
    title="Dadaji Ki 'Meethi Goli' Kha Li 😨💊 Ulti Karwaoge Ya 108? | Raat Ki Kahaani",
    description=("दादाजी अपनी बीपी की दवाई को मज़ाक में 'मीठी गोली' कहते थे। फ़ोन आया, पत्ता टेबल पर छूट गया… और गुड़िया ने चार गोलियाँ खा लीं। "
                 "पड़ोसन कहती हैं नमक पानी से उल्टी करवा दो। आप क्या करते?\n\n"
                 "✅ दवाई और बच्चे:\n"
                 "1. दवाइयाँ ऊपर, बंद डिब्बे में; इस्तेमाल के बाद तुरंत वापस\n"
                 "2. बच्चों के सामने दवाई को 'टॉफ़ी' या 'मीठी गोली' मत कहो\n"
                 "3. बच्चा दवाई खा ले तो ख़ुद उल्टी मत करवाओ, कुछ खिलाओ-पिलाओ मत\n"
                 "4. तुरंत 108 / नज़दीकी अस्पताल; बच्चा ठीक दिखे तब भी\n"
                 "5. दवाई का पत्ता या बोतल साथ ले जाओ\n"
                 "6. डॉक्टर को बताओ: कौन सी दवाई, कितनी, कब\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #poisoning #2danimation"),
    tags=["child swallowed medicine", "raat ki kahani", "hindi animated story", "medicine safety hindi", "poisoning first aid hindi",
          "child safety hindi", "grandparents story", "family story hindi", "emotional story hindi", "moral story hindi"]))

STORIES.append(GOLI)


# --------------------------------------------------------------------------- RK-20  "like videos, earn money" task scam (storyboard: storyboards/rk20_like_karo_paise_kamao.md)
TASK = dict(slug="rk20_like_karo_paise_kamao", thumb=dict(scene=3, face=("beta", "shock", 1660, 600, 1.0),
                                                       text=[("LIKE KARO, 150 RS LO", "white", 120), ("JAAL!", RED, 180)]),
            scenes=[
    dict(kind="story", layers=close("beta", "happy", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("RAAT 10:30 · 'PART-TIME JOB'", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         title=[("RAAT 10:30", "white", 110), ("GHAR BAITHE KAMAAI...", YEL, 100)],
         lines=[("caller", "Telegram 'mentor'", "बधाई हो! पार्ट टाइम जॉब। हर वीडियो लाइक करने के डेढ़ सौ रुपये। बस स्क्रीनशॉट भेजो।",
                 ["BADHAAI ho! Part-time job.", "Har video LIKE karne ke 150 rupaye. Bas SCREENSHOT bhejo."], "overly friendly online recruiter, fast and sweet"),
                ("beta", "Rahul", "सच में? तीन लाइक... और ये देखो, चार सौ पचास आ गए!", ["Sach mein? Teen like...", "...aur ye dekho, 450 AA GAYE!"], "college boy, amazed, excited")]),
    dict(kind="story", layers=flat(("actor", "beta", 760, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "sunny", 1040, 610, 0.6, "worried", (-1, 0.2), {"pose": "open"})), tint=NIGHT,
         cam=(1.0, 1.05, 0.45, 0.5), chips=[("'PREPAID TASK' · ₹5,000 DO, ₹8,000 LO", RED, "white", 0)],
         lines=[("beta", "Rahul", "अब प्रीपेड टास्क है। पाँच हज़ार डालो, एक घंटे में आठ हज़ार वापस!", ["Ab PREPAID task hai.", "PAANCH hazaar daalo, ek ghante mein AATH hazaar wapas!"], "college boy, thrilled"),
                ("sunny", "Sunny", "भाई, पहले थोड़े पैसे देते हैं ताकि भरोसा हो जाए... यही तो जाल होता है।", ["Bhai, pehle THODE paise dete hain taaki bharosa ho jaaye...", "...yahi to JAAL hota hai."], "friend, uneasy")]),
    dict(kind="choice", hold=2.8, a=("RS 5,000 DAAL DO", "450 to mile the"), b=("RUKO", "pehle check karo"),
         lines=[("narr", "", "आप राहुल होते तो क्या करते? पाँच हज़ार डाल देते... या रुककर जाँच करते?",
                 ["Aap Rahul hote to?", "PAANCH hazaar daal dete... ya RUK ke jaanch karte?"], ASK)]),
    dict(kind="story", layers=close("beta", "shock", "flat-midnight:blur", {"pose": "phone"}), tint=NIGHT, cam=(1.02, 1.1, 0.5, 0.5), red=True,
         chips=[("PAISE NIKAALNE KE LIYE ₹20,000 AUR?", RED, "white", 0)],
         lines=[("beta", "Rahul", "मैंने डाल दिए... पर अब बैलेंस निकालने के लिए बीस हज़ार की टैक्स फ़ीस माँग रहे हैं!", ["Maine DAAL diye...", "...par ab nikaalne ke liye BEES hazaar ki 'tax fee' maang rahe hain!"], "college boy, panicking"),
                ("caller", "Telegram 'mentor'", "जल्दी करो, वरना तुम्हारा अकाउंट फ़्रीज़ और सारा पैसा ज़ब्त।", ["JALDI karo...", "...warna account FREEZE aur saara paisa ZABT."], "recruiter now cold and threatening")]),
    dict(kind="choice", hold=2.8, a=("RS 20,000 AUR DO", "pehle wale bachaao"), b=("PAPA + 1930", "abhi, isi waqt"),
         lines=[("narr", "", "अब क्या करते? पहले वाले पैसे बचाने के लिए बीस हज़ार और देते... या अभी पापा को बताकर उन्नीस तीस पर शिकायत करते?",
                 ["Ab kya karte?", "BEES hazaar aur dete... ya abhi PAPA ko bata ke 1930?"], ASK)]),
    dict(kind="story", layers=flat(("actor", "papa", 560, 590, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 820, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp", "tear": True}),
                                   ("actor", "beti", 1060, 660, 0.5, "worried", (-1, 0.2))), tint=NIGHT,
         cam=(1.0, 1.05, 0.45, 0.5), chips=[("1930 · JITNA JALDI, UTNA ACHHA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा, सॉरी... मैं लालच में आ गया।", ["Papa, SORRY...", "...main LAALACH mein aa gaya."], "college boy crying, ashamed"),
                ("papa", "Papa", "बताया, यही सही किया। पहले उन्नीस तीस, फिर बैंक को फ़ोन, ट्रांज़ैक्शन की डिटेल साथ। एक पैसा और नहीं।",
                 ["BATAYA, yahi sahi kiya.", "Pehle 1930, phir BANK ko phone, transaction detail saath. Ek paisa AUR nahi."], "father, calm, taking charge")]),
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               ("actor", "police", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 940, 610, 0.6, "sad", (-1, 0.2)),
                               ("actor", "papa", 1160, 590, 0.62, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SUBAH · CYBER CELL", "white", "#111", 0)],
         lines=[("police", "Inspector", "रात को ही शिकायत हो गई, इसलिए उस खाते में पैसे रोक दिए गए हैं। देर करते तो निकल जाते।",
                 ["Raat ko hi SHIKAYAT ho gayi, isliye us khaate mein paise ROK diye gaye hain.", "DER karte to nikal jaate."], "police inspector, steady"),
                ("police", "Inspector", "और कोई तुम्हारा बैंक खाता किराए पर माँगे, तो मना करना। वो भी इसी गिरोह का काम है।",
                 ["Aur koi tumhara bank khaata KIRAYE pe maange...", "...to MANA karna. Wo bhi isi giroh ka kaam hai."], "police inspector, warning")]),
    dict(kind="story", layers=flat(("actor", "beta", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "sunny", 960, 610, 0.6, "happy", (-1, 0.2)),
                                   ("actor", "beti", 1180, 660, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1}), bg="flat-day"),
         cam=(1.0, 1.04, 0.45, 0.5), chips=[("EK HAFTE BAAD", "white", "#111", 0)],
         lines=[("beta", "Rahul", "कॉलेज ग्रुप में सबको बता दिया। तीन लोगों को वही मैसेज आया था!", ["College group mein SABKO bata diya.", "TEEN logon ko wahi message aaya tha!"], "college boy, relieved"),
                ("beti", "Gudiya", "भैया, असली कमाई ट्यूशन पढ़ाकर करो! मुझे पढ़ाओ, मैं पचास दूँगी!", ["Bhaiya, ASLI kamaai tuition padha ke karo!", "Mujhe padhao, main PACHAAS doongi!"], "little girl teasing, laughing")]),
    dict(kind="steps", steps_title="'LIKE KARO, PAISE LO' JOB: YAAD RAKHO",
         steps=["LIKE / REVIEW SE KAMAAI = SCAM", "PEHLE CHHOTE PAISE = JAAL", "'PEHLE BHARO, PHIR NIKAALO' KABHI NAHI",
                "TELEGRAM / WHATSAPP JOB? JAANCH KARO", "BANK KHAATA KIRAYE PE MAT DO", "1930 TURANT · BANK KO PHONE"],
         lines=[("narr", "", "वीडियो लाइक करने, रिव्यू लिखने या रेटिंग देने के पैसे देने वाली नौकरी ठगी है। पहले छोटे पैसे देकर भरोसा जीतते हैं, फिर बड़ा 'प्रीपेड टास्क' माँगते हैं। पैसे निकालने के लिए फ़ीस या टैक्स माँगें, तो एक रुपया मत दो। अनजान टेलीग्राम या व्हाट्सएप जॉब की पहले जाँच करो। अपना बैंक खाता किसी को किराए पर मत दो। ठगी हो जाए तो तुरंत उन्नीस तीस पर शिकायत करो, और बैंक को फ़ोन करो।",
                 ["LIKE / REVIEW se kamaai = SCAM.", "Pehle CHHOTE paise = JAAL.", "'Pehle bharo, phir nikaalo' KABHI nahi.",
                  "Telegram / WhatsApp job? JAANCH karo.", "Bank khaata KIRAYE pe mat do.", "1930 TURANT, bank ko phone."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 590, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 590, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 610, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.48, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAPKO AISA MESSAGE AAYA?", "white", 90), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपको भी ऐसा पार्ट टाइम जॉब मैसेज आया है? कमेंट में बताओ, और ये वीडियो कॉलेज वाले हर दोस्त तक पहुँचाओ।",
                 ["Aapko bhi aisa MESSAGE aaya hai?", "COMMENT karo, aur ye video SHARE karo."], None)]),
], seo=dict(
    title="Like Karo, ₹150 Lo: Part-Time Job Ya Jaal? 😱📱 | Raat Ki Kahaani",
    description=("रात साढ़े दस बजे राहुल को मैसेज आया: 'हर वीडियो लाइक करने के ₹150'। तीन लाइक, ₹450 सच में आ गए… फिर 'प्रीपेड टास्क': "
                 "₹5,000 डालो, ₹8,000 लो। और फिर पैसे निकालने के लिए ₹20,000 'टैक्स फ़ीस'। आप क्या करते?\n\n"
                 "✅ ऐसी 'नौकरी' से बचो:\n"
                 "1. लाइक, रिव्यू, रेटिंग के पैसे देने वाली नौकरी ठगी है\n"
                 "2. पहले छोटे पैसे देकर भरोसा जीतते हैं — यही जाल है\n"
                 "3. 'पहले पैसे डालो, फिर निकालो' या निकालने की फ़ीस — कभी नहीं\n"
                 "4. अनजान टेलीग्राम / व्हाट्सएप जॉब की कंपनी की जाँच करो\n"
                 "5. अपना बैंक खाता या UPI किसी को 'किराए' पर मत दो — ये भी अपराध है\n"
                 "6. ठगी हो तो तुरंत 1930 या cybercrime.gov.in और अपने बैंक को फ़ोन — जितनी जल्दी, उतना पैसा बचने की उम्मीद\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #taskscam #cyberfraud #2danimation"),
    tags=["part time job scam", "raat ki kahani", "hindi animated story", "task scam hindi", "telegram job fraud",
          "1930 helpline", "cyber fraud hindi", "college students", "suspense story hindi", "moral story hindi"]))

STORIES.append(TASK)


# --------------------------------------------------------------------------- RK-21  low blood sugar on a morning walk (storyboard: storyboards/rk21_dadaji_ko_chakkar.md)
CHAKKAR = dict(slug="rk21_dadaji_ko_chakkar", thumb=dict(scene=2, face=("kaka", "pain", 1660, 600, 1.0),
                                                       text=[("SUGAR PATIENT KO", "white", 120), ("MEETHA DOGE?", RED, 150)]),
               scenes=[
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "kaka", 700, 620, 0.62, "happy", (1, 0.2), {"pose": "open", "move": (80, 0), "walk": True}),
                               ("actor", "beta", 940, 630, 0.6, "happy", (1, 0.2), {"move": (80, 0), "walk": True})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("SUBAH 7:30 · MORNING WALK", "white", "#111", 0)],
         title=[("SUBAH 7:30", "white", 110), ("KHAALI PET WALK...", YEL, 110)],
         lines=[("kaka", "Dadaji", "आज एकादशी का व्रत है, कुछ नहीं खाया। पर शुगर की दवाई तो ले ली थी।", ["Aaj EKADASHI ka vrat hai, kuchh NAHI khaya.", "Par SUGAR ki dawai to le li thi."], "old man cheerful, walking"),
                ("beta", "Rahul", "दादाजी, दवाई लेकर खाली पेट? चलो धीरे चलते हैं।", ["Dadaji, dawai le ke KHAALI pet?", "Chalo DHEERE chalte hain."], "grandson, a little worried")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "kaka", 860, 620, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 10}),
                               ("actor", "beta", 1100, 630, 0.6, "shock", (-1, 0.2), {"pose": "stop"})],
         shake=(4, 1.2), cam=(1.04, 1.1, 0.5, 0.55), red=True, chips=[("PASEENA · KAANPNA · CHAKKAR", RED, "white", 0)],
         lines=[("kaka", "Dadaji", "राहुल... हाथ काँप रहे हैं... पसीना... सब घूम रहा है...", ["Rahul... haath KAANP rahe hain...", "...PASEENA... sab GHOOM raha hai..."], "old man confused, weak, sweating")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "aurat", 560, 630, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "kaka", 860, 640, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 10}),
                               ("actor", "beta", 1100, 630, 0.6, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.06, 0.5, 0.55),
         lines=[("aurat", "Raahgir aunty", "शुगर के मरीज़ हैं? तो मीठा बिल्कुल मत देना! बस पानी पिलाओ।", ["SUGAR ke mareez hain?", "To MEETHA bilkul mat dena! Bas PAANI pilao."], "passer-by woman, sure of herself, wrong")]),
    dict(kind="choice", hold=2.8, a=("MEETHA MAT DO", "sugar patient hain"), b=("TURANT CHEENI / JUICE", "hosh mein hain"),
         lines=[("narr", "", "आप क्या करते? शुगर के मरीज़ हैं तो मीठा न देते... या तुरंत चीनी या जूस देते?",
                 ["Aap kya karte?", "MEETHA na dete... ya TURANT cheeni ya juice?"], ASK)]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "kaka", 860, 640, 0.62, "sad", (1, 0.2), {"pose": "clasp", "rot": 6}),
                               ("actor", "beta", 1080, 630, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("LOW SUGAR · 3 CHAMMACH CHEENI / AADHA GLASS JUICE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं आंटी! दवाई लेकर खाना नहीं खाया, ये लो शुगर है। दादाजी होश में हैं, निगल सकते हैं। दादाजी, ये जूस पियो।",
                 ["Nahi aunty! Ye LOW sugar hai.", "Dadaji HOSH mein hain, nigal sakte hain. Dadaji, ye JUICE piyo."], "grandson, firm and fast"),
                ("beta", "Rahul", "पंद्रह मिनट बैठो, फिर देखेंगे।", ["PANDRAH minute baitho...", "...phir dekhenge."], "grandson, calm")]),
    dict(kind="story", layers=close("kaka", "happy", "street-day:blur", {"pose": "open"}), cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("15 MINUTE BAAD", "white", "#111", 0)],
         lines=[("kaka", "Dadaji", "अब ठीक लग रहा है... काँपना बंद। बेटा, मुझे लगा मीठा मेरे लिए ज़हर है।", ["Ab THEEK lag raha hai... kaanpna BAND.", "Beta, mujhe laga MEETHA mere liye zehar hai."], "old man relieved, surprised"),
                ("beta", "Rahul", "शुगर बहुत कम हो जाए, तो उसी वक़्त मीठा ही दवाई है। अब कुछ खाना खाओ, फिर डॉक्टर।", ["Sugar bahut KAM ho jaaye...", "...to usi waqt MEETHA hi dawai hai. Ab KHAANA, phir doctor."], "grandson, gentle")]),
    dict(kind="choice", hold=2.8, a=("MUNH MEIN CHEENI DAALO", "jaldi asar"), b=("KUCHH NAHI, 108", "karwat se litao"),
         lines=[("narr", "", "और अगर दादाजी बेहोश हो जाते? आप मुँह में चीनी डालते... या कुछ नहीं डालते और एक सौ आठ बुलाते?",
                 ["Aur agar Dadaji BEHOSH ho jaate?", "MUNH mein cheeni... ya KUCHH nahi, 108?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 940, 600, 0.62, "happy", (-1, 0.2)),
                               ("actor", "beta", 1160, 610, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("CLINIC · DAWAI KI JAANCH", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "राहुल ने बिल्कुल सही किया। बेहोश व्यक्ति के मुँह में कुछ भी डालने से साँस की नली में जा सकता है, तब सिर्फ़ एक सौ आठ।",
                 ["Rahul ne bilkul SAHI kiya.", "BEHOSH ke munh mein kuchh bhi daalne se saans ki nali mein ja sakta hai... tab sirf 108."], "doctor, clear and kind"),
                ("doctor", "Doctor", "व्रत रखना हो तो पहले मुझसे पूछिए, दवाई बदलनी पड़ती है। और जेब में ग्लूकोज़ रखिए।",
                 ["VRAT rakhna ho to pehle mujhse poochhiye, dawai BADALNI padti hai.", "Aur JEB mein glucose rakhiye."], "doctor, warm")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "kaka", 700, 620, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 940, 630, 0.6, "happy", (1, 0.2)),
                               ("actor", "beti", 1160, 680, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("AGLI SUBAH · JEB MEIN GLUCOSE + CARD", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "दादाजी, आपकी जेब में ग्लूकोज़ और कार्ड! 'मुझे शुगर है' लिखा है!", ["Dadaji, aapki jeb mein GLUCOSE aur CARD!", "'Mujhe SUGAR hai' likha hai!"], "little girl, proud"),
                ("kaka", "Dadaji", "और नाश्ता करके ही वॉक! चलो, आज पार्क के तीन चक्कर!", ["Aur NAASHTA karke hi walk!", "Chalo, aaj park ke TEEN chakkar!"], "old man laughing, energetic")]),
    dict(kind="steps", steps_title="LOW SUGAR: YAAD RAKHO",
         steps=["PASEENA, KAANPNA = LOW SUGAR?", "HOSH MEIN? 3 CHAMMACH CHEENI / JUICE", "15 MIN BAAD CHECK, PHIR KHAANA",
                "BEHOSH? MUNH MEIN KUCHH NAHI · 108", "DAWAI LI TO KHAANA MAT CHHODO", "JEB MEIN GLUCOSE + CARD"],
         lines=[("narr", "", "शुगर की दवाई लेने वाले को अचानक पसीना, काँपना, चक्कर या घबराहट हो, तो शुगर कम हो सकती है। व्यक्ति होश में है और निगल सकता है, तो तुरंत तीन चम्मच चीनी, ग्लूकोज़ या आधा गिलास जूस दो। पंद्रह मिनट बाद फिर देखो, ठीक हो तो कुछ खाना खिलाओ। बेहोश हो, तो मुँह में कुछ मत डालो, करवट से लिटाओ और एक सौ आठ बुलाओ। दवाई लेकर खाना मत छोड़ो, व्रत से पहले डॉक्टर से पूछो, और जेब में ग्लूकोज़ और कार्ड रखो।",
                 ["Paseena, kaanpna, chakkar = LOW SUGAR?", "Hosh mein? 3 chammach CHEENI / JUICE.", "15 min baad CHECK, phir KHAANA.",
                  "BEHOSH? Munh mein KUCHH nahi, 108.", "Dawai li to KHAANA mat chhodo.", "Jeb mein GLUCOSE + CARD."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "papa", 420, 630, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 620, 620, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 820, 630, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1000, 690, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR MEIN SUGAR PATIENT?", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में किसी को शुगर है? ये वीडियो उन्हें और उनके साथ रहने वालों को ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein kisi ko SUGAR hai?", "Ye video unhe zaroor DIKHAO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Dadaji Ko Walk Pe Chakkar: Sugar Patient Ko Meetha Doge? 😨🍬 | Raat Ki Kahaani",
    description=("एकादशी का व्रत, शुगर की दवाई ले ली, और खाली पेट मॉर्निंग वॉक… दादाजी को अचानक पसीना, काँपना और चक्कर। "
                 "राह चलती आंटी कहती हैं 'शुगर के मरीज़ को मीठा मत देना!' आप क्या करते?\n\n"
                 "✅ लो शुगर (हाइपोग्लाइसीमिया) में:\n"
                 "1. शुगर की दवाई / इंसुलिन लेने वाले को पसीना, काँपना, चक्कर, घबराहट, उलझन — शुगर कम हो सकती है\n"
                 "2. होश में है और निगल सकता है: तुरंत 3 चम्मच चीनी / ग्लूकोज़ या आधा गिलास जूस\n"
                 "3. 15 मिनट बाद फिर देखो (मशीन हो तो जाँचो), ठीक हो तो कुछ खाना\n"
                 "4. बेहोश हो: मुँह में कुछ मत डालो, करवट से लिटाओ, 108\n"
                 "5. दवाई लेकर खाना मत छोड़ो; व्रत रखना हो तो पहले डॉक्टर से पूछो\n"
                 "6. जेब में ग्लूकोज़ / टॉफ़ी और 'मुझे डायबिटीज़ है' वाला कार्ड रखो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #diabetes #lowsugar #2danimation"),
    tags=["low sugar first aid", "raat ki kahani", "hindi animated story", "hypoglycemia hindi", "diabetes tips hindi",
          "sugar patient care", "grandparents story", "family story hindi", "health awareness hindi", "moral story hindi"]))

STORIES.append(CHAKKAR)


# --------------------------------------------------------------------------- RK-22  earphones while crossing the road (storyboard: storyboards/rk22_kaan_mein_earphone.md)
EARPHONE = dict(slug="rk22_kaan_mein_earphone", thumb=dict(scene=1, face=("beta", "shock", 1660, 600, 1.0),
                                                         text=[("KAAN MEIN EARPHONE", "white", 110), ("SADAK PAR?", RED, 160)]),
                scenes=[
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "beta", 760, 630, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("prop", "earbuds", 760, 640, 1.0, {"ear": 92}),
                               ("actor", "dost", 1020, 630, 0.6, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("SHAAM 6 BAJE · COACHING KE BAAHAR", "white", "#111", 0)],
         title=[("SHAAM 6 BAJE", "white", 110), ("NAYA GAANA...", YEL, 110)],
         lines=[("dost", "Aman", "रोहन, नया गाना सुना? फ़ुल वॉल्यूम पे सुन, मज़ा आ जाएगा!", ["Rohan, naya GAANA suna?", "FULL volume pe sun, maza aa jaayega!"], "teen friend, excited"),
                ("beta", "Rohan", "ईयरफ़ोन लगा लिए! चल, सड़क पार करके चाय पीते हैं।", ["EARPHONE laga liye!", "Chal, SADAK paar karke chai peete hain."], "teenager, happy, a bit loud")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "lorry", 1500, 980, 0.9, {"move": (-260, 0), "flip": True}),
                               ("actor", "beta", 900, 660, 0.6, "happy", (1, 0.2), {}),
                               ("prop", "earbuds", 900, 668, 1.0, {"ear": 90}),
                               ("actor", "dost", 420, 630, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1})],
         shake=(5, 1.2), red=True, cam=(1.04, 1.1, 0.55, 0.6), chips=[("HORN... HORN... SUNAAI NAHI DIYA", RED, "white", 0)],
         fx=[("horn", 0.2), ("horn", 1.0), ("brakes", 1.8)],
         lines=[("dost", "Aman", "रोहन! ट्रक! रोहन, पीछे हट!", ["ROHAN! TRUCK!", "Rohan, PEECHHE hat!"], "friend screaming"),
                ("beta", "Rohan", "आँ? क्या? कुछ बोला?", ["Aan? KYA?", "Kuchh bola?"], "teenager confused, can't hear")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "lorry", 1300, 980, 0.9, {"flip": True}),
                               ("actor", "dost", 760, 640, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 960, 650, 0.6, "shock", (-1, 0.2), {"pose": "stop", "rot": -8})],
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("EK HAATH KI DOORI", YEL, "#111", 0)],
         lines=[("dost", "Aman", "मैंने हाथ पकड़ के खींचा, वरना...! तुझे हॉर्न भी सुनाई नहीं दिया!", ["Maine HAATH pakad ke kheencha, warna...!", "Tujhe HORN bhi sunaai nahi diya!"], "friend shaken, angry and scared"),
                ("beta", "Rohan", "मैं... मैंने तो दाएँ देखा था... फ़ोन में गाना बदल रहा था...", ["Main... maine to DAAYE dekha tha...", "...phone mein GAANA badal raha tha..."], "teenager shaking, scared")]),
    dict(kind="choice", hold=2.8, a=("EK KAAN MEIN EARPHONE", "aadha sun lunga"), b=("DONO NIKAAL DO", "sadak par sirf sadak"),
         lines=[("narr", "", "आप क्या करते? एक कान में ईयरफ़ोन रखकर सड़क पार करते... या दोनों निकाल देते?",
                 ["Aap kya karte?", "EK kaan mein earphone... ya DONO nikaal dete?"], ASK)]),
    dict(kind="story", layers=close("beta", "sad", "street-day:blur", {"pose": "clasp"}), cam=(1.0, 1.05, 0.5, 0.5),
         lines=[("beta", "Rohan", "एक कान से भी पता नहीं चलता गाड़ी किधर से आ रही है। अब से सड़क पर ईयरफ़ोन जेब में।", ["Ek kaan se bhi pata nahi chalta gaadi KIDHAR se aa rahi hai.", "Ab se sadak par earphone JEB mein."], "teenager, quiet, learning")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "police", 560, 620, 0.62, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 900, 640, 0.6, "worried", (-1, 0.2)),
                               ("actor", "dost", 1120, 640, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("TRAFFIC POLICE · ZEBRA CROSSING", "white", "#111", 0)],
         lines=[("police", "Havaldar", "बेटा, ट्रक वाले को तुम उसके शीशे में दिखते ही नहीं थे। बड़ी गाड़ी के ठीक आगे और पीछे ड्राइवर को कुछ नहीं दिखता।",
                 ["Beta, truck wale ko tum uske SHEESHE mein dikhte hi nahi the.", "Badi gaadi ke theek AAGE aur PEECHHE driver ko kuchh nahi dikhta."], "traffic policeman, firm but kind"),
                ("police", "Havaldar", "ज़ेबरा क्रॉसिंग से, रुककर, दाएँ, बाएँ, फिर दाएँ देखो। और फ़ोन जेब में।",
                 ["ZEBRA crossing se, ruk kar, DAAYE, BAAYE, phir DAAYE dekho.", "Aur PHONE jeb mein."], "policeman, clear")]),
    dict(kind="choice", hold=2.8, a=("BHAAG KE PAAR", "gaadi abhi door hai"), b=("RUKO, GUZARNE DO", "phir chalo, bhaago mat"),
         lines=[("narr", "", "और अगर गाड़ी दूर दिखे? आप भागकर पार करते... या रुककर उसे जाने देते?",
                 ["Aur agar gaadi DOOR dikhe?", "BHAAG ke paar... ya RUKO, guzarne do?"], ASK)]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "beta", 800, 640, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "dost", 1040, 640, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1240, 690, 0.48, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("AGLE DIN · EARPHONE JEB MEIN", "white", "#111", 0)],
         lines=[("beti", "Chhoti", "भैया, आपके ईयरफ़ोन कहाँ गए?", ["Bhaiya, aapke EARPHONE kahan gaye?"], "little sister, curious"),
                ("beta", "Rohan", "सड़क पर जेब में! पहले रुको, देखो, सुनो, फिर चलो। गाना चाय पर सुनेंगे!", ["Sadak par JEB mein! Ruko, DEKHO, SUNO, phir chalo.", "GAANA chai par sunenge!"], "teenager laughing, proud")]),
    dict(kind="steps", steps_title="SADAK PAAR: YAAD RAKHO",
         steps=["SADAK PAR EARPHONE NAHI", "FONE JEB MEIN, AANKH SADAK PAR", "ZEBRA CROSSING SE PAAR",
                "RUKO · DAAYE · BAAYE · DAAYE", "GAADI DOOR? FIR BHI BHAAGO MAT", "TRUCK KE AAGE-PEECHHE MAT"],
         lines=[("narr", "", "सड़क पर ईयरफ़ोन मत लगाओ, एक कान में भी नहीं, ताकि हॉर्न और गाड़ी की आवाज़ सुनाई दे। फ़ोन जेब में रखो और आँखें सड़क पर। ज़ेबरा क्रॉसिंग से पार करो। रुककर दाएँ, बाएँ, फिर दाएँ देखो। गाड़ी दूर दिखे तब भी भागो मत, उसे जाने दो। और ट्रक या बस के ठीक आगे या पीछे से कभी मत निकलो, ड्राइवर तुम्हें देख नहीं पाता।",
                 ["Sadak par EARPHONE nahi.", "Phone JEB mein, aankh SADAK par.", "ZEBRA crossing se paar.",
                  "Ruko, DAAYE, BAAYE, DAAYE.", "Gaadi door? Phir bhi BHAAGO mat.", "Truck ke AAGE-PEECHHE mat."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "police", 420, 620, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 640, 640, 0.58, "happy", (1, 0.2)),
                               ("actor", "dost", 840, 640, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1020, 690, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR MEIN TEENAGER?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में कोई ईयरफ़ोन लगाकर बाहर जाता है? ये वीडियो उसे ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein koi EARPHONE laga ke bahar jaata hai?", "Ye video use zaroor DIKHAO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Kaan Mein Earphone, Saamne Truck! 😱🎧 Sadak Par Ek Galti | Raat Ki Kahaani",
    description=("कोचिंग के बाहर नया गाना, फ़ुल वॉल्यूम, और सड़क पार… पीछे से ट्रक का हॉर्न, पर रोहन को कुछ सुनाई नहीं दिया। "
                 "दोस्त ने आखिरी पल में हाथ खींचा। आप क्या करते?\n\n"
                 "✅ सड़क पार करते समय:\n"
                 "1. सड़क पर ईयरफ़ोन मत लगाओ — एक कान में भी नहीं\n"
                 "2. फ़ोन जेब में, आँखें सड़क पर\n"
                 "3. ज़ेबरा क्रॉसिंग / सिग्नल से पार करो\n"
                 "4. रुको, दाएँ-बाएँ-फिर दाएँ देखो, फिर चलो\n"
                 "5. गाड़ी दूर दिखे तब भी भागकर पार मत करो\n"
                 "6. ट्रक या बस के ठीक आगे-पीछे से मत निकलो, ड्राइवर को नहीं दिखता\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #roadsafety #earphones #2danimation"),
    tags=["road safety hindi", "raat ki kahani", "hindi animated story", "earphones road accident", "road crossing tips",
          "teenager safety", "truck blind spot", "zebra crossing", "suspense story hindi", "moral story hindi"]))

STORIES.append(EARPHONE)


# --------------------------------------------------------------------------- RK-23  room heater and the quilt at night (storyboard: storyboards/rk23_heater_aur_rajai.md)
def heater_room(*actors, on=True, fire=0):
    """room-winter with the heater close to the bed; fire = 0 (none), 1 (quilt edge smouldering), 2 (flames)."""
    lay = [("bg", "room-winter"), ("prop", "heater", 1300, 900, 0.8, {"on": on}), *actors]
    if fire:
        lay.insert(2, ("prop", "flames", 1180, 660, 0.45 if fire == 1 else 0.8, {}))
    return lay


HEATER = dict(slug="rk23_heater_aur_rajai", thumb=dict(scene=2, face=("mummy", "shock", 1660, 600, 1.0),
                                                     text=[("HEATER KE PAAS", "white", 130), ("RAJAI?", RED, 170)]),
              scenes=[
    dict(kind="story", layers=heater_room(("actor", "beti", 800, 600, 0.5, "happy", (1, 0.2), {"rot": 80, "still": True}),
                                          ("actor", "mummy", 440, 600, 0.62, "happy", (1, 0.2), {"pose": "open"})),
         tint=COLD, cam=(1.0, 1.05, 0.5, 0.55), chips=[("RAAT 11 BAJE · KADAKTI THAND", "white", "#111", 0)],
         title=[("RAAT 11 BAJE", "white", 110), ("HEATER CHALU...", YEL, 110)],
         lines=[("beti", "Gudiya", "मम्मी, हीटर पास में रखो ना, बहुत ठंड है!", ["Mummy, HEATER paas mein rakho na,", "bahut THAND hai!"], "little girl in bed, shivering"),
                ("mummy", "Mummy", "ठीक है, पलंग के पास रख दिया। रात भर चलने दो, सो जाओ।", ["Theek hai, PALANG ke paas rakh diya.", "RAAT bhar chalne do, so jao."], "mother, sleepy, loving")]),
    dict(kind="story", layers=heater_room(("actor", "beti", 800, 600, 0.5, "sad", (1, 0.2), {"rot": 80, "still": True}), fire=1),
         tint=COLD, cam=(1.05, 1.12, 0.7, 0.6), chips=[("RAAT 2 BAJE · RAJAI KHISAK GAYI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "खाँसी... ये जलने की बदबू कैसी? मम्मी... मम्मी!", ["...ye JALNE ki badboo kaisi?", "Mummy... MUMMY!"], "little girl coughing, frightened")]),
    dict(kind="story", layers=heater_room(("actor", "mummy", 560, 600, 0.62, "shock", (1, 0.2), {"pose": "stop"}),
                                          ("actor", "papa", 300, 600, 0.62, "shock", (1, 0.2)),
                                          ("actor", "beti", 860, 660, 0.48, "shock", (-1, 0.2), {"pose": "clasp"}), fire=2),
         shake=(5, 1.2), red=True, cam=(1.04, 1.1, 0.6, 0.55), chips=[("RAJAI KA KONA JAL RAHA HAI", RED, "white", 0)],
         lines=[("mummy", "Mummy", "हे भगवान! रज़ाई जल रही है! पानी लाओ, जल्दी पानी डालो!", ["Hey bhagwan! RAJAI jal rahi hai!", "PAANI lao, jaldi paani daalo!"], "mother screaming"),
                ("papa", "Papa", "रुको! हीटर चालू है, उसमें करंट है!", ["RUKO! HEATER chalu hai,", "usmein KARANT hai!"], "father, sharp, alert")]),
    dict(kind="choice", hold=2.8, a=("TURANT PAANI DAALO", "aag bujhao"), b=("PEHLE PLUG / MAIN SWITCH", "phir kambal se dabao"),
         lines=[("narr", "", "आप क्या करते? तुरंत पानी डालते... या पहले हीटर का बिजली बंद करते?",
                 ["Aap kya karte?", "Turant PAANI... ya pehle BIJLI band?"], ASK)]),
    dict(kind="story", layers=heater_room(("actor", "papa", 1100, 600, 0.62, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                          ("actor", "mummy", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "clasp"}),
                                          ("actor", "beti", 380, 660, 0.48, "worried", (1, 0.2)), on=False, fire=1),
         cam=(1.0, 1.06, 0.6, 0.55), chips=[("PEHLE SWITCH · PHIR GEELA KAMBAL", YEL, "#111", 0)],
         lines=[("papa", "Papa", "स्विच बंद, प्लग निकाला। अब मोटे गीले कंबल से दबाओ, हवा बंद तो आग बंद।",
                 ["SWITCH band, PLUG nikala.", "Ab mote GEELE kambal se dabao, hawa band to aag band."], "father, fast and steady"),
                ("mummy", "Mummy", "बुझ गई... गुड़िया, बाहर चलो, यहाँ धुआँ है।", ["Bujh gayi...", "Gudiya, BAAHAR chalo, yahan DHUAAN hai."], "mother, shaken, protective")]),
    dict(kind="story", layers=close("papa", "sad", "room-winter:blur", {"pose": "open"}), cam=(1.0, 1.05, 0.5, 0.5),
         lines=[("papa", "Papa", "हीटर को पलंग के इतने पास रख दिया था। सोते में रज़ाई खिसकी, और सीधे गरम रॉड पर।",
                 ["HEATER ko palang ke itne PAAS rakh diya tha.", "Sote mein RAJAI khiski, aur seedhe garam ROD par."], "father, quiet, guilty")]),
    dict(kind="choice", hold=2.8, a=("RAAT BHAR CHALAO", "thand bahut hai"), b=("SONE SE PEHLE BAND", "rajai, garam kapde"),
         lines=[("narr", "", "और ठंडी रात में? आप हीटर रात भर चलाते... या सोने से पहले बंद कर देते?",
                 ["Aur THANDI raat mein?", "Raat bhar CHALAO... ya sone se pehle BAND?"], ASK)]),
    dict(kind="story", layers=[("bg", "room-winter"), ("prop", "heater", 1500, 900, 0.7, {"on": False}),
                               ("actor", "papa", 500, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 760, 600, 0.62, "happy", (1, 0.2)),
                               ("actor", "beti", 1000, 680, 0.48, "happy", (-1, 0.2), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("AGLI RAAT · 1 METER DOOR, SONE SE PEHLE BAND", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "हीटर एक मीटर दूर, और सोने से पहले बंद! मैंने दो रज़ाई ओढ़ ली!", ["Heater EK METER door, aur sone se pehle BAND!", "Maine DO rajai odh li!"], "little girl, proud"),
                ("mummy", "Mummy", "और परदे, कपड़े सब हीटर से दूर। शाबाश!", ["Aur PARDE, KAPDE sab heater se door.", "SHAABASH!"], "mother, happy")]),
    dict(kind="steps", steps_title="HEATER: YAAD RAKHO",
         steps=["HEATER 1 METER DOOR", "SONE SE PEHLE BAND", "RAJAI, PARDE, KAPDE DOOR",
                "AAG? PEHLE PLUG / SWITCH", "BIJLI KI AAG PE PAANI NAHI", "DHUAAN? SAB BAAHAR · 101"],
         lines=[("narr", "", "हीटर को पलंग, रज़ाई, परदे और कपड़ों से कम से कम एक मीटर दूर रखो। सोने से पहले हीटर बंद करो, रात भर मत चलाओ। आग लगे तो पहले प्लग या मेन स्विच बंद करो, चालू बिजली की आग पर पानी मत डालो। छोटी आग को मोटे गीले कंबल से दबाओ। धुआँ ज़्यादा हो, तो सबको बाहर निकालो और एक सौ एक पर फ़ायर ब्रिगेड बुलाओ।",
                 ["Heater 1 METER door.", "Sone se pehle BAND.", "Rajai, parde, kapde DOOR.",
                  "Aag? Pehle PLUG / SWITCH.", "Bijli ki aag pe PAANI nahi.", "Dhuaan? Sab BAAHAR, 101."], None)]),
    dict(kind="outro", layers=[("bg", "room-winter"),
                               ("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 640, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "kaka", 860, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1040, 690, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR MEIN HEATER?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में रात को हीटर चलता है? ये वीडियो पूरे परिवार को दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein raat ko HEATER chalta hai?", "Ye video poore PARIVAR ko dikhao, aur COMMENT karo."], None)]),
], seo=dict(
    title="Heater Ke Paas Rajai, Raat 2 Baje Aag! 🔥😨 Paani Daaloge? | Raat Ki Kahaani",
    description=("कड़कती ठंड, हीटर पलंग के पास, रात भर चालू… रात दो बजे रज़ाई खिसकी और जलने लगी। "
                 "मम्मी चिल्लाईं 'पानी डालो!' पर हीटर में करंट था। आप क्या करते?\n\n"
                 "✅ रूम हीटर की सुरक्षा:\n"
                 "1. हीटर को पलंग, रज़ाई, परदे और कपड़ों से कम से कम 1 मीटर दूर रखो\n"
                 "2. सोने से पहले हीटर बंद करो\n"
                 "3. आग लगे तो पहले प्लग / मेन स्विच बंद करो\n"
                 "4. चालू बिजली की आग पर पानी मत डालो\n"
                 "5. छोटी आग: मोटे गीले कंबल से दबाओ\n"
                 "6. धुआँ ज़्यादा: सब बाहर, 101 फ़ायर ब्रिगेड\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #firesafety #roomheater #2danimation"),
    tags=["room heater safety", "raat ki kahani", "hindi animated story", "fire safety hindi", "winter safety tips",
          "electric fire", "heater fire", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(HEATER)


# --------------------------------------------------------------------------- RK-24  LPG gas leak at dawn (storyboard: storyboards/rk24_gas_ki_badboo.md)
def rasoi(*actors, night=True, smell=1.0):
    """kitchen with the gas smell drifting up from the stove; smell=0 for none."""
    lay = [("bg", "kitchen-night" if night else "kitchen")]
    if smell:
        lay.append(("prop", "gas_smell", 1410, 500, 1.2, {"k": smell}))
    return lay + list(actors)


GAS = dict(slug="rk24_gas_ki_badboo", thumb=dict(scene=1, face=("papa", "shock", 1660, 600, 1.0),
                                               text=[("GAS KI BADBOO", "white", 140), ("LIGHT JALAOGE?", RED, 140)]),
           scenes=[
    dict(kind="story", layers=rasoi(("actor", "mummy", 560, 600, 0.62, "worried", (1, 0.2), {"pose": "cheeks"}), smell=0.6),
         tint=COLD, cam=(1.0, 1.05, 0.45, 0.55), chips=[("SUBAH 5 BAJE · RASOI ANDHERI", "white", "#111", 0)],
         title=[("SUBAH 5 BAJE", "white", 110), ("AJEEB SI BADBOO...", YEL, 110)],
         lines=[("mummy", "Mummy", "ये कैसी बदबू है? सड़े अंडे जैसी... लगता है गैस!", ["Ye kaisi BADBOO hai?", "Sade ande jaisi... lagta hai GAS!"], "mother sniffing, alarmed, half asleep")]),
    dict(kind="story", layers=rasoi(("actor", "papa", 620, 600, 0.62, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "mummy", 380, 600, 0.62, "shock", (1, 0.2), {"pose": "cheeks"})),
         tint=COLD, red=True, cam=(1.04, 1.1, 0.4, 0.45), chips=[("SWITCH = CHINGAARI", RED, "white", 0)],
         lines=[("papa", "Papa", "इतना अँधेरा है, कुछ दिख नहीं रहा। रुको, लाइट जलाता हूँ, फिर देखते हैं।", ["Itna ANDHERA hai, kuchh dikh nahi raha.", "Ruko, LIGHT jalata hoon, phir dekhte hain."], "father sleepy, reaching for the switch")]),
    dict(kind="story", layers=rasoi(("actor", "beta", 300, 610, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                    ("actor", "papa", 760, 600, 0.62, "shock", (-1, 0.2)),
                                    ("actor", "mummy", 560, 600, 0.62, "worried", (1, 0.2), {"pose": "clasp"})),
         shake=(4, 1.0), cam=(1.0, 1.06, 0.4, 0.55),
         lines=[("beta", "Rahul", "पापा रुको! स्विच मत छुओ! एक चिंगारी और पूरी रसोई...!", ["PAPA RUKO! SWITCH mat chhuo!", "Ek CHINGAARI aur poori rasoi...!"], "teenager shouting, urgent")]),
    dict(kind="choice", hold=2.8, a=("LIGHT JALAO", "pehle dekh to lein"), b=("KOI SWITCH NAHI", "regulator band, khidki kholo"),
         lines=[("narr", "", "आप क्या करते? लाइट जलाकर देखते... या कोई स्विच नहीं छूते?",
                 ["Aap kya karte?", "LIGHT jalate... ya koi SWITCH nahi?"], ASK)]),
    dict(kind="story", layers=rasoi(("actor", "beta", 1300, 610, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "papa", 400, 600, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                                    ("actor", "mummy", 700, 600, 0.62, "worried", (1, 0.2)), smell=0.5),
         cam=(1.0, 1.05, 0.55, 0.55), chips=[("REGULATOR BAND · KHIDKI-DARWAAZE KHULE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "रेगुलेटर बंद कर दिया। पापा, सारी खिड़कियाँ, दरवाज़े खोलो। मम्मी, गुड़िया और दादाजी को बाहर ले चलो।",
                 ["REGULATOR band kar diya.", "Papa, saari KHIDKIYAAN kholo. Mummy, sabko BAAHAR le chalo."], "teenager, quick and steady"),
                ("papa", "Papa", "मोबाइल की टॉर्च जला लूँ?", ["Mobile ki TORCH jala loon?"], "father, unsure")]),
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "beta", 760, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 1000, 600, 0.62, "worried", (-1, 0.2)),
                               ("actor", "mummy", 1220, 600, 0.62, "worried", (-1, 0.2)),
                               ("actor", "beti", 1420, 680, 0.48, "sad", (-1, 0.2))],
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("BAAHAR SE CALL · 1906 GAS EMERGENCY", "white", "#111", 0)],
         lines=[("beta", "Rahul", "अंदर कुछ भी चालू-बंद नहीं, फ़ोन भी नहीं। बाहर आकर अब गैस इमरजेंसी उन्नीस सौ छह पर कॉल कर रहा हूँ।",
                 ["ANDAR kuchh bhi chalu-band nahi, phone bhi nahi.", "BAAHAR aa ke ab gas emergency 1906 par call."], "teenager on phone, calm"),
                ("mummy", "Mummy", "अच्छा हुआ लाइट नहीं जलाई...", ["Achha hua LIGHT nahi jalaayi..."], "mother, shaken, relieved")]),
    dict(kind="choice", hold=2.8, a=("MAACHIS SE CHECK", "lau se pata chalega"), b=("SAABUN KA PAANI", "ya mechanic ka intezaar"),
         lines=[("narr", "", "और लीक कहाँ है, ये कैसे ढूँढते? माचिस जलाकर... या साबुन के पानी से?",
                 ["Aur LEAK kaise dhoondhte?", "MAACHIS jala ke... ya SAABUN ke paani se?"], ASK)]),
    dict(kind="story", layers=rasoi(("actor", "dost", 1180, 610, 0.6, "happy", (-1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "beta", 760, 610, 0.6, "happy", (1, 0.2)),
                                    ("actor", "papa", 500, 600, 0.62, "happy", (1, 0.2)), night=False, smell=0),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("GAS MECHANIC · PIPE PURANA THA", "white", "#111", 0)],
         lines=[("dost", "Mechanic", "पाइप फट गया था, पाँच साल पुराना। साबुन के पानी से बुलबुले दिखे। माचिस से ढूँढते तो धमाका हो जाता।",
                 ["PIPE phat gaya tha, paanch saal purana.", "SAABUN ke paani se bulbule dikhe. MAACHIS se dhoondhte to DHAMAAKA."], "gas mechanic, matter of fact"),
                ("dost", "Mechanic", "आई एस आई मार्क वाला पाइप लगाओ, और रात को रेगुलेटर बंद करके सोओ।",
                 ["ISI mark wala PIPE lagao,", "aur raat ko REGULATOR band karke so-o."], "mechanic, friendly")]),
    dict(kind="story", layers=rasoi(("actor", "beti", 760, 680, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "mummy", 500, 600, 0.62, "happy", (1, 0.2)), smell=0),
         cam=(1.0, 1.04, 0.45, 0.55), chips=[("AGLI RAAT · REGULATOR OFF", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "मम्मी, खाना बन गया, अब रेगुलेटर ऑफ़! पीला वाला नॉब घुमाओ!", ["Mummy, khaana ban gaya, ab REGULATOR off!", "PEELA wala knob ghumao!"], "little girl, proud"),
                ("mummy", "Mummy", "शाबाश! अब हमारी रसोई का नया नियम।", ["SHAABASH!", "Ab hamari rasoi ka naya NIYAM."], "mother, smiling")]),
    dict(kind="steps", steps_title="GAS LEAK: YAAD RAKHO",
         steps=["BADBOO? KOI SWITCH NAHI", "MAACHIS, LIGHTER, AGARBATTI NAHI", "REGULATOR TURANT BAND",
                "KHIDKI-DARWAAZE KHOLO", "SAB BAAHAR · BAAHAR SE 1906", "LEAK: SAABUN KA PAANI, MAACHIS NAHI"],
         lines=[("narr", "", "गैस की बदबू आए, तो कोई भी स्विच चालू या बंद मत करो, माचिस, लाइटर या अगरबत्ती मत जलाओ। तुरंत रेगुलेटर बंद करो, सारे खिड़की-दरवाज़े खोलो, और सबको बाहर ले जाओ। फ़ोन भी बाहर जाकर करो, एल पी जी इमरजेंसी नंबर उन्नीस सौ छह पर। लीक ढूँढना हो तो साबुन का पानी, माचिस कभी नहीं। और रात को सोने से पहले रेगुलेटर बंद करो।",
                 ["Badboo? Koi SWITCH nahi.", "MAACHIS, lighter, agarbatti NAHI.", "REGULATOR turant band.",
                  "KHIDKI-darwaaze kholo.", "Sab BAAHAR, baahar se 1906.", "Leak: SAABUN ka paani, maachis NAHI."], None)]),
    dict(kind="outro", layers=rasoi(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                    ("actor", "beta", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                    ("actor", "beti", 1000, 690, 0.48, "happy", (1, 0.2)), night=False, smell=0),
         cam=(1.04, 1.0, 0.4, 0.6), outro_title=[("GHAR MEIN GAS CYLINDER?", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में गैस सिलेंडर है? ये वीडियो पूरे परिवार को दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein GAS cylinder hai?", "Ye video poore PARIVAR ko dikhao, aur COMMENT karo."], None)]),
], seo=dict(
    title="Subah 5 Baje Gas Ki Badboo! Light Jalaoge? 😱🔥 | Raat Ki Kahaani",
    description=("सुबह पाँच बजे रसोई में सड़े अंडे जैसी बदबू… पापा अँधेरे में लाइट का स्विच दबाने वाले थे। "
                 "एक चिंगारी और पूरा घर… आप क्या करते?\n\n"
                 "✅ गैस लीक हो तो:\n"
                 "1. कोई भी स्विच चालू या बंद मत करो\n"
                 "2. माचिस, लाइटर, अगरबत्ती, दीया मत जलाओ\n"
                 "3. तुरंत रेगुलेटर बंद करो\n"
                 "4. सारे खिड़की-दरवाज़े खोलो, सबको बाहर ले जाओ\n"
                 "5. फ़ोन बाहर जाकर करो: LPG इमरजेंसी 1906\n"
                 "6. लीक ढूँढने के लिए साबुन का पानी, माचिस कभी नहीं; ISI पाइप, रात को रेगुलेटर बंद\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #gasleak #lpgsafety #2danimation"),
    tags=["gas leak safety", "raat ki kahani", "hindi animated story", "lpg cylinder safety", "1906 helpline",
          "kitchen safety hindi", "fire safety hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(GAS)


# --------------------------------------------------------------------------- RK-25  "scan this QR to get paid" scam (storyboard: storyboards/rk25_qr_scan_karo_paise_lo.md)
QR = dict(slug="rk25_qr_scan_karo_paise_lo", thumb=dict(scene=1, face=("papa", "shock", 1660, 600, 1.0),
                                                       text=[("PAISE LENE KE LIYE", "white", 110), ("PIN DAALO?", RED, 160)]),
          scenes=[
    dict(kind="story", layers=ghar(("actor", "papa", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 900, 600, 0.62, "happy", (-1, 0.2), {"pose": "open"})),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("PURAANA SOFA · ONLINE BECHNA HAI", "white", "#111", 0)],
         title=[("DOPAHAR 2 BAJE", "white", 110), ("PEHLA GRAAHAK!", YEL, 110)],
         lines=[("papa", "Papa", "सोफ़ा ऑनलाइन डाला और दस मिनट में ग्राहक का फ़ोन! फ़ौजी हैं, पूरे आठ हज़ार दे रहे हैं।", ["Sofa ONLINE daala, das minute mein GRAAHAK!", "FAUJI hain, poore AATH hazaar de rahe hain."], "father delighted"),
                ("mummy", "Mummy", "बिना देखे ही? अच्छा है, जल्दी बिक जाएगा।", ["Bina DEKHE hi?", "Achha hai, jaldi bik jaayega."], "mother, pleased")]),
    dict(kind="story", layers=call("happy"), cam=(1.0, 1.05, 0.5, 0.5), chips=[("'FAUJI' GRAAHAK · VIDEO NAHI", RED, "white", 0)],
         lines=[("nakli", "Graahak", "सर, मैं आर्मी में हूँ, अभी बाहर नहीं आ सकता। मैंने व्हाट्सऐप पर क्यू आर कोड भेजा है, स्कैन करके अपना पिन डालिए, पैसे आपके खाते में आ जाएँगे।",
                 ["Sir, main ARMY mein hoon, bahar nahi aa sakta.", "QR code bheja hai, SCAN karke PIN daaliye, paise aa jaayenge."], "smooth caller, polite, in a hurry")]),
    dict(kind="story", layers=ghar(("actor", "papa", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 860, 680, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1})),
         cam=(1.04, 1.1, 0.4, 0.55), chips=[("SCREEN PAR: PAY ₹8000? ENTER UPI PIN".replace("₹", "RS "), YEL, "#111", 0)],
         lines=[("beti", "Priya", "पापा, स्क्रीन पर तो लिखा है 'पे आठ हज़ार'! पैसे आने के लिए पिन क्यों?", ["Papa, screen par to likha hai 'PAY 8000'!", "Paise AANE ke liye PIN kyon?"], "teenage daughter, sharp, suspicious")]),
    dict(kind="choice", hold=2.8, a=("PIN DAALO", "fauji hain, bharosa"), b=("CALL KAATO", "paise lene mein PIN nahi"),
         lines=[("narr", "", "आप क्या करते? फ़ौजी पर भरोसा करके पिन डालते... या कॉल काट देते?",
                 ["Aap kya karte?", "PIN daalte... ya CALL kaat dete?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beti", 760, 680, 0.5, "worried", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "papa", 1040, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"})),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("PIN = PAISE BHEJNA, LENA NAHI", YEL, "#111", 0)],
         lines=[("beti", "Priya", "पापा, पैसे लेने के लिए कभी कुछ स्कैन नहीं करना पड़ता, न पिन। पिन डालो तो पैसे जाते हैं।",
                 ["Papa, paise LENE ke liye kabhi SCAN nahi, na PIN.", "PIN daalo to paise JAATE hain."], "daughter, firm and clear"),
                ("papa", "Papa", "मैं तो डालने ही वाला था... आठ हज़ार चले जाते।", ["Main to daalne hi wala tha...", "...AATH hazaar chale jaate."], "father, shocked, embarrassed")]),
    dict(kind="story", layers=call("shock", {"pose": "point"}), cam=(1.0, 1.06, 0.5, 0.5), shake=(3, 0.8),
         chips=[("DOBARA CALL · DHAMKI", RED, "white", 0)],
         lines=[("nakli", "Graahak", "सर, मैंने पहले एक रुपया भेजकर टेस्ट किया था, अब आप पिन नहीं डालोगे तो आर्मी में शिकायत करूँगा!",
                 ["Sir, maine pehle EK RUPAYA bhej ke test kiya tha,", "ab PIN nahi daaloge to SHIKAYAT karunga!"], "caller turning rude, pressuring")]),
    dict(kind="choice", hold=2.8, a=("DARR KE PIN DAALO", "shikayat na ho"), b=("BLOCK + 1930", "report karo"),
         lines=[("narr", "", "और जब वो धमकी दे? आप डरकर पिन डालते... या नंबर ब्लॉक करके रिपोर्ट करते?",
                 ["Aur jab wo DHAMKI de?", "Darr ke PIN... ya BLOCK aur REPORT?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "papa", 560, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 820, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 1080, 600, 0.62, "happy", (-1, 0.2))),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("BLOCK · REPORT · 1930 / CYBERCRIME.GOV.IN", "white", "#111", 0)],
         lines=[("papa", "Papa", "ब्लॉक किया, और साइबरक्राइम पोर्टल पर रिपोर्ट भी। असली ग्राहक घर आकर देखेगा, फिर नक़द या मेरे खाते में भेजेगा।",
                 ["BLOCK kiya, aur CYBERCRIME portal par report bhi.", "Asli graahak ghar aa ke DEKHEGA, phir paise BHEJEGA."], "father, confident now"),
                ("beti", "Priya", "और कभी पैसे कट जाएँ, तो उसी वक़्त उन्नीस सौ तीस पर कॉल!", ["Aur kabhi paise KAT jaayein,", "to usi waqt 1930 par CALL!"], "daughter, proud")]),
    dict(kind="steps", steps_title="QR SCAM: YAAD RAKHO",
         steps=["PAISE LENE MEIN PIN NAHI", "QR SCAN = PAISE BHEJNA", "'FAUJI / SIR' KI JALDI = SHAK",
                "GRAAHAK GHAR AAKE DEKHE", "DHAMKI? BLOCK + REPORT", "PAISE KATE? TURANT 1930"],
         lines=[("narr", "", "पैसे लेने के लिए कभी क्यू आर स्कैन नहीं करना पड़ता, और न ही यू पी आई पिन डालना पड़ता है। पिन सिर्फ़ पैसे भेजने के लिए है। जो ख़ुद को फ़ौजी या अफ़सर बताकर जल्दी मचाए, उस पर शक करो। सामान ऑनलाइन बेचो तो ग्राहक को घर आकर देखने दो। धमकी मिले तो नंबर ब्लॉक करो और रिपोर्ट करो। और पैसे कट जाएँ, तो तुरंत उन्नीस सौ तीस पर कॉल करो।",
                 ["Paise LENE mein PIN nahi.", "QR scan = paise BHEJNA.", "'Fauji / Sir' ki JALDI = SHAK.",
                  "Graahak GHAR aake dekhe.", "Dhamki? BLOCK + REPORT.", "Paise kate? Turant 1930."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "kaka", 820, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.5, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("ONLINE SAAMAN BECHTE HO?", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में कोई ऑनलाइन सामान बेचता है? ये वीडियो उन्हें ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein koi ONLINE saaman bechta hai?", "Ye video unhe zaroor DIKHAO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Paise Lene Ke Liye PIN Daalo? 😨📱 QR Code Scam | Raat Ki Kahaani",
    description=("पापा ने पुराना सोफ़ा ऑनलाइन डाला, दस मिनट में 'फ़ौजी' ग्राहक का फ़ोन: 'क्यू आर स्कैन करो, पिन डालो, पैसे आ जाएँगे।' "
                 "स्क्रीन पर लिखा था PAY ₹8000… आप क्या करते?\n\n"
                 "✅ QR / UPI स्कैम से बचो:\n"
                 "1. पैसे लेने के लिए कभी QR स्कैन या UPI पिन नहीं डालना पड़ता\n"
                 "2. पिन डालना = पैसे भेजना\n"
                 "3. ख़ुद को फ़ौजी / अफ़सर बताकर जल्दी मचाए तो शक करो\n"
                 "4. ऑनलाइन बेचो तो ग्राहक घर आकर सामान देखे\n"
                 "5. धमकी मिले: ब्लॉक करो, cybercrime.gov.in पर रिपोर्ट\n"
                 "6. पैसे कट जाएँ: तुरंत 1930\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #upiscam #cyberfraud #2danimation"),
    tags=["qr code scam", "raat ki kahani", "hindi animated story", "upi fraud hindi", "olx scam",
          "fake army buyer", "1930 helpline", "cyber fraud hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(QR)


# --------------------------------------------------------------------------- RK-26  snake bite on the way back from the field (storyboard: storyboards/rk26_khet_mein_saanp.md)
SAANP = dict(slug="rk26_khet_mein_saanp", thumb=dict(scene=1, face=("kaka", "pain", 1660, 600, 1.0),
                                                   text=[("SAANP NE KAATA!", "white", 130), ("KHOON CHOOSOGE?", RED, 140)]),
             scenes=[
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("actor", "kaka", 820, 640, 0.62, "happy", (1, 0.2), {"pose": "open", "walk": True, "move": (80, 0)}),
                               ("actor", "beta", 1080, 650, 0.6, "happy", (-1, 0.2), {"walk": True, "move": (80, 0)})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("SHAAM 7 BAJE · KHET SE WAAPSI", "white", "#111", 0)],
         title=[("SHAAM 7 BAJE", "white", 110), ("KHET KI PAGDANDI...", YEL, 110)],
         lines=[("kaka", "Dadaji", "आज गेहूँ को पानी दे दिया। चप्पल तो खेत में ही छूट गई, चल नंगे पाँव ही सही।", ["Aaj GEHOON ko paani de diya.", "Chappal khet mein CHHOOT gayi, chal NANGE paon hi sahi."], "old farmer, content, tired"),
                ("beta", "Rahul", "दादाजी, अँधेरा हो रहा है, टॉर्च जला लेता हूँ।", ["Dadaji, ANDHERA ho raha hai,", "TORCH jala leta hoon."], "grandson, careful")]),
    dict(kind="story", layers=[("bg", "khet-dusk"), ("prop", "snake", 1360, 960, 1.6, {}),
                               ("actor", "kaka", 880, 650, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 12}),
                               ("actor", "beta", 1140, 650, 0.6, "shock", (-1, 0.2), {"pose": "stop"})],
         shake=(5, 1.0), red=True, cam=(1.04, 1.1, 0.5, 0.6), chips=[("PAIR PAR DO DAANT KE NISHAAN", RED, "white", 0)],
         lines=[("kaka", "Dadaji", "आह! पैर में कुछ चुभा! वो देख... साँप! भाग गया!", ["AAH! Pair mein kuchh CHUBHA!", "Wo dekh... SAANP! Bhaag gaya!"], "old man crying out in pain"),
                ("beta", "Rahul", "दादाजी, हिलो मत! बैठ जाओ!", ["Dadaji, HILO mat!", "BAITH jao!"], "grandson, scared but quick")]),
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("actor", "aurat", 560, 640, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "kaka", 880, 680, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 25}),
                               ("actor", "beta", 1140, 650, 0.6, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.06, 0.5, 0.6),
         lines=[("aurat", "Padosan kaki", "रस्सी कसके बाँधो ऊपर! और ब्लेड से चीरकर ज़हर चूस लो, जल्दी!", ["RASSI kas ke baandho upar!", "Aur BLADE se cheer ke zeher CHOOS lo, jaldi!"], "village neighbour, panicking, sure of herself")]),
    dict(kind="choice", hold=2.8, a=("RASSI + CHEER KE CHOOSO", "zeher nikaalo"), b=("HILNE MAT DO", "pair seedha, turant hospital"),
         lines=[("narr", "", "आप क्या करते? रस्सी बाँधकर ज़हर चूसते... या पैर को हिलने न देकर सीधे अस्पताल?",
                 ["Aap kya karte?", "RASSI aur CHOOSNA... ya HILNE mat do, seedha HOSPITAL?"], ASK)]),
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("actor", "kaka", 820, 680, 0.62, "sad", (1, 0.2), {"pose": "clasp", "rot": 20}),
                               ("actor", "beta", 1080, 650, 0.6, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.06, 0.5, 0.6), chips=[("108 · PAIR SEEDHA, LAKDI SE SAHAARA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं काकी! चीरने-चूसने से ज़हर नहीं निकलता, घाव बिगड़ता है। कसी रस्सी से पैर ख़राब हो सकता है।",
                 ["Nahi kaki! CHEERNE-CHOOSNE se zeher nahi nikalta.", "KASI rassi se pair KHARAB ho sakta hai."], "grandson, firm"),
                ("beta", "Rahul", "दादाजी, घबराओ मत, हिलो मत। एक सौ आठ आ रही है। पैर को लकड़ी से सीधा बाँध दिया, ढीला।",
                 ["Dadaji, GHABRAO mat, hilo mat. 108 aa rahi hai.", "Pair LAKDI se seedha baandh diya, DHEELA."], "grandson, calm and gentle")]),
    dict(kind="choice", hold=2.8, a=("PEHLE GHAR KE NUSKHE", "jhaad-phoonk, jadi-booti"), b=("SEEDHA SARKAARI HOSPITAL", "anti-venom wahin"),
         lines=[("narr", "", "और अस्पताल गाँव से दूर हो तो? पहले घर के नुस्ख़े... या सीधे सरकारी अस्पताल?",
                 ["Aur hospital DOOR ho to?", "Pehle NUSKHE... ya seedha SARKAARI hospital?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 940, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1160, 610, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("SARKAARI HOSPITAL · ANTI-VENOM (ASV)", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "बहुत अच्छा किया राहुल। ज़हरीला साँप था। एंटी-वेनम सही वक़्त पे लग गया, दादाजी ठीक हो जाएँगे।",
                 ["Bahut ACHHA kiya Rahul. ZEHREELA saanp tha.", "ANTI-VENOM sahi waqt pe lag gaya, Dadaji theek ho jaayenge."], "doctor, relieved, kind"),
                ("doctor", "Doctor", "साँप के ज़हर का इलाज सिर्फ़ एंटी-वेनम है, और ये सरकारी अस्पताल में मुफ़्त मिलता है। एक-एक मिनट क़ीमती है।",
                 ["Zeher ka ilaaj sirf ANTI-VENOM hai,", "SARKAARI hospital mein MUFT. Ek-ek MINUTE keemti hai."], "doctor, clear")]),
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("actor", "kaka", 760, 640, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1000, 650, 0.6, "happy", (-1, 0.2)),
                               ("actor", "beti", 1200, 690, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("EK HAFTE BAAD · JOOTE + TORCH", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "दादाजी, अब खेत में जूते और टॉर्च! और डंडे से ठक-ठक करके चलना!", ["Dadaji, ab khet mein JOOTE aur TORCH!", "Aur DANDE se thak-thak karke chalna!"], "little girl, bossy and proud"),
                ("kaka", "Dadaji", "हाँ मेरी डॉक्टर! अब नंगे पाँव कभी नहीं।", ["Haan meri DOCTOR!", "Ab NANGE paon kabhi nahi."], "old man laughing")]),
    dict(kind="steps", steps_title="SAANP KAATE TO: YAAD RAKHO",
         steps=["GHABRAO MAT, HILO MAT", "PAIR / HAATH SEEDHA, DHEELA SAHAARA", "CHEERNA, CHOOSNA, KASI RASSI NAHI",
                "ANGOOTHI, CHOODI UTAARO", "TURANT 108 · SARKAARI HOSPITAL", "RAAT KO JOOTE + TORCH"],
         lines=[("narr", "", "साँप काटे, तो घबराओ मत और कटे हुए हिस्से को हिलने मत दो। उसे सीधा रखकर लकड़ी से ढीला सहारा दो। घाव को चीरना, चूसना, बर्फ़ लगाना या कसकर रस्सी बाँधना नहीं। अँगूठी, चूड़ी या पायल उतार दो, सूजन आ सकती है। तुरंत एक सौ आठ बुलाओ और सीधे सरकारी अस्पताल जाओ, वहाँ एंटी-वेनम मुफ़्त है। और रात को खेत में जूते पहनो और टॉर्च रखो।",
                 ["Ghabrao mat, HILO mat.", "Pair / haath SEEDHA, dheela sahaara.", "Cheerna, choosna, KASI RASSI nahi.",
                  "ANGOOTHI, choodi utaaro.", "Turant 108, SARKAARI hospital.", "Raat ko JOOTE + TORCH."], None)]),
    dict(kind="outro", layers=[("bg", "khet-dusk"),
                               ("actor", "papa", 420, 630, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 620, 630, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 820, 640, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1000, 690, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GAON MEIN RISHTEDAAR?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके गाँव में कोई खेत में काम करता है? ये वीडियो उन्हें ज़रूर भेजो, और कमेंट में बताओ।",
                 ["Gaon mein koi KHET mein kaam karta hai?", "Ye video unhe zaroor BHEJO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Khet Mein Saanp Ne Kaata! Zeher Chooso Ya Hospital? 😱🐍 | Raat Ki Kahaani",
    description=("शाम सात बजे, खेत से नंगे पाँव वापसी… दादाजी के पैर में साँप ने काट लिया। "
                 "पड़ोस की काकी चिल्लाईं 'रस्सी बाँधो, चीरकर ज़हर चूसो!' आप क्या करते?\n\n"
                 "✅ साँप काटे तो:\n"
                 "1. घबराओ मत, कटे हुए हिस्से को हिलने मत दो\n"
                 "2. हाथ / पैर सीधा रखो, लकड़ी से ढीला सहारा दो\n"
                 "3. घाव चीरना, चूसना, बर्फ़, कसी रस्सी — कुछ नहीं\n"
                 "4. अँगूठी, चूड़ी, पायल उतारो\n"
                 "5. तुरंत 108, सीधे सरकारी अस्पताल — एंटी-वेनम (ASV) मुफ़्त\n"
                 "6. रात को खेत में जूते और टॉर्च\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #snakebite #firstaid #2danimation"),
    tags=["snake bite first aid", "raat ki kahani", "hindi animated story", "saanp kaate to kya kare", "anti venom",
          "village story hindi", "108 ambulance", "farmer safety", "suspense story hindi", "moral story hindi"]))

STORIES.append(SAANP)


# --------------------------------------------------------------------------- RK-27  "electricity will be cut tonight" SMS scam (storyboard: storyboards/rk27_aaj_raat_bijli_kategi.md)
BIJLI = dict(slug="rk27_aaj_raat_bijli_kategi", thumb=dict(scene=1, face=("papa", "shock", 1660, 600, 1.0),
                                                         text=[("AAJ RAAT 9:30", "white", 140), ("BIJLI KATEGI?", RED, 150)]),
             scenes=[
    dict(kind="story", layers=ghar(("actor", "papa", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 900, 600, 0.62, "worried", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("SMS: 'BILL UPDATE NAHI, AAJ 9:30 BIJLI KATEGI'", RED, "white", 0)],
         title=[("RAAT 8 BAJE", "white", 110), ("EK SMS...", YEL, 110)],
         lines=[("papa", "Papa", "ये देखो मैसेज! पिछले महीने का बिल अपडेट नहीं हुआ, आज रात साढ़े नौ बजे बिजली कट जाएगी। ऑफ़िसर का नंबर दिया है।",
                 ["Ye dekho MESSAGE! Bill UPDATE nahi hua,", "aaj raat 9:30 BIJLI kat jaayegi. OFFICER ka number diya hai."], "father worried, reading phone"),
                ("mummy", "Mummy", "पर बिल तो भर दिया था! कल बच्चों का पेपर है, बिजली गई तो?", ["Par BILL to bhar diya tha!", "Kal bachchon ka PAPER hai, bijli gayi to?"], "mother anxious")]),
    dict(kind="story", layers=call("happy"), cam=(1.0, 1.05, 0.5, 0.5), chips=[("'BIJLI OFFICER' · PERSONAL MOBILE", RED, "white", 0)],
         lines=[("nakli", "Officer", "जी, आपका कनेक्शन आज कटेगा। रोकना है तो प्ले स्टोर से ये सपोर्ट ऐप डाउनलोड कीजिए, मैं आपका बिल अपडेट कर दूँगा। बस दस रुपये लगेंगे।",
                 ["Ji, aapka connection aaj KATEGA.", "Ye SUPPORT APP download kijiye, main bill update kar dunga. Bas DAS rupaye."], "smooth official-sounding caller, hurried")]),
    dict(kind="story", layers=ghar(("actor", "papa", 600, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beta", 880, 610, 0.6, "shock", (-1, 0.2), {"pose": "stop"}), bg="flat-night"),
         cam=(1.04, 1.1, 0.4, 0.55), chips=[("APP = AAPKA PHONE UNKE HAATH", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा रुको! ये स्क्रीन शेयर करने वाला ऐप है। डाउनलोड किया तो आपका पूरा फ़ोन, बैंक, ओ टी पी सब उनके हाथ में!",
                 ["Papa RUKO! Ye SCREEN SHARE wala app hai.", "Download kiya to poora PHONE, BANK, OTP sab unke haath!"], "teenager, urgent")]),
    dict(kind="choice", hold=2.8, a=("APP DAALO, 10 RS BHARO", "bijli na kate"), b=("CALL KAATO", "khud official app par check"),
         lines=[("narr", "", "आप क्या करते? ऐप डालकर दस रुपये भरते... या कॉल काटकर ख़ुद बिजली विभाग का बिल चेक करते?",
                 ["Aap kya karte?", "APP daal ke 10 rupaye... ya CALL kaat ke khud CHECK?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beta", 760, 610, 0.6, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "papa", 1040, 600, 0.62, "worried", (-1, 0.2)),
                                   ("actor", "mummy", 1260, 600, 0.62, "worried", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("OFFICIAL APP: BILL PAID · KOI BAAKI NAHI", "white", "#111", 0)],
         lines=[("beta", "Rahul", "बिजली विभाग की असली ऐप में देखा: बिल भरा हुआ है, कुछ बाक़ी नहीं! बिजली विभाग कभी किसी पर्सनल नंबर से ऐसा मैसेज नहीं भेजता।",
                 ["ASLI app mein dekha: bill BHARA hua hai!", "Bijli vibhag kabhi PERSONAL number se aisa message nahi bhejta."], "teenager, relieved, confident"),
                ("papa", "Papa", "और मैं डर के मारे ऐप डालने वाला था...", ["Aur main DARR ke maare", "app daalne wala tha..."], "father, embarrassed")]),
    dict(kind="choice", hold=2.8, a=("CHUP RAHO, SHARM AAYEGI", "kisi ko mat batao"), b=("TURANT 1930", "net band, bank ko call"),
         lines=[("narr", "", "और अगर ऐप डाल दिया होता, और पैसे कट जाते? आप चुप रहते... या तुरंत एक नौ तीन शून्य पर कॉल करते?",
                 ["Aur agar paise KAT jaate?", "CHUP rehte... ya TURANT 1930?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "kaka", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "papa", 860, 600, 0.62, "happy", (-1, 0.2)),
                                   ("actor", "beta", 1080, 610, 0.6, "happy", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("PAISE KATE? NET BAND · BANK · 1930", YEL, "#111", 0)],
         lines=[("kaka", "Dadaji", "हमारे शर्मा जी के साथ यही हुआ था। उन्होंने तुरंत नेट बंद किया, बैंक को फ़ोन किया, उन्नीस सौ तीस पर शिकायत की, आधे पैसे बच गए।",
                 ["SHARMA ji ke saath yahi hua tha. Turant NET band,", "BANK ko phone, 1930 par shikayat... aadhe paise BACH gaye."], "grandfather, wise, calm"),
                ("beta", "Rahul", "जितनी जल्दी शिकायत, उतने ज़्यादा पैसे रुकते हैं। शर्म नहीं, जल्दी!", ["Jitni JALDI shikayat, utne zyada paise RUKTE hain.", "SHARM nahi, JALDI!"], "teenager, firm")]),
    dict(kind="story", layers=ghar(("actor", "mummy", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "beti", 860, 680, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "papa", 1080, 600, 0.62, "happy", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("RAAT 9:30 · BIJLI CHALU HAI!", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "साढ़े नौ बज गए! बिजली तो गई ही नहीं!", ["9:30 baj gaye!", "Bijli to gayi hi NAHI!"], "little girl, laughing"),
                ("papa", "Papa", "और वो नंबर ब्लॉक, मैसेज रिपोर्ट। चलो, अब पढ़ाई!", ["Aur wo number BLOCK, message REPORT.", "Chalo, ab PADHAAI!"], "father, cheerful")]),
    dict(kind="steps", steps_title="BIJLI BILL SCAM: YAAD RAKHO",
         steps=["PERSONAL NUMBER SE 'BIJLI KATEGI'? SCAM", "BILL SIRF OFFICIAL APP / OFFICE SE", "CALL PE KOI APP NAHI DAALNA",
                "OTP, PIN, SCREEN KISI KO NAHI", "PAISE KATE? NET BAND · BANK · 1930", "NUMBER BLOCK + REPORT"],
         lines=[("narr", "", "बिजली विभाग किसी पर्सनल मोबाइल नंबर से 'आज रात बिजली कटेगी' वाला मैसेज नहीं भेजता। बिल हमेशा बिजली विभाग की असली ऐप, वेबसाइट या दफ़्तर से ही चेक करो और भरो। फ़ोन पर किसी के कहने पर कोई ऐप मत डालो, और ओ टी पी, पिन या स्क्रीन किसी को मत दिखाओ। पैसे कट जाएँ, तो तुरंत नेट बंद करो, बैंक को फ़ोन करो और उन्नीस सौ तीस पर शिकायत करो।",
                 ["Personal number se 'bijli KATEGI'? SCAM.", "Bill sirf OFFICIAL app / office se.", "Call pe koi APP nahi daalna.",
                  "OTP, PIN, SCREEN kisi ko NAHI.", "Paise kate? NET band, BANK, 1930.", "Number BLOCK + REPORT."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "kaka", 820, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.5, "happy", (1, 0.2)), bg="flat-night"),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("AISA SMS AAYA HAI?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपको भी कभी ऐसा मैसेज आया है? ये वीडियो घर के बड़ों को ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Aapko bhi kabhi aisa MESSAGE aaya hai?", "Ye video ghar ke BADON ko dikhao, aur COMMENT karo."], None)]),
], seo=dict(
    title="'Aaj Raat 9:30 Bijli Kategi' SMS! Officer Ka Number? 😨⚡ | Raat Ki Kahaani",
    description=("रात आठ बजे एक मैसेज: 'बिल अपडेट नहीं हुआ, आज रात 9:30 बिजली कटेगी, ऑफ़िसर को कॉल करें।' "
                 "ऑफ़िसर ने कहा 'ये सपोर्ट ऐप डाउनलोड करो, बस दस रुपये लगेंगे।' आप क्या करते?\n\n"
                 "✅ बिजली बिल स्कैम से बचो:\n"
                 "1. बिजली विभाग पर्सनल मोबाइल नंबर से 'बिजली कटेगी' मैसेज नहीं भेजता\n"
                 "2. बिल सिर्फ़ असली ऐप / वेबसाइट / दफ़्तर से चेक करो और भरो\n"
                 "3. फ़ोन पर किसी के कहने पर कोई ऐप (स्क्रीन शेयर) मत डालो\n"
                 "4. OTP, PIN, स्क्रीन किसी को नहीं\n"
                 "5. पैसे कटे: तुरंत नेट बंद, बैंक को फ़ोन, 1930 / cybercrime.gov.in\n"
                 "6. नंबर ब्लॉक करो, मैसेज रिपोर्ट करो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #electricitybillscam #cyberfraud #2danimation"),
    tags=["electricity bill scam", "raat ki kahani", "hindi animated story", "bijli bill sms fraud", "screen share app scam",
          "1930 helpline", "cyber fraud hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(BIJLI)


# --------------------------------------------------------------------------- RK-28  child left in a parked car in the sun (storyboard: storyboards/rk28_band_gaadi_mein_gudiya.md)
def parked(*actors, car_x=1250):
    """street-day with the family car parked at the kerb (engine off)."""
    return [("bg", "street-day"), ("prop", "car", car_x, 960, 1.0, {"lights": False, "colour": "#3d6fb3"}), *actors]


GAADI = dict(slug="rk28_band_gaadi_mein_gudiya", thumb=dict(scene=1, face=("beti", "sad", 1660, 620, 1.1),
                                                          text=[("BAS 5 MINUTE...", "white", 130), ("GAADI MEIN BACHCHI!", RED, 120)]),
             scenes=[
    dict(kind="story", layers=parked(("actor", "papa", 760, 620, 0.62, "happy", (1, 0.2), {"pose": "phone"})),
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("DOPAHAR 1 BAJE · 41°C · BANK KE BAAHAR", "white", "#111", 0)],
         title=[("DOPAHAR 1 BAJE", "white", 110), ("41 DEGREE...", YEL, 110)],
         lines=[("papa", "Papa", "गुड़िया पीछे सो गई है, उठाऊँगा तो रोएगी। बस पाँच मिनट, बैंक से पैसे निकालकर आता हूँ।", ["Gudiya peechhe SO gayi hai, uthaunga to royegi.", "Bas PAANCH minute, bank se aata hoon."], "father, in a hurry, talking to himself"),
                ("papa", "Papa", "शीशा थोड़ा खुला छोड़ देता हूँ, हवा आती रहेगी।", ["SHEESHA thoda khula chhod deta hoon,", "HAWA aati rahegi."], "father, sure it is fine")]),
    dict(kind="story", layers=[("bg", "cabin-day"), ("actor", "beti", 960, 480, 0.5, "sad", (1, 0.2), {"pose": "clasp", "tear": True, "sit": True})],
         red=True, cam=(1.04, 1.12, 0.5, 0.5), chips=[("20 MINUTE BAAD · ANDAR 55°C", RED, "white", 0)],
         lines=[("beti", "Gudiya", "पापा... बहुत गर्मी... दरवाज़ा नहीं खुल रहा... पापा...", ["Papa... bahut GARMI...", "...darwaza nahi KHUL raha... papa..."], "little girl crying weakly, hot and tired")]),
    dict(kind="story", layers=parked(("actor", "aurat", 520, 630, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                                     ("actor", "dost", 800, 630, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1})),
         shake=(3, 0.8), cam=(1.0, 1.06, 0.55, 0.6), chips=[("GAADI MEIN BACHCHI · PASEENE SE LATHPATH", RED, "white", 0)],
         lines=[("dost", "Aman", "आंटी देखो! गाड़ी में बच्ची बंद है! पसीने से भीगी है, आँखें बंद हो रही हैं!", ["Aunty dekho! Gaadi mein BACHCHI band hai!", "PASEENE se bheegi, aankhein BAND ho rahi hain!"], "young man, alarmed"),
                ("aurat", "Raahgir aunty", "रुको बेटा, मालिक आता होगा। शीशा तोड़ा तो तुम पर ही केस हो जाएगा।", ["Ruko beta, MAALIK aata hoga.", "Sheesha toda to tum par hi CASE ho jaayega."], "passer-by woman, nervous")]),
    dict(kind="choice", hold=2.8, a=("MAALIK KA INTEZAAR", "sheesha mat todo"), b=("112 + SHEESHA TODO", "bachchi se door wala"),
         lines=[("narr", "", "आप क्या करते? मालिक का इंतज़ार करते... या एक सौ बारह बुलाकर शीशा तोड़ते?",
                 ["Aap kya karte?", "MAALIK ka intezaar... ya 112 aur SHEESHA todo?"], ASK)]),
    dict(kind="story", layers=parked(("actor", "dost", 900, 630, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                                     ("actor", "aurat", 600, 630, 0.6, "worried", (1, 0.2), {"pose": "clasp"})),
         fx=[("glass", 1.6)], cam=(1.0, 1.06, 0.55, 0.6), chips=[("112 PAR CALL · DOOR WALA SHEESHA", YEL, "#111", 0)],
         lines=[("dost", "Aman", "हेलो एक सौ बारह? स्टेट बैंक के बाहर, नीली कार में बच्ची बंद है, बेहोश हो रही है! मैं शीशा तोड़ रहा हूँ।",
                 ["Hello 112? Bank ke baahar NEELI car mein bachchi band,", "BEHOSH ho rahi hai! Main SHEESHA tod raha hoon."], "young man on phone, fast and clear"),
                ("dost", "Aman", "बच्ची से दूर वाला शीशा, आंटी, पीछे हटो!", ["Bachchi se DOOR wala sheesha,", "aunty, PEECHHE hato!"], "young man, firm")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "papa", 1240, 620, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "dost", 760, 630, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 980, 700, 0.46, "sad", (-1, 0.2), {"rot": 20})],
         cam=(1.0, 1.06, 0.5, 0.6), chips=[("CHHAAON · GEELA KAPDA · 108", "white", "#111", 0)],
         lines=[("papa", "Papa", "गुड़िया! मैं तो बस पंद्रह मिनट... शीशा भी खुला छोड़ा था!", ["GUDIYA! Main to bas PANDRAH minute...", "...sheesha bhi KHULA chhoda tha!"], "father horrified, breathless"),
                ("dost", "Aman", "अंकल, धूप में बंद गाड़ी दस मिनट में भट्ठी बन जाती है। थोड़ा खुला शीशा कुछ नहीं करता।",
                 ["Uncle, dhoop mein band gaadi das minute mein BHATTHI.", "Thoda khula sheesha KUCHH nahi karta."], "young man, serious")]),
    dict(kind="choice", hold=2.8, a=("ZABARDASTI THANDA PAANI", "jaldi pilao"), b=("CHHAAON, GEELA KAPDA", "hosh ho to ghoont-ghoont, 108"),
         lines=[("narr", "", "और बच्ची सुस्त हो तो? ज़बरदस्ती ढेर सारा ठंडा पानी पिलाते... या छाँव में गीले कपड़े से ठंडा करते?",
                 ["Aur bachchi SUST ho to?", "Zabardasti PAANI... ya CHHAAON aur GEELA kapda?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 940, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 1150, 680, 0.48, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("HEAT STROKE · SAHI WAQT PE BACHI", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "हीट स्ट्रोक था। उस लड़के ने जल्दी निकाला और छाँव में गीले कपड़े से ठंडा किया, इसीलिए बच गई। बेहोश बच्चे को ज़बरदस्ती पानी नहीं, साँस में जा सकता है।",
                 ["HEAT STROKE tha. Jaldi nikaala, CHHAAON mein thanda kiya, isliye bachi.", "BEHOSH bachche ko zabardasti PAANI nahi."], "doctor, kind but serious"),
                ("doctor", "Doctor", "बच्चे को गाड़ी में दो मिनट के लिए भी अकेला मत छोड़िए, एसी चालू हो तब भी नहीं।",
                 ["Bachche ko gaadi mein DO minute bhi akela mat chhodiye,", "AC chalu ho tab bhi NAHI."], "doctor, firm")]),
    dict(kind="story", layers=parked(("actor", "papa", 600, 620, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                     ("actor", "beti", 820, 690, 0.48, "happy", (-1, 0.2), {"pose": "point", "dir": -1})),
         cam=(1.0, 1.04, 0.45, 0.6), chips=[("AGLE HAFTE · GAADI LOCK SE PEHLE PEECHHE DEKHO", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पापा, अब मैं बैंक भी आपके साथ चलूँगी! गाड़ी में अकेले नहीं!", ["Papa, ab main BANK bhi aapke saath chalungi!", "Gaadi mein AKELE nahi!"], "little girl, cheerful"),
                ("papa", "Papa", "हमेशा। और लॉक करने से पहले पीछे की सीट देखूँगा।", ["HAMESHA.", "Aur LOCK se pehle PEECHHE ki seat dekhunga."], "father, warm, learned")]),
    dict(kind="steps", steps_title="BACHCHA + GAADI: YAAD RAKHO",
         steps=["2 MINUTE BHI AKELA NAHI", "THODA KHULA SHEESHA BEKAAR", "LOCK SE PEHLE PEECHHE DEKHO",
                "BAND BACHCHA DIKHE? 112", "DOOR WALA SHEESHA TODO", "CHHAAON, GEELA KAPDA, 108"],
         lines=[("narr", "", "बच्चे को गाड़ी में दो मिनट के लिए भी अकेला मत छोड़ो। धूप में बंद गाड़ी कुछ ही मिनट में भट्ठी बन जाती है, थोड़ा खुला शीशा कुछ नहीं करता। गाड़ी लॉक करने से पहले हमेशा पीछे की सीट देखो। किसी गाड़ी में बच्चा बंद दिखे, तो तुरंत एक सौ बारह बुलाओ, और बच्चा बेहाल हो तो बच्चे से दूर वाला शीशा तोड़ो। बाहर निकालकर छाँव में, गीले कपड़े से ठंडा करो, होश में हो तो घूँट-घूँट पानी दो, और एक सौ आठ बुलाओ।",
                 ["2 minute bhi AKELA nahi.", "Thoda khula SHEESHA bekaar.", "LOCK se pehle PEECHHE dekho.",
                  "Band bachcha dikhe? 112.", "DOOR wala sheesha todo.", "CHHAAON, geela kapda, 108."], None)]),
    dict(kind="outro", layers=parked(("actor", "papa", 420, 620, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                     ("actor", "mummy", 620, 620, 0.6, "happy", (1, 0.2)),
                                     ("actor", "dost", 820, 630, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                     ("actor", "beti", 1000, 690, 0.48, "happy", (1, 0.2)), car_x=1500),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR MEIN CHHOTA BACHCHA?", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में छोटा बच्चा है और गाड़ी भी? ये वीडियो हर माता-पिता को भेजो, और कमेंट में बताओ।",
                 ["Ghar mein chhota BACHCHA aur GAADI bhi?", "Ye video har MAATA-PITA ko bhejo, aur COMMENT karo."], None)]),
], seo=dict(
    title="Bas 5 Minute... Band Gaadi Mein Bachchi! 😱🚗 Sheesha Todoge? | Raat Ki Kahaani",
    description=("दोपहर एक बजे, इकतालीस डिग्री, पापा 'बस पाँच मिनट' के लिए बैंक गए… सोती गुड़िया बंद गाड़ी में। "
                 "बीस मिनट बाद एक लड़के ने उसे पसीने से भीगा, बेहाल देखा। आंटी बोलीं 'शीशा तोड़ा तो केस होगा!' आप क्या करते?\n\n"
                 "✅ बच्चे और गाड़ी:\n"
                 "1. बच्चे को गाड़ी में दो मिनट भी अकेला मत छोड़ो, AC चालू हो तब भी नहीं\n"
                 "2. थोड़ा खुला शीशा गर्मी नहीं रोकता\n"
                 "3. लॉक करने से पहले पीछे की सीट देखो\n"
                 "4. किसी गाड़ी में बच्चा बंद दिखे: तुरंत 112\n"
                 "5. बच्चा बेहाल हो: बच्चे से दूर वाला शीशा तोड़ो\n"
                 "6. छाँव, गीला कपड़ा, होश हो तो घूँट-घूँट पानी, 108\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #heatstroke #2danimation"),
    tags=["child left in car", "raat ki kahani", "hindi animated story", "heat stroke child", "car safety hindi",
          "parenting tips hindi", "112 helpline", "summer safety", "suspense story hindi", "moral story hindi"]))

STORIES.append(GAADI)


# --------------------------------------------------------------------------- RK-29  fake TV-show lottery call (storyboard: storyboards/rk29_25_lakh_ki_lottery.md)
LOTTERY = dict(slug="rk29_25_lakh_ki_lottery", thumb=dict(scene=1, face=("kaka", "happy", 1660, 600, 1.0),
                                                        text=[("25 LAKH JEETE!", "white", 140), ("PEHLE TAX BHEJO?", RED, 130)]),
               scenes=[
    dict(kind="story", layers=ghar(("actor", "kaka", 640, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "mummy", 940, 600, 0.62, "worried", (-1, 0.2))),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("WHATSAPP CALL · 'TV SHOW LOTTERY' PHOTO", "white", "#111", 0)],
         title=[("SUBAH 11 BAJE", "white", 110), ("LOTTERY LAG GAYI!", YEL, 110)],
         lines=[("kaka", "Dadaji", "बहू! मेरी पच्चीस लाख की लॉटरी लगी है! व्हाट्सऐप पर फ़ोटो भी आई है, टीवी वाले शो की!", ["Bahu! Meri PACHCHEES LAAKH ki lottery lagi hai!", "WhatsApp par PHOTO bhi aayi hai!"], "grandfather thrilled"),
                ("mummy", "Mummy", "पापाजी, आपने लॉटरी का टिकट कब लिया था?", ["Papaji, aapne lottery ka TICKET", "kab liya tha?"], "daughter-in-law, puzzled")]),
    dict(kind="story", layers=call("happy"), cam=(1.0, 1.05, 0.5, 0.5), chips=[("'LOTTERY MANAGER' · +92 NUMBER", RED, "white", 0)],
         lines=[("nakli", "Manager", "बधाई हो सर! आपके सिम कार्ड नंबर पर पच्चीस लाख निकले हैं। बस बारह हज़ार पाँच सौ टैक्स आज भेज दीजिए, कल पैसे खाते में।",
                 ["BADHAAI ho sir! Aapke SIM number par 25 lakh nikle hain.", "Bas 12,500 TAX aaj bhej dijiye, kal paise khaate mein."], "fast cheerful caller, a showman")]),
    dict(kind="story", layers=ghar(("actor", "kaka", 640, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 900, 680, 0.5, "shock", (-1, 0.2), {"pose": "stop"})),
         cam=(1.04, 1.1, 0.4, 0.55), chips=[("JEETNE KE LIYE PEHLE PAISE?", YEL, "#111", 0)],
         lines=[("kaka", "Dadaji", "सिर्फ़ बारह हज़ार! पच्चीस लाख के सामने क्या है। पेंशन वाले खाते से भेज देता हूँ।", ["Sirf BAARAH hazaar! 25 lakh ke saamne kya hai.", "PENSION wale khaate se bhej deta hoon."], "grandfather, excited, reaching for phone"),
                ("beti", "Priya", "दादाजी रुको! जो इनाम जीता हो, उसके लिए पहले पैसे क्यों भेजें?", ["Dadaji RUKO!", "Inaam ke liye PEHLE paise kyon bhejein?"], "teenage granddaughter, sharp")]),
    dict(kind="choice", hold=2.8, a=("TAX BHEJ DO", "25 lakh aayenge"), b=("CALL KAATO", "bina ticket lottery nahi"),
         lines=[("narr", "", "आप क्या करते? पच्चीस लाख के लिए टैक्स भेज देते... या कॉल काट देते?",
                 ["Aap kya karte?", "TAX bhej dete... ya CALL kaat dete?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beti", 760, 680, 0.5, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "kaka", 1000, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"})),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("TICKET NAHI = LOTTERY NAHI", YEL, "#111", 0)],
         lines=[("beti", "Priya", "दादाजी, आपने टिकट ही नहीं लिया तो लॉटरी कैसे? और टीवी शो कभी फ़ोन करके पैसे नहीं माँगता। ये प्लस नौ दो वाला नंबर तो विदेशी है!",
                 ["Dadaji, TICKET hi nahi liya to lottery kaise?", "Aur ye +92 wala number to VIDESHI hai!"], "granddaughter, gentle but firm"),
                ("kaka", "Dadaji", "सच में... मैं तो ख़ुशी में भूल ही गया।", ["Sach mein...", "...main to KHUSHI mein bhool hi gaya."], "grandfather, embarrassed")]),
    dict(kind="story", layers=call("worried", {"pose": "point"}), cam=(1.0, 1.06, 0.5, 0.5), shake=(3, 0.8),
         chips=[("DOBARA CALL · 'BAS AADHAAR BHEJ DO'", RED, "white", 0)],
         lines=[("nakli", "Manager", "सर, टैक्स मत दीजिए, कोई बात नहीं! बस आधार कार्ड की फ़ोटो और बैंक पासबुक भेज दीजिए, वेरिफ़िकेशन के लिए।",
                 ["Sir, TAX mat dijiye, koi baat nahi!", "Bas AADHAAR ki photo aur PASSBOOK bhej dijiye."], "caller, sweet and pushy")]),
    dict(kind="choice", hold=2.8, a=("SIRF AADHAAR BHEJ DO", "paise to nahi maange"), b=("KUCHH NAHI · BLOCK", "report karo"),
         lines=[("narr", "", "और अब वो सिर्फ़ आधार और पासबुक माँगे? आप भेज देते... या कुछ नहीं भेजते और ब्लॉक करते?",
                 ["Aur ab sirf AADHAAR aur PASSBOOK maange?", "Bhej dete... ya KUCHH nahi, BLOCK?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "kaka", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 860, 680, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 1080, 600, 0.62, "happy", (-1, 0.2))),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("BLOCK · REPORT · SANCHAR SAATHI / 1930", "white", "#111", 0)],
         lines=[("beti", "Priya", "आधार और पासबुक से वो आपके नाम पर लोन या नया सिम निकाल सकते हैं। ब्लॉक किया, और संचार साथी पर नंबर रिपोर्ट भी।",
                 ["AADHAAR aur PASSBOOK se aapke naam par LOAN ya SIM nikal sakte hain.", "BLOCK kiya, aur Sanchar Saathi par REPORT bhi."], "granddaughter, proud"),
                ("kaka", "Dadaji", "आज से नियम: जो लॉटरी मैंने ख़रीदी नहीं, वो मेरी नहीं!", ["Aaj se NIYAM:", "jo lottery maine KHAREEDI nahi, wo meri NAHI!"], "grandfather laughing")]),
    dict(kind="steps", steps_title="LOTTERY SCAM: YAAD RAKHO",
         steps=["TICKET NAHI = LOTTERY NAHI", "INAAM KE LIYE PEHLE PAISA? SCAM", "TV SHOW CALL PE PAISE NAHI MAANGTA",
                "AADHAAR, PASSBOOK, OTP NAHI", "VIDESHI / ANJAAN NUMBER = SHAK", "BLOCK + REPORT · PAISE KATE? 1930"],
         lines=[("narr", "", "जो लॉटरी आपने ख़रीदी ही नहीं, वो कभी नहीं लगती। इनाम देने के लिए जो पहले टैक्स या फ़ीस माँगे, वो ठग है। कोई टीवी शो या कंपनी फ़ोन करके पैसे नहीं माँगती। आधार की फ़ोटो, पासबुक या ओ टी पी किसी अनजान को मत भेजो। ऐसे नंबर को ब्लॉक करो, संचार साथी पर रिपोर्ट करो, और पैसे कट जाएँ तो तुरंत उन्नीस सौ तीस पर कॉल करो।",
                 ["Ticket NAHI = lottery NAHI.", "Inaam ke liye PEHLE paisa? SCAM.", "TV show call pe paise NAHI maangta.",
                  "AADHAAR, passbook, OTP nahi.", "Videshi / anjaan NUMBER = shak.", "BLOCK + REPORT, paise kate? 1930."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "kaka", 820, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.5, "happy", (1, 0.2))),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("DADA-DADI KO DIKHAO", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर के बड़ों को भी ऐसा कॉल आया है? ये वीडियो उन्हें ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Ghar ke BADON ko bhi aisa call aaya hai?", "Ye video unhe zaroor DIKHAO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Dadaji Ki 25 Lakh Ki Lottery! Pehle Tax Bhejo? 🤑😨 | Raat Ki Kahaani",
    description=("व्हाट्सऐप पर टीवी शो वाली फ़ोटो, और कॉल: 'बधाई हो! आपके सिम नंबर पर पच्चीस लाख निकले हैं, बस बारह हज़ार पाँच सौ टैक्स भेज दो।' "
                 "दादाजी पेंशन के खाते से भेजने ही वाले थे… आप क्या करते?\n\n"
                 "✅ लॉटरी / इनाम स्कैम से बचो:\n"
                 "1. जो लॉटरी ख़रीदी नहीं, वो कभी नहीं लगती\n"
                 "2. इनाम के लिए पहले टैक्स / फ़ीस माँगे = ठगी\n"
                 "3. कोई टीवी शो या कंपनी कॉल पर पैसे नहीं माँगती\n"
                 "4. आधार की फ़ोटो, पासबुक, OTP किसी अनजान को नहीं\n"
                 "5. विदेशी / अनजान नंबर से कॉल पर शक करो\n"
                 "6. ब्लॉक करो, Sanchar Saathi पर रिपोर्ट; पैसे कटे तो 1930\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #lotteryscam #cyberfraud #2danimation"),
    tags=["lottery scam", "raat ki kahani", "hindi animated story", "tv show lottery fraud", "whatsapp lottery call",
          "senior citizen scam", "1930 helpline", "cyber fraud hindi", "family story hindi", "moral story hindi"]))

STORIES.append(LOTTERY)


# --------------------------------------------------------------------------- RK-30  toddler and a full bucket of water (storyboard: storyboards/rk30_balti_bhar_paani.md)
def gusalkhana(*actors, splash=False):
    """bathroom with a full bucket on the floor."""
    return [("bg", "bathroom"), ("prop", "balti", 1100, 1000, 0.9, {"splash": splash}), *actors]


BALTI = dict(slug="rk30_balti_bhar_paani", thumb=dict(scene=2, face=("mummy", "shock", 1660, 600, 1.0),
                                                    text=[("SIRF EK BALTI...", "white", 130), ("2 SAAL KI CHINKI!", RED, 130)]),
             scenes=[
    dict(kind="story", layers=gusalkhana(("actor", "mummy", 620, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                         ("actor", "beti", 900, 720, 0.36, "happy", (-1, 0.2), {"pose": "point", "dir": 1})),
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("SUBAH 10 BAJE · KAPDE DHONE KA DIN", "white", "#111", 0)],
         title=[("SUBAH 10 BAJE", "white", 110), ("BALTI BHAR GAYI...", YEL, 110)],
         lines=[("mummy", "Mummy", "बाल्टी भर गई, अब कपड़े भिगोती हूँ। चिंकी, पानी में हाथ मत डालना!", ["BALTI bhar gayi, ab kapde bhigoti hoon.", "Chinki, PAANI mein haath mat daalna!"], "mother busy, cheerful"),
                ("beti", "Chinki", "पानी! छप छप!", ["PAANI!", "Chhap CHHAP!"], "two-year-old toddler babbling happily")]),
    dict(kind="story", layers=gusalkhana(("actor", "mummy", 400, 600, 0.62, "worried", (-1, 0.2), {"pose": "phone"}),
                                         ("actor", "beti", 980, 720, 0.36, "happy", (1, 0.2), {"pose": "point", "dir": 1})),
         cam=(1.0, 1.06, 0.55, 0.6), chips=[("DARWAAZE PAR COURIER · 'BAS EK MINUTE'", YEL, "#111", 0)], fx=[("knock", 0.2)],
         lines=[("mummy", "Mummy", "आई भैया! चिंकी, यहीं बैठी रहना, मम्मी बस एक मिनट में आई।", ["AAYI bhaiya!", "Chinki, yahin baithi rehna, bas EK MINUTE."], "mother hurrying to the door")]),
    dict(kind="story", layers=gusalkhana(("actor", "beta", 700, 610, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                         ("actor", "beti", 1060, 760, 0.36, "shock", (1, 0.2), {"rot": 60}), splash=True),
         shake=(6, 1.2), red=True, cam=(1.04, 1.12, 0.55, 0.65), chips=[("SIR AAGE · PAIR HAWA MEIN", RED, "white", 0)], fx=[("splash", 0.3)],
         lines=[("beta", "Rahul", "चिंकी! मम्मी! चिंकी बाल्टी में गिर गई!", ["CHINKI! MUMMY!", "Chinki BALTI mein gir gayi!"], "teenage brother screaming, running")]),
    dict(kind="choice", hold=2.8, a=("ULTA LATKAAO, HILAAO", "paani nikalega"), b=("SAANS DEKHO, 108", "saans nahi to CPR"),
         lines=[("narr", "", "आप क्या करते? बच्ची को उल्टा लटकाकर हिलाते... या साँस देखते और एक सौ आठ बुलाते?",
                 ["Aap kya karte?", "ULTA latkaate... ya SAANS dekhte aur 108?"], ASK)]),
    dict(kind="story", layers=gusalkhana(("actor", "mummy", 560, 600, 0.62, "shock", (1, 0.2), {"pose": "phone"}),
                                         ("actor", "beta", 820, 610, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                                         ("actor", "beti", 1060, 760, 0.36, "sad", (-1, 0.2), {"rot": 80, "still": True})),
         cam=(1.0, 1.06, 0.55, 0.6), chips=[("108 PAR CALL · SAANS CHAL RAHI HAI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "मम्मी, एक सौ आठ लगाओ! मैंने निकाल ली, खाँस रही है, साँस चल रही है। उल्टा नहीं लटकाना, करवट पे लिटाता हूँ।",
                 ["Mummy, 108 lagao! Khaans rahi hai, SAANS chal rahi hai.", "ULTA nahi latkaana, KARWAT pe litata hoon."], "brother, fast and steady"),
                ("mummy", "Mummy", "हे भगवान... मैं बस एक मिनट के लिए गई थी...", ["He bhagwan...", "...main bas EK MINUTE ke liye gayi thi..."], "mother crying, shaking")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 940, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 1140, 720, 0.36, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("HOSPITAL · NIGRAANI MEIN · THEEK", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "छोटा बच्चा दो इंच पानी में भी डूब सकता है, और चुपचाप, बिना आवाज़। सिर भारी होता है, बाल्टी में गिरे तो ख़ुद नहीं निकल पाता।",
                 ["Chhota bachcha DO INCH paani mein bhi doob sakta hai,", "CHUPCHAAP. Sir bhaari, khud nahi nikal paata."], "doctor, serious and kind"),
                ("doctor", "Doctor", "साँस न चले तो उल्टा लटकाना नहीं, तुरंत एक सौ आठ और सी पी आर। आज भाई की फुर्ती ने बचा लिया।",
                 ["Saans na chale to ULTA nahi, turant 108 aur CPR.", "Aaj BHAI ki phurti ne bacha liya."], "doctor, warm")]),
    dict(kind="choice", hold=2.8, a=("BHARI BALTI RAKHO", "dhyan rakhenge"), b=("KHAALI KARO, ULTI RAKHO", "darwaaza band, dhakkan"),
         lines=[("narr", "", "और घर में छोटा बच्चा हो तो? भरी बाल्टी रखते और ध्यान रखते... या काम होते ही ख़ाली करके उल्टी रखते?",
                 ["Aur ghar mein chhota BACHCHA ho to?", "BHARI balti... ya KHAALI karke ULTI?"], ASK)]),
    dict(kind="story", layers=[("bg", "bathroom"), ("prop", "balti", 1100, 1000, 0.9, {"colour": "#e04848"}),
                               ("actor", "mummy", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 860, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "beti", 380, 720, 0.36, "happy", (1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("AGLE HAFTE · BALTI KHAALI · DARWAAZE PE KUNDI", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "काम ख़त्म, बाल्टी ख़ाली और उल्टी! और बाथरूम के दरवाज़े पे ऊपर कुंडी लगवा दी।", ["Kaam khatam, balti KHAALI aur ULTI!", "Aur bathroom ke darwaaze pe upar KUNDI."], "mother, confident"),
                ("beta", "Rahul", "और कोई भी बुलाए, चिंकी को गोद में लेकर जाना है, अकेला नहीं!", ["Aur koi bhi bulaaye, Chinki ko GOD mein le ke jaana hai,", "AKELA nahi!"], "brother, proud")]),
    dict(kind="steps", steps_title="BACHCHA + PAANI: YAAD RAKHO",
         steps=["2 INCH PAANI BHI KHATARNAAK", "EK MINUTE BHI AKELA NAHI", "BALTI / TUB KAAM KE BAAD KHAALI",
                "BATHROOM DARWAAZE PE UPAR KUNDI", "ULTA MAT LATKAAO", "SAANS NAHI? 108 + CPR"],
         lines=[("narr", "", "छोटा बच्चा दो इंच पानी में भी, चुपचाप डूब सकता है। पानी के पास उसे एक मिनट के लिए भी अकेला मत छोड़ो, दरवाज़े पर जाना हो तो गोद में ले जाओ। बाल्टी, टब या ड्रम काम होते ही ख़ाली करके उल्टा रखो, और बाथरूम के दरवाज़े पर ऊपर कुंडी लगाओ। बच्चा पानी में गिरे, तो तुरंत निकालो, उल्टा मत लटकाओ। साँस देखो, न चले तो एक सौ आठ बुलाओ और सी पी आर शुरू करो।",
                 ["2 inch paani bhi KHATARNAAK.", "Ek minute bhi AKELA nahi.", "Balti / tub kaam ke baad KHAALI.",
                  "Bathroom darwaaze pe upar KUNDI.", "ULTA mat latkaao.", "Saans nahi? 108 + CPR."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1000, 720, 0.36, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR MEIN CHHOTA BACHCHA?", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में छोटा बच्चा है? ये वीडियो हर माँ-बाप और दादा-दादी को भेजो, और कमेंट में बताओ।",
                 ["Ghar mein chhota BACHCHA hai?", "Ye video har MAA-BAAP aur DADA-DADI ko bhejo."], None)]),
], seo=dict(
    title="Sirf Ek Balti Paani... 2 Saal Ki Chinki! 😱🪣 Ulta Latkaoge? | Raat Ki Kahaani",
    description=("कपड़े धोने के लिए भरी बाल्टी, दरवाज़े पर कूरियर, मम्मी 'बस एक मिनट' के लिए गईं… "
                 "और दो साल की चिंकी सिर के बल बाल्टी में। आप क्या करते?\n\n"
                 "✅ छोटे बच्चे और पानी:\n"
                 "1. बच्चा दो इंच पानी में भी, बिना आवाज़ डूब सकता है\n"
                 "2. पानी के पास एक मिनट भी अकेला नहीं — दरवाज़े पर भी गोद में ले जाओ\n"
                 "3. बाल्टी, टब, ड्रम काम के बाद ख़ाली और उल्टे; ढक्कन लगाओ\n"
                 "4. बाथरूम के दरवाज़े पर ऊपर कुंडी\n"
                 "5. बच्चा गिरे: तुरंत निकालो, उल्टा मत लटकाओ\n"
                 "6. साँस न चले: 108 और CPR\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #drowning #2danimation"),
    tags=["toddler drowning bucket", "raat ki kahani", "hindi animated story", "child safety at home", "baby safety hindi",
          "parenting tips hindi", "cpr child", "108 ambulance", "suspense story hindi", "moral story hindi"]))

STORIES.append(BALTI)


# --------------------------------------------------------------------------- RK-31  alone in an auto late at night (storyboard: storyboards/rk31_raat_ka_auto.md)
AUTO = dict(slug="rk31_raat_ka_auto", thumb=dict(scene=2, face=("aurat", "shock", 1660, 600, 1.0),
                                               text=[("RAAT 11 BAJE AUTO", "white", 120), ("GALAT RAASTA?", RED, 150)]),
            scenes=[
    dict(kind="story", layers=[("bg", "road-night"), ("prop", "auto", 1300, 960, 1.0, {}),
                               ("actor", "aurat", 760, 630, 0.6, "worried", (1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("RAAT 10:50 · OFFICE KE BAAHAR", "white", "#111", 0)],
         title=[("RAAT 10:50", "white", 110), ("AAKHRI AUTO...", YEL, 110)],
         lines=[("aurat", "Neha", "ऐप पर कोई कैब नहीं मिल रही। सड़क वाला ऑटो ही ले लेती हूँ। भैया, सेक्टर बारह चलोगे?", ["App par koi CAB nahi mil rahi.", "Sadak wala AUTO hi le leti hoon. Bhaiya, Sector 12?"], "young woman, tired, a little uneasy")]),
    dict(kind="story", layers=close("aurat", "shock", "road-night:blur", {"pose": "phone"}), red=True, cam=(1.04, 1.1, 0.5, 0.5),
         chips=[("MAIN ROAD CHHOD KE ANDHERI GALI", RED, "white", 0)],
         lines=[("ajnabi", "Auto wala", "मैडम, मेन रोड पे जाम है, शॉर्टकट से ले चलता हूँ।", ["Madam, main road pe JAAM hai,", "SHORTCUT se le chalta hoon."], "auto driver, casual, flat voice"),
                ("aurat", "Neha", "ये तो अँधेरी गली है... मैप में तो ये रास्ता नहीं...", ["Ye to ANDHERI gali hai...", "...MAP mein to ye raasta nahi..."], "young woman whispering, scared")]),
    dict(kind="choice", hold=2.8, a=("CHUPCHAAP BAITHI RAHO", "jhagda na ho"), b=("LOCATION SHARE + ZOR SE CALL", "auto number batao"),
         lines=[("narr", "", "आप क्या करतीं? चुपचाप बैठी रहतीं... या लाइव लोकेशन भेजकर ज़ोर से घर फ़ोन करतीं?",
                 ["Aap kya kartin?", "CHUPCHAAP baithi... ya LOCATION bhej ke ZOR se call?"], ASK)]),
    dict(kind="story", layers=close("aurat", "worried", "road-night:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("LIVE LOCATION · AUTO NUMBER · ZOR SE", YEL, "#111", 0)],
         lines=[("aurat", "Neha", "हाँ भैया! मेरी लाइव लोकेशन भेज दी है, ऑटो नंबर डी एल वन आर ज़ीरो ज़ीरो ज़ीरो ज़ीरो। पाँच मिनट में पहुँच रही हूँ, गेट पे आ जाओ!",
                 ["Haan bhaiya! LIVE LOCATION bhej di hai,", "auto number DL 1R 0000. Paanch minute mein, GATE pe aa jao!"], "young woman on phone, loud and clear on purpose"),
                ("aurat", "Neha", "भैया, मेन रोड पे वापस चलिए। आगे पेट्रोल पंप पे रोकिए।", ["Bhaiya, MAIN ROAD pe waapas chaliye.", "Aage PETROL PUMP pe rokiye."], "young woman, firm and calm")]),
    dict(kind="story", layers=[("bg", "road-night"), ("prop", "auto", 1200, 960, 1.0, {"flip": True}),
                               ("actor", "aurat", 700, 630, 0.6, "worried", (1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.05, 0.5, 0.6), chips=[("AUTO MUDA... PAR DHEERE", "white", "#111", 0)],
         lines=[("ajnabi", "Auto wala", "अरे मैडम, ठीक है, मेन रोड से ही चलते हैं...", ["Arre madam, theek hai,", "MAIN ROAD se hi chalte hain..."], "auto driver, grumbling")]),
    dict(kind="choice", hold=2.8, a=("CHALTE AUTO SE KOODO", "jaldi bhaago"), b=("112 / SOS DABAO", "bheed wali jagah utro"),
         lines=[("narr", "", "और अगर वो न रुकता? चलते ऑटो से कूदतीं... या एक सौ बारह और एस ओ एस दबातीं?",
                 ["Aur agar wo na RUKTA?", "Chalte auto se KOODTIN... ya 112 aur SOS?"], ASK)]),
    dict(kind="story", layers=[("bg", "chowki"),
                               ("actor", "police", 620, 610, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "aurat", 880, 630, 0.6, "worried", (-1, 0.2)),
                               ("actor", "beta", 1100, 630, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("POLICE · 112 INDIA APP · SOS", "white", "#111", 0)],
         lines=[("police", "Inspector", "आपने बिल्कुल सही किया। लोकेशन, नंबर और ज़ोर से बात, ये तीन चीज़ें बड़ी हिम्मत देती हैं। चलते ऑटो से कूदना नहीं, चोट लगेगी।",
                 ["Aapne bilkul SAHI kiya. LOCATION, NUMBER aur ZOR se baat.", "Chalte auto se KOODNA nahi, chot lagegi."], "police officer, reassuring"),
                ("police", "Inspector", "एक सौ बारह इंडिया ऐप रखिए, पावर बटन तीन बार दबाने से एस ओ एस जाता है। हम रास्ते पे गाड़ी भेज देते हैं।",
                 ["112 INDIA app rakhiye, POWER button teen baar = SOS.", "Hum raaste pe GAADI bhej dete hain."], "police officer, helpful")]),
    dict(kind="story", layers=[("bg", "office-night"),
                               ("actor", "aurat", 700, 630, 0.6, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 960, 600, 0.62, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("AGLE HAFTE · OFFICE CAB · TRUSTED CONTACTS", "white", "#111", 0)],
         lines=[("aurat", "Neha", "अब देर हो तो ऑफ़िस की कैब, या ऐप वाली राइड, और ट्रस्टेड कॉन्टैक्ट में मम्मी!", ["Ab der ho to OFFICE ki cab, ya APP wali ride,", "aur TRUSTED contact mein Mummy!"], "young woman, confident"),
                ("mummy", "Mummy", "और बैठते ही नंबर प्लेट की फ़ोटो मुझे भेजना। हमेशा।", ["Aur baithte hi NUMBER PLATE ki photo mujhe bhejna.", "HAMESHA."], "mother, warm and firm")]),
    dict(kind="steps", steps_title="RAAT KA SAFAR: YAAD RAKHO",
         steps=["APP / PREPAID / OFFICE CAB", "NUMBER PLATE KI PHOTO BHEJO", "LIVE LOCATION SHARE KARO",
                "GALAT RAASTA? ZOR SE CALL", "112 INDIA APP · POWER x3 = SOS", "CHALTE AUTO SE KOODO MAT"],
         lines=[("narr", "", "रात को सफ़र करना हो, तो ऐप वाली राइड, प्रीपेड ऑटो या ऑफ़िस की कैब लो। बैठते ही गाड़ी की नंबर प्लेट की फ़ोटो घर भेजो और लाइव लोकेशन शेयर करो। रास्ता ग़लत लगे, तो ज़ोर से फ़ोन पर बात करो, गाड़ी का नंबर बोलो, और भीड़ वाली जगह पर रुकने को कहो। एक सौ बारह इंडिया ऐप रखो, पावर बटन तीन बार दबाने से एस ओ एस जाता है। और चलती गाड़ी से कभी मत कूदो।",
                 ["APP / prepaid / office CAB.", "NUMBER PLATE ki photo bhejo.", "LIVE LOCATION share karo.",
                  "Galat raasta? ZOR se call.", "112 India app, POWER x3 = SOS.", "Chalte auto se KOODO mat."], None)]),
    dict(kind="outro", layers=[("bg", "flat-night"),
                               ("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "aurat", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beta", 1020, 620, 0.58, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("BEHEN, BETI, DOST KO", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपकी बहन, बेटी या दोस्त रात को अकेले सफ़र करती है? ये वीडियो उन्हें ज़रूर भेजो, और कमेंट में बताओ।",
                 ["Behen, beti ya dost raat ko AKELE safar karti hai?", "Ye video unhe zaroor BHEJO, aur COMMENT karo."], None)]),
], seo=dict(
    title="Raat 11 Baje Auto Ne Raasta Badla! 😨🛺 Chup Rahogi Ya...? | Raat Ki Kahaani",
    description=("ऑफ़िस से देर, ऐप पर कोई कैब नहीं, सड़क से ऑटो… और ड्राइवर ने मेन रोड छोड़कर अँधेरी गली पकड़ ली। "
                 "'मैडम, शॉर्टकट है।' आप क्या करतीं?\n\n"
                 "✅ रात के सफ़र में:\n"
                 "1. ऐप वाली राइड, प्रीपेड ऑटो या ऑफ़िस कैब लो\n"
                 "2. बैठते ही नंबर प्लेट की फ़ोटो घर भेजो\n"
                 "3. लाइव लोकेशन शेयर करो\n"
                 "4. रास्ता ग़लत लगे: ज़ोर से फ़ोन पर बात, गाड़ी नंबर बोलो, भीड़ वाली जगह रुकवाओ\n"
                 "5. 112 India ऐप — पावर बटन 3 बार = SOS\n"
                 "6. चलती गाड़ी से कभी मत कूदो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #womensafety #112india #2danimation"),
    tags=["women safety tips", "raat ki kahani", "hindi animated story", "night travel safety", "auto safety hindi",
          "112 india app", "live location share", "safety tips hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(AUTO)


# --------------------------------------------------------------------------- RK-32  AI-copied voice: "Mummy, bachao!" (storyboard: storyboards/rk32_mummy_main_musibat_mein.md)
AWAAZ = dict(slug="rk32_mummy_main_musibat_mein", thumb=dict(scene=1, face=("mummy", "shock", 1660, 600, 1.0),
                                                           text=[("AWAAZ BETE KI...", "white", 120), ("PAR BETA NAHI?", RED, 150)]),
             scenes=[
    dict(kind="story", layers=ghar(("actor", "mummy", 600, 600, 0.62, "shock", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 880, 680, 0.5, "worried", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("RAAT 8:40 · ANJAAN NUMBER", "white", "#111", 0)],
         title=[("RAAT 8:40", "white", 110), ("EK ANJAAN CALL...", YEL, 110)],
         lines=[("beta", "'Rahul' (call par)", "मम्मी! मम्मी मुझे बचा लो! मुझसे एक्सीडेंट हो गया, पुलिस पकड़ के ले आई है!", ["MUMMY! Mummy mujhe BACHA lo!", "ACCIDENT ho gaya, POLICE pakad ke le aayi hai!"], "teenage boy crying, panicked, on a bad phone line"),
                ("mummy", "Mummy", "राहुल?! बेटा, तू ठीक है? कहाँ है तू?", ["RAHUL?! Beta, tu theek hai?", "KAHAN hai tu?"], "mother terrified")]),
    dict(kind="story", layers=call("worried", {"pose": "point"}), cam=(1.0, 1.06, 0.5, 0.5), shake=(3, 0.8),
         chips=[("'INSPECTOR' · 'ABHI 50,000 BHEJO'", RED, "white", 0)],
         lines=[("nakli", "'Inspector'", "देखिए मैडम, लड़के ने एक आदमी को टक्कर मारी है। केस नहीं चाहिए तो अभी पचास हज़ार इस नंबर पे भेजिए। और किसी को फ़ोन मत करना, वरना बात बिगड़ जाएगी।",
                 ["Ladke ne TAKKAR maari hai. Case nahi chahiye to ABHI 50,000 bhejiye.", "Aur KISI ko phone mat karna!"], "man posing as police, hard and hurried")]),
    dict(kind="story", layers=ghar(("actor", "mummy", 600, 600, 0.62, "sad", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 860, 680, 0.5, "shock", (-1, 0.2), {"pose": "stop"}), bg="flat-night"),
         cam=(1.04, 1.1, 0.4, 0.55), chips=[("AWAAZ BILKUL RAHUL JAISI", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "प्रिया, उसकी आवाज़ थी! रो रहा था! मैं पैसे भेज देती हूँ!", ["Priya, USKI awaaz thi! Ro raha tha!", "Main PAISE bhej deti hoon!"], "mother sobbing, rushing"),
                ("beti", "Priya", "मम्मी रुको! उन्होंने किसी को फ़ोन करने से मना क्यों किया?", ["Mummy RUKO!", "Kisi ko phone karne se MANA kyon kiya?"], "teenage daughter, quick and sharp")]),
    dict(kind="choice", hold=2.8, a=("TURANT PAISE BHEJO", "awaaz to usi ki thi"), b=("RAHUL KE NUMBER PAR CALL", "pehle khud pakka karo"),
         lines=[("narr", "", "आप क्या करते? आवाज़ बेटे की थी, तुरंत पैसे भेजते... या पहले राहुल के अपने नंबर पर फ़ोन करते?",
                 ["Aap kya karte?", "Turant PAISE... ya pehle Rahul ke APNE number par call?"], ASK)]),
    dict(kind="story", layers=close("beta", "happy", "office-night:blur", {"pose": "phone"}), cam=(1.0, 1.05, 0.5, 0.5),
         chips=[("RAHUL KA ASLI NUMBER · COACHING MEIN", "white", "#111", 0)],
         lines=[("beta", "Rahul", "हाँ मम्मी? मैं तो कोचिंग में हूँ, टेस्ट चल रहा है! क्या हुआ, आप रो क्यों रही हो?", ["Haan Mummy? Main to COACHING mein hoon,", "TEST chal raha hai! Aap RO kyon rahi ho?"], "teenage boy, surprised and cheerful")]),
    dict(kind="story", layers=ghar(("actor", "beti", 700, 680, 0.5, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "mummy", 960, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}), bg="flat-night"),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("AI SE AWAAZ KI NAKAL", YEL, "#111", 0)],
         lines=[("beti", "Priya", "मम्मी, आजकल मशीन से किसी की भी आवाज़ बना लेते हैं। राहुल की रील्स में उसकी आवाज़ है, वहीं से उठाई होगी।",
                 ["Mummy, aajkal MACHINE se kisi ki bhi AWAAZ bana lete hain.", "Rahul ki REELS mein awaaz hai, wahin se uthaayi hogi."], "daughter, calm, explaining"),
                ("mummy", "Mummy", "मैं तो पचास हज़ार भेजने वाली थी...", ["Main to PACHAAS hazaar", "bhejne wali thi..."], "mother, shaken, relieved")]),
    dict(kind="choice", hold=2.8, a=("HAR BAAR AWAAZ PE BHAROSA", "apna hi to hai"), b=("GHAR KA CODE WORD", "jo sirf hum jaanein"),
         lines=[("narr", "", "और आगे से कैसे पहचानेंगे? आवाज़ पर भरोसा करेंगे... या घर का एक कोड वर्ड रखेंगे?",
                 ["Aage se kaise PEHCHAANENGE?", "AWAAZ par bharosa... ya ghar ka CODE WORD?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "papa", 500, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 740, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "mummy", 980, 600, 0.62, "happy", (-1, 0.2)),
                                   ("actor", "beti", 1200, 680, 0.5, "happy", (-1, 0.2), {"pose": "point", "dir": -1}), bg="flat-night"),
         cam=(1.0, 1.04, 0.5, 0.55), chips=[("RAAT 10 BAJE · GHAR KA CODE WORD", "white", "#111", 0)],
         lines=[("beti", "Priya", "आज से हमारा कोड वर्ड: वो जो किसी को नहीं पता! मुसीबत में फ़ोन आए, तो पहले कोड वर्ड पूछो।",
                 ["Aaj se hamara CODE WORD: wo jo kisi ko nahi pata!", "Musibat mein phone aaye, to pehle CODE WORD poochho."], "daughter, proud and playful"),
                ("papa", "Papa", "और उस नंबर की शिकायत उन्नीस सौ तीस पे कर दी है। शाबाश प्रिया!", ["Aur us number ki shikayat 1930 pe kar di hai.", "SHAABASH Priya!"], "father, warm")]),
    dict(kind="steps", steps_title="NAKLI AWAAZ: YAAD RAKHO",
         steps=["AWAAZ ASLI LAGE, FIR BHI RUKO", "KHUD USKE NUMBER PAR CALL", "'KISI KO MAT BATAO' = SCAM",
                "GHAR KA CODE WORD RAKHO", "DARR MEIN PAISE NAHI", "SHIKAYAT: 1930 / CYBERCRIME.GOV.IN"],
         lines=[("narr", "", "आजकल मशीन से किसी की भी आवाज़ की नक़ल बनाई जा सकती है। कोई अपना रोते हुए मुसीबत में पैसे माँगे, तो रुको, और पहले उसके अपने नंबर पर या किसी और घरवाले को फ़ोन करो। जो कहे किसी को मत बताना, वो ठग है। घर का एक कोड वर्ड रखो जो सिर्फ़ परिवार जानता हो। डर में पैसे मत भेजो, और ऐसे कॉल की शिकायत उन्नीस सौ तीस पर करो।",
                 ["Awaaz ASLI lage, phir bhi RUKO.", "Khud USKE number par call.", "'Kisi ko mat batao' = SCAM.",
                  "Ghar ka CODE WORD rakho.", "DARR mein paise nahi.", "Shikayat: 1930 / cybercrime.gov.in"], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1000, 680, 0.5, "happy", (1, 0.2)), bg="flat-night"),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GHAR KA CODE WORD HAI?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर का कोड वर्ड है? ये वीडियो मम्मी-पापा और दादा-दादी को ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Ghar ka CODE WORD hai?", "Ye video MUMMY-PAPA aur DADA-DADI ko dikhao."], None)]),
], seo=dict(
    title="Mummy Bachao! Awaaz Bete Ki, Par Beta Nahi? 😱📞 | Raat Ki Kahaani",
    description=("रात पौने नौ बजे अनजान नंबर से कॉल, और बेटे की रोती आवाज़: 'मम्मी, एक्सीडेंट हो गया, पुलिस पकड़ के ले आई!' "
                 "फिर 'इंस्पेक्टर': 'अभी पचास हज़ार भेजो, और किसी को फ़ोन मत करना।' आप क्या करते?\n\n"
                 "✅ नक़ली आवाज़ वाले कॉल से बचो:\n"
                 "1. मशीन से किसी की भी आवाज़ की नक़ल बन सकती है — आवाज़ असली लगे, फिर भी रुको\n"
                 "2. पहले उसके अपने नंबर पर या किसी और घरवाले को फ़ोन करो\n"
                 "3. 'किसी को मत बताना' कहने वाला ठग है\n"
                 "4. घर का एक कोड वर्ड रखो जो सिर्फ़ परिवार जानता हो\n"
                 "5. डर में पैसे मत भेजो\n"
                 "6. शिकायत: 1930 / cybercrime.gov.in\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #voicecloning #cyberfraud #2danimation"),
    tags=["ai voice scam", "raat ki kahani", "hindi animated story", "voice cloning fraud", "fake police call",
          "family code word", "1930 helpline", "cyber fraud hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(AWAAZ)


# --------------------------------------------------------------------------- RK-33  Dadaji chokes at dinner (storyboard: storyboards/rk33_gale_mein_atka_nivala.md)
def khaana(*actors, cx=940, w=1120):
    """flat-night dinner: actors behind the table, the table drawn last so it hides their legs."""
    return [("bg", "flat-night"), *actors, ("prop", "dinner_table", cx, 1080, 1.0, {"w": w})]


NIVALA = dict(slug="rk33_gale_mein_atka_nivala", thumb=dict(scene=1, face=("kaka", "pain", 1660, 600, 1.0),
                                                          text=[("GALE MEIN NIVALA!", "white", 130), ("PAANI PILAOGE?", RED, 140)]),
              scenes=[
    dict(kind="story", layers=khaana(("actor", "kaka", 600, 620, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                     ("actor", "beta", 840, 630, 0.6, "happy", (-1, 0.2)),
                                     ("actor", "mummy", 1080, 620, 0.62, "happy", (-1, 0.2)),
                                     ("actor", "beti", 1280, 690, 0.5, "happy", (-1, 0.2))),
         cam=(1.0, 1.05, 0.5, 0.55), chips=[("RAAT 9 BAJE · KHAANE KI MEZ", "white", "#111", 0)],
         title=[("RAAT 9 BAJE", "white", 110), ("HANSI-MAZAAK...", YEL, 110)],
         lines=[("kaka", "Dadaji", "फिर मैंने उस मास्टर से कहा... हा हा हा!", ["Phir maine us MASTER se kaha...", "...HA HA HA!"], "grandfather laughing loudly while eating"),
                ("beti", "Gudiya", "दादाजी, मुँह में खाना रखके मत हँसो!", ["Dadaji, MUNH mein khaana rakh ke", "mat HANSO!"], "little girl giggling")]),
    dict(kind="story", layers=khaana(("actor", "kaka", 600, 620, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 6}),
                                     ("actor", "beta", 840, 630, 0.6, "shock", (-1, 0.2), {"pose": "stop"}),
                                     ("actor", "mummy", 1080, 620, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         shake=(5, 1.2), red=True, cam=(1.04, 1.12, 0.35, 0.5), chips=[("NA AWAAZ · NA SAANS · HAATH GALE PE", RED, "white", 0)],
         lines=[("mummy", "Mummy", "पापाजी! पापाजी क्या हुआ? कुछ बोलिए!", ["PAPAJI! Papaji kya hua?", "Kuchh BOLIYE!"], "daughter-in-law panicking"),
                ("mummy", "Mummy", "जल्दी पानी दो! पानी पिलाओ!", ["Jaldi PAANI do!", "Paani PILAAO!"], "woman shouting, reaching for the jug")]),
    dict(kind="choice", hold=2.8, a=("PAANI PILAAO", "nivala neeche jaayega"), b=("PEETH PE 5 THAPKI", "phir pet pe 5 dhakke"),
         lines=[("narr", "", "आप क्या करते? पानी पिलाते... या पीठ पर पाँच थपकी और पेट पर पाँच धक्के?",
                 ["Aap kya karte?", "PAANI pilaate... ya PEETH pe thapki, PET pe dhakke?"], ASK)]),
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "kaka", 860, 630, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 14}),
                               ("actor", "beta", 1060, 630, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 560, 620, 0.62, "worried", (1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.08, 0.55, 0.55), chips=[("JHUKAAO · 5 THAPKI · 5 DHAKKE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पानी नहीं मम्मी, साँस की नली बंद है! दादाजी, आगे झुको। एक, दो, तीन, चार, पाँच!", ["PAANI nahi Mummy, saans ki NALI band hai!", "Dadaji, AAGE jhuko. Ek, do, teen, chaar, PAANCH!"], "teenager, fast, counting back blows"),
                ("beta", "Rahul", "अब पीछे से, नाभि के ऊपर मुट्ठी, अंदर और ऊपर! एक, दो, तीन...", ["Ab PEECHHE se, naabhi ke upar MUTTHI,", "ANDAR aur UPAR! Ek, do, teen..."], "teenager, steady, pushing")]),
    dict(kind="story", layers=khaana(("actor", "kaka", 600, 620, 0.62, "sad", (1, 0.2), {"pose": "clasp"}),
                                     ("actor", "beta", 840, 630, 0.6, "happy", (-1, 0.2)),
                                     ("actor", "mummy", 1080, 620, 0.62, "worried", (-1, 0.2))),
         cam=(1.0, 1.06, 0.4, 0.55), chips=[("NIVALA NIKLA · SAANS WAAPAS", "white", "#111", 0)], fx=[("cough", 0.3)],
         lines=[("kaka", "Dadaji", "खाँसी... निकल गया... साँस आ गई। बेटा, तूने तो जान बचा ली।", ["...NIKAL gaya... SAANS aa gayi.", "Beta, tune to JAAN bacha li."], "grandfather coughing, hoarse, grateful"),
                ("beta", "Rahul", "स्कूल के फ़र्स्ट-एड कैंप में सीखा था, दादाजी।", ["School ke FIRST-AID camp mein", "seekha tha, Dadaji."], "teenager, relieved, shy")]),
    dict(kind="choice", hold=2.8, a=("GHAR PE ARAAM", "nivala to nikal gaya"), b=("DOCTOR KO DIKHAO", "dhakkon se chot ho sakti"),
         lines=[("narr", "", "और निवाला निकल जाने के बाद? घर पे आराम... या डॉक्टर को दिखाते?",
                 ["Aur nivala NIKAL jaane ke baad?", "Ghar pe ARAAM... ya DOCTOR ko dikhaate?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 940, 600, 0.62, "happy", (-1, 0.2)),
                               ("actor", "beta", 1160, 610, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("CHECK-UP · SAB THEEK", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "दिखाने आए, अच्छा किया। पेट के धक्कों से कभी अंदर चोट लग जाती है। सब ठीक है।",
                 ["Dikhaane aaye, ACHHA kiya.", "Pet ke DHAKKON se kabhi andar chot lag jaati hai. Sab THEEK."], "doctor, kind"),
                ("doctor", "Doctor", "और याद रखिए, अगर व्यक्ति बेहोश हो जाए, तो ज़मीन पर लिटाकर एक सौ आठ और सी पी आर।",
                 ["Aur agar BEHOSH ho jaaye,", "to zameen par litaakar 108 aur CPR."], "doctor, clear")]),
    dict(kind="steps", steps_title="GALE MEIN NIVALA: YAAD RAKHO",
         steps=["KHAANSI AA RAHI? KHAANSNE DO", "AWAAZ / SAANS NAHI? PAANI NAHI", "AAGE JHUKAAO · PEETH PE 5 THAPKI",
                "PEECHHE SE PET PE 5 DHAKKE", "BEHOSH? LITAAO · 108 · CPR", "BAAD MEIN DOCTOR KO DIKHAO"],
         lines=[("narr", "", "गले में कुछ अटके और व्यक्ति खाँस पा रहा हो, तो उसे खाँसने दो। अगर बोल नहीं पा रहा, साँस नहीं ले पा रहा, तो पानी मत पिलाओ। उसे आगे झुकाकर कंधों के बीच पाँच ज़ोरदार थपकी दो, फिर पीछे से नाभि के ऊपर मुट्ठी रखकर पाँच बार अंदर और ऊपर धक्का दो। जब तक निकले, यही दोहराओ। बेहोश हो जाए तो लिटाकर एक सौ आठ बुलाओ और सी पी आर करो। और निकल जाने के बाद भी डॉक्टर को दिखाओ।",
                 ["Khaansi aa rahi? KHAANSNE do.", "Awaaz / saans NAHI? Paani NAHI.", "Aage jhukaao, PEETH pe 5 thapki.",
                  "Peechhe se PET pe 5 dhakke.", "BEHOSH? Litaao, 108, CPR.", "Baad mein DOCTOR ko dikhao."], None)]),
    dict(kind="outro", layers=khaana(("actor", "papa", 500, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                     ("actor", "kaka", 720, 610, 0.6, "happy", (1, 0.2)),
                                     ("actor", "beta", 940, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                     ("actor", "beti", 1140, 690, 0.48, "happy", (1, 0.2)), cx=820, w=1060),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("PAANI YA THAPKI?", "white", 100), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "ये पाँच थपकी, पाँच धक्के आपके घर में कौन जानता है? ये वीडियो सबको दिखाओ, और कमेंट में बताओ।",
                 ["5 thapki, 5 dhakke ghar mein KAUN jaanta hai?", "Ye video SABKO dikhao, aur COMMENT karo."], None)]),
], seo=dict(
    title="Dadaji Ke Gale Mein Atka Nivala! Paani Pilaoge? 😨🍽️ | Raat Ki Kahaani",
    description=("रात के खाने पर हँसी-मज़ाक, और दादाजी के गले में निवाला अटक गया — न आवाज़, न साँस। "
                 "मम्मी चिल्लाईं 'जल्दी पानी पिलाओ!' आप क्या करते?\n\n"
                 "✅ गले में कुछ अटके (बड़ों में):\n"
                 "1. खाँस पा रहा है तो खाँसने दो\n"
                 "2. बोल / साँस नहीं पा रहा: पानी मत पिलाओ\n"
                 "3. आगे झुकाकर कंधों के बीच 5 ज़ोरदार थपकी\n"
                 "4. पीछे से नाभि के ऊपर मुट्ठी, 5 बार अंदर-ऊपर धक्के; निकलने तक दोहराओ\n"
                 "5. बेहोश हो: लिटाओ, 108, CPR\n"
                 "6. निकल जाने के बाद भी डॉक्टर को दिखाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #choking #firstaid #2danimation"),
    tags=["choking first aid", "raat ki kahani", "hindi animated story", "heimlich maneuver hindi", "back blows",
          "elderly safety", "108 ambulance", "first aid hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(NIVALA)


# --------------------------------------------------------------------------- RK-34  "just gas" chest pain is a heart attack (storyboard: storyboards/rk34_gas_ka_dard_ya_dil.md)
DIL = dict(slug="rk34_gas_ka_dard_ya_dil", thumb=dict(scene=1, face=("papa", "pain", 1660, 600, 1.0),
                                                   text=[("SEENE MEIN DARD", "white", 130), ("SIRF GAS?", RED, 160)]),
           scenes=[
    dict(kind="story", layers=ghar(("actor", "papa", 620, 600, 0.62, "pain", (1, 0.2), {"pose": "clutch"}),
                                   ("actor", "mummy", 900, 600, 0.62, "worried", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.05, 0.45, 0.55), chips=[("RAAT 10:30 · KHAANE KE BAAD", "white", "#111", 0)],
         title=[("RAAT 10:30", "white", 110), ("SEENE MEIN JALAN...", YEL, 110)],
         lines=[("papa", "Papa", "आज छोले ज़्यादा खा लिए, सीने में जलन सी है। गैस है, सोडा पीकर सो जाता हूँ।", ["Aaj CHHOLE zyada kha liye, SEENE mein jalan si hai.", "GAS hai, soda pee ke so jaata hoon."], "father, uncomfortable, brushing it off"),
                ("mummy", "Mummy", "हाँ, लेट जाओ, सुबह तक ठीक हो जाएगा।", ["Haan, LET jao,", "subah tak theek ho jaayega."], "wife, tired, not alarmed")]),
    dict(kind="story", layers=ghar(("actor", "papa", 620, 600, 0.62, "pain", (1, 0.2), {"pose": "clutch", "rot": 6}),
                                   ("actor", "beta", 880, 610, 0.6, "shock", (-1, 0.2), {"pose": "stop"}), bg="flat-night"),
         red=True, cam=(1.04, 1.1, 0.4, 0.55), chips=[("PASEENA · BAAYAN HAATH · SAANS PHOOLNA", RED, "white", 0)],
         lines=[("papa", "Papa", "दबाव बढ़ रहा है... बायाँ हाथ भारी लग रहा है... पसीना...", ["DABAAV badh raha hai...", "...BAAYAN haath bhaari... PASEENA..."], "father breathless, scared, sweating"),
                ("beta", "Rahul", "पापा, ये गैस नहीं लग रहा! पसीना, बाएँ हाथ में दर्द, साँस फूल रही है!", ["Papa, ye GAS nahi lag raha!", "Paseena, BAAYE haath mein dard, SAANS phool rahi!"], "teenager alarmed")]),
    dict(kind="choice", hold=2.8, a=("GAS KI DAWAI, SO JAO", "subah dekhenge"), b=("ABHI 108", "har minute keemti"),
         lines=[("narr", "", "आप क्या करते? गैस की दवाई देकर सुला देते... या अभी एक सौ आठ बुलाते?",
                 ["Aap kya karte?", "GAS ki dawai... ya ABHI 108?"], ASK)]),
    dict(kind="story", layers=ghar(("actor", "beta", 620, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "papa", 880, 620, 0.62, "pain", (-1, 0.2), {"pose": "clasp", "rot": 8}),
                                   ("actor", "mummy", 1100, 600, 0.62, "worried", (-1, 0.2)), bg="flat-night"),
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("108 · BAITHAAO · KAPDE DHEELE · CHALNA NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "एक सौ आठ? पापा को सीने में दर्द, पसीना, साँस फूल रही है। पता: फ़्लैट नौ सौ चार, सनराइज़ टावर।",
                 ["108? Papa ko SEENE mein dard, paseena, saans phool rahi.", "Pata: flat 904, Sunrise Tower."], "teenager on phone, clear"),
                ("beta", "Rahul", "पापा, आराम से बैठो, चलना नहीं। मम्मी, उनका कुर्ता ढीला करो, और दरवाज़ा खोल के रखो।",
                 ["Papa, aaraam se BAITHO, chalna NAHI.", "Mummy, kurta DHEELA karo, DARWAAZA khol ke rakho."], "teenager, calm and in charge")]),
    dict(kind="story", layers=ghar(("actor", "papa", 900, 700, 0.62, "sad", (1, 0.2), {"rot": 80, "still": True}),
                                   ("actor", "beta", 620, 610, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "mummy", 1180, 600, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"}), bg="flat-night"),
         shake=(6, 1.0), red=True, cam=(1.04, 1.12, 0.5, 0.6), chips=[("PAPA GIR GAYE · NA HOSH, NA SAANS", RED, "white", 0)],
         lines=[("mummy", "Mummy", "सुनिए! सुनिए! आँखें खोलिए! पानी के छींटे मारूँ?", ["SUNIYE! Aankhein KHOLIYE!", "PAANI ke chheente maaroon?"], "wife screaming")]),
    dict(kind="choice", hold=2.8, a=("PAANI KE CHHEENTE", "hilaao, uthaao"), b=("SEENE PE CPR", "zor se, tez, beech mein"),
         lines=[("narr", "", "और अब न होश, न साँस। आप पानी के छींटे मारते... या सीने पर सी पी आर करते?",
                 ["Na HOSH, na SAANS.", "PAANI ke chheente... ya seene pe CPR?"], ASK)]),
    dict(kind="story", layers=close("beta", "worried", "flat-night:blur", {"pose": "clasp"}), cam=(1.0, 1.06, 0.5, 0.5),
         fx=[("siren", 3.0, -8)], chips=[("CPR · 100-120 PER MINUTE · 5 CM GEHRA", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सीने के बीच, दोनों हाथ, ज़ोर से और तेज़! एक, दो, तीन, चार, पाँच, छह... मम्मी, गिनती मत रुकने देना!",
                 ["Seene ke BEECH, dono haath, ZOR se aur TEZ!", "Ek, do, teen, chaar, paanch, chhah... GINTI mat rukne dena!"], "teenager pushing hard, breathless, counting")]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 940, 600, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1160, 610, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("ICU · STENT LAGA · KHATRE SE BAAHAR", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "हार्ट अटैक था। जल्दी एक सौ आठ, और एम्बुलेंस आने तक सी पी आर, इसीलिए पापा आज ज़िंदा हैं। सी पी आर के बिना हर मिनट उम्मीद घटती है।",
                 ["HEART ATTACK tha. Jaldi 108 aur CPR, isliye Papa aaj ZINDA hain.", "CPR ke bina har MINUTE umeed ghat-ti hai."], "doctor, serious and kind"),
                ("doctor", "Doctor", "सीने का दर्द, ख़ासकर पसीने के साथ, कभी गैस समझकर मत टालिए।",
                 ["SEENE ka dard, khaaskar PASEENE ke saath,", "kabhi GAS samajh ke mat taaliye."], "doctor, firm")]),
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "papa", 700, 620, 0.62, "happy", (1, 0.2), {"pose": "open", "walk": True, "move": (60, 0)}),
                               ("actor", "mummy", 940, 620, 0.62, "happy", (1, 0.2), {"walk": True, "move": (60, 0)}),
                               ("actor", "beta", 1180, 630, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.6), chips=[("EK MAHINE BAAD · SUBAH KI SAIR", "white", "#111", 0)],
         lines=[("papa", "Papa", "अब रोज़ सैर, कम तेल, और दवाई टाइम पे। और पूरा परिवार सी पी आर सीखेगा!", ["Ab roz SAIR, kam TEL, dawai TIME pe.", "Aur poora PARIVAR CPR seekhega!"], "father, grateful, cheerful"),
                ("beta", "Rahul", "रविवार को कैम्प है, सब चल रहे हो!", ["RAVIVAAR ko camp hai,", "SAB chal rahe ho!"], "teenager, proud")]),
    dict(kind="steps", steps_title="DIL KA DAURA: YAAD RAKHO",
         steps=["SEENE MEIN DABAAV + PASEENA = 108", "BAAYAN HAATH, JABDA, PEETH MEIN DARD", "GAS SAMAJH KE MAT TAALO",
                "BAITHAAO, CHALNA NAHI, KAPDE DHEELE", "NA HOSH, NA SAANS? TURANT CPR", "100-120 / MIN · BEECH MEIN · ZOR SE"],
         lines=[("narr", "", "सीने में दबाव या दर्द हो, और साथ में पसीना, साँस फूलना, या बाएँ हाथ, जबड़े या पीठ में दर्द, तो इसे गैस समझकर मत टालो, तुरंत एक सौ आठ बुलाओ। व्यक्ति को आराम से बिठाओ, चलने मत दो, कपड़े ढीले करो। एम्बुलेंस वाले डॉक्टर की सलाह मानो। और अगर व्यक्ति गिर जाए, न होश हो, न साँस, तो तुरंत सीने के बीच में ज़ोर से और तेज़ सी पी आर शुरू करो, एक मिनट में सौ से एक सौ बीस बार, मदद आने तक।",
                 ["Seene mein DABAAV + paseena = 108.", "Baayan HAATH, JABDA, PEETH mein dard.", "GAS samajh ke mat TAALO.",
                  "Baithaao, CHALNA nahi, kapde DHEELE.", "Na hosh, na saans? Turant CPR.", "100-120 / min, BEECH mein, ZOR se."], None)]),
    dict(kind="outro", layers=ghar(("actor", "papa", 420, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 620, 610, 0.6, "happy", (1, 0.2)),
                                   ("actor", "beta", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "kaka", 1020, 610, 0.6, "happy", (1, 0.2)), bg="flat-night"),
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("CPR AATA HAI?", "white", 110), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में किसी को सी पी आर आता है? ये वीडियो पूरे परिवार को दिखाओ, और कमेंट में बताओ।",
                 ["Ghar mein kisi ko CPR aata hai?", "Ye video poore PARIVAR ko dikhao, aur COMMENT karo."], None)]),
], seo=dict(
    title="Papa Ko 'Gas' Ka Dard... Ya Heart Attack? 😨❤️ | Raat Ki Kahaani",
    description=("खाने के बाद पापा को सीने में जलन: 'गैस है, सोडा पीकर सो जाता हूँ।' फिर पसीना, बाएँ हाथ में भारीपन, साँस फूलना… "
                 "और फिर वो गिर पड़े। आप क्या करते?\n\n"
                 "✅ दिल के दौरे के संकेत और क्या करें:\n"
                 "1. सीने में दबाव / दर्द + पसीना, साँस फूलना, बाएँ हाथ / जबड़े / पीठ में दर्द — तुरंत 108\n"
                 "2. गैस समझकर मत टालो\n"
                 "3. आराम से बिठाओ, चलने मत दो, कपड़े ढीले करो; एम्बुलेंस डॉक्टर की सलाह मानो\n"
                 "4. गिर जाए, न होश न साँस: तुरंत CPR\n"
                 "5. सीने के बीच, ज़ोर से, एक मिनट में 100-120 बार, मदद आने तक\n"
                 "6. परिवार में सबको CPR सिखाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #heartattack #cpr #2danimation"),
    tags=["heart attack symptoms", "raat ki kahani", "hindi animated story", "cpr hindi", "chest pain not gas",
          "108 ambulance", "first aid hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(DIL)


# --------------------------------------------------------------------------- RK-35  live current in rainwater near a pole (storyboard: storyboards/rk35_baarish_mein_khamba.md)
def gali_paani(*actors, sparks=False, level=1000):
    """street in the rain, ankle-deep water drawn over the actors' feet, an electric pole on the right."""
    return [("bg", "street-day"), ("prop", "khamba", 1500, 1000, 1.0, {"sparks": sparks}), *actors, ("water", level, level, (0, 1920))]


KHAMBA = dict(slug="rk35_baarish_mein_khamba", thumb=dict(scene=1, face=("dost", "shock", 1660, 600, 1.0),
                                                        text=[("BAARISH KA PAANI", "white", 130), ("KHAMBE MEIN CURRENT!", RED, 110)]),
              scenes=[
    dict(kind="story", layers=gali_paani(("actor", "beta", 700, 640, 0.6, "happy", (1, 0.2), {"walk": True, "move": (80, 0)}),
                                         ("actor", "dost", 940, 640, 0.6, "happy", (1, 0.2), {"pose": "open", "walk": True, "move": (80, 0)})),
         rain="all", tint=(20, 30, 60, 0.25), cam=(1.0, 1.05, 0.5, 0.6), chips=[("SHAAM 6 BAJE · GALI MEIN PAANI", "white", "#111", 0)],
         title=[("SHAAM 6 BAJE", "white", 110), ("PEHLI BAARISH!", YEL, 110)],
         lines=[("dost", "Aman", "वाह, पहली बारिश! चल, पानी में छप-छप करते घर चलते हैं!", ["Waah, PEHLI baarish!", "Chal, paani mein CHHAP-CHHAP karte ghar chalte hain!"], "teen boy, delighted"),
                ("beta", "Rahul", "रुक, आगे खंभे के पास पानी ज़्यादा है, फिसल जाएगा।", ["Ruk, aage KHAMBE ke paas paani zyada hai,", "PHISAL jaayega."], "teenager, a bit careful")]),
    dict(kind="story", layers=gali_paani(("actor", "dost", 1350, 650, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1, "rot": -6}),
                                         ("actor", "beta", 1000, 640, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1}), sparks=True),
         rain="all", tint=(20, 30, 60, 0.25), shake=(7, 1.4), red=True, cam=(1.04, 1.12, 0.65, 0.6), chips=[("KHAMBA PAKDA · HAATH CHIPAK GAYA", RED, "white", 0)],
         lines=[("dost", "Aman", "आ... आ... आ... हाथ... छूट नहीं रहा...!", ["Aa... aa... aa...", "HAATH... chhoot nahi raha...!"], "teen boy being shocked, jerky, strained voice"),
                ("beta", "Rahul", "अमन! अमन!", ["AMAN!", "AMAN!"], "teenager screaming")]),
    dict(kind="choice", hold=2.8, a=("HAATH PAKAD KE KHEENCHO", "dost hai, jaldi"), b=("CHHOONA NAHI", "sookhi lakdi, bijli band"),
         lines=[("narr", "", "आप क्या करते? दोस्त का हाथ पकड़कर खींचते... या उसे छुए बिना सूखी लकड़ी से हटाते?",
                 ["Aap kya karte?", "HAATH pakad ke kheenchte... ya CHHOONA nahi, sookhi LAKDI?"], ASK)]),
    dict(kind="story", layers=gali_paani(("actor", "dost", 1350, 650, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1, "rot": -6}),
                                         ("prop", "stick", 1240, 600, 1.6, {}),
                                         ("actor", "beta", 1060, 640, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                         ("actor", "papa", 560, 620, 0.62, "worried", (1, 0.2), {"pose": "phone"}), sparks=True),
         rain="all", tint=(20, 30, 60, 0.25), cam=(1.0, 1.06, 0.6, 0.6), chips=[("SOOKHI LAKDI · CHAPPAL · 'MAIN BAND KARO!'", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "कोई छूना मत, पानी में भी करंट है! दुकान वाले भैया, मेन स्विच बंद करो! मैं सूखी लकड़ी से हाथ हटाता हूँ!",
                 ["Koi CHHOONA mat, paani mein bhi CURRENT hai!", "Bhaiya, MAIN SWITCH band karo! Main sookhi LAKDI se hataata hoon!"], "teenager shouting orders, fast"),
                ("papa", "Dukaan wale uncle", "बंद कर दिया! और बिजली दफ़्तर को उन्नीस सौ बारह पे फ़ोन कर रहा हूँ!", ["BAND kar diya!", "Aur bijli daftar ko 1912 pe phone kar raha hoon!"], "shopkeeper, loud, quick")]),
    dict(kind="story", layers=gali_paani(("actor", "dost", 1100, 720, 0.6, "sad", (1, 0.2), {"rot": 70, "still": True}),
                                         ("actor", "beta", 860, 640, 0.6, "worried", (1, 0.2), {"pose": "phone"})),
         rain="all", tint=(20, 30, 60, 0.25), cam=(1.0, 1.06, 0.55, 0.6), chips=[("SAANS CHAL RAHI · 108", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "एक सौ आठ? मेरे दोस्त को करंट लगा है, होश में है, साँस चल रही है, हाथ जल गया है। पता: गली नंबर तीन, पानी की टंकी के पास।",
                 ["108? Dost ko CURRENT laga hai, hosh mein hai, SAANS chal rahi hai.", "Haath JAL gaya hai. Gali number teen, tanki ke paas."], "teenager on phone, steady")]),
    dict(kind="choice", hold=2.8, a=("THEEK LAG RAHA, GHAR JAO", "doctor ki kya zaroorat"), b=("HOSPITAL MEIN JAANCH", "dil aur andar ki chot"),
         lines=[("narr", "", "अगर अमन ठीक लगता? घर भेज देते... या फिर भी अस्पताल में जाँच कराते?",
                 ["Agar Aman THEEK lagta?", "GHAR bhejte... ya HOSPITAL mein jaanch?"], ASK)]),
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 700, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 940, 610, 0.6, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1160, 610, 0.6, "happy", (-1, 0.2))],
         cam=(1.0, 1.04, 0.5, 0.5), chips=[("ECG · HAATH KI PATTI · 1 RAAT NIGRAANI", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "करंट बाहर से छोटा घाव दिखाता है, पर अंदर दिल की धड़कन बिगाड़ सकता है। इसलिए आज रात यहीं रखेंगे।",
                 ["CURRENT bahar se chhota ghaav dikhaata hai,", "par andar DIL ki dhadkan bigaad sakta hai. Aaj raat YAHIN."], "doctor, calm and serious"),
                ("doctor", "Doctor", "और राहुल, तुमने उसे छुआ नहीं, ये बहुत समझदारी थी। वरना आज दो मरीज़ होते।",
                 ["Aur Rahul, tumne use CHHUA nahi, bahut SAMAJHDAARI.", "Warna aaj DO mareez hote."], "doctor, approving")]),
    dict(kind="story", layers=[("bg", "street-day"), ("prop", "khamba", 1500, 1000, 1.0, {}),
                               ("actor", "beta", 700, 630, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "dost", 940, 630, 0.6, "happy", (1, 0.2)),
                               ("actor", "police", 1180, 620, 0.62, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.04, 0.55, 0.6), chips=[("AGLE DIN · LINEMAN NE TAAR THEEK KIYA", "white", "#111", 0)],
         lines=[("dost", "Aman", "अब बारिश में खंभे, तार, ट्रांसफ़ॉर्मर से दस क़दम दूर!", ["Ab BAARISH mein khambe, TAAR, transformer se", "DAS kadam door!"], "teen boy, bandaged hand, cheerful"),
                ("police", "Lineman", "और कहीं तार लटका दिखे, तो छूना नहीं, उन्नीस सौ बारह पर फ़ोन।", ["Aur kahin TAAR latka dikhe, to CHHOONA nahi,", "1912 par PHONE."], "electricity lineman, friendly")]),
    dict(kind="steps", steps_title="BAARISH + BIJLI: YAAD RAKHO",
         steps=["KHAMBE, TAAR, TRANSFORMER SE DOOR", "PAANI BHARI GALI MEIN SAMBHAL KE", "KARANT LAGE? CHHOONA NAHI",
                "MAIN SWITCH BAND · SOOKHI LAKDI", "108 · BAAD MEIN BHI HOSPITAL", "LATAKTA TAAR? 1912"],
         lines=[("narr", "", "बारिश में बिजली के खंभे, लटकते तार और ट्रांसफ़ॉर्मर से दूर रहो, और पानी भरी गली में संभलकर चलो, खंभे को सहारे के लिए मत पकड़ो। किसी को करंट लगे, तो उसे हाथ से मत छुओ। पहले मेन स्विच बंद करवाओ, या सूखी लकड़ी, प्लास्टिक से उसे दूर करो। फिर एक सौ आठ बुलाओ, और ठीक लगे तब भी अस्पताल में जाँच कराओ। लटकता तार दिखे, तो बिजली विभाग को उन्नीस सौ बारह पर बताओ।",
                 ["Khambe, TAAR, transformer se DOOR.", "Paani bhari gali mein SAMBHAL ke.", "Current lage? CHHOONA nahi.",
                  "MAIN switch band, sookhi LAKDI.", "108, baad mein bhi HOSPITAL.", "Latakta taar? 1912."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "papa", 420, 620, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 620, 630, 0.58, "happy", (1, 0.2)),
                               ("actor", "dost", 820, 630, 0.58, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1000, 690, 0.48, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("BAARISH AANE WAALI HAI", "white", 90), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपकी गली में भी बारिश में पानी भरता है? ये वीडियो बच्चों और दोस्तों को ज़रूर भेजो, और कमेंट में बताओ।",
                 ["Aapki GALI mein bhi baarish mein paani bharta hai?", "Ye video BACHCHON aur DOSTON ko bhejo."], None)]),
], seo=dict(
    title="Baarish Ka Paani Aur Khambe Mein Current! Haath Pakdoge? 😱⚡ | Raat Ki Kahaani",
    description=("पहली बारिश, गली में पानी, और अमन ने सहारे के लिए बिजली का खंभा पकड़ लिया… हाथ चिपक गया। "
                 "राहुल उसे खींचने ही वाला था। आप क्या करते?\n\n"
                 "✅ बारिश और बिजली:\n"
                 "1. खंभे, लटकते तार, ट्रांसफ़ॉर्मर से दूर रहो; खंभे को सहारे के लिए मत पकड़ो\n"
                 "2. पानी भरी गली में संभलकर चलो\n"
                 "3. किसी को करंट लगे: उसे हाथ से मत छुओ\n"
                 "4. मेन स्विच बंद करवाओ, या सूखी लकड़ी / प्लास्टिक से दूर करो\n"
                 "5. 108 बुलाओ; ठीक लगे तब भी अस्पताल में जाँच\n"
                 "6. लटकता तार दिखे: बिजली हेल्पलाइन 1912\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #electricshock #monsoonsafety #2danimation"),
    tags=["electric shock first aid", "raat ki kahani", "hindi animated story", "monsoon safety", "current in water",
          "1912 helpline", "electric pole rain", "safety tips hindi", "suspense story hindi", "moral story hindi"]))

STORIES.append(KHAMBA)


# --------------------------------------------------------------------------- RK-36  earthquake at 3 a.m. on the 7th floor (storyboard: storyboards/rk36_raat_3_baje_bhookamp.md)
# Long-form (about 6 min): three choices, a reveal after each, a light beat between the tense ones (owner: up to ~10 min,
# never boring). Safety lines follow NDMA earthquake guidance.
def quake_flat(*actors, amp=0.0, k=0.0, crack=None, table=False):
    """flat-quake (702, 3:12 a.m.): swinging lamp + its light, optional falling plaster, window cracks and an open table."""
    lay = [("bg", "flat-quake"), ("prop", "lamp_swing", 1200, 240, 1.0, {"amp": amp}), ("glow", 1200, 300, 420, "#ffcf7a", 0.35)]
    if crack:
        lay.append(("prop", "cracks", 370, 355, 1.2, {"ext": crack}))
    lay += list(actors)
    if table:
        lay.append(("prop", "table_open", 900, 1000, 1.0, {"w": 760, "shake": 1.0 if k else 0.0}))
    if k:
        lay.append(("prop", "debris", 900, 0, 1.0, {"w": 1500, "k": k}))
    return lay


QUAKE_SHAKE = (9, None)  # constant shake while the ground moves

BHOOKAMP = dict(slug="rk36_raat_3_baje_bhookamp", thumb=dict(scene=1, face=("beta", "shock", 1660, 600, 1.0),
                                                            text=[("RAAT 3:12 BHOOKAMP!", "white", 120), ("BHAAGOGE?", RED, 150)]),
                scenes=[
    # 1 - hook: the only one awake, and the lamp moves on its own
    dict(kind="story", layers=quake_flat(("actor", "beta", 620, 610, 0.6, "happy", (1, 0.1), {"pose": "phone"}),
                                         ("glow", 700, 420, 260, "#7fb7ff", 0.45), amp=4),
         tint=NIGHT, cam=(1.0, 1.08, 0.4, 0.5), chips=[("RAAT 3:12 · FLAT 702 · 7TH FLOOR", "white", "#111", 0)],
         title=[("RAAT 3:12", "white", 110), ("SAB SO RAHE HAIN...", YEL, 100)],
         lines=[("beta", "Rahul", "बस एक लेवल और... फिर पक्का सो जाऊँगा।", ["Bas ek LEVEL aur...", "phir PAKKA so jaaunga."], "teenager whispering, gaming late at night"),
                ("beta", "Rahul", "ये लैंप क्यों हिल रहा है? पंखा तो बंद है...", ["Ye LAMP kyun hil raha hai?", "PANKHA to band hai..."], "teenager, puzzled, slowly looking up")]),
    # 2 - it starts: everything shakes, Papa's instinct is to run
    dict(kind="story", layers=quake_flat(("actor", "beta", 620, 610, 0.6, "shock", (1, -0.2)),
                                         ("actor", "beti", 1000, 690, 0.48, "shock", (-1, 0.2), {"move": (-120, 0, 0, 0.4), "walk": True}),
                                         ("actor", "papa", 1500, 610, 0.62, "shock", (-1, 0.2), {"pose": "point", "dir": -1}),
                                         amp=22, k=0.5, crack=(0.0, 0.6)),
         tint=NIGHT, shake=QUAKE_SHAKE, red=True, cam=(1.04, 1.12, 0.55, 0.5),
         chips=[("BHOOKAMP!", RED, "white", 0)], fx=[("alarm_bell", 0.4, -8)],
         lines=[("beti", "Gudiya", "भैया! मेरा बिस्तर हिल रहा है! सब हिल रहा है!", ["BHAIYA! Mera BISTAR hil raha hai!", "Sab HIL raha hai!"], "little girl screaming, running in"),
                ("papa", "Papa", "भूकंप! सब बाहर भागो! लिफ़्ट से नीचे चलो, जल्दी!", ["BHOOKAMP! Sab BAAHAR bhaago!", "LIFT se neeche chalo, jaldi!"], "father shouting, panicking")]),
    dict(kind="choice", hold=2.8, a=("BAAHAR BHAAGO", "lift ya seedhi se neeche"), b=("JHUKO, DHAKO, PAKDO", "table ke neeche, sir dhako"),
         lines=[("narr", "", "आप क्या करते? हिलती ज़मीन पर बाहर भागते... या झुककर, सिर ढककर, टेबल पकड़ते?",
                 ["Aap kya karte?", "Hilti zameen pe BAAHAR bhaagte...", "ya JHUKKAR, sir DHAKKAR, table PAKADTE?"], ASK)]),
    # 4 - Rahul's call: drop, cover, hold on (Gudiya keeps her pillow on her head)
    dict(kind="story", layers=quake_flat(("actor", "mummy", 700, 820, 0.45, "shock", (1, 0.2), {"pose": "cover"}),
                                         ("actor", "beti", 900, 860, 0.4, "sad", (1, 0.2), {"pose": "cover"}),
                                         ("prop", "pillow", 900, 780, 0.55, {}),
                                         ("actor", "beta", 1100, 820, 0.45, "worried", (-1, 0.2), {"pose": "cover"}),
                                         ("actor", "papa", 300, 610, 0.62, "shock", (1, 0.2), {"pose": "cheeks"}),
                                         amp=26, k=1.0, crack=(0.6, 0.9), table=True),
         tint=NIGHT, shake=QUAKE_SHAKE, cam=(1.0, 1.1, 0.5, 0.6), chips=[("JHUKO · SIR DHAKO · PAKDO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा, हिलते वक़्त भागना नहीं! झुको, सिर ढको, टेबल पकड़ो!", ["Papa, HILTE waqt bhaagna NAHI!", "JHUKO, sir DHAKO, table PAKDO!"], "teenager shouting, firm, under a table"),
                ("beti", "Gudiya", "मैंने तकिया सिर पे रखा है, भैया!", ["Maine TAKIYA sir pe rakha hai, Bhaiya!"], "little girl, scared but brave")]),
    # 5 - reveal: the window Papa was running past shatters
    dict(kind="story", layers=quake_flat(("actor", "papa", 560, 640, 0.62, "shock", (1, 0.2), {"move": (260, 140, 0.15, 0.5)}),
                                         ("actor", "mummy", 760, 820, 0.45, "shock", (-1, 0.2), {"pose": "cover"}),
                                         ("actor", "beta", 1100, 820, 0.45, "worried", (-1, 0.2), {"pose": "cover"}),
                                         ("prop", "debris", 370, 160, 1.2, {"w": 520, "k": 1.4}),
                                         amp=24, k=0.8, crack=(0.9, 1.0), table=True),
         tint=NIGHT, shake=(14, 1.0), red=True, cam=(1.0, 1.2, 0.25, 0.45), chips=[("KHIDKI KA SHEESHA TOOTA", RED, "white", 0.2)],
         fx=[("glass", 0.15), ("glass", 0.45)],
         lines=[("mummy", "Mummy", "खिड़की का शीशा! आप ठीक वहीं से भाग रहे थे!", ["KHIDKI ka sheesha!", "Aap THEEK wahin se bhaag rahe the!"], "mother screaming"),
                ("papa", "Papa", "हे भगवान... अंदर आ गया, अंदर आ गया!", ["Hey Bhagwan...", "ANDAR aa gaya, andar aa gaya!"], "father, breathless, diving under the table")]),
    # 6 - shaking stops: shoes, gas off, no matches
    dict(kind="story", layers=quake_flat(("actor", "beta", 820, 610, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                                         ("actor", "mummy", 1180, 610, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": 1}),
                                         ("actor", "papa", 500, 610, 0.62, "sad", (1, 0.2)),
                                         ("actor", "beti", 640, 700, 0.46, "sad", (1, 0.2)),
                                         amp=5, crack=(1.0, 1.0)),
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.5), chips=[("HILNA RUKA · AB AARAAM SE NIKLO", "white", "#111", 0)],
         lines=[("beta", "Rahul", "रुक गया। अब निकलो, पर आराम से। चप्पल पहनो, फ़र्श पर काँच है।", ["RUK gaya. Ab niklo, par AARAAM se.", "CHAPPAL pehno, farsh pe KAANCH hai."], "teenager, steady, taking charge"),
                ("mummy", "Mummy", "मैं गैस का रेगुलेटर बंद करती हूँ। कोई स्विच नहीं, माचिस नहीं, टॉर्च जलाओ।", ["Main GAS ka regulator band karti hoon.", "Koi SWITCH nahi, MAACHIS nahi, TORCH jalao."], "mother, calm, practical")]),
    # 7 - corridor: Papa goes for the lift
    dict(kind="story", layers=[("bg", "corridor7"),
                               ("actor", "papa", 560, 640, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "mummy", 820, 640, 0.6, "worried", (-1, 0.2)),
                               ("actor", "beti", 980, 720, 0.46, "sad", (-1, 0.2)),
                               ("actor", "beta", 1180, 640, 0.58, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("glow", 1240, 500, 240, "#e8f2ff", 0.5)],
         tint=NIGHT, cam=(1.0, 1.1, 0.3, 0.5), chips=[("7TH FLOOR · CORRIDOR", "white", "#111", 0)],
         lines=[("papa", "Papa", "लिफ़्ट बुलाओ! सात मंज़िल सीढ़ी से कौन उतरेगा, गुड़िया थक जाएगी।", ["LIFT bulao! Saat manzil SEEDHI se kaun utrega,", "Gudiya THAK jaayegi."], "father, hurried, pressing the button")]),
    dict(kind="choice", hold=2.6, a=("LIFT LO", "jaldi neeche, Gudiya thakegi nahi"), b=("SEEDHI SE UTRO", "lift atak sakti hai"),
         lines=[("narr", "", "भूकंप के बाद आप क्या लेते? लिफ़्ट... या सीढ़ी?", ["Bhookamp ke baad aap kya lete?", "LIFT... ya SEEDHI?"], ASK)]),
    # 9 - the lift goes dark; a neighbour is stuck behind a jammed door
    dict(kind="story", layers=[("bg", "corridor7"),
                               ("actor", "beta", 700, 640, 0.58, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 460, 640, 0.6, "shock", (1, 0.2)),
                               ("actor", "mummy", 1100, 640, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=(0, 0, 0, 0.45), cam=(1.0, 1.08, 0.6, 0.5), chips=[("LIFT KI BATTI BUJH GAYI", RED, "white", 0.3)],
         fx=[("knock", 1.6)],
         lines=[("beta", "Rahul", "देखो, लिफ़्ट की बत्ती बुझ गई। भूकंप के बाद बिजली गई, तो लिफ़्ट बीच में अटक जाती है।", ["Dekho, LIFT ki batti bujh gayi.", "Bijli gayi, to lift BEECH mein atak jaati hai."], "teenager, serious"),
                ("kaka", "Verma Uncle", "अरे कोई है? मेरा दरवाज़ा जाम हो गया है!", ["Arre KOI hai?", "Mera DARWAAZA jaam ho gaya hai!"], "old man shouting from behind a door, muffled")]),
    # 10 - light beat: Verma Uncle won't leave without his radio
    dict(kind="story", layers=[("bg", "corridor7"),
                               ("actor", "kaka", 1500, 640, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 1260, 640, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1040, 720, 0.46, "happy", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=NIGHT, cam=(1.0, 1.08, 0.7, 0.55), chips=[("DARWAAZA KHULA · VERMA UNCLE", "white", "#111", 0)],
         lines=[("kaka", "Verma Uncle", "रुको! मेरा रेडियो! चालीस साल पुराना है, इसके बिना नहीं जाऊँगा!", ["Ruko! Mera RADIO!", "CHAALIS saal purana hai, iske bina NAHI jaaunga!"], "old man, stubborn, comic"),
                ("beti", "Gudiya", "अंकल, रेडियो ज़रूरी नहीं, आप ज़रूरी हो!", ["Uncle, RADIO zaroori nahi,", "AAP zaroori ho!"], "little girl, sweet, firm"),
                ("kaka", "Verma Uncle", "हा हा, ठीक है गुड़िया रानी, चलो।", ["Ha ha, THEEK hai Gudiya rani, chalo."], "old man laughing, giving in")]),
    # 11 - stairwell: the aftershock hits mid-way
    dict(kind="story", layers=[("bg", "stairwell4"),
                               ("actor", "beta", 760, 206, 0.52, "shock", (1, 0.2), {"pose": "cover"}),
                               ("actor", "kaka", 1020, 276, 0.54, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("actor", "papa", 1200, 319, 0.56, "shock", (-1, 0.2), {"pose": "cover"}),
                               ("actor", "mummy", 1420, 394, 0.56, "shock", (-1, 0.2), {"pose": "cover"}),
                               ("actor", "beti", 1580, 557, 0.44, "sad", (-1, 0.2), {"pose": "cover"}),
                               ("prop", "debris", 1100, 0, 1.0, {"w": 1400, "k": 0.7})],
         tint=(0, 0, 0, 0.4), shake=(12, 2.2), red=True, cam=(1.0, 1.06, 0.6, 0.62), chips=[("AFTERSHOCK!", RED, "white", 0)],
         fx=[("alarm_bell", 0.2, -10)],
         lines=[("beta", "Rahul", "आफ़्टरशॉक! वहीं रुको, झुको, सिर ढको, रेलिंग पकड़ो!", ["AFTERSHOCK! Wahin RUKO!", "JHUKO, sir DHAKO, railing PAKDO!"], "teenager shouting over rumbling"),
                ("kaka", "Verma Uncle", "हे राम... ये फिर से!", ["Hey RAAM... ye phir se!"], "old man, frightened")]),
    # 12 - outside, but everyone huddles right under the building
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "aurat", 620, 760, 0.5, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 840, 760, 0.5, "worried", (-1, 0.2)),
                               ("actor", "mummy", 1000, 760, 0.5, "worried", (-1, 0.2)),
                               ("actor", "kaka", 1160, 760, 0.5, "sad", (-1, 0.2)),
                               ("actor", "beti", 1300, 820, 0.4, "sad", (-1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.75), chips=[("BAAHAR · BUILDING KE NEECHE", "white", "#111", 0)],
         lines=[("aurat", "Padosan", "यहीं खड़े रहो, सबके साथ। बिल्डिंग के पास ठंड कम लगती है।", ["YAHIN khade raho, sabke saath.", "BUILDING ke paas thand kam lagti hai."], "neighbour woman, shivering, friendly"),
                ("papa", "Papa", "हाँ, यहीं रुकते हैं। अब तो रुक गया।", ["Haan, YAHIN rukte hain.", "Ab to RUK gaya."], "father, tired")]),
    dict(kind="choice", hold=2.6, a=("BUILDING KE PAAS", "sab yahin hain, thand kam"), b=("KHULE MAIDAN MEIN", "building, taar, khambe se door"),
         lines=[("narr", "", "आप कहाँ रुकते? सबके साथ बिल्डिंग के पास... या दूर खुले मैदान में?",
                 ["Aap kahaan rukte?", "Sabke saath BUILDING ke paas...", "ya door KHULE MAIDAN mein?"], ASK)]),
    # 14 - reveal: Rahul pulls everyone away; a balcony pot crashes where they stood
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "beta", 1500, 780, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 900, 760, 0.5, "shock", (1, 0.2), {"move": (420, 20, 0.0, 0.5), "walk": True}),
                               ("actor", "mummy", 1060, 760, 0.5, "shock", (1, 0.2), {"move": (360, 20, 0.0, 0.5), "walk": True}),
                               ("actor", "aurat", 640, 760, 0.5, "shock", (1, 0.2), {"pose": "cheeks"}),
                               ("prop", "debris", 900, 300, 1.4, {"w": 260, "k": 1.2})],
         tint=NIGHT, cam=(1.0, 1.1, 0.6, 0.7), chips=[("BAALCONY SE GAMLA GIRA", RED, "white", 1.0)], fx=[("thud", 1.0), ("glass", 1.1)],
         lines=[("beta", "Rahul", "बिल्डिंग से दूर आओ! ऊपर से गमले, शीशे गिर सकते हैं। और बिजली के तार से भी दूर!", ["Building se DOOR aao!", "Upar se GAMLE, SHEESHE gir sakte hain.", "Aur bijli ke TAAR se bhi door!"], "teenager shouting, waving them over"),
                ("aurat", "Padosan", "अरे! गमला ठीक वहीं गिरा जहाँ हम खड़े थे!", ["Arre! GAMLA theek wahin gira", "jahaan hum KHADE the!"], "neighbour woman, shocked")]),
    # 15 - dawn, open ground: the fire officer's rules for the hours after
    dict(kind="story", layers=[("bg", "street-dawn"),
                               ("actor", "fireman", 980, 700, 0.56, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 700, 700, 0.55, "worried", (1, 0.2)),
                               ("actor", "kaka", 480, 700, 0.55, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 260, 710, 0.53, "happy", (1, 0.2))],
         cam=(1.0, 1.06, 0.4, 0.6), chips=[("SUBAH 5:40 · KHULA MAIDAN", "white", "#111", 0)], fx=[("siren", 0.0, -12)],
         lines=[("fireman", "Fire Officer", "शाबाश, सब खुले में हैं। जाँच से पहले कोई अंदर नहीं जाएगा, आफ़्टरशॉक घंटों आ सकते हैं।", ["SHAABAASH, sab khule mein hain.", "JAANCH se pehle koi ANDAR nahi jaayega.", "AFTERSHOCK ghanton aa sakte hain."], "fire officer, calm, commanding"),
                ("papa", "Papa", "पर अंदर दवाइयाँ, फ़ोन, कागज़...", ["Par andar DAWAIYAAN, phone, KAAGAZ..."], "father, worried"),
                ("fireman", "Fire Officer", "इसीलिए हर घर में इमरजेंसी बैग: टॉर्च, पानी, दवाई, कागज़ात। दरवाज़े के पास।", ["Isiliye har ghar mein EMERGENCY BAG:", "TORCH, paani, DAWAI, kaagzaat. DARWAAZE ke paas."], "fire officer, clear")]),
    # 16 - payoff with a laugh: the gamer was the one awake
    dict(kind="story", layers=[("bg", "street-dawn"),
                               ("actor", "beti", 520, 760, 0.46, "happy", (1, 0.2)),
                               ("actor", "beta", 720, 700, 0.55, "relief", (1, 0.2)),
                               ("actor", "mummy", 940, 700, 0.56, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 1140, 700, 0.56, "relief", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.1, 0.45, 0.55), chips=[("SAB SALAAMAT", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "भैया, आपको ये सब कैसे पता था?", ["Bhaiya, aapko ye sab KAISE pata tha?"], "little girl, admiring"),
                ("beta", "Rahul", "स्कूल की मॉक ड्रिल में सीखा था।", ["School ki MOCK DRILL mein seekha tha."], "teenager, proud, shy"),
                ("mummy", "Mummy", "और रात तीन बजे गेम? वो कहाँ सीखा?", ["Aur raat TEEN baje GAME?", "Wo kahaan seekha?"], "mother, mock-angry, teasing"),
                ("beta", "Rahul", "...पर आज वही जगा हुआ था, तो सबको जगाया!", ["...par aaj wahi JAAGA hua tha,", "to SABKO jagaaya!"], "teenager, sheepish grin, everyone laughs")]),
    dict(kind="steps", steps_title="BHOOKAMP: YAAD RAKHO",
         steps=["HILTE WAQT BHAAGO MAT", "JHUKO · SIR DHAKO · PAKDO", "KHIDKI, SHEESHE SE DOOR", "BISTAR PE? TAKIYA SIR PE",
                "GAS BAND · MAACHIS NAHI", "LIFT NAHI · SIRF SEEDHI", "KHULA MAIDAN · TAAR SE DOOR", "AFTERSHOCK? BAAHAR · 112"],
         lines=[("narr", "", "भूकंप में हिलते वक़्त भागो मत। झुको, सिर ढको, और किसी मज़बूत चीज़ को पकड़ो। खिड़की और शीशे से दूर रहो। बिस्तर पर हो तो वहीं रहो और तकिया सिर पर रखो। हिलना रुके तो गैस बंद करो, माचिस या स्विच नहीं, टॉर्च जलाओ। लिफ़्ट नहीं, सिर्फ़ सीढ़ी। बाहर खुले मैदान में जाओ, बिल्डिंग, पेड़, खंभे और तारों से दूर। आफ़्टरशॉक आते हैं, जाँच होने तक अंदर मत जाओ, और मदद के लिए एक सौ बारह।",
                 ["Hilte waqt BHAAGO mat.", "JHUKO, sir DHAKO, PAKDO.", "KHIDKI, sheeshe se DOOR.", "Bistar pe? TAKIYA sir pe.",
                  "Rukne pe GAS band, MAACHIS nahi.", "LIFT nahi, sirf SEEDHI.", "KHULA maidan, TAAR se door.", "AFTERSHOCK aate hain. Madad: 112."], None)]),
    dict(kind="outro", layers=[("bg", "street-dawn"),
                               ("actor", "kaka", 360, 700, 0.55, "happy", (1, 0.2)),
                               ("actor", "papa", 580, 700, 0.55, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 790, 700, 0.55, "happy", (1, 0.2)),
                               ("actor", "beta", 990, 700, 0.54, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1170, 770, 0.45, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.4, 0.6), outro_title=[("AAP BHAAGTE YA JHUKTE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में इमरजेंसी बैग है? कमेंट में बताओ, और ये वीडियो पूरे परिवार को दिखाओ।",
                 ["Aapke ghar mein EMERGENCY BAG hai?", "COMMENT mein batao, aur ye video PARIVAR ko dikhao."], None)]),
], seo=dict(
    title="Raat 3:12, Bhookamp! 7th Floor Se Bhaagoge Ya Table Ke Neeche? 😱🏢 | Raat Ki Kahaani",
    description=("रात के 3:12 बजे, सब सो रहे हैं, बस राहुल गेम खेल रहा है। तभी लैंप हिलने लगा... भूकंप! "
                 "पापा चिल्लाए 'सब बाहर भागो, लिफ़्ट से नीचे!' आप क्या करते?\n\n"
                 "✅ भूकंप में (NDMA की सलाह):\n"
                 "1. हिलते वक़्त भागो मत: झुको, सिर ढको, मज़बूत चीज़ पकड़ो\n"
                 "2. खिड़की, शीशे और भारी अलमारी से दूर\n"
                 "3. बिस्तर पर हो तो वहीं रहो, तकिया सिर पर\n"
                 "4. हिलना रुके तो गैस बंद; माचिस, मोमबत्ती, स्विच नहीं; टॉर्च\n"
                 "5. लिफ़्ट नहीं, सिर्फ़ सीढ़ी\n"
                 "6. खुले मैदान में, बिल्डिंग, पेड़, खंभे, तारों से दूर\n"
                 "7. आफ़्टरशॉक आते हैं; जाँच होने तक अंदर मत जाओ\n"
                 "8. घर में इमरजेंसी बैग: टॉर्च, पानी, दवाई, कागज़ात · मदद: 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #earthquake #bhookamp #2danimation"),
    tags=["earthquake safety", "bhookamp story", "drop cover hold on", "raat ki kahani", "hindi animated story",
          "aftershock safety", "emergency bag", "112 helpline", "suspense story hindi", "moral story hindi"]))

STORIES.append(BHOOKAMP)


# --------------------------------------------------------------------------- framing fixes for older stories
# The pacing check (storyboard.py --check) flagged three scenes running in the same place with the same framing.
# The middle scene of each run becomes a push-in close on the speakers (and a low angle where it adds tension).
def _push_in(slug, n, actors_fx, head_y, angle=None):
    st = next(s for s in STORIES if s["slug"] == slug)
    sc = st["scenes"][n - 1]
    sc["cam"] = (1.12, 1.34, actors_fx, head_y)
    if angle:
        sc["angle"] = angle


for _slug, _n, _fx, _fy, _ang in [
    ("rk01_gps_shortcut_underpass", 18, 0.42, 0.58, None),
    ("rk04_darwaze_pe_dastak", 13, 0.78, 0.66, "low"),
    ("rk05_nadi_mein_dost", 9, 0.22, 0.62, None),
    ("rk07_mele_mein_gudiya", 2, 0.57, 0.72, None),
    ("rk11_bucket_mein_rod", 2, 0.55, 0.74, None),
    ("rk15_sikka_gale_mein", 2, 0.47, 0.66, None),
    ("rk16_garam_kadhai", 2, 0.47, 0.66, None),
    ("rk21_dadaji_ko_chakkar", 2, 0.51, 0.66, "low"),
    ("rk22_kaan_mein_earphone", 2, 0.35, 0.66, None),
    ("rk24_gas_ki_badboo", 2, 0.26, 0.64, "low"),
    ("rk26_khet_mein_saanp", 2, 0.52, 0.68, None),
    ("rk30_balti_bhar_paani", 2, 0.36, 0.64, None),
]:
    _push_in(_slug, _n, _fx, _fy, _ang)

# --------------------------------------------------------------------------- RK-37 onward: one file per story in stories_more/
def _load_more():
    import importlib
    import pkgutil
    import sys as _sys
    import stories_more
    for m in sorted(pkgutil.iter_modules(stories_more.__path__), key=lambda m: m.name):
        try:
            st = importlib.import_module("stories_more." + m.name).STORY
        except Exception as e:  # a story still being written must not break every other story
            print(f"[stories] skipped stories_more/{m.name}.py: {e!r}", file=_sys.stderr)
            continue
        if all(o["slug"] != st["slug"] for o in STORIES):
            STORIES.append(st)


_load_more()
