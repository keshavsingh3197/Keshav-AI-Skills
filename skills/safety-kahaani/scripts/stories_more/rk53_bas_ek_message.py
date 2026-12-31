"""RK-53  Papa replies to the boss's WhatsApp at a red light and keeps typing as traffic moves (storyboard: storyboards/rk53_bas_ek_message.md)
Lesson: no phone in hand while driving, not even at a red light; a passenger handles calls and maps; driving mode / DND;
to talk, pull over at a safe spot with hazard lights; a handheld phone while driving is a challan offence (MV Act)."""
import stories as S
from stories import YEL, RED, ASK

DAY = (255, 220, 170, 0.05)


def cabin(papa="worried", mummy="worried", beta="worried", beti="worried", texting=False, popts=None, bopts=None, gopts=None):
    """S.car() family layout in the daytime cabin; texting=True puts a lit phone in Papa's hands, eyes down."""
    lay = S.car(papa, mummy, beta, beti, popts=dict({"pose": "clasp"} if texting else {}, **(popts or {})), bopts=bopts, gopts=gopts)
    lay[0] = ("bg", "cabin-day")
    if texting:
        lay += [("prop", "d-phone", 640, 905, 0.15, {"screen": "chat", "title": "Boss", "msgs": [("in", "Report?")]}),
                ("glow", 640, 760, 240, "#bcd4ff", 0.25)]
    return lay


def phone_close(style, mood, scr, bg="cabin-day:blur", x=560, opts=None):
    return [("bg", bg), ("actor", style, x, 430, 1.15, mood, (1, 0.2), dict({"pose": "phone"}, **(opts or {}))),
            ("prop", "d-phone", 1360, 560, 0.86, scr)]


def crossing(state, num="", car=True, extra=()):
    """d-chauraha street level: signal on the right, the family's red car from behind in the near lane."""
    lay = [("bg", "d-chauraha"), ("prop", "auto", 380, 830, 0.55, {"flip": True}), *extra]
    if car:
        lay.append(("prop", "car", 980, 930, 0.95, {"view": "rear", "lights": state == "red"}))
    lay.append(("prop", "d-signal", 1660, 900, 0.9, {"state": state, "num": num}))
    return lay


BOSS = {"screen": "chat", "title": "Boss", "msgs": [("in", "Sharma ji, client report kahaan hai?"), ("out", "Sir bas bhej raha hoon, abhi")]}
BOSS2 = {"screen": "chat", "title": "Boss", "msgs": [("in", "Sharma ji, client report kahaan hai?"), ("out", "Ok sir"),
                                                       ("in", "Koi jaldi nahi, Monday ko dekhenge. Happy Sunday!")]}
DND = {"screen": "dnd", "title": "DRIVING MODE ON", "msgs": [("", "Auto-reply: Main gaadi chala raha hoon, baad mein baat karta hoon")]}

