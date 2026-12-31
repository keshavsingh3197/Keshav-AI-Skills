"""RK-51  a waterlogged lane hides an open manhole on the walk home from school (storyboard: storyboards/rk51_paani_mein_chhupa_manhole.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# c-lane-flood: houses along the back, muddy flood water from y 640. People stand with feet ~980 and the
# 'c-floodwater' prop (level FLOOD) is listed after them, so the water covers their shins. The open manhole sits at
# (MX, MY): a slow whirlpool is the only sign of it.
FLOOD = 880
MX, MY = 1120, 905
RAINY = dict(rain="all", amb="rain", tint=(30, 40, 60, 0.18))


def water():
    return ("prop", "c-floodwater", 0, FLOOD, 1.0, {})


def swirl(**o):
    return ("prop", "c-manhole", MX, MY, 1.0, o)


MANHOLE = dict(slug="rk51_paani_mein_chhupa_manhole", thumb=dict(scene=4, face=("sunny", "shock", 1660, 600, 1.0),
                                                                text=[("PAANI MEIN KHULA MANHOLE!", "white", 100), ("KOODOGE?", RED, 150)]),
               scenes=[
    # 1 - hook: the lane is a river; Sunny wants the shortcut right through the middle (over the swirl)
    dict(kind="story", layers=[("bg", "c-lane-flood"),
                               ("actor", "mummy", 520, 528, 0.5, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "beti", 330, 624, 0.4, "happy", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("actor", "sunny", 780, 536, 0.49, "happy", (1, 0.1), {"pose": "point", "dir": 1}),
                               water(), swirl(lid=False)],
         cam=(1.0, 1.08, 0.5, 0.55), chips=[("DOPAHAR 2:10 · SCHOOL SE WAAPSI", "white", "#111", 0)], **RAINY,
         title=[("PAANI BHARI GALI...", "white", 110), ("NEECHE KYA HAI?", YEL, 110)], fx=[("thunder", 0.2, -10)],
         lines=[("sunny", "Sunny", "अरे वाह, गली तो नदी बन गई! चलो, बीच से सीधा शॉर्टकट। पानी तो बस घुटने तक है!", ["Arre waah, gali to NADI ban gayi!", "Chalo, BEECH se seedha SHORTCUT.", "Paani to bas GHUTNE tak hai!"], "teenage boy, excited, already stepping out"),
                ("beti", "Gudiya", "छप-छप! मम्मी, चलो ना बीच से!", ["CHHAP-CHHAP!", "Mummy, chalo na BEECH se!"], "little girl, delighted"),
                ("mummy", "Mummy", "रुको। ये बीच वाला रास्ता हमने कभी देखा ही नहीं। पानी के नीचे क्या है, किसे पता?", ["RUKO. Ye beech wala raasta", "humne kabhi DEKHA hi nahi.", "Paani ke NEECHE kya hai, kise pata?"], "mother, wary, holding the girl back")]),
    dict(kind="choice", hold=2.8, a=("BEECH SE SHORTCUT", "paani bas ghutne tak"), b=("JAANA RAASTA, DANDE SE", "kinare se, tatolte hue"),
         lines=[("narr", "", "आप कौन सा रास्ता लेते? बीच से छोटा शॉर्टकट... या जाना-पहचाना रास्ता, डंडे से तटोलते हुए?",
                 ["Aap kaun sa raasta lete?", "BEECH se chhota shortcut...", "ya jaana-pehchaana raasta, DANDE se tatolte hue?"], ASK)]),
    # 3 - Mummy takes a stick and the known edge path; Sunny splashes off on his own
    dict(kind="story", layers=[("bg", "c-lane-flood"),
                               ("actor", "beti", 380, 624, 0.4, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "mummy", 560, 528, 0.5, "worried", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("prop", "stick", 700, 900, 1.3, {}),
                               ("actor", "sunny", 900, 536, 0.49, "happy", (1, 0.1), {"pose": "gesture", "move": (200, 0, 0.3, 1.0), "walk": True}),
                               water(), swirl(lid=False)],
         cam=(1.12, 1.0, 0.4, 0.55), chips=[("HAATH PAKDO · DANDE SE TATOLO", YEL, "#111", 0)], **RAINY,
         lines=[("mummy", "Mummy", "गुड़िया, हाथ कसके पकड़ो। हम रोज़ वाला रास्ता लेंगे, दुकानों के सामने से। और आगे डंडा मारकर देखेंगे।", ["Gudiya, HAATH kaske pakdo.", "Hum ROZ wala raasta lenge, dukaanon ke saamne se.", "Aur aage DANDA maarkar dekhenge."], "mother, calm, probing ahead with a bamboo stick"),
                ("beti", "Gudiya", "डंडा क्यों, मम्मी?", ["DANDA kyun, Mummy?"], "little girl, curious"),
                ("mummy", "Mummy", "पानी के नीचे गड्ढा, नाला, खुला मैनहोल, कुछ भी हो सकता है।", ["Paani ke neeche GADDHA, NAALA,", "khula MANHOLE, kuchh bhi ho sakta hai."], "mother, serious"),
                ("sunny", "Sunny", "आंटी, आप धीरे आओ! मैं बीच से पहले पहुँचकर दिखाता हूँ!", ["Aunty, aap DHEERE aao!", "Main BEECH se pehle pahunch kar dikhata hoon!"], "teenage boy, cocky, splashing away")]),
    # 4 - the stick finds a hidden drain edge; Mummy spots the swirl in Sunny's path
    dict(kind="story", layers=[("bg", "c-lane-flood"),
                               ("actor", "sunny", 980, 536, 0.49, "happy", (1, 0.1), {"back": True, "move": (100, 0, 0.0, 1.0), "walk": True}),
                               water(), swirl(lid=False),
                               ("actor", "beti", 300, 624, 0.4, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "mummy", 480, 528, 0.5, "shock", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("prop", "stick", 640, 1010, 1.3, {})],
         cam=(1.0, 1.18, 0.45, 0.65), chips=[("DANDA NEECHE TAK DOOB GAYA", YEL, "#111", 0.2)], **RAINY,
         lines=[("mummy", "Mummy", "अरे! यहाँ डंडा पूरा डूब गया, नीचे नाला है! सनी, रुको! वहाँ पानी गोल-गोल घूम रहा है!", ["Arre! Yahan DANDA poora doob gaya,", "neeche NAALA hai!", "SUNNY, RUKO! Wahan paani GOL-GOL ghoom raha hai!"], "mother, alarmed, shouting across the water"),
                ("sunny", "Sunny", "अरे आंटी, कुछ नहीं होता, बस दो क़दम और!", ["Arre aunty, KUCHH nahi hota,", "bas DO kadam aur!"], "teenage boy, laughing, not turning back")]),
    # 4 - the swirl swallows him: Sunny drops into the hidden manhole up to his chest
    dict(kind="story", layers=[("bg", "c-lane-flood"),
                               ("actor", "sunny", MX, 560, 0.47, "shock", (-1, 0.1), {"pose": "stop", "move": (0, 250, 0.0, 0.25)}),
                               water(), swirl(),
                               ("actor", "beti", 380, 624, 0.4, "shock", (1, 0.1), {"pose": "cheeks"}),
                               ("actor", "mummy", 580, 528, 0.5, "shock", (1, 0.1), {"pose": "cheeks"})],
         shake=(10, 1.2), red=True, tilt=(0, 5), cam=(1.0, 1.22, 0.58, 0.68), chips=[("KHULA MANHOLE!", RED, "white", 0.3)],
         rain="all", amb="rain", fx=[("splash", 0.3)],
         lines=[("sunny", "Sunny", "आह! बचाओ! पैर नीचे कुछ नहीं! पानी खींच रहा है!", ["AAH! BACHAO!", "Pair neeche KUCHH nahi!", "Paani KHEENCH raha hai!"], "teenage boy screaming, clinging to the rim"),
                ("beti", "Gudiya", "सनी भैया! मम्मी, जल्दी!", ["SUNNY BHAIYA!", "Mummy, JALDI!"], "little girl screaming")]),
    dict(kind="choice", hold=2.6, a=("KOOD KE BACHAO", "paani mein jaao, kheencho"), b=("DOOR SE DUPATTA / RASSI", "khud mat utro · 112"),
         lines=[("narr", "", "आप क्या करते? पानी में कूदकर उसे खींचते... या पक्की जगह से दुपट्टा, रस्सी या डंडा देते?",
                 ["Aap kya karte?", "Paani mein KOODKAR use kheenchte...", "ya PAKKI jagah se dupatta, RASSI ya danda dete?"], ASK)]),
    # 6 - right: from the firm step, a dupatta to hold; the shopkeeper brings rope; Gudiya calls 112
    dict(kind="story", layers=[("bg", "c-lane-flood"),
                               ("actor", "sunny", MX, 800, 0.47, "pain", (-1, 0.1), {"pose": "stop"}),
                               water(), swirl(),
                               ("prop", "c-dupatta-flow", 770, 580, 1.0, {"tx": MX + 90, "ty": 790, "caught": True, "colour": "#f2b134"}),
                               ("actor", "kaka", 400, 540, 0.48, "worried", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("actor", "mummy", 600, 508, 0.5, "worried", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 200, 630, 0.4, "worried", (1, 0.1), {"pose": "phone"})],
         cam=(1.0, 1.12, 0.5, 0.62), chips=[("PAKKI JAGAH SE · DUPATTA DO", YEL, "#111", 0)], **RAINY,
         lines=[("mummy", "Mummy", "गुड़िया, पीछे रहो, पानी में मत आना! सनी, ये दुपट्टा पकड़ो, छोड़ना मत!", ["Gudiya, PEECHHE raho, paani mein mat aana!", "Sunny, ye DUPATTA pakdo,", "CHHODNA mat!"], "mother, bracing on the doorstep, firm"),
                ("kaka", "Dukaandaar", "ये लो रस्सी! मैं भी पीछे से पकड़ता हूँ, खींचो!", ["Ye lo RASSI!", "Main bhi peechhe se PAKADTA hoon, kheencho!"], "old shopkeeper, hurrying out with a rope"),
                ("beti", "Gudiya", "हेलो, एक सौ बारह? शांति नगर, गली चार, स्कूल के पास, एक भैया मैनहोल में गिरे हैं!", ["Hello, 112? SHANTI NAGAR, gali chaar,", "SCHOOL ke paas,", "ek bhaiya MANHOLE mein gire hain!"], "little girl on the phone, crying but clear")]),
    # 7 - reveal: out and safe; jumping in would have put two people in the hole
    dict(kind="story", layers=[("bg", "c-lane-flood"), water(), swirl(),
                               ("prop", "c-warn-stick", MX - 10, MY + 10, 1.0, {}),
                               ("actor", "sunny", 760, 545, 0.47, "sad", (1, 0.1), {"pose": "clutch"}),
                               ("actor", "mummy", 520, 528, 0.5, "relief", (1, 0.1), {"pose": "open"}),
                               ("actor", "kaka", 1450, 540, 0.48, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.1, 1.0, 0.55, 0.55), chips=[("KOODTE, TO DO LOG ANDAR", RED, "white", 0.3)], **RAINY, fx=[("cough", 0.2)],
         lines=[("mummy", "Mummy", "मैं कूदती, तो हम दोनों अंदर होते। गंदे पानी में मैनहोल दिखता ही नहीं, और भँवर नीचे खींचती है।", ["Main KOODTI, to hum DONO andar hote.", "Gande paani mein MANHOLE dikhta hi nahi,", "aur BHANWAR neeche kheenchti hai."], "mother, breathless, shaking"),
                ("kaka", "Dukaandaar", "मैंने बाँस गाड़कर लाल कपड़ा बाँध दिया। अब कोई इधर नहीं आएगा।", ["Maine BAANS gaadkar", "LAAL kapda baandh diya.", "Ab koi idhar nahi aayega."], "old shopkeeper, planting the warning stick")]),
    # 8 - light beat: the manhole kept a souvenir
    dict(kind="story", layers=[("bg", "c-lane-flood"), water(),
                               ("actor", "sunny", 760, 545, 0.47, "sad", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 520, 624, 0.4, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "kaka", 1040, 540, 0.48, "happy", (-1, 0.1), {"pose": "gesture"})],
         cam=(1.0, 1.25, 0.42, 0.5), chips=[("EK JOOTA KAM", "white", "#111", 0)], **RAINY,
         lines=[("sunny", "Sunny", "मेरा जूता! मैनहोल मेरा एक जूता खा गया!", ["Mera JOOTA!", "Manhole mera ek joota KHA gaya!"], "teenage boy, wailing, one shoe on"),
                ("beti", "Gudiya", "जूता गया, सनी भैया बच गए। डील अच्छी है!", ["JOOTA gaya, Sunny bhaiya BACH gaye.", "DEAL achhi hai!"], "little girl, cheeky"),
                ("kaka", "Dukaandaar", "और शॉर्टकट का शौक़ भी उसी में बह गया!", ["Aur SHORTCUT ka shauk bhi", "usi mein BEH gaya!"], "old shopkeeper chuckling, everyone laughs")]),
    # 9 - clinic: a scrape from dirty flood water still needs a doctor
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "sunny", 1480, 290, 0.45, "sad", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1080, 520, 0.56, "worried", (1, 0.1), {"pose": "open"}),
                               ("actor", "mummy", 720, 512, 0.55, "worried", (1, 0.1), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("CLINIC · GHAAV KI SAFAI", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "नाले का पानी गंदा होता है। छोटी खरोंच भी साफ़ पानी से धोकर दिखानी चाहिए। टेटनस का टीका चाहिए या नहीं, मैं देख लेती हूँ।", ["NAALE ka paani ganda hota hai.", "Chhoti KHAROCH bhi saaf paani se dhokar dikhao.", "TETANUS ka teeka chahiye ya nahi, main dekh leti hoon."], "doctor, calm, cleaning the wound"),
                ("doctor", "Doctor", "और बुख़ार या सूजन आए, तो फ़ौरन वापस आना।", ["Aur BUKHAAR ya SOOJAN aaye,", "to fauran WAAPAS aana."], "doctor, kind, firm")]),
    # 10 - next morning: water down, the hole in plain sight; Mummy reports it
    dict(kind="story", layers=[("bg", "c-lane-flood"), ("prop", "c-floodwater", 0, 960, 1.0, {}),
                               ("prop", "c-manhole", MX, MY, 1.4, {"mode": "hole"}),
                               ("prop", "c-warn-stick", MX + 190, MY + 40, 1.0, {}),
                               ("actor", "mummy", 560, 528, 0.5, "worried", (1, 0.1), {"pose": "phone"}),
                               ("actor", "driver", 1560, 536, 0.49, "happy", (-1, 0.1), {"pose": "open", "move": (-120, 0, 0.0, 0.5), "walk": True})],
         cam=(1.0, 1.1, 0.6, 0.6), chips=[("AGLI SUBAH · PAANI UTRA", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "नगर निगम हेल्पलाइन? शांति नगर, गली चार, स्कूल के पास मैनहोल खुला है। फ़ोटो और लोकेशन भेज रही हूँ।", ["Nagar Nigam HELPLINE?", "Shanti Nagar, gali chaar, MANHOLE khula hai.", "PHOTO aur LOCATION bhej rahi hoon."], "mother, on the phone, determined"),
                ("driver", "Nigam Karmchari", "मैडम, ढक्कन आ गया। आज ही लगेगा, और नाले की सफ़ाई भी।", ["Madam, DHAKKAN aa gaya.", "AAJ hi lagega,", "aur NAALE ki safai bhi."], "municipal worker, gruff, carrying a new iron lid")]),
    # 11 - warm close at the school gate
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "teacher", 1200, 540, 0.52, "happy", (-1, 0.1), {"pose": "open"}),
                               ("actor", "beti", 880, 648, 0.4, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "sunny", 620, 545, 0.48, "relief", (1, 0.1)),
                               ("actor", "mummy", 380, 540, 0.5, "happy", (1, 0.1))],
         cam=(1.04, 1.0, 0.5, 0.55), chips=[("SCHOOL GATE · AGLE DIN", "white", "#111", 0)],
         lines=[("teacher", "Teacher", "गुड़िया ने आज पूरी क्लास को सिखाया: बारिश के पानी में अनजान रास्ता नहीं, और कोई गिरे तो खुद मत कूदो।", ["Gudiya ne aaj poori CLASS ko sikhaya:", "baarish ke paani mein ANJAAN raasta nahi,", "koi gire to khud mat KOODO."], "teacher, proud, smiling"),
                ("sunny", "Sunny", "और मैंने सिखाया, शॉर्टकट से लंबा रास्ता कोई नहीं!", ["Aur maine sikhaya:", "SHORTCUT se lamba raasta koi nahi!"], "teenage boy, grinning, a fresh plaster on his knee"),
                ("mummy", "Mummy", "बस, अब ये बात याद रखना, जूते वाले!", ["Bas, ab ye baat YAAD rakhna,", "JOOTE wale!"], "mother, laughing, ruffling his hair")]),
    dict(kind="steps", steps_title="PAANI BHARI SADAK: YAAD RAKHO",
         steps=["SIRF JAANA-PEHCHAANA RAASTA", "RAASTE KE BEECH, KINARE NAALA", "AAGE DANDE SE TATOLO", "BACHCHON KA HAATH KASKE",
                "BEHTE PAANI MEIN NAHI", "BHANWAR = KHULA MANHOLE", "GIRE? KOODO MAT · RASSI / DANDA", "112 · NAGAR NIGAM KO BATAO"],
         lines=[("narr", "", "बारिश में पानी भरी सड़क पर सिर्फ़ वही रास्ता लो जो आप रोज़ देखते हो, उसके बीच वाले हिस्से में, किनारे पर नाले हो सकते हैं। आगे डंडे से तटोलकर चलो, बच्चों का हाथ कसके पकड़ो, और तेज़ बहते पानी में कभी मत उतरो। पानी में भँवर दिखे, तो वहाँ खुला मैनहोल हो सकता है। कोई गिर जाए, तो खुद मत कूदो; पक्की जगह से रस्सी, दुपट्टा या डंडा दो और एक सौ बारह मिलाओ। खुला मैनहोल दिखे, तो वहाँ निशान लगाओ और नगर निगम हेल्पलाइन पर बताओ।",
                 ["Sirf JAANA-PEHCHAANA raasta.", "Raaste ke BEECH, kinare NAALA.", "Aage DANDE se tatolo.", "Bachchon ka HAATH kaske.",
                  "BEHTE paani mein nahi.", "BHANWAR = khula MANHOLE.", "Gire? KOODO mat. Rassi ya danda.", "112. NAGAR NIGAM ko batao."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "mummy", 560, 540, 0.5, "happy", (1, 0.1)),
                               ("actor", "beti", 780, 648, 0.4, "happy", (1, 0.1), {"pose": "stop"}),
                               ("actor", "sunny", 1000, 545, 0.48, "happy", (-1, 0.1), {"pose": "open"}),
                               ("actor", "teacher", 1240, 540, 0.52, "happy", (-1, 0.1))],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("SHORTCUT YA JAANA RAASTA?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपकी गली में कहीं खुला मैनहोल है? कमेंट में बताओ, और ये वीडियो हर स्कूल वाले बच्चे तक पहुँचाओ।",
                 ["Aapki gali mein kahin KHULA MANHOLE hai?", "COMMENT mein batao, aur ye video har SCHOOL wale bachche tak pahunchao."], None)]),
], seo=dict(
    title="Paani Bhari Gali Mein Chhupa Khula Manhole! Koodoge Bachane? 😱🌧️ | Raat Ki Kahaani",
    description=("बारिश के बाद स्कूल से लौटते वक़्त पूरी गली में घुटनों तक पानी। सनी बोला, 'बीच से शॉर्टकट!' "
                 "पर पानी के नीचे एक खुला मैनहोल छुपा था... आप क्या करते?\n\n"
                 "✅ पानी भरी सड़क पर:\n"
                 "1. सिर्फ़ जाना-पहचाना रास्ता लो, उसके बीच वाले हिस्से से (किनारों पर नाले)\n"
                 "2. आगे डंडे से तटोलकर चलो\n"
                 "3. बच्चों का हाथ कसके पकड़ो\n"
                 "4. तेज़ बहते पानी में कभी मत उतरो\n"
                 "5. पानी में भँवर या घूमता पानी = खुला मैनहोल हो सकता है\n"
                 "6. कोई गिरे तो खुद मत कूदो; पक्की जगह से रस्सी, दुपट्टा या डंडा दो, 112 मिलाओ\n"
                 "7. नाले के पानी से लगी चोट: साफ़ पानी से धोओ, डॉक्टर को दिखाओ\n"
                 "8. खुला मैनहोल दिखे तो निशान लगाओ और नगर निगम हेल्पलाइन पर फ़ोटो-लोकेशन के साथ बताओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #monsoonsafety #openmanhole #2danimation"),
    tags=["open manhole safety", "raat ki kahani", "hindi animated story", "waterlogged road", "baarish mein gaddha",
          "nagar nigam helpline", "school walk safety", "do not jump in to rescue", "suspense story hindi", "moral story hindi"]))

STORY = MANHOLE
