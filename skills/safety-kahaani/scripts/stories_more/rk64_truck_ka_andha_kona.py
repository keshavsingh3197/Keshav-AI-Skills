"""RK-64  a scooter on the left of a turning truck: the blind spot (storyboard: storyboards/rk64_truck_ka_andha_kona.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice (MoRTH / state traffic police road-safety guidance): if you cannot see the driver's face in his mirror he cannot
# see you; never ride or overtake on the left of a truck or bus; overtake only from the right, briefly, after a horn;
# give way to a vehicle indicating a turn and stay well behind; keep a safe gap (do not tailgate); pedestrians keep back
# from the kerb corner when a heavy vehicle turns (its rear wheels cut the corner); always wear a helmet.
JN = ("bg", "f-junction")
TOP = ("bg", "road-top")
SC_S, A_S = 0.65, 0.3      # scooter / rider scale at the junction


def rider(x, by, mood, look, opts=None, s=A_S, ss=SC_S, flip=True):
    """Rahul (helmet) sitting on the scooter whose base centre is (x, by)."""
    ax = x + 50 * ss * (1 if flip else -1)
    o = dict({"sit": True, "helmet": True}, **(opts or {}))
    return [("actor", "beta", ax, by - 228 * ss - 560 * s, s, mood, look, o),
            ("prop", "f-scooter", x, by, ss, {"flip": flip, "rider": "#2b3550"})]


def lorry_side(x, by, s=1.4, flip=True, blink=True):
    lay = [("prop", "lorry", x, by, s, {"flip": flip})]
    if blink:  # front-left indicator (the cab corner facing the camera)
        lay.append(("prop", "f-blinker", x - 395 * s if flip else x + 395 * s, by - 135 * s, s, {}))
    return lay


STORY = dict(slug="rk64_truck_ka_andha_kona",
             thumb=dict(scene=4, face=("beta", "shock", 1620, 560, 1.0),
                        text=[("TRUCK MUD RAHA THA!", "white", 120), ("LEFT SE NIKLOGE?", RED, 140)]),
             scenes=[
    # 1 - hook: late for the exam, a lorry with its left indicator blinking
    dict(kind="story", layers=[JN] + lorry_side(1000, 985, s=1.7) + rider(1500, 1035, "worried", (-1, 0.0)),
         cam=(1.0, 1.08, 0.7, 0.62), chips=[("SUBAH 8:42 · EXAM 9 BAJE", "white", "#111", 0)],
         title=[("BAS EK OVERTAKE...", "white", 110), ("LEFT SE?", YEL, 120)],
         lines=[("beta", "Rahul", "नौ बजे पेपर है, और ये ट्रक आगे अटका है! बत्ती हरी होते ही बाएँ से निकल जाऊँगा।",
                 ["Nau baje PAPER hai,", "aur ye TRUCK aage atka hai!", "Batti hari hote hi BAAYEIN se nikal jaaunga."], "college boy on a scooter, impatient, muttering"),
                ("beta", "Rahul", "इंडिकेटर दे रहा है... अरे, अभी कहाँ मुड़ेगा।", ["INDICATOR de raha hai...", "arre, abhi KAHAN mudega."], "college boy, dismissive")]),
    # 2 - overhead: the gap on the left
    dict(kind="story", layers=[TOP,
                               ("prop", "f-lorry-top", 1050, 478, 0.6, {"blink": True}),
                               ("prop", "f-scooter-top", 560, 372, 0.6, {"rot": 0})],
         cam=(1.0, 1.1, 0.45, 0.4), chips=[("LEFT INDICATOR ON", "#ffb020", "#111", 0)], fx=[("horn", 1.2, -10)],
         lines=[("beta", "Rahul", "बाएँ में इतनी जगह है, स्कूटर तो निकल ही जाएगा। चलो!", ["Baayein mein itni JAGAH hai,", "SCOOTER to nikal hi jaayega. CHALO!"], "college boy, revving, confident")]),
    dict(kind="choice", hold=2.8, a=("LEFT SE NIKLO", "jagah hai, exam hai"), b=("PEECHHE RUKO", "indicator = jagah do"),
         lines=[("narr", "", "आप क्या करते? मुड़ते ट्रक के बाएँ से निकलते... या पीछे रुककर उसे मुड़ने देते?",
                 ["Aap kya karte?", "Mudte truck ke BAAYEIN se nikalte...", "ya PEECHHE rukkar mudne dete?"], ASK)]),
    # 4 - reveal from above: the lorry swings left, the whole left flank is a blind zone
    dict(kind="story", layers=[TOP,
                               ("prop", "f-lorry-top", 1050, 478, 0.6, {"blink": True, "rot": (0, -28, 0.4, 3.0), "zones": (0, 1, 0.2, 1.2)}),
                               ("prop", "f-scooter-top", 860, 372, 0.6, {"rot": (0, -10, 0.5, 2.0)})],
         red=True, shake=(8, 1.5), cam=(1.0, 1.18, 0.5, 0.4), chips=[("TRUCK KA ANDHA KONA", RED, "white", 0.4)],
         fx=[("horn", 0.3), ("brakes", 1.0)],
         lines=[("beta", "Rahul", "अरे! ये तो मुड़ रहा है! मैं बीच में दब जाऊँगा!", ["Arre! Ye to MUD raha hai!", "Main BEECH mein dab jaaunga!"], "college boy screaming, braking hard")]),
    # 5 - the skid: down on the road, the driver jumps out
    dict(kind="story", layers=[JN] + lorry_side(900, 985, s=1.7, blink=False) + [
                               ("prop", "f-scooter", 1420, 1000, SC_S, {"flip": True, "fallen": 1.0, "lights": False}),
                               ("actor", "beta", 1680, 1020 - 905 * A_S, A_S, "pain", (-1, 0.2), {"helmet": True, "pose": "clutch"}),
                               ("actor", "driver", 150, 1000 - 905 * 0.32, 0.32, "shock", (1, 0.1), {"pose": "open"})],
         shake=(12, 0.8), cut=True, cam=(1.06, 1.0, 0.6, 0.6), chips=[("SKID · BAAL BAAL BACHA", RED, "white", 0)],
         fx=[("crash", 0.05, -4)],
         lines=[("driver", "Driver", "अरे भाई! तू कहाँ से आया? मुझे तो दिखा ही नहीं!", ["Arre BHAI! Tu kahan se aaya?", "Mujhe to DIKHA hi nahi!"], "truck driver, shaken, shouting"),
                ("beta", "Rahul", "मैं तो बिल्कुल आपकी बगल में था!", ["Main to bilkul aapki BAGAL mein tha!"], "college boy, in pain, angry")]),
    # 6 - the mirror rule
    dict(kind="story", layers=[("bg", "f-junction:blur"),
                               ("prop", "f-mirror", 1000, 520, 1.45, {"face": False}),
                               ("actor", "driver", 380, 1000 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.08, 0.55, 0.45), chips=[("SHEESHE MEIN DRIVER KA CHEHRA?", YEL, "#111", 0)],
         lines=[("driver", "Driver", "बगल में था, इसीलिए नहीं दिखा। देख मेरे शीशे में, तुझे मेरा चेहरा दिख रहा है?",
                 ["BAGAL mein tha, isiliye nahi dikha.", "Dekh mere SHEESHE mein,", "tujhe mera CHEHRA dikh raha hai?"], "truck driver, calmer, explaining"),
                ("beta", "Rahul", "नहीं...", ["Nahi..."], "college boy, quietly"),
                ("driver", "Driver", "तो मैं भी तुझे नहीं देख सकता। सीधा नियम।", ["To main bhi tujhe NAHI dekh sakta.", "SEEDHA niyam."], "truck driver, firm")]),
    # 7 - overhead lesson + light beat
    dict(kind="story", layers=[TOP,
                               ("prop", "f-lorry-top", 1000, 478, 0.6, {"zones": 1.0}),
                               ("prop", "f-scooter-top", 360, 478, 0.6, {}),
                               ("prop", "f-mirror", 1620, 640, 0.6, {"face": True})],
         cam=(1.0, 1.06, 0.5, 0.5), chips=[("PEECHHE · DOOR · SHEESHE MEIN DIKHO", YEL, "#111", 0)],
         lines=[("driver", "Driver", "ट्रक के पीछे रहो, इतनी दूर कि शीशे में दिखो। ओवरटेक सिर्फ़ दाएँ से, हॉर्न देकर, जल्दी।",
                 ["Truck ke PEECHHE raho, itni door ki SHEESHE mein dikho.", "OVERTAKE sirf DAAYEIN se,", "HORN dekar, jaldi."], "truck driver, clear, like a teacher"),
                ("driver", "Driver", "और मुड़ते वक़्त पीछे के पहिये कोना काटते हैं। मेरा ट्रक लंबा है, दिल भी बड़ा है... पर आँखें सिर्फ़ दो हैं!",
                 ["Aur mudte waqt PEECHHE ke pahiye kona kaat-te hain.", "Mera truck LAMBA hai, dil bhi BADA hai...", "par AANKHEIN sirf do hain!"], "truck driver, then chuckling")]),
    # 8 - traffic police: helmet, and the exam
    dict(kind="story", layers=[JN,
                               ("actor", "police", 760, 1000 - 905 * 0.5, 0.5, "relief", (1, 0.1), {"pose": "open"}),
                               ("actor", "beta", 1060, 1010 - 905 * 0.5, 0.5, "sad", (-1, 0.1), {"helmet": True, "pose": "clasp"}),
                               ("actor", "driver", 1320, 1000 - 905 * 0.5, 0.5, "happy", (-1, 0.1))],
         cam=(1.0, 1.1, 0.5, 0.55), chips=[("HELMET NE BACHAYA", "white", "#111", 0)],
         lines=[("police", "Traffic Police", "हेलमेट था, इसलिए बस खरोंच है। आज ड्राइवर ने ब्रेक मार दिया, हर बार नहीं मारेगा।",
                 ["HELMET tha, isliye bas kharonch hai.", "Aaj driver ne BREAK maar diya,", "har baar NAHI maarega."], "traffic policeman, stern but kind"),
                ("beta", "Rahul", "सर, मेरे पेपर का क्या?", ["Sir, mere PAPER ka kya?"], "college boy, sheepish"),
                ("police", "Traffic Police", "पेपर दोबारा आ जाता है, बेटा। ज़िंदगी नहीं।", ["Paper DOBAARA aa jaata hai, beta.", "ZINDAGI nahi."], "traffic policeman, softly")]),
    # 9 - evening: Mummy and Gudiya on the corner of the side lane, a lorry coming to turn in
    dict(kind="story", layers=[JN,
                               ("actor", "mummy", 820, 790 - 905 * 0.36, 0.36, "happy", (1, 0.1)),
                               ("actor", "beti", 920, 790 - 905 * 0.28, 0.28, "happy", (-1, 0.1), {"pose": "point", "dir": -1})]
         + lorry_side(150, 960, s=1.2, flip=False, blink=True)
         + [("actor", "beta", 1500, 1060 - 905 * 0.46, 0.46, "worried", (-1, 0.0), {"pose": "point", "dir": -1})],
         tint=(255, 150, 80, 0.12), cam=(1.0, 1.1, 0.5, 0.55), chips=[("SHAAM 6:30 · SABZI MANDI MOD", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "मम्मी, बिल्कुल कोने पे खड़े हो जाओ, गाड़ी निकलते ही सबसे पहले पार करेंगे!",
                 ["Mummy, bilkul KONE pe khade ho jao,", "gaadi nikalte hi sabse PEHLE paar karenge!"], "little girl, eager"),
                ("mummy", "Mummy", "हाँ, ट्रक तो सीधा जा रहा है।", ["Haan, TRUCK to seedha ja raha hai."], "mother, distracted")]),
    dict(kind="choice", hold=2.6, a=("KONE PE KHADE RAHO", "truck seedha ja raha hai"), b=("PEECHHE HATO", "mudta truck kona kaat-ta hai"),
         lines=[("narr", "", "आप क्या करते? कोने पे खड़े रहते... या मुड़ते ट्रक से पीछे हट जाते?",
                 ["Aap kya karte?", "KONE pe khade rehte...", "ya mudte truck se PEECHHE hat jaate?"], ASK)]),
    # 11 - reveal: the rear wheels ride over the corner where they stood
    dict(kind="story", layers=[JN,
                               ("actor", "mummy", 470, 760 - 905 * 0.36, 0.36, "shock", (1, 0.1), {"move": (-120, -20, 0, 0.6), "walk": True}),
                               ("actor", "beti", 560, 765 - 905 * 0.28, 0.28, "shock", (1, 0.1), {"move": (-120, -20, 0, 0.6), "walk": True}),
                               ("actor", "beta", 600, 760 - 905 * 0.36, 0.36, "worried", (1, 0.1), {"pose": "stop"})]
         + lorry_side(1180, 940, s=1.2, flip=False, blink=True),
         red=True, shake=(8, 1.2), cam=(1.0, 1.14, 0.45, 0.6), chips=[("PEECHHE KA PAHIYA KONE PAR", RED, "white", 0.4)],
         fx=[("horn", 0.2), ("thud", 1.3, -6)],
         lines=[("beta", "Rahul", "पीछे हटो! मुड़ता ट्रक कोना काटता है, उसके पीछे के पहिये फ़ुटपाथ पर चढ़ जाते हैं!",
                 ["PEECHHE hato! Mudta truck KONA kaat-ta hai,", "uske peechhe ke PAHIYE footpath pe chadh jaate hain!"], "college boy shouting, pulling them back"),
                ("mummy", "Mummy", "हे भगवान... पहिया ठीक वहीं से गया जहाँ हम खड़े थे!", ["Hey Bhagwan... pahiya THEEK wahin se gaya", "jahaan hum KHADE the!"], "mother, breathless")]),
    # 12 - Sunday trip: Vicky wants to tailgate the truck and slip past on the left
    dict(kind="story", layers=[("bg", "expressway")] + lorry_side(720, 960, s=1.6, blink=False)
         + [("actor", "dost", 1620 + 50 * 0.65 + 70, 1000 - 228 * 0.65 - 560 * 0.3 - 14, 0.3, "happy", (-1, 0.0), {"sit": True, "helmet": True})]
         + rider(1620, 1000, "worried", (-1, 0.0)),
         cam=(1.0, 1.1, 0.65, 0.6), chips=[("RAVIVAAR · HIGHWAY", "white", "#111", 0)],
         lines=[("dost", "Vicky", "भाई, ट्रक के एकदम पीछे चिपक के चल, हवा नहीं लगती। जगह मिलते ही बाएँ से निकल लेंगे!",
                 ["Bhai, truck ke EKDUM peechhe chipak ke chal,", "HAWA nahi lagti.", "Jagah milte hi BAAYEIN se nikal lenge!"], "loud careless college boy, shouting over wind"),
                ("beta", "Rahul", "बाएँ से? बस करो, मैं वो सबक एक बार सीख चुका हूँ।", ["BAAYEIN se? Bas karo,", "main wo SABAK ek baar seekh chuka hoon."], "college boy, half laughing, firm")]),
    dict(kind="choice", hold=2.6, a=("PEECHHE CHIPKO", "hawa kam, jaldi nikal jayenge"), b=("DOORI RAKHO", "sheeshe mein dikho, daayein se overtake"),
         lines=[("narr", "", "आप क्या करते? ट्रक के पीछे चिपककर चलते... या इतनी दूरी रखते कि उसके शीशे में दिखें?",
                 ["Aap kya karte?", "Truck ke peechhe CHIPAK kar chalte...", "ya itni DOORI ki uske sheeshe mein dikhein?"], ASK)]),
    # 14 - reveal: sudden brakes; the gap saves them
    dict(kind="story", layers=[("bg", "expressway")] + lorry_side(520, 960, s=1.6, blink=False)
         + [("glow", 520 + 424 * 1.6, 960 - 170 * 1.6, 150, "#ff2a2a", 0.7, True)]
         + [("actor", "dost", 1720 + 50 * 0.65 + 70, 1000 - 228 * 0.65 - 560 * 0.3 - 14, 0.3, "shock", (-1, 0.0), {"sit": True, "helmet": True})]
         + rider(1720, 1000, "shock", (-1, 0.0)),
         red=True, shake=(6, 1.0), cam=(1.0, 1.12, 0.7, 0.6), chips=[("TRUCK NE ACHAANAK BREAK MAARA", RED, "white", 0.2)],
         fx=[("brakes", 0.2)],
         lines=[("dost", "Vicky", "अरे! अचानक ब्रेक! हम चिपके होते तो सीधे ट्रक के नीचे!", ["ARRE! Achaanak BREAK!", "Hum chipke hote to seedhe truck ke NEECHE!"], "loud college boy, shocked"),
                ("beta", "Rahul", "इसीलिए दूरी। पीछे से भी ड्राइवर नहीं देख पाता। ओवरटेक करना हो तो दाएँ से, हॉर्न देकर।",
                 ["Isiliye DOORI. Peechhe se bhi driver nahi dekh paata.", "Overtake karna ho to DAAYEIN se,", "HORN dekar."], "college boy, calm, sure")]),
    # 15 - warm close at home
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beti", 760, 920 - 905 * 0.44, 0.44, "happy", (1, 0.1), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 1060, 905 - 905 * 0.6, 0.6, "happy", (-1, 0.1), {"pose": "open"}),
                               ("actor", "mummy", 1320, 905 - 905 * 0.6, 0.6, "happy", (-1, 0.1))],
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.45), chips=[("RAAT · GHAR", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "भैया, मतलब ट्रक के शीशे में ड्राइवर अंकल दिखें...", ["Bhaiya, matlab truck ke SHEESHE mein", "DRIVER uncle dikhein..."], "little girl, thinking hard"),
                ("beta", "Rahul", "तभी वो हमें देख सकते हैं! वरना हम उनके अंधे कोने में हैं।", ["TABHI wo humein dekh sakte hain!", "Warna hum unke ANDHE KONE mein hain."], "college boy, proud of her"),
                ("mummy", "Mummy", "और कल से हेलमेट के साथ दस मिनट पहले निकलना!", ["Aur kal se HELMET ke saath", "DAS minute pehle nikalna!"], "mother, teasing, warm")]),
    dict(kind="steps", steps_title="TRUCK / BUS: YAAD RAKHO",
         steps=["DRIVER NA DIKHE = WO NAHI DEKHTA", "TRUCK / BUS KE LEFT SE KABHI NAHI", "OVERTAKE SIRF DAAYEIN SE, HORN DEKAR",
                "INDICATOR DIKHE? PEECHHE RUKO", "PEECHHE CHIPKO MAT · DOORI RAKHO", "PAIDAL? MUDTE TRUCK KE KONE SE DOOR", "HELMET HAMESHA"],
         lines=[("narr", "", "अगर ट्रक के शीशे में आपको ड्राइवर का चेहरा नहीं दिखता, तो वो भी आपको नहीं देख सकता। ट्रक या बस के बाएँ से कभी मत निकलो। ओवरटेक सिर्फ़ दाएँ से, हॉर्न देकर, जल्दी। इंडिकेटर दिखे तो पीछे रुको और मुड़ने दो। पीछे चिपककर मत चलो, दूरी रखो। पैदल हो तो मुड़ते ट्रक के कोने से दूर रहो, उसके पीछे के पहिये कोना काटते हैं। और हेलमेट हमेशा।",
                 ["Sheeshe mein DRIVER nahi? Wo tumhe NAHI dekhta.", "Truck ke LEFT se kabhi nahi.", "Overtake sirf DAAYEIN se.", "INDICATOR? Peechhe RUKO.",
                  "CHIPKO mat, DOORI rakho.", "Paidal? KONE se door.", "HELMET hamesha."], None)]),
    dict(kind="outro", layers=[JN,
                               ("actor", "driver", 620, 1000 - 905 * 0.4, 0.4, "happy", (1, 0.1), {"pose": "open"}),
                               ("actor", "beta", 880, 1005 - 905 * 0.4, 0.4, "happy", (1, 0.1), {"helmet": True, "pose": "stop"}),
                               ("actor", "beti", 1080, 1010 - 905 * 0.32, 0.32, "happy", (1, 0.1)),
                               ("actor", "police", 1300, 1000 - 905 * 0.4, 0.4, "happy", (-1, 0.1))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAP TRUCK KE LEFT SE NIKALTE HO?", "white", 88), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप कभी ट्रक के बाएँ से निकले हो? सच-सच कमेंट में बताओ, और ये वीडियो हर बाइक-स्कूटर चलाने वाले दोस्त को भेजो।",
                 ["Aap kabhi truck ke BAAYEIN se nikle ho?", "SACH-SACH comment mein batao,", "aur ye video har BIKE-SCOOTER wale dost ko bhejo."], None)]),
], seo=dict(
    title="Truck Mud Raha Tha, Rahul Left Se Nikal Raha Tha! 😱🚛 Andha Kona | Raat Ki Kahaani",
    description=("सुबह 8:42, नौ बजे पेपर, और आगे इंडिकेटर देता ट्रक। राहुल ने सोचा 'बाएँ में जगह है, निकल जाता हूँ'... "
                 "तभी ट्रक बाएँ मुड़ा। ड्राइवर बोला, 'मुझे तो दिखा ही नहीं!' आप क्या करते?\n\n"
                 "✅ ट्रक / बस के पास (सड़क सुरक्षा सलाह):\n"
                 "1. ट्रक के शीशे में ड्राइवर का चेहरा नहीं दिखता? वो भी आपको नहीं देख सकता\n"
                 "2. ट्रक या बस के बाएँ से कभी मत निकलो\n"
                 "3. ओवरटेक सिर्फ़ दाएँ से, हॉर्न देकर, जल्दी; बगल में देर तक मत चलो\n"
                 "4. इंडिकेटर दिखे तो पीछे रुको, मुड़ने दो\n"
                 "5. पीछे चिपककर मत चलो, दूरी रखो\n"
                 "6. पैदल हो तो मुड़ते ट्रक के कोने से दूर; पीछे के पहिये कोना काटते हैं\n"
                 "7. हेलमेट हमेशा\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #roadsafety #truckblindspot #2danimation"),
    tags=["truck blind spot", "andha kona truck", "overtake from left danger", "scooter safety hindi", "raat ki kahani",
          "hindi animated story", "heavy vehicle turning", "helmet safety", "suspense story hindi", "moral story hindi"]))
