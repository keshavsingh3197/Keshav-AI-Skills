"""RK-73  school bus: a boy runs back in front of the bus for a dropped bottle (storyboard: storyboards/rk73_bus_ke_aage_bottle.md)"""
import stories as S
from stories import YEL, RED, ASK

# School-bus safety as in the CBSE / state school-transport guidelines and road-safety advice: the area all around a
# bus is a blind "danger zone"; never go back for a dropped thing, tell the driver / helper; cross only well in front
# where the driver can see you and after he signals, or wait for the bus to leave; parents wait on the same side.

KIDS = ("beti", "sunny")


def st(style, x, mood, look, opts=None, ground=1050, sc=None):
    """A standing person in the road foreground (feet = y + 905 * scale)."""
    sc = sc or (0.42 if style in KIDS else 0.5)
    return ("actor", style, x, ground - 905 * sc, sc, mood, look, opts or {})


def far(style, x, mood, look, opts=None, ground=880):
    """A child out at the bus (further away, so smaller than the foreground people)."""
    return st(style, x, mood, look, opts, ground=ground, sc=0.25)


BUS = ("prop", "h-schoolbus", 760, 880, 1.4, {"door": True})

BOTTLE = dict(slug="rk73_bus_ke_aage_bottle", thumb=dict(scene=2, face=("sunny", "shock", 1660, 600, 1.0),
                                                          text=[("BUS KE AAGE", "white", 130), ("BOTTLE UTHAOGE?", RED, 140)]),
              scenes=[
    # 1 - hook: the bottle rolls under the front of the bus
    dict(kind="story", layers=[("bg", "h-colony-road"), BUS,
                               ("prop", "bottle", 1520, 870, 0.8, {}),
                               st("sunny", 1120, "shock", (1, 0.3), {"pose": "point", "dir": 1}),
                               st("beti", 1360, "worried", (-1, 0.2)),
                               st("kaka", 420, "happy", (1, 0.2))],
         cam=(1.0, 1.08, 0.6, 0.6), chips=[("DOPAHAR 1:40 · SCHOOL SE WAAPSI", "white", "#111", 0)],
         title=[("DOPAHAR 1:40", "white", 110), ("BUS SE UTRE HI THE...", YEL, 100)],
         lines=[("sunny", "Sunny", "अरे मेरी नई बोतल! हाथ से छूटी और बस के आगे लुढ़क गई!", ["ARRE meri nayi BOTTLE!", "Haath se chhooti aur", "BUS ke aage ludhak gayi!"], "schoolboy, dismayed"),
                ("beti", "Gudiya", "भैया, छोड़ो ना! मम्मी उधर सड़क के उस पार बुला रही हैं।", ["Bhaiya, CHHODO na!", "Mummy sadak ke US PAAR bula rahi hain."], "little girl, tugging his sleeve")]),
    # 2 - the driver's view: he only sees the road far ahead
    dict(kind="story", layers=S.close("driver", "happy", "h-colony-road:blur", {"pose": "wheel"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("DRIVER KI SEAT SE: AAGE KA NEECHE WAALA HISSA NAHI DIKHTA", RED, "white", 0.8)],
         lines=[("driver", "Driver Bhaiya", "रामू, सब उतर गए? दरवाज़ा बंद करो, अगला स्टॉप दूर है।", ["RAAMU, sab utar gaye?", "DARWAAZA band karo,", "agla STOP door hai."], "bus driver, routine, in a hurry"),
                ("kaka", "Ramu Kaka", "हाँ उस्ताद, चलो।", ["Haan USTAAD, chalo."], "old bus helper, casual, not looking")]),
    # 3 - dramatic irony: Sunny right in front of the bumper, below the windscreen
    dict(kind="story", layers=[("bg", "h-colony-road"), BUS,
                               ("prop", "bottle", 1500, 870, 0.8, {}),
                               far("sunny", 1560, "worried", (-1, 0.4), {"move": (-60, 0, 0.0, 0.6), "walk": True}),
                               ("glow", 1330, 470, 220, "#ffffff", 0.25)],
         cam=(1.0, 1.18, 0.72, 0.62), chips=[("BUS KE AAGE: DRIVER KO NAHI DIKHTA", RED, "white", 0.3)],
         lines=[("sunny", "Sunny", "बस एक सेकंड... झुककर उठा लेता हूँ। बस अभी खड़ी तो है।", ["Bas EK second...", "JHUKKAR utha leta hoon.", "Bus abhi KHADI to hai."], "schoolboy, whispering to himself, crouching")]),
    dict(kind="choice", hold=2.8, a=("JHUKKAR BOTTLE UTHAO", "bas ek second, bus khadi hai"), b=("RUKO, HELPER KO BATAO", "bus ke aage kabhi nahi"),
         lines=[("narr", "", "आप क्या करते? बस के आगे झुककर बोतल उठाते... या रुककर हेल्पर को बताते?",
                 ["Aap kya karte?", "Bus ke AAGE jhukkar bottle uthaate...", "ya RUKKAR helper ko batate?"], ASK)]),
    # 5 - reveal 1: the bus rolls; Gudiya and Ramu Kaka scream
    dict(kind="story", layers=[("bg", "h-colony-road"),
                               ("prop", "h-schoolbus", 760, 880, 1.4, {"door": False, "moving": True, "move": (70, 0, 0.0, 0.35)}),
                               far("sunny", 1500, "shock", (-1, 0.4), {"pose": "cover"}),
                               st("beti", 1300, "shock", (1, 0.3), {"pose": "cheeks"}),
                               st("kaka", 380, "shock", (1, 0.2), {"pose": "stop"})],
         shake=(12, 1.2), red=True, cam=(1.0, 1.14, 0.7, 0.6), chips=[("BUS CHAL PADI!", RED, "white", 0.2)],
         fx=[("horn", 0.1), ("brakes", 0.9)],
         lines=[("beti", "Gudiya", "रुको! भैया बस के आगे है!", ["RUKO! Bhaiya bus ke AAGE hai!"], "little girl screaming"),
                ("kaka", "Ramu Kaka", "उस्ताद, रोको! रोको! आगे बच्चा है!", ["Ustaad, ROKO! ROKO!", "Aage BACHCHA hai!"], "old helper banging the bus side, shouting")]),
    # 6 - the driver climbs down, shaking: the danger zone
    dict(kind="story", layers=[("bg", "h-colony-road"), ("prop", "h-schoolbus", 830, 880, 1.4, {"door": True}),
                               st("driver", 1560, "shock", (-1, 0.2), {"pose": "open", "sweat": True}),
                               st("sunny", 1260, "sad", (1, 0.2), {"tear": True}),
                               ("prop", "bottle", 1080, 1040, 0.9, {})],
         cam=(1.2, 1.3, 0.92, 0.4), chips=[("BUS KE CHAARON TARAF 10 KADAM: KHATRE KA GHERA", YEL, "#111", 0.5)],
         lines=[("driver", "Driver Bhaiya", "बेटा, मेरी सीट से बस के आगे के दस कदम तक कुछ नहीं दिखता। मुझे लगा सब उतर गए।", ["Beta, meri SEAT se bus ke aage", "DAS KADAM tak kuch nahi dikhta.", "Mujhe laga SAB utar gaye."], "driver, breathless, shaken"),
                ("driver", "Driver Bhaiya", "बस के चारों तरफ़ दस कदम, ये खतरे का घेरा है। कुछ गिरे, तो कभी वापस मत जाना।", ["Bus ke CHAARON taraf das kadam,", "ye KHATRE ka ghera hai.", "Kuch gire, to kabhi WAAPAS mat jaana."], "driver, firm, kind")]),
    # 7 - light beat: Ramu Kaka fishes out the dinosaur bottle with his stick
    dict(kind="story", layers=[("bg", "h-colony-road"), ("prop", "h-schoolbus", 830, 880, 1.4, {"door": True}),
                               st("kaka", 1180, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("prop", "stick", 1300, 860, 1.1, {}),
                               ("prop", "bottle", 1360, 1000, 0.9, {}),
                               st("sunny", 1560, "sad", (-1, 0.2), {"pose": "clasp"}),
                               st("beti", 1760, "angry", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.75, 0.6), chips=[("BOTTLE MILI · DANDE SE", "white", "#111", 0)],
         lines=[("kaka", "Ramu Kaka", "ये लो तुम्हारी डायनासोर वाली बोतल। हमें बोलते, तो डंडे से निकाल देते।", ["Ye lo tumhari DINOSAUR waali bottle.", "Humein BOLTE, to dande se nikaal dete."], "old helper, gentle, a little teasing"),
                ("sunny", "Sunny", "बोतल खोती तो मम्मी बहुत डाँटतीं...", ["Bottle khoti to MUMMY", "bahut daanttin..."], "schoolboy, sheepish"),
                ("beti", "Gudiya", "बोतल नई मिल जाती है भैया, भैया नया नहीं मिलता!", ["BOTTLE nayi mil jaati hai Bhaiya,", "BHAIYA naya nahi milta!"], "little girl, cross and loving")]),
    # 8 - reverse shot: Mummy on the far side, calling them across
    dict(kind="story", layers=[("bg", "h-market"),
                               st("mummy", 900, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("glow", 900, 300, 300, "#fff2c0", 0.2)],
         cam=(1.0, 1.12, 0.47, 0.45), chips=[("SADAK KE US PAAR: MUMMY", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "सनी! गुड़िया! क्या कर रहे हो वहाँ? जल्दी इधर आओ, धूप है!", ["SUNNY! GUDIYA!", "Kya kar rahe ho wahan?", "JALDI idhar aao, dhoop hai!"], "mother calling across the street, impatient")]),
    # 9 - Sunny starts for the gap behind the bus
    dict(kind="story", layers=[("bg", "h-colony-road"), ("prop", "h-schoolbus", 900, 880, 1.4, {"door": False}),
                               st("sunny", 360, "worried", (1, 0.2), {"move": (-120, 0, 0.0, 0.7), "walk": True}),
                               st("beti", 560, "worried", (-1, 0.2))],
         cam=(1.0, 1.1, 0.25, 0.6), chips=[("BUS KE PEECHE SE...", RED, "white", 0.4)],
         lines=[("sunny", "Sunny", "चल गुड़िया, बस के पीछे से भागकर निकल जाते हैं। बस तो खड़ी है।", ["Chal Gudiya, bus ke PEECHE se", "BHAAGKAR nikal jaate hain.", "Bus to KHADI hai."], "schoolboy, hurried, already moving")]),
    dict(kind="choice", hold=2.6, a=("PEECHE SE BHAAGO", "bus khadi hai, jaldi niklo"), b=("BUS JAANE DO", "phir dono taraf dekhkar cross"),
         lines=[("narr", "", "अब आप क्या करते? खड़ी बस के पीछे से भागकर निकलते... या बस जाने देते, फिर देखकर सड़क पार करते?",
                 ["Ab aap kya karte?", "Khadi bus ke PEECHE se bhaagte...", "ya bus JAANE dete, phir dekhkar cross?"], ASK)]),
    # 11 - reveal 2: a car overtakes the standing bus exactly where Sunny would have stepped out
    dict(kind="story", layers=[("bg", "h-colony-road"),
                               ("prop", "h-schoolbus", 1150, 880, 1.4, {"door": False}),
                               far("sunny", 470, "shock", (1, 0.3), {"pose": "stop"}),
                               ("prop", "car", -300, 1010, 1.3, {"view": "side", "moving": True, "colour": "#c33d3d", "move": (2300, 0, 0.1, 0.7)}),
                               st("kaka", 170, "shock", (1, 0.2), {"pose": "point", "dir": 1})],
         red=True, cam=(1.0, 1.1, 0.3, 0.6), chips=[("PEECHE SE OVERTAKE KARTI GAADI", RED, "white", 0.2)],
         fx=[("horn", 0.3), ("brakes", 0.6)],
         lines=[("kaka", "Ramu Kaka", "रुको! खड़ी बस के पीछे से गाड़ियाँ ओवरटेक करती हैं। वो तुम्हें नहीं देख पातीं, तुम उन्हें नहीं!", ["RUKO! Khadi bus ke peeche se", "gaadiyaan OVERTAKE karti hain.", "Wo tumhe nahi dekh paatin, tum unhe NAHI!"], "old helper shouting, grabbing the boy's bag")]),
    # 12 - Ramu Kaka: how to cross, if you must
    dict(kind="story", layers=S.close("kaka", "worried", "h-colony-road:blur", {"pose": "point", "dir": 1}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("BUS JAANE DO · YA DRIVER KA ISHAARA", YEL, "#111", 0.4)],
         lines=[("kaka", "Ramu Kaka", "सबसे अच्छा, बस को जाने दो, फिर दोनों तरफ़ देखकर पार करो।", ["Sabse achha, bus ko JAANE do,", "phir DONO taraf dekhkar paar karo."], "old helper, patient"),
                ("kaka", "Ramu Kaka", "पार करना ही हो, तो बस से दस कदम आगे, जहाँ ड्राइवर तुम्हें देख सके, और उसके इशारे के बाद।", ["Paar karna hi ho, to bus se DAS kadam aage,", "jahan DRIVER tumhe dekh sake,", "aur uske ISHAARE ke baad."], "old helper, clear")]),
    # 13 - Mummy crosses over herself: the parents' mistake
    dict(kind="story", layers=[("bg", "h-colony-road"),
                               st("mummy", 700, "sad", (1, 0.2), {"pose": "clasp"}),
                               st("sunny", 940, "sad", (-1, 0.2)),
                               st("beti", 1110, "happy", (-1, 0.2)),
                               st("driver", 1400, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.04, 1.12, 0.55, 0.6), chips=[("BUS GAYI · MUMMY ISI TARAF AAYI", "white", "#111", 0)], fx=[("horn", 0.0, -14)],
         lines=[("mummy", "Mummy", "गलती मेरी थी। मैं उस पार खड़ी होकर बुला रही थी, तो ये भागते ही।", ["GALTI meri thi.", "Main US PAAR khadi hokar bula rahi thi,", "to ye BHAAGTE hi."], "mother, guilty, hugging the kids"),
                ("driver", "Driver Bhaiya", "दीदी, बच्चे जिस तरफ़ उतरते हैं, लेने वाले उसी तरफ़ खड़े हों। फिर कोई सड़क पार नहीं भागेगा।", ["Didi, bachche jis taraf UTARTE hain,", "lene waale USI taraf khade hon.", "Phir koi sadak paar nahi BHAAGEGA."], "driver, polite, firm")]),
    # 14 - next morning at the school gate: kids rush a moving bus
    dict(kind="story", layers=[("bg", "h-school-gate"),
                               ("prop", "h-schoolbus", 300, 880, 1.4, {"door": False, "moving": True, "move": (260, 0, 0.0, 0.8)}),
                               st("dost", 1380, "happy", (-1, 0.2), {"move": (-160, 0, 0.0, 0.6), "walk": True}),
                               st("sunny", 1640, "worried", (-1, 0.2), {"pose": "stop"}),
                               st("beti", 1820, "worried", (-1, 0.2))],
         cam=(1.0, 1.08, 0.7, 0.6), chips=[("AGLI SUBAH 7:10 · BUS AA RAHI HAI", "white", "#111", 0)], fx=[("horn", 0.2, -8)],
         lines=[("dost", "Bunty", "बस आ गई! चलो, दौड़ के पहले चढ़ते हैं, खिड़की वाली सीट मेरी!", ["Bus aa gayi! Chalo, DAUD ke pehle chadhte hain,", "KHIDKI waali seat meri!"], "loud schoolboy, running at the bus")]),
    dict(kind="choice", hold=2.4, a=("DAUDKAR CHADHO", "pehle chadho, khidki seat"), b=("LINE MEIN, PEECHE RUKO", "bus poori rukne tak door"),
         lines=[("narr", "", "चलती बस की तरफ़ दौड़ते... या लाइन में पीछे रुककर बस के पूरा रुकने का इंतज़ार करते?",
                 ["Chalti bus ki taraf DAUDTE...", "ya LINE mein peeche rukkar", "bus ke poora RUKNE ka intezaar?"], ASK)]),
    # 16 - reveal 3: Sunny holds Bunty back; the rear wheel swings by
    dict(kind="story", layers=[("bg", "h-school-gate"),
                               ("prop", "h-schoolbus", 560, 880, 1.4, {"door": True}),
                               st("sunny", 1500, "worried", (-1, 0.2), {"pose": "stop"}),
                               st("dost", 1300, "shock", (1, 0.2)),
                               st("beti", 1760, "happy", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.1, 0.65, 0.6), chips=[("PAHIYE KE PAAS NAHI · BUS RUKNE DO", YEL, "#111", 0.3)],
         lines=[("sunny", "Sunny", "बंटी, रुक! मुड़ती बस का पिछला पहिया बहुत अंदर तक आता है। लाइन में खड़े हो, घेरे से बाहर।", ["BUNTY, ruk! Mudti bus ka PICHHLA pahiya", "bahut andar tak aata hai.", "LINE mein khade ho, ghere se BAAHAR."], "schoolboy, firm, holding his friend back"),
                ("dost", "Bunty", "अरे बाप रे... ये तो मेरे पैर के ऊपर से जाता!", ["Arre BAAP re...", "Ye to mere PAIR ke upar se jaata!"], "schoolboy, wide-eyed")]),
    # 17 - payoff: the driver salutes the new "bus captain"
    dict(kind="story", layers=S.close("driver", "happy", "h-school-gate:blur", {"pose": "open"}), cam=(1.06, 1.0, 0.5, 0.45),
         chips=[("SUNNY: BUS CAPTAIN", YEL, "#111", 0)],
         lines=[("driver", "Driver Bhaiya", "शाबाश सनी! आज से तुम इस बस के कैप्टन। सब बच्चे बैठ जाएँ, तभी बस चलेगी।", ["SHAABAASH Sunny!", "Aaj se tum is bus ke CAPTAIN.", "Sab baith jaayein, TABHI bus chalegi."], "driver, proud, smiling"),
                ("beti", "Gudiya", "और कैप्टन की बोतल अब बैग के अंदर रहेगी!", ["Aur CAPTAIN ki bottle", "ab BAG ke andar rahegi!"], "little girl, giggling")]),
    dict(kind="steps", steps_title="SCHOOL BUS: YAAD RAKHO",
         steps=["BUS KE CHAARON TARAF 10 KADAM: KHATRA", "KUCH GIRE? WAAPAS MAT JAO", "DRIVER / HELPER KO BATAO",
                "BEHTAR: BUS JAANE DO, PHIR CROSS", "AAGE SE? DOOR SE, DRIVER KE ISHAARE PE", "PEECHE SE KABHI NAHI",
                "LENE WAALE: USI TARAF KHADE HON", "BUS RUKNE TAK LINE MEIN DOOR"],
         lines=[("narr", "", "स्कूल बस के चारों तरफ़ करीब दस कदम का घेरा खतरे का है, वहाँ ड्राइवर बच्चों को नहीं देख पाता। कुछ गिर जाए तो कभी वापस मत जाओ, ड्राइवर या हेल्पर को बताओ। सबसे अच्छा, बस को जाने दो, फिर दोनों तरफ़ देखकर पार करो। आगे से पार करना हो तो बस से दूर, जहाँ ड्राइवर देख सके, और उसके इशारे के बाद। खड़ी बस के पीछे से कभी नहीं। लेने वाले माता-पिता उसी तरफ़ खड़े हों जहाँ बच्चे उतरते हैं। और बस पूरी रुकने तक लाइन में दूर रहो।",
                 ["Bus ke chaaron taraf 10 KADAM: khatra.", "Kuch gire? WAAPAS mat jao.", "DRIVER / helper ko batao.", "Behtar: bus JAANE do, phir cross.",
                  "Aage se? DOOR se, driver ke ISHAARE pe.", "PEECHE se kabhi nahi.", "Lene waale USI taraf khade hon.", "Bus RUKNE tak line mein door."], None)]),
    dict(kind="outro", layers=[("bg", "h-school-gate"),
                               st("kaka", 420, "happy", (1, 0.2)),
                               st("driver", 640, "happy", (1, 0.2), {"pose": "open"}),
                               st("mummy", 1260, "happy", (-1, 0.2)),
                               st("sunny", 1460, "happy", (-1, 0.2), {"pose": "stop"}),
                               st("beti", 1640, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKA BACHCHA BUS SE JAATA HAI?", "white", 88), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपका बच्चा स्कूल बस से जाता है? ये वीडियो उसे और उसके दोस्तों को ज़रूर दिखाओ, और कमेंट में बताओ।",
                 ["Aapka bachcha SCHOOL BUS se jaata hai?", "Ye video use aur DOSTON ko dikhao, COMMENT karo."], None)]),
], seo=dict(
    title="Bus Ke Aage Gir Gayi Bottle! Jhukkar Uthaoge? 😱🚌 | Raat Ki Kahaani",
    description=("दोपहर 1:40, स्कूल बस से उतरते ही सनी की नई बोतल हाथ से छूटी और बस के आगे लुढ़क गई। "
                 "'बस एक सेकंड, बस तो खड़ी है…' ड्राइवर को आगे का बच्चा नहीं दिखता। आप क्या करते?\n\n"
                 "✅ स्कूल बस सुरक्षा:\n"
                 "1. बस के चारों तरफ़ करीब दस कदम का घेरा खतरे का है; ड्राइवर वहाँ बच्चे नहीं देख पाता\n"
                 "2. कुछ गिर जाए तो कभी वापस मत जाओ; ड्राइवर या हेल्पर को बताओ\n"
                 "3. सबसे अच्छा: बस को जाने दो, फिर दोनों तरफ़ देखकर सड़क पार करो\n"
                 "4. आगे से पार करना हो तो बस से दूर, जहाँ ड्राइवर देख सके, उसके इशारे के बाद\n"
                 "5. खड़ी बस के पीछे से कभी मत निकलो; पीछे से गाड़ियाँ ओवरटेक करती हैं\n"
                 "6. लेने वाले माता-पिता उसी तरफ़ खड़े हों जहाँ बच्चे उतरते हैं\n"
                 "7. बस पूरी रुकने तक लाइन में दूर खड़े रहो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #schoolbussafety #roadsafety #2danimation"),
    tags=["school bus safety", "raat ki kahani", "hindi animated story", "bus danger zone", "school bus accident",
          "kids road safety hindi", "bus stop safety", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = BOTTLE
