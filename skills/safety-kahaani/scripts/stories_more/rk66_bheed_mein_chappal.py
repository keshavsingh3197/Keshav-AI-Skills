"""RK-66  a temple-fair crowd surges at the gate; Gudiya bends for her chappal (storyboard: storyboards/rk66_bheed_mein_chappal.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice (NDMA guidelines on crowd management at places of mass gathering, police mela advisories): keep children in
# front / up high and hold hands, a card with name + phone number in the child's pocket, fix a meeting point; avoid the
# narrowest point (gates, ramps); never stop or bend down to pick something up in a pushing crowd; do not push against the
# crowd, move diagonally with its flow towards the open edge; keep arms up in front of the chest like a boxer to keep
# breathing room; report to the police help desk; 112.
GATE = ("bg", "f-temple-gate")
NIGHTG = ("bg", "f-temple-night")
DUSK = (255, 140, 80, 0.06)
FEET = 1000


def a(style, x, mood, look, opts=None, s=0.48, feet=FEET):
    return ("actor", style, x, feet - 905 * s, s, mood, look, opts or {})


def back_crowd(push=0.2, seed=3, dim=0.0):
    return ("prop", "f-crowd", 960, 830, 1.0, {"w": 2100, "rows": 3, "push": push, "seed": seed, "dir": 1, "dim": dim})


def front_crowd(push=0.2, seed=8, gap=None):
    o = {"w": 2200, "rows": 1, "push": push, "seed": seed, "dir": 1}
    if gap:
        o["gap"] = gap
    return ("prop", "f-crowd", 960, 1060, 1.5, o)


def shoulders(x, mood_g, mood_p, look=(1, 0.1)):
    """Gudiya up on Papa's shoulders (drawn behind his head)."""
    return [("actor", "beti", x, 400, 0.36, mood_g, look, {"sit": True}), a("papa", x, mood_p, look)]