STORY = dict(slug="rk53_bas_ek_message", thumb=dict(scene=6, face=("papa", "shock", 1660, 600, 1.0),
                                                    text=[("BAS EK MESSAGE...", "white", 120), ("SAAMNE DADAJI!", RED, 140)]),
             scenes=[
    # 1 - hook: red light, a work WhatsApp, "just one line"
    dict(kind="story", layers=cabin("worried", "sad", "worried", "worried", texting=True), tint=DAY, cam=(1.0, 1.06, 0.4, 0.55),
         chips=[("DOPAHAR 1:20 · LAAL BATTI · NANI KE GHAR", "white", "#111", 0)],
         title=[("LAAL BATTI PE", "white", 110), ("BAS EK MESSAGE...", YEL, 110)],
         lines=[("papa", "Papa", "बॉस का व्हाट्सऐप... 'रिपोर्ट कहाँ है?' बस एक लाइन लिख दूँ, लाल बत्ती तो है।", ["BOSS ka WhatsApp... 'Report kahaan hai?'", "Bas EK line likh doon,", "LAAL BATTI to hai."], "father, distracted, typing"),
                ("mummy", "Mummy", "संडे को भी ऑफ़िस? माँ खाने पे इंतज़ार कर रही हैं।", ["SUNDAY ko bhi office?", "Maa KHAANE pe intezaar kar rahi hain."], "mother, annoyed"),
                ("beti", "Gudiya", "पापा, नानी के घर पहुँच के करना!", ["Papa, NANI ke ghar pahunch ke karna!"], "little girl, whining from the back seat")]),
    # 2 - the light turns green; horns; Papa keeps typing
    dict(kind="story", layers=[("bg", "cabin-day:blur"), ("prop", "d-phone", 1000, 560, 0.9, BOSS)], ots=("papa", "left", "worried"),
         cam=(1.0, 1.1, 0.55, 0.5), chips=[("SIGNAL HARA · PEECHE HORN", RED, "white", 0)], fx=[("horn", 0.3), ("horn", 1.4, -3)],
         lines=[("beta", "Rahul", "पापा, हरी बत्ती हो गई! पीछे सब हॉर्न बजा रहे हैं!", ["Papa, HARI batti ho gayi!", "Peeche sab HORN baja rahe hain!"], "teenager, alarmed"),
                ("papa", "Papa", "हाँ हाँ, चल रहा हूँ... बस ये भेज दूँ। एक हाथ से चला लूँगा।", ["Haan haan, chal raha hoon...", "bas ye BHEJ doon.", "EK haath se chala loonga."], "father, eyes on the phone, careless")]),
    # 3 - outside: the car rolls off the line, Papa still looking down
    dict(kind="story", layers=crossing("green", "", extra=[("prop", "car", 1420, 760, 0.55, {"view": "rear", "colour": "#2f6fb0", "lights": False})]),
         cam=(1.0, 1.1, 0.5, 0.65), chips=[("GAADI CHALI · NAZAR PHONE PAR", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "फ़ोन नीचे रखिए! आप सड़क देख ही नहीं रहे!", ["PHONE neeche rakhiye!", "Aap SADAK dekh hi nahi rahe!"], "mother, sharp, worried"),
                ("papa", "Papa", "बस दो शब्द... 'ओके सर'... हो गया, बस...", ["Bas DO shabd...", "'OK SIR'... ho gaya, bas..."], "father, mumbling, typing")]),
    dict(kind="choice", hold=2.8, a=("CHALATE CHALATE REPLY", "bas do shabd hain"), b=("PHONE MUMMY KO DO", "ya gaadi kinare roko"),
         lines=[("narr", "", "आप पापा की जगह होते तो? चलाते-चलाते दो शब्द लिख देते... या फ़ोन मम्मी को दे देते?",
                 ["Aap Papa ki jagah hote to?", "Chalaate-chalaate DO SHABD likh dete...", "ya PHONE Mummy ko de dete?"], ASK)]),
    # 5 - reveal from above: the car drifts out of its lane toward the crossing
    dict(kind="story", layers=[("bg", "road-top"),
                               ("prop", "car", 360, 735, 0.42, {"view": "top", "moving": True, "move": (640, -150, 0.0, 0.9)}),
                               ("prop", "car", 1700, 450, 0.42, {"view": "top", "colour": "#2f6fb0", "flip": True, "moving": True, "move": (-260, 30, 0.0, 0.9)})],
         red=True, tilt=(0, 4), cam=(1.0, 1.12, 0.6, 0.6), chips=[("2 SECOND · AANKHEN PHONE PAR · GAADI BHATKI", RED, "white", 0)],
         fx=[("horn", 0.8), ("horn", 1.2)],
         lines=[("beti", "Gudiya", "पापा, सामने!", ["PAPA, SAAMNE!"], "little girl screaming"),
                ("beta", "Rahul", "ज़ेबरा पे दादाजी हैं! ब्रेक!", ["ZEBRA pe DADAJI hain!", "BREAK!"], "teenager shouting")]),
    # 6 - street level: the car stops a hand's width from an old man on the zebra
    dict(kind="story", layers=[("bg", "d-chauraha"),
                               ("actor", "kaka", 720, 480, 0.56, "shock", (1, 0.1), {"pose": "stop"}),
                               ("prop", "car", 1220, 1080, 1.15, {"view": "front", "lights": False}),
                               ("prop", "d-signal", 1780, 900, 0.8, {"state": "green"})],
         shake=(18, 1.2), cam=(1.08, 1.0, 0.5, 0.6), angle="low", chips=[("EK HAATH KA FAASLA", RED, "white", 0)], fx=[("horn", 0.0)],
         lines=[("kaka", "Buzurg", "अरे! अंधे हो क्या? ज़ेबरा पे भी नहीं रुकोगे?", ["ARRE! Andhe ho kya?", "ZEBRA pe bhi nahi rukoge?"], "old man, shaking, furious and frightened"),
                ("papa", "Papa", "माफ़ कीजिए बाबा... माफ़ कीजिए... आपको लगी तो नहीं?", ["MAAF kijiye Baba... maaf kijiye...", "Aapko LAGI to nahi?"], "father, trembling, from the car")]),
    # 7 - inside, shaken: what two seconds mean
    dict(kind="story", layers=cabin("sad", "angry", "worried", "sad", popts={"tear": True}), tint=DAY, cam=(1.06, 1.12, 0.35, 0.5),
         chips=[("60 KM/H PE 2 SECOND = 33 METRE ANDHE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा, आपने दो सेकंड फ़ोन देखा। साठ की रफ़्तार पे गाड़ी तैंतीस मीटर अंधी चली।", ["Papa, aapne DO SECOND phone dekha.", "SAATH ki raftaar pe gaadi", "TAINTEES metre ANDHI chali."], "teenager, shaken, quiet"),
                ("papa", "Papa", "सिर्फ़ दो सेकंड...", ["Sirf DO second..."], "father, whispering, ashamed"),
                ("mummy", "Mummy", "उन्हीं दो सेकंड में दादाजी... और हम सब भी।", ["Unhi DO second mein Dadaji...", "aur HUM SAB bhi."], "mother, angry, voice breaking")]),
    # 8 - light beat: the Phone Minister reads the "urgent" message
    dict(kind="story", layers=phone_close("beti", "happy", BOSS2, opts={"pose": "point", "dir": 1}), tint=DAY, cam=(1.0, 1.06, 0.5, 0.5),
         chips=[("NAYI 'PHONE MINISTER'", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "आज से मैं इस गाड़ी की फ़ोन मिनिस्टर! और सुनो, बॉस ने लिखा है: 'कोई जल्दी नहीं, मंडे को देखेंगे। हैप्पी संडे!'",
                 ["Aaj se main is gaadi ki PHONE MINISTER!", "Boss ne likha hai: 'Koi JALDI nahi,", "MONDAY ko dekhenge. Happy Sunday!'"], "little girl, bossy and delighted"),
                ("papa", "Papa", "...और मैं इसके लिए दादाजी को...? हे भगवान।", ["...aur main ISKE liye Dadaji ko...?", "Hey Bhagwan."], "father, half laughing, half horrified"),
                ("beta", "Rahul", "हा हा, सबसे 'अर्जेंट' मैसेज!", ["Ha ha, sabse 'URGENT' message!"], "teenager laughing")]),
    # 9 - the next temptation: maps at the next red light
    dict(kind="story", layers=cabin("worried", "worried", "worried", "happy", gopts={"pose": "phone"}), tint=DAY, cam=(1.0, 1.06, 0.6, 0.5),
         chips=[("NANI KA NAYA FLAT · RAASTA?", "white", "#111", 0)],
         lines=[("papa", "Papa", "अच्छा, नानी का नया फ़्लैट किधर है? अगली लाल बत्ती पे मैप देख लूँगा, तब तो गाड़ी रुकी होगी।",
                 ["Achha, Nani ka NAYA flat kidhar hai?", "Agli LAAL BATTI pe MAP dekh loonga,", "tab to gaadi RUKI hogi."], "father, thinking aloud, reasonable")]),
    dict(kind="choice", hold=2.8, a=("LAAL BATTI PE MAP", "gaadi to ruki hai"), b=("CO-PILOT SAMBHALE", "Mummy map dekhe, phone DND"),
         lines=[("narr", "", "लाल बत्ती पर गाड़ी रुकी हो, तो फ़ोन देख सकते हैं? या ये काम साथ बैठे को देना चाहिए?",
                 ["LAAL BATTI pe gaadi ruki ho,", "to PHONE dekh sakte hain?", "Ya SAATH baithe ko dena chahiye?"], ASK)]),
    # 11 - at the next red light: why not even here
    dict(kind="story", layers=crossing("red", "12", extra=[("actor", "aurat", 1560, 462, 0.4, "worried", (-1, 0.2), {"move": (-260, 0, 0.0, 1.0), "walk": True})]),
         cam=(1.05, 1.12, 0.6, 0.6), chips=[("LAAL BATTI PE BHI PHONE NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "लाल बत्ती पे भी नहीं, पापा! बत्ती कब हरी हुई, कौन सड़क पार कर रहा, आँख फ़ोन में हो तो कुछ नहीं दिखता।",
                 ["LAAL BATTI pe bhi nahi, Papa!", "Batti kab HARI hui, kaun sadak PAAR kar raha,", "aankh PHONE mein ho to kuch nahi dikhta."], "teenager, firm, from the back seat"),
                ("mummy", "Mummy", "मैप मैं देखूँगी, आप सिर्फ़ सड़क देखिए।", ["MAP main dekhungi,", "aap sirf SADAK dekhiye."], "mother, calm, taking the phone")]),
    # 12 - driving mode on
    dict(kind="story", layers=phone_close("beti", "happy", DND, opts={"pose": "point", "dir": 1}), tint=DAY, cam=(1.04, 1.1, 0.6, 0.5),
         chips=[("DRIVING MODE / DND ON", "white", "#1f4e8c", 0)],
         lines=[("beti", "Gudiya", "और ड्राइविंग मोड ऑन! अब कोई मैसेज करे, तो अपने आप जवाब जाएगा: 'मैं गाड़ी चला रहा हूँ।'",
                 ["Aur DRIVING MODE on!", "Ab koi message kare, to APNE AAP jawaab jaayega:", "'Main GAADI chala raha hoon.'"], "little girl, proud, showing the screen")]),
    # 13 - a real call: pull over safely, hazards on, then talk
    dict(kind="story", layers=[("bg", "street-day"), ("prop", "car", 980, 930, 0.95, {"view": "side", "hazard": True, "lights": False})],
         cam=(1.0, 1.08, 0.5, 0.7), chips=[("ZAROORI CALL? SAFE JAGAH ROKO · HAZARD ON", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -8)],
         lines=[("mummy", "Mummy", "बॉस का फ़ोन फिर आया। बात ज़रूरी है, तो पहले किनारे रोकिए।", ["BOSS ka phone phir aaya.", "Baat ZAROORI hai, to pehle KINAARE rokiye."], "mother, practical"),
                ("papa", "Papa", "सर, मैंने गाड़ी साइड में रोक के कॉल किया है। बताइए।", ["Sir, maine gaadi SIDE mein rok ke", "CALL kiya hai. Bataiye."], "father, calm now"),
                ("driver", "Boss (phone)", "रोक के? शाबाश शर्मा! रिपोर्ट मंडे को, आज परिवार के साथ रहो।", ["Rok ke? SHAABAASH Sharma!", "Report MONDAY ko,", "aaj PARIVAAR ke saath raho."], "boss on the phone, gruff but warm")]),
    # 14 - the next junction: a biker texting gets a challan
    dict(kind="story", layers=[("bg", "d-chauraha"), ("prop", "d-bike", 1180, 960, 0.85, {"flip": True}),
                               ("actor", "dost", 900, 500, 0.5, "sad", (1, 0.2), {"pose": "phone"}),
                               ("actor", "police", 620, 495, 0.51, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("prop", "car", 1650, 760, 0.5, {"view": "three_quarter", "flip": True, "lights": False})],
         cam=(1.04, 1.1, 0.4, 0.55), chips=[("HAATH MEIN PHONE = CHALLAN", RED, "white", 0)],
         lines=[("police", "Traffic Inspector", "चलाते हुए फ़ोन पे मैसेज? ये ख़तरनाक ड्राइविंग है। चालान कटेगा, और लाइसेंस भी जा सकता है।",
                 ["Chalaate hue PHONE pe message?", "Ye KHATARNAAK driving hai.", "CHALLAN katega, aur LICENSE bhi ja sakta hai."], "traffic inspector, firm"),
                ("dost", "Biker", "सर, बस एक मैसेज था...", ["Sir, bas EK message tha..."], "young man, sheepish"),
                ("police", "Traffic Inspector", "वो एक मैसेज किसी की जान ले लेता।", ["Wo EK message", "kisi ki JAAN le leta."], "inspector, quiet, serious")]),
    # 15 - at Nani's gate: Papa's promise (warm close, a laugh)
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "car", 1500, 930, 0.7, {"view": "three_quarter", "lights": False}),
                               ("actor", "papa", 560, 520, 0.56, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 340, 525, 0.55, "happy", (1, 0.2)),
                               ("actor", "beta", 800, 525, 0.55, "happy", (-1, 0.2)),
                               ("actor", "beti", 1000, 590, 0.46, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.04, 1.0, 0.4, 0.55), chips=[("NANI KE GHAR · SAB SALAAMAT", "white", "#111", 0)],
         lines=[("papa", "Papa", "वादा। गाड़ी में फ़ोन अब मेरा नहीं, को-पायलट का।", ["WAADA.", "Gaadi mein phone ab mera nahi,", "CO-PILOT ka."], "father, sincere"),
                ("beta", "Rahul", "और जब मेरा लाइसेंस बनेगा?", ["Aur jab MERA license banega?"], "teenager, teasing"),
                ("papa", "Papa", "तब भी यही नियम!", ["Tab bhi YAHI niyam!"], "father, laughing"),
                ("beti", "Gudiya", "और फ़ोन मिनिस्टर मैं ही रहूँगी!", ["Aur PHONE MINISTER main hi rahungi!"], "little girl, grinning, everyone laughs")]),
    dict(kind="steps", steps_title="GAADI MEIN PHONE: YAAD RAKHO",
         steps=["CHALAATE WAQT PHONE HAATH MEIN NAHI", "LAAL BATTI PE BHI NAHI", "CALL / MAP: SAATH BAITHA SAMBHALE",
                "DRIVING MODE / DND ON", "ZAROORI? SAFE JAGAH ROKO, HAZARD ON", "KOI MESSAGE JAAN SE ZAROORI NAHI", "HAATH MEIN PHONE = CHALLAN"],
         lines=[("narr", "", "गाड़ी चलाते वक़्त फ़ोन हाथ में मत लो, न मैसेज, न कॉल, लाल बत्ती पर भी नहीं। कॉल और मैप साथ बैठे को दो। फ़ोन में ड्राइविंग मोड या डू नॉट डिस्टर्ब चालू रखो। बात ज़रूरी हो, तो सुरक्षित जगह गाड़ी रोको, हैज़र्ड लाइट जलाओ, फिर बात करो। कोई भी मैसेज किसी की जान से ज़रूरी नहीं। और याद रखो, चलाते हुए हाथ में फ़ोन पर चालान भी कटता है।",
                 ["Chalaate waqt PHONE haath mein nahi.", "LAAL BATTI pe bhi nahi.", "Call / map: SAATH baitha sambhale.",
                  "DRIVING MODE / DND on.", "Zaroori? SAFE jagah roko, HAZARD on.", "Koi message JAAN se zaroori nahi.", "Haath mein phone = CHALLAN."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "mummy", 520, 525, 0.55, "happy", (1, 0.2)),
                               ("actor", "papa", 760, 520, 0.56, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1000, 525, 0.55, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1200, 590, 0.46, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKI GAADI KA PHONE MINISTER KAUN?", "white", 84), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में गाड़ी चलाते हुए फ़ोन कौन देखता है? कमेंट में बताओ, और ये वीडियो उन्हें ज़रूर दिखाओ।",
                 ["Aapke ghar mein gaadi chalaate PHONE kaun dekhta hai?", "COMMENT karo, aur ye video unhe zaroor DIKHAO."], None)]),
], seo=dict(
    title="Laal Batti Pe Bas Ek Message... Saamne Dadaji! Gaadi Chalate Phone? 😱📱🚗 | Raat Ki Kahaani",
    description=("संडे की दोपहर, पूरा परिवार नानी के घर जा रहा था। लाल बत्ती पर पापा के बॉस का व्हाट्सऐप आया, "
                 "'बस एक लाइन लिख दूँ'... बत्ती हरी हुई, और पापा लिखते ही रहे। आप क्या करते?\n\n"
                 "✅ गाड़ी में फ़ोन, याद रखो:\n"
                 "1. गाड़ी चलाते वक़्त फ़ोन हाथ में नहीं: न मैसेज, न कॉल\n"
                 "2. लाल बत्ती पर भी नहीं, सड़क से नज़र मत हटाओ\n"
                 "3. कॉल और मैप साथ बैठा व्यक्ति संभाले\n"
                 "4. फ़ोन में ड्राइविंग मोड / Do Not Disturb चालू रखो\n"
                 "5. बात ज़रूरी हो तो सुरक्षित जगह गाड़ी रोको, हैज़र्ड लाइट जलाओ\n"
                 "6. 60 km/h पर 2 सेकंड फ़ोन देखा = 33 मीटर अंधी गाड़ी\n"
                 "7. चलाते हुए हाथ में फ़ोन पर चालान (मोटर वाहन अधिनियम)\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #roadsafety #distracteddriving #2danimation"),
    tags=["texting while driving", "raat ki kahani", "hindi animated story", "phone while driving hindi", "distracted driving",
          "driving mode dnd", "traffic challan", "car safety family", "suspense story hindi", "moral story hindi"]))
