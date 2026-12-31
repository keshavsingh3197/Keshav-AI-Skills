"""RK-50  a closed level crossing; Papa's friend wants to duck his bike under the boom (storyboard: storyboards/rk50_band_phatak_jhuk_ke.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# c-crossing: track across the picture (near rail y 676), road toward the camera, the near boom is the 'barrier' prop at
# (600, 780, 1.25), the warning board (139) is the 'c-crossing-board' foreground: list it after the train, before people.
# Vehicles wait seen from behind ('c-scooter-rear'), riders {'back': True, 'sit': True}.
SC, A, BY = 0.95, 0.42, 1000
FY = BY - 330 * SC - 700 * A
BOOM = ("prop", "barrier", 600, 780, 1.25, {"up": 0.0})


def waiting(bablu_mood="happy", papa_mood="worried"):
    """Papa + Rahul on the scooter (left) and Bablu Chacha on his bike (right), at the stop line, seen from behind."""
    return [("prop", "c-scooter-rear", 720, BY, SC, {}),
            ("actor", "papa", 760, FY - 10, A, papa_mood, (1, 0), {"back": True, "sit": True}),
            ("actor", "beta", 690, FY + 20, A, "worried", (1, 0), {"back": True, "sit": True}),
            ("prop", "c-scooter-rear", 1250, BY, SC, {"kind": "bike", "colour": "#b3261e", "plate": "UP 32 BL 07"}),
            ("actor", "driver", 1250, FY, A, bablu_mood, (1, 0), {"back": True, "sit": True})]


def train(x, move=None, **o):
    opts = {"dir": 1, "n": 4}
    opts.update(o)
    if move:
        opts["move"] = move
    return ("prop", "c-train", x, 676, 1.0, opts)


def close(*actors, dusk=False):
    """Medium close-up against the blurred crossing."""
    return [("bg", "c-crossing-dusk:blur" if dusk else "c-crossing:blur"), *actors]


PHATAK = dict(slug="rk50_band_phatak_jhuk_ke", thumb=dict(scene=1, face=("driver", "happy", 1660, 600, 1.0),
                                                         text=[("BAND PHATAK!", "white", 120), ("JHUK KE NIKLOGE?", RED, 140)]),
              scenes=[
    # 1 - hook: the boom comes down in their faces
    dict(kind="story", layers=[("bg", "c-crossing"), ("fg", "c-crossing-board"), ("prop", "barrier", 600, 780, 1.25, {"up": (1.0, 0.0)}),
                               ("glow", 60, 560, 70, "#fff3b0", 0.5, True), *waiting()],
         cam=(1.0, 1.06, 0.5, 0.55), chips=[("DOPAHAR 1:20 · PHATAK NO. 47", "white", "#111", 0)], fx=[("alarm_bell", 0.0, -10)],
         title=[("PHATAK BAND...", "white", 110), ("TRAIN DOOR HAI?", YEL, 100)],
         lines=[("driver", "Bablu Chacha", "अरे यार! फिर फाटक बंद! दो मिनट का काम, दस मिनट खड़े रहो।", ["Arre yaar! Phir PHATAK band!", "DO minute ka kaam,", "DAS minute khade raho."], "gruff man in his forties, irritated, revving his bike"),
                ("beta", "Rahul", "चाचू, घंटी बज रही है। ट्रेन आ रही है।", ["Chachu, GHANTI baj rahi hai.", "TRAIN aa rahi hai."], "teenager, uneasy")]),
    # 2 - Bablu's idea, face to face
    dict(kind="story", layers=close(("actor", "driver", 1180, 400, 0.85, "happy", (-1, 0.1), {"pose": "point", "dir": -1}),
                                    ("actor", "papa", 620, 410, 0.82, "worried", (1, 0.1), {"pose": "clasp", "helmet": True})),
         cam=(1.0, 1.1, 0.62, 0.45), chips=[("DOOR EK BATTI SI...", "white", "#111", 0)],
         lines=[("driver", "Bablu Chacha", "ट्रेन? वो देखो, बस एक बत्ती सी दिख रही है, कोसों दूर! झुककर बाइक नीचे से निकाल लेते हैं।", ["TRAIN? Wo dekho, bas ek BATTI si,", "koson DOOR!", "JHUKKAR bike neeche se nikaal lete hain."], "gruff man, confident, grinning"),
                ("papa", "Papa", "बबलू... ऐसा करें? लोग तो रोज़ निकलते हैं...", ["Bablu... AISA karein?", "Log to ROZ nikalte hain..."], "father, tempted, unsure")]),
    dict(kind="choice", hold=2.8, a=("JHUK KE NIKAL JAO", "train abhi door hai"), b=("RUKO, INTEZAAR", "phatak khulne tak"),
         lines=[("narr", "", "आप क्या करते? बंद फाटक के नीचे से झुककर निकल जाते... या फाटक खुलने तक रुकते?",
                 ["Aap kya karte?", "Band phatak ke neeche se JHUKKAR nikal jaate...", "ya phatak KHULNE tak rukte?"], ASK)]),
    # 4 - reveal: the "far" train is through the crossing in seconds
    dict(kind="story", layers=[("bg", "c-crossing"), train(-150, move=(3650, 0, 0.05, 0.75)), ("fg", "c-crossing-board"), BOOM,
                               *waiting(bablu_mood="shock", papa_mood="shock")],
         shake=(9, 1.5), cam=(1.0, 1.12, 0.5, 0.5), chips=[("SIRF 6 SECOND MEIN!", RED, "white", 0.4)],
         fx=[("horn", 0.1), ("horn", 1.2, -4)],
         lines=[("driver", "Bablu Chacha", "बाप रे! ये... ये तो अभी कोसों दूर थी!", ["BAAP re!", "Ye... ye to abhi KOSON door thi!"], "gruff man, terrified, shouting over the train"),
                ("beta", "Rahul", "हम बूम के नीचे होते, तो ठीक पटरी के बीच!", ["Hum BOOM ke neeche hote,", "to theek PATRI ke beech!"], "teenager, shaken")]),
    # 5 - why the eye lies: speed, and a kilometre to stop
    dict(kind="story", layers=close(("actor", "beta", 760, 400, 0.85, "worried", (1, 0.1), {"pose": "open"}),
                                    ("actor", "driver", 1260, 410, 0.82, "sad", (-1, 0.1), {"pose": "clasp"})),
         cam=(1.1, 1.0, 0.45, 0.45), chips=[("TRAIN KO RUKNE MEIN ~1 KM", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सामने से आती ट्रेन धीमी लगती है, पर होती बहुत तेज़ है। और ब्रेक लगे, तब भी रुकने में लगभग एक किलोमीटर।", ["Saamne se aati train DHEEMI lagti hai,", "par hoti bahut TEZ hai.", "Brake lage, tab bhi rukne mein lagbhag EK KILOMETRE."], "teenager, serious, clear"),
                ("papa", "Papa", "और बाइक का पहिया पटरी में फँस जाता, तो?", ["Aur bike ka PAHIYA", "patri mein PHANS jaata, to?"], "father, quietly horrified")]),
    # 6 - light beat: the gateman and the samosas
    dict(kind="story", layers=[("bg", "c-crossing"), ("fg", "c-crossing-board"), BOOM,
                               ("actor", "kaka", 560, 540, 0.5, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "driver", 900, 560, 0.48, "sad", (-1, 0.1), {"pose": "clasp"})],
         cam=(1.0, 1.25, 0.32, 0.55), chips=[("GATEMAN KAKA", "white", "#111", 0)],
         lines=[("driver", "Bablu Chacha", "मैं तो बस... दुकान पर समोसे ठंडे हो रहे थे।", ["Main to bas...", "dukaan pe SAMOSE thande ho rahe the."], "gruff man, sheepish, mumbling"),
                ("kaka", "Gateman Kaka", "समोसे फिर गरम हो जाएँगे, बेटा। ज़िंदगी फिर गरम नहीं होती।", ["SAMOSE phir garam ho jaayenge, beta.", "ZINDAGI phir garam nahi hoti."], "old gateman, dry humour, everyone laughs")]),
    # 7 - the gate opens; a car ahead stalls on the tracks just as the bell rings again
    dict(kind="story", layers=[("bg", "c-crossing"), ("prop", "car", 960, 700, 0.72, {"view": "rear", "hazard": True, "colour": "#3d7bd6"}),
                               ("fg", "c-crossing-board"), ("prop", "barrier", 600, 780, 1.25, {"up": (1.0, 0.0)}), *waiting(papa_mood="shock")],
         cam=(1.0, 1.15, 0.5, 0.6), chips=[("GAADI PATRI PE BAND!", RED, "white", 0.2)], fx=[("alarm_bell", 0.4, -8)],
         lines=[("aurat", "Seema Ji", "स्टार्ट नहीं हो रही! मुन्नी, बैठी रहो, मैं फिर से कोशिश करती हूँ!", ["START nahi ho rahi!", "Munni, BAITHI raho,", "main phir se KOSHISH karti hoon!"], "woman, panicking, cranking the engine again and again"),
                ("beti", "Munni", "मम्मी, फिर घंटी बज रही है!", ["Mummy, phir GHANTI baj rahi hai!"], "little girl, scared")]),
    dict(kind="choice", hold=2.6, a=("GAADI MEIN RAHO, START KARO", "bas ek baar aur"), b=("SAB BAAHAR · DOOR BHAAGO", "train ki taraf, tirchha"),
         lines=[("narr", "", "पटरी पर गाड़ी बंद हो जाए, तो? अंदर बैठकर स्टार्ट करते... या सब बाहर निकलकर दूर भागते?",
                 ["Patri pe gaadi BAND ho jaaye, to?", "ANDAR baithkar start karte...", "ya sab BAAHAR nikalkar door bhaagte?"], ASK)]),
    # 9 - right: everyone out, away at an angle toward the train's side; Papa dials the number on the board
    dict(kind="story", layers=[("bg", "c-crossing"), ("prop", "car", 960, 700, 0.72, {"view": "rear", "hazard": True, "colour": "#3d7bd6"}),
                               ("fg", "c-crossing-board"), BOOM,
                               ("actor", "aurat", 900, 470, 0.44, "shock", (-1, 0.1), {"move": (-420, 150, 0.0, 0.8), "walk": True}),
                               ("actor", "beti", 1000, 540, 0.34, "shock", (-1, 0.1), {"move": (-430, 150, 0.0, 0.8), "walk": True}),
                               ("actor", "beta", 1500, 530, 0.52, "worried", (-1, 0.1), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 1760, 520, 0.53, "worried", (-1, 0.1), {"pose": "phone"})],
         cam=(1.0, 1.08, 0.55, 0.55), chips=[("TRAIN KI TARAF · TIRCHHA · PATRI SE DOOR", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बाहर निकलो! ट्रेन जिधर से आ रही है, उसी तरफ़, पटरी से दूर, तिरछे भागो! टक्कर के बाद टुकड़े आगे उड़ते हैं!", ["BAAHAR niklo!", "Train jidhar se aa rahi hai, USI taraf,", "patri se DOOR, TIRCHHE bhaago!", "TAKKAR ke tukde AAGE udte hain!"], "teenager shouting, waving them toward the left"),
                ("papa", "Papa", "बोर्ड पर नंबर है, एक सौ उनतालीस! हेलो, फाटक सैंतालीस पर गाड़ी पटरी पर फँसी है!", ["BOARD pe number hai, 139!", "Hello, phatak 47 pe", "GAADI patri pe phansi hai!"], "father, fast and clear on the phone")]),
    # 10 - reveal: the train cannot stop; the empty car is smashed aside
    dict(kind="story", layers=[("bg", "c-crossing"), train(1560, moving=False), ("prop", "debris", 1700, 520, 1.2, {"w": 420, "k": 1.2}),
                               ("smoke", 420, 700, 0.6, True), ("fg", "c-crossing-board"), BOOM,
                               ("actor", "aurat", 420, 640, 0.44, "shock", (1, 0.1), {"pose": "cheeks"}),
                               ("actor", "beti", 520, 712, 0.34, "sad", (1, 0.1), {"pose": "clasp", "tear": True})],
         shake=(16, 1.0), red=True, cam=(1.0, 1.1, 0.5, 0.55), chips=[("GAADI CHOOR · SAB SALAAMAT", RED, "white", 0.6)],
         fx=[("horn", 0.0), ("brakes", 0.2), ("crash", 0.9)],
         lines=[("aurat", "Seema Ji", "हमारी गाड़ी... हम अंदर बैठे होते, तो...", ["Hamari GAADI...", "Hum ANDAR baithe hote, to..."], "woman, shaking, clutching her daughter"),
                ("beti", "Munni", "मम्मी, मैं डर गई!", ["Mummy, main DAR gayi!"], "little girl crying")]),
    # 11 - the RPF officer: closed gates are not a suggestion
    dict(kind="story", layers=close(("actor", "police", 1120, 400, 0.85, "worried", (-1, 0.1), {"pose": "open"}),
                                    ("actor", "driver", 640, 420, 0.8, "sad", (1, 0.1), {"pose": "clasp"})),
         cam=(1.0, 1.1, 0.55, 0.45), chips=[("RPF · RAILWAY POLICE", "white", "#111", 0)], fx=[("siren", 0.0, -14)],
         lines=[("police", "RPF Inspector", "आप लोगों ने सही किया। गाड़ी फँसे, तो पहले जान बचाओ, फिर एक सौ उनतालीस।", ["Aap logon ne SAHI kiya.", "Gaadi phanse, to pehle JAAN bachao,", "phir 139."], "railway police officer, firm, calm"),
                ("police", "RPF Inspector", "और बंद फाटक के नीचे से निकलना जुर्म भी है। ट्रेन किसी के लिए नहीं रुक सकती।", ["Aur BAND phatak ke neeche se nikalna", "JURM bhi hai.", "Train kisi ke liye RUK nahi sakti."], "officer, looking hard at Bablu"),
                ("driver", "Bablu Chacha", "जी साहब... आज समझ आ गया।", ["Ji sahab...", "aaj SAMAJH aa gaya."], "gruff man, ashamed, quiet")]),
    # 12 - dusk, warm close
    dict(kind="story", layers=close(("actor", "driver", 1220, 410, 0.82, "relief", (-1, 0.1), {"pose": "open"}),
                                    ("actor", "beta", 720, 400, 0.85, "happy", (1, 0.1), {"pose": "gesture"}), dusk=True),
         cam=(1.04, 1.0, 0.5, 0.45), chips=[("SHAAM · GHAR WAAPSI", "white", "#111", 0)],
         lines=[("driver", "Bablu Chacha", "आज से फाटक बंद, तो इंजन बंद, और आराम से इंतज़ार।", ["Aaj se PHATAK band,", "to ENGINE band,", "aur aaraam se INTEZAAR."], "gruff man, sincere, a little emotional"),
                ("beta", "Rahul", "और समोसे?", ["Aur SAMOSE?"], "teenager, teasing"),
                ("driver", "Bablu Chacha", "समोसे भी इंतज़ार करेंगे!", ["Samose bhi INTEZAAR karenge!"], "gruff man laughing, slapping his shoulder")]),
    dict(kind="steps", steps_title="RAIL PHATAK: YAAD RAKHO",
         steps=["BAND PHATAK KE NEECHE SE KABHI NAHI", "TRAIN JITNI DIKHE, USSE TEZ", "BRAKE KE BAAD BHI ~1 KM", "GHANTI / BATTI = RUKO",
                "PATRI PE GAADI BAND? SAB BAAHAR", "TRAIN KI TARAF, TIRCHHA, DOOR", "BOARD KA NUMBER / 139", "BINA PHATAK? RUKO, DEKHO, SUNO"],
         lines=[("narr", "", "बंद फाटक के नीचे से कभी मत निकलो। ट्रेन जितनी दिखती है उससे कहीं तेज़ होती है, और ब्रेक लगने के बाद भी उसे रुकने में लगभग एक किलोमीटर लगता है। घंटी या लाल बत्ती का मतलब, रुको। अगर गाड़ी पटरी पर बंद हो जाए, तो उसे बचाने की कोशिश मत करो, सब तुरंत बाहर निकलो, और ट्रेन जिस तरफ़ से आ रही है उसी तरफ़, पटरी से तिरछे दूर जाओ। फिर फाटक के बोर्ड का नंबर या एक सौ उनतालीस मिलाओ। और जहाँ फाटक नहीं, वहाँ रुको, दोनों तरफ़ देखो, सुनो।",
                 ["Band phatak ke NEECHE se kabhi nahi.", "Train jitni dikhe, usse TEZ.", "Brake ke baad bhi ~1 KM.", "GHANTI ya batti = RUKO.",
                  "Patri pe gaadi band? SAB BAAHAR.", "Train ki TARAF, tirchha, door.", "BOARD ka number ya 139.", "Bina phatak? RUKO, DEKHO, SUNO."], None)]),
    dict(kind="outro", layers=[("bg", "c-crossing-dusk"), ("fg", "c-crossing-board-dusk"), BOOM,
                               ("actor", "kaka", 420, 560, 0.48, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "papa", 800, 540, 0.5, "happy", (1, 0.1)),
                               ("actor", "beta", 1020, 545, 0.49, "happy", (1, 0.1), {"pose": "stop"}),
                               ("actor", "driver", 1240, 540, 0.5, "happy", (-1, 0.1), {"pose": "open"})],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAP JHUKTE YA RUKTE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपने कभी किसी को बंद फाटक के नीचे से निकलते देखा है? कमेंट में बताओ, और ये वीडियो हर बाइक वाले को भेजो।",
                 ["Kabhi kisi ko BAND phatak ke neeche se nikalte dekha hai?", "COMMENT mein batao, aur ye video har BIKE wale ko bhejo."], None)]),
], seo=dict(
    title="Phatak Band, Train Door Hai... Jhuk Ke Niklo? 😱🚆 Railway Crossing | Raat Ki Kahaani",
    description=("दोपहर का वक़्त, रेल फाटक बंद, घंटी बज रही है, और ट्रेन बस एक छोटी सी बत्ती दिख रही है। "
                 "बबलू चाचा बोले, 'झुककर बाइक नीचे से निकाल लेते हैं!' आप क्या करते?\n\n"
                 "✅ रेल फाटक पर:\n"
                 "1. बंद फाटक के नीचे से या पटरी पार करके कभी मत निकलो (ये क़ानूनन जुर्म भी है)\n"
                 "2. ट्रेन जितनी दिखती है उससे कहीं तेज़; दूरी का अंदाज़ा धोखा देता है\n"
                 "3. ब्रेक लगने के बाद भी ट्रेन को रुकने में लगभग एक किलोमीटर लगता है\n"
                 "4. घंटी या लाल बत्ती = रुको, इंजन बंद करके इंतज़ार\n"
                 "5. पटरी पर गाड़ी बंद हो जाए: गाड़ी छोड़ो, सब तुरंत बाहर\n"
                 "6. ट्रेन जिस तरफ़ से आ रही है उसी तरफ़, पटरी से तिरछे दूर जाओ (टक्कर के टुकड़े आगे उड़ते हैं)\n"
                 "7. फाटक के बोर्ड पर लिखा नंबर या रेल मदद 139 मिलाओ\n"
                 "8. बिना फाटक वाली जगह: रुको, दोनों तरफ़ देखो, सुनो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #railwaycrossing #railsafety #2danimation"),
    tags=["railway crossing safety", "raat ki kahani", "hindi animated story", "band phatak", "139 rail madad",
          "car stuck on railway track", "train braking distance", "level crossing india", "suspense story hindi", "moral story hindi"]))

STORY = PHATAK