STORY = dict(slug="rk66_bheed_mein_chappal",
             thumb=dict(scene=6, face=("beti", "shock", 1620, 560, 1.0),
                        text=[("BHEED MEIN GIRI CHAPPAL!", "white", 110), ("JHUKOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: the announcement, and everyone starts to run for the gate
    dict(kind="story", layers=[GATE, back_crowd(0.35),
                               a("papa", 620, "happy", (1, -0.1)),
                               a("mummy", 820, "worried", (1, -0.1)),
                               a("beti", 1000, "shock", (-1, -0.1), {"pose": "point", "dir": 1}, s=0.38),
                               a("beta", 1200, "worried", (-1, -0.1))],
         tint=DUSK, amb="crowd", cam=(1.0, 1.08, 0.5, 0.55), chips=[("NAVRATRI MELA · SHAAM 7:05", "white", "#111", 0)],
         title=[("AARTI SE PEHLE...", "white", 110), ("BHEED BADH RAHI HAI", YEL, 100)],
         lines=[("beti", "Gudiya", "मम्मी, सब लोग अचानक गेट की तरफ़ भाग क्यों रहे हैं?", ["Mummy, sab log achaanak", "GATE ki taraf bhaag kyun rahe hain?"], "little girl, uneasy"),
                ("beta", "Rahul", "अनाउंसमेंट हुआ, आरती शुरू होने वाली है। सब एक ही गेट से घुसना चाहते हैं।",
                 ["ANNOUNCEMENT hua, AARTI shuru hone wali hai.", "Sab EK hi gate se ghusna chahte hain."], "college boy, watching the crowd")]),
    # 2 - Mummy's prep + light beat: the 'parcel'
    dict(kind="story", layers=[("bg", "mela"),
                               a("mummy", 760, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               a("beti", 980, "happy", (-1, 0.1), {"pose": "cheeks"}, s=0.38),
                               a("beta", 1240, "happy", (-1, 0.1), {"pose": "gesture"})],
         tint=DUSK, cam=(1.0, 1.1, 0.5, 0.5), chips=[("JEB MEIN NAAM + PAPA KA NUMBER", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "ये कार्ड जेब में रखो, नाम और पापा का नंबर। बिछड़ गए, तो मिलेंगे इस बड़े झूले के नीचे।",
                 ["Ye CARD jeb mein rakho, naam aur Papa ka NUMBER.", "Bichhad gaye, to milenge", "is BADE JHOOLE ke neeche."], "mother, calm, careful"),
                ("beti", "Gudiya", "मम्मी, मैं कोई पार्सल हूँ क्या, जिस पे पता लिखा हो?", ["Mummy, main koi PARCEL hoon kya,", "jis pe PATA likha ho?"], "little girl, giggling, offended"),
                ("beta", "Rahul", "हाँ, वीआईपी पार्सल! सबसे क़ीमती!", ["Haan, VIP parcel!", "Sabse KEEMTI!"], "college boy, teasing, laughing")]),
    # 3 - Papa wants to push in
    dict(kind="story", layers=[GATE, back_crowd(0.55),
                               a("papa", 1100, "happy", (-1, 0.0), {"pose": "point", "dir": 1}),
                               a("mummy", 880, "worried", (1, 0.0)),
                               a("beti", 720, "worried", (1, 0.0), {}, s=0.38),
                               a("beta", 540, "worried", (1, 0.0), {"pose": "stop"}),
                               front_crowd(0.5, gap=(360, 1300))],
         tint=DUSK, amb="crowd", cam=(1.05, 1.14, 0.5, 0.55), chips=[("GATE KI TARAF DHAKKA-MUKKI", RED, "white", 0)],
         lines=[("papa", "Papa", "चलो, बीच से घुस जाते हैं! आगे पहुँच गए तो आरती पास से दिखेगी!", ["Chalo, BEECH se ghus jaate hain!", "AAGE pahunch gaye to aarti paas se dikhegi!"], "father, excited, waving them on"),
                ("beta", "Rahul", "पापा, गेट पे तो जगह और तंग है...", ["Papa, GATE pe to jagah aur TANG hai..."], "college boy, doubtful")]),
    dict(kind="choice", hold=2.8, a=("BHEED MEIN GHUSO", "aage se aarti dikhegi"), b=("KINAARE RUKO", "bheed kam hone do"),
         lines=[("narr", "", "आप क्या करते? धक्के वाली भीड़ में घुसकर आगे जाते... या किनारे रुककर भीड़ कम होने देते?",
                 ["Aap kya karte?", "Dhakke wali BHEED mein ghuskar aage jaate...", "ya KINAARE rukkar bheed kam hone dete?"], ASK)]),
    # 5 - reveal: the surge from behind, packed at the narrowest point
    dict(kind="story", layers=[GATE, back_crowd(1.0, seed=5),
                               a("papa", 1060, "shock", (1, -0.2), {"pose": "cover"}),
                               a("mummy", 900, "pain", (1, -0.2), {"pose": "clutch"}),
                               a("beti", 760, "shock", (1, -0.2), {"pose": "cheeks"}, s=0.38),
                               a("beta", 600, "shock", (1, -0.2), {"pose": "stop"}),
                               front_crowd(1.0, seed=9, gap=(470, 1150))],
         tint=DUSK, amb="crowd", red=True, shake=(9, None), tilt=(0, -4), cam=(1.08, 1.2, 0.48, 0.55),
         chips=[("PEECHHE SE RELA · GATE SABSE TANG", RED, "white", 0.2)],
         lines=[("mummy", "Mummy", "पीछे से धक्का! हिल भी नहीं पा रही!", ["PEECHHE se dhakka!", "HIL bhi nahi pa rahi!"], "mother, squeezed, panicking"),
                ("beta", "Rahul", "पापा, गेट सबसे तंग जगह है, वहीं सबसे ज़्यादा दबाव! अब पीछे भी नहीं जा सकते!",
                 ["Papa, GATE sabse tang jagah hai,", "wahin sabse zyada DABAAV!", "Ab PEECHHE bhi nahi ja sakte!"], "college boy shouting over the crowd")]),
    # 6 - the chappal
    dict(kind="story", layers=[GATE, back_crowd(0.9, seed=6),
                               a("beti", 800, "shock", (1, 0.6), {"pose": "point", "dir": 1}, s=0.38, feet=1010),
                               a("mummy", 1020, "pain", (-1, 0.1), {"pose": "clutch"}),
                               a("beta", 600, "shock", (1, 0.2), {"pose": "stop"}),
                               front_crowd(0.9, seed=11, gap=(500, 1150)),
                               ("prop", "f-chappal", 900, 960, 0.9, {"rot": 25})],
         tint=DUSK, amb="crowd", shake=(7, None), cam=(1.15, 1.3, 0.45, 0.75), chips=[("CHAPPAL GIR GAYI", RED, "white", 0)],
         lines=[("beti", "Gudiya", "मेरी चप्पल! रुको, उठा लेती हूँ!", ["Meri CHAPPAL!", "Ruko, UTHA leti hoon!"], "little girl, bending down, shrill")]),
    dict(kind="choice", hold=2.6, a=("JHUK KE UTHAO", "bas ek second"), b=("CHAPPAL CHHODO", "jhukna nahi, chalte raho"),
         lines=[("narr", "", "आप क्या करते? धक्के वाली भीड़ में झुककर चप्पल उठाते... या चप्पल छोड़कर चलते रहते?",
                 ["Aap kya karte?", "Bheed mein JHUKKAR chappal uthaate...", "ya chappal CHHODKAR chalte rehte?"], ASK)]),
    # 8 - reveal: Rahul yanks her up, a man behind who bent goes down
    dict(kind="story", layers=[GATE, back_crowd(1.0, seed=7),
                               ("actor", "ajnabi", 1300, 905, 0.42, "pain", (1, 0.2), {"rot": 70}),
                               a("beta", 760, "worried", (1, 0.1), {"pose": "stop"}),
                               a("beti", 900, "sad", (-1, 0.1), {"tear": True}, s=0.38),
                               a("mummy", 1060, "shock", (1, 0.1), {"pose": "cheeks"}),
                               front_crowd(1.0, seed=12, gap=(600, 1400))],
         tint=DUSK, amb="crowd", red=True, shake=(8, None), cam=(1.05, 1.16, 0.55, 0.6), chips=[("JHUKA AADMI GIRA · LOG UPAR", RED, "white", 0.3)],
         fx=[("thud", 0.6, -6)],
         lines=[("beta", "Rahul", "नहीं गुड़िया! भीड़ में झुकी तो लोग ऊपर गिर जाएँगे, फिर उठना नामुमकिन! वो देख, वो अंकल झुके थे!",
                 ["NAHI Gudiya! Bheed mein JHUKI to log UPAR gir jaayenge,", "phir uthna NAAMUMKIN!", "Wo dekh, wo uncle JHUKE the!"], "college boy, shouting, pulling her up"),
                ("mummy", "Mummy", "हे माँ... उठाओ उन्हें! जगह दो!", ["Hey MAA... UTHAO unhe!", "JAGAH do!"], "mother screaming at the crowd")]),
    # 9 - up on Papa's shoulders; breathing room like a boxer
    dict(kind="story", layers=[GATE, back_crowd(0.9, seed=13)] + shoulders(980, "worried", "worried") + [
                               a("beta", 760, "worried", (1, 0.0), {"pose": "cover"}),
                               a("mummy", 1200, "pain", (-1, 0.0), {"pose": "clutch"}),
                               front_crowd(0.9, seed=14, gap=(620, 1350))],
         tint=DUSK, amb="crowd", shake=(6, None), cam=(1.0, 1.1, 0.5, 0.5), chips=[("BACHCHI UPAR · HAATH BOXER JAISE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "गुड़िया, पापा के कंधे पे! मम्मी, हाथ ऐसे, बॉक्सर जैसे, छाती के आगे। साँस की जगह बनी रहेगी।",
                 ["Gudiya, Papa ke KANDHE pe!", "Mummy, haath aise, BOXER jaise, chhati ke aage.", "SAANS ki jagah bani rahegi."], "college boy, fast, in control"),
                ("papa", "Papa", "गेट दिख रहा है! पूरा ज़ोर लगाके सीधा धक्का दें?", ["GATE dikh raha hai!", "Poora zor lagaake SEEDHA dhakka dein?"], "father, straining")]),
    dict(kind="choice", hold=2.6, a=("SEEDHA GATE KI TARAF", "poora zor, dhakka do"), b=("TEDHA, KINAARE KI TARAF", "bheed ke saath, khuli jagah"),
         lines=[("narr", "", "आप क्या करते? पूरा ज़ोर लगाकर सीधे गेट की तरफ़ धक्का देते... या भीड़ के साथ तिरछे, किनारे की तरफ़ निकलते?",
                 ["Aap kya karte?", "Poora zor lagaakar SEEDHE gate ki taraf...", "ya bheed ke saath TIRCHHE, kinaare ki taraf?"], ASK)]),
    # 11 - reveal: diagonal with the waves, out to the open side
    dict(kind="story", layers=[GATE, back_crowd(0.7, seed=15)]
         + [("actor", "beti", 1180, 400, 0.36, "worried", (1, 0.0), {"sit": True, "move": (380, 0, 0, 1.0)}),
            a("papa", 1180, "worried", (1, 0.0), {"move": (380, 0, 0, 1.0), "walk": True}),
            a("beta", 960, "worried", (1, 0.0), {"pose": "cover", "move": (380, 0, 0, 1.0), "walk": True})]
         + [front_crowd(0.7, seed=16, gap=(820, 1700))],
         tint=DUSK, amb="crowd", cam=(1.0, 1.12, 0.7, 0.5), chips=[("BHEED KE SAATH · TIRCHHE · KINAARE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "भीड़ से लड़ो मत, उसके साथ चलो। हर धक्के के साथ एक क़दम तिरछा, किनारे की तरफ़!",
                 ["Bheed se LADO mat, uske SAATH chalo.", "Har dhakke ke saath ek kadam TIRCHHA,", "KINAARE ki taraf!"], "college boy, guiding, steady"),
                ("papa", "Papa", "निकल आए! यहाँ जगह है... पर तुम्हारी मम्मी कहाँ है?", ["NIKAL aaye! Yahan JAGAH hai...", "par tumhari MUMMY kahan hai?"], "father, gasping, then alarmed")]),
    # 12 - the meeting point works
    dict(kind="story", layers=[("bg", "mela"),
                               a("mummy", 1420, "relief", (-1, 0.1), {"pose": "open"}),
                               a("beti", 1180, "relief", (1, 0.1), {"move": (60, 0, 0, 0.6), "walk": True}, s=0.38),
                               a("papa", 900, "relief", (1, 0.1)),
                               a("beta", 680, "relief", (1, 0.1))],
         tint=DUSK, cam=(1.06, 1.0, 0.7, 0.45), chips=[("BADA JHOOLA · MILNE KI JAGAH", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "मम्मी! आप झूले के नीचे!", ["MUMMY! Aap JHOOLE ke neeche!"], "little girl, crying with relief, running"),
                ("mummy", "Mummy", "मैं भी भीड़ के साथ किनारे निकली, और सीधे यहाँ आई, जैसा तय किया था।",
                 ["Main bhi bheed ke saath KINAARE nikli,", "aur seedhe YAHAN aayi,", "jaisa TAY kiya tha."], "mother, hugging her, shaky")]),
    # 13 - police help desk
    dict(kind="story", layers=[("bg", "mela-desk"),
                               a("police", 1040, "worried", (-1, 0.1), {"pose": "open"}, s=0.52, feet=990),
                               a("papa", 1420, "worried", (-1, 0.1), {"pose": "point", "dir": -1}, s=0.52, feet=990),
                               a("beta", 1660, "worried", (-1, 0.1), {}, s=0.52, feet=990)],
         tint=DUSK, cam=(1.0, 1.08, 0.6, 0.5), chips=[("POLICE SAHAYATA KENDRA", "white", "#111", 0)],
         lines=[("papa", "Papa", "इंस्पेक्टर साहब, गेट पे बहुत दबाव है, एक आदमी गिर गया था!", ["Inspector sahab, GATE pe bahut dabaav hai,", "ek aadmi GIR gaya tha!"], "father, urgent"),
                ("police", "Inspector", "टीम भेज रहा हूँ, दूसरा गेट खुलवाते हैं। आपने बच्ची को ऊपर उठाया, कार्ड दिया, मिलने की जगह तय की, सब सही किया।",
                 ["TEAM bhej raha hoon, DOOSRA gate khulwaate hain.", "Bachchi ko UPAR uthaaya, CARD diya,", "milne ki JAGAH tay ki, sab SAHI kiya."], "police inspector, calm, quick")]),
    # 14 - warm close: one chappal for God
    dict(kind="story", layers=[NIGHTG,
                               a("beti", 900, "happy", (1, 0.1), {"pose": "point", "dir": 1}, s=0.4),
                               a("papa", 1150, "happy", (-1, 0.1), {"pose": "open"}),
                               a("mummy", 1380, "happy", (-1, 0.1))],
         tint=NIGHT, cam=(1.1, 1.2, 0.55, 0.5), chips=[("RAAT · BHEED CHHATI", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "एक चप्पल भगवान जी को दान!", ["Ek CHAPPAL Bhagwan ji ko DAAN!"], "little girl, giggling, barefoot"),
                ("papa", "Papa", "और मैं नई दिलाऊँगा, पर अगले मेले में भीड़ से पहले आएँगे, और बीच में कभी नहीं घुसेंगे!",
                 ["Aur main NAYI dilaaunga, par agle mele mein", "BHEED se pehle aayenge,", "aur BEECH mein kabhi nahi ghusenge!"], "father, laughing, relieved")]),
    dict(kind="steps", steps_title="BHEED MEIN: YAAD RAKHO",
         steps=["HAATH PAKDO · BACHCHA KANDHE PE", "JEB MEIN NAAM + PHONE NUMBER", "MILNE KI JAGAH PEHLE TAY KARO",
                "DHAKKE MEIN KABHI JHUKO / RUKO MAT", "BHEED KE SAATH, TIRCHHE, KINAARE", "HAATH BOXER JAISE, CHHATI BACHAO",
                "TANG GATE SE BACHO · POLICE / 112"],
         lines=[("narr", "", "भीड़ में बच्चे का हाथ पकड़ो, उसे आगे या कंधे पर रखो। उसकी जेब में नाम और फ़ोन नंबर का कार्ड रखो, और मिलने की जगह पहले से तय करो। धक्के वाली भीड़ में कभी मत झुको, चप्पल या फ़ोन गिरे तो छोड़ दो। भीड़ से लड़ो मत, उसके साथ तिरछे चलते हुए किनारे की खुली जगह की तरफ़ निकलो। हाथ बॉक्सर की तरह छाती के आगे रखो। सबसे तंग गेट से बचो, और ख़तरा दिखे तो पुलिस हेल्प डेस्क या एक सौ बारह।",
                 ["Bachcha AAGE ya KANDHE pe.", "Jeb mein NAAM, NUMBER.", "MILNE ki jagah tay karo.", "Dhakke mein kabhi JHUKO mat.",
                  "Bheed ke SAATH, TIRCHHE, kinaare.", "Haath BOXER jaise.", "TANG gate se bacho. 112."], None)]),
    dict(kind="outro", layers=[NIGHTG,
                               a("papa", 700, "happy", (1, 0.1), {"pose": "open"}, s=0.42),
                               a("mummy", 900, "happy", (1, 0.1), {}, s=0.42),
                               a("beti", 1080, "happy", (1, 0.1), {}, s=0.34),
                               a("beta", 1260, "happy", (-1, 0.1), {"pose": "stop"}, s=0.42)],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAP CHAPPAL UTHAATE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में मेले जाने से पहले बच्चों की जेब में नंबर रखते हैं? कमेंट में बताओ, और ये वीडियो हर उस परिवार को भेजो जो इस बार मेले जा रहा है।",
                 ["Mele se pehle bachchon ki JEB mein NUMBER rakhte ho?", "COMMENT mein batao, aur ye video har us parivaar ko bhejo", "jo is baar MELE ja raha hai."], None)]),
], seo=dict(
    title="Mele Ki Bheed Mein Gudiya Ki Chappal Giri! Jhukogi Ya Chalte Rahogi? 😱🛕 | Raat Ki Kahaani",
    description=("नवरात्रि का मेला, आरती से पहले अनाउंसमेंट, और पूरी भीड़ एक ही गेट की तरफ़ दौड़ पड़ी। पापा बोले 'बीच से घुस जाते हैं'... "
                 "तभी धक्के में गुड़िया की चप्पल गिर गई और वो झुकने लगी। आप क्या करते?\n\n"
                 "✅ भीड़ में (NDMA भीड़ प्रबंधन सलाह):\n"
                 "1. बच्चे का हाथ पकड़ो, उसे आगे या कंधे पर रखो\n"
                 "2. बच्चे की जेब में नाम और फ़ोन नंबर का कार्ड\n"
                 "3. मिलने की जगह पहले से तय करो\n"
                 "4. धक्के वाली भीड़ में कभी मत झुको या रुको; गिरी चीज़ छोड़ दो\n"
                 "5. भीड़ से लड़ो मत: उसके साथ तिरछे चलकर किनारे की खुली जगह\n"
                 "6. हाथ बॉक्सर की तरह छाती के आगे, साँस की जगह बचाओ\n"
                 "7. सबसे तंग गेट या रास्ते से बचो; पुलिस हेल्प डेस्क / 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #crowdsafety #melasafety #2danimation"),
    tags=["crowd crush safety", "bheed mein bhagdad", "temple fair crowd", "boxer stance crowd", "raat ki kahani",
          "hindi animated story", "child id card mela", "meeting point family", "suspense story hindi", "moral story hindi"]))
