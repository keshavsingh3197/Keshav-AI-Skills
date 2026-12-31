"""RK-39  A stray-dog pack in a dark gali chases two boys walking their cycles home at night (storyboard: storyboards/rk39_raat_ki_gali_kutton_ka_jhund.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Safety lines follow MoHFW / NCDC (National Rabies Control Programme) and WHO guidance: do not run, stand still, avoid
# staring, keep an object between you and the dogs, back away slowly, curl up and protect the neck if knocked down;
# after a bite wash the wound with soap and running water for 15 minutes, nothing on the wound (no haldi, chilli, mitti),
# and get anti-rabies vaccine (plus immunoglobulin for deep bites) the same day, completing the course.

GALI = (10, 15, 50, 0.22)


def dogs(k=0.0, angry=True, bark=True, run=False, near=False):
    """The pack: three dogs, further away when k=0, close when near=True."""
    if near:
        return [("prop", "a-dog", 1480, 930, 0.75, {"flip": True, "angry": angry, "colour": "#d9c7a0", "bark": bark, "run": run}),
                ("prop", "a-dog", 1640, 960, 0.9, {"flip": True, "angry": angry, "colour": "#3a3030", "run": run}),
                ("prop", "a-dog", 1310, 1010, 1.1, {"flip": True, "angry": angry, "bark": bark, "run": run})]
    return [("prop", "a-dog", 1180 - 120 * k, 760, 0.55, {"flip": True, "angry": angry, "bark": bark, "run": run}),
            ("prop", "a-dog", 1300 - 120 * k, 730, 0.45, {"flip": True, "angry": angry, "colour": "#3a3030", "run": run}),
            ("prop", "a-dog", 1060 - 120 * k, 720, 0.42, {"flip": True, "angry": angry, "colour": "#d9c7a0", "run": run})]


JHUND = dict(slug="rk39_raat_ki_gali_kutton_ka_jhund",
             thumb=dict(scene=2, face=("sunny", "shock", 1640, 600, 1.0),
                        text=[("RAAT KI GALI, KUTTON KA JHUND!", "white", 100), ("BHAAGOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: the shortcut gali, the light is out, and something growls
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("prop", "a-cycle", 640, 1060, 0.9, {"colour": "#c0392b"}),
                               ("actor", "sunny", 560, 600, 0.6, "worried", (1, 0.2), {"move": (80, 0, 0, 1), "walk": True}),
                               ("prop", "a-cycle", 1100, 1060, 0.9, {}),
                               ("actor", "beta", 1020, 600, 0.6, "worried", (1, 0.2), {"pose": "phone"})],
         tint=GALI, cam=(1.0, 1.08, 0.55, 0.5), chips=[("RAAT 9:40 · TUITION SE WAAPSI", "white", "#111", 0)],
         title=[("RAAT 9:40", "white", 110), ("SHORTCUT WALI GALI...", YEL, 100)],
         lines=[("sunny", "Sunny", "शॉर्टकट वाली गली में बत्ती फिर गुल। गड्ढे दिखते नहीं, साइकिल पैदल ही ले चल।", ["SHORTCUT wali gali mein BATTI phir gul.", "Gaddhe dikhte nahi,", "cycle PAIDAL hi le chal."], "teen boy, uneasy, half joking"),
                ("beta", "Rahul", "श्श्श... सुना? ये घुर्र-घुर्र... आगे अँधेरे में कुछ है।", ["Shhh... SUNA? Ye GHURR-ghurr...", "aage ANDHERE mein kuch hai."], "young man, whispering, stopping dead")]),
    # 2 - the pack steps into the light
    dict(kind="story", layers=[("bg", "a-gali-raat"), *dogs(k=0.5),
                               ("actor", "sunny", 680, 620, 0.6, "shock", (1, 0.2)),
                               ("actor", "beta", 450, 640, 0.6, "worried", (1, 0.2), {"pose": "stop"})],
         tint=GALI, cam=(1.1, 1.3, 0.6, 0.6), chips=[("EK NAHI... CHAAR!", RED, "white", 0.8)],
         lines=[("sunny", "Sunny", "एक, दो, तीन... चार कुत्ते! और सब हमें घूर रहे हैं!", ["Ek, do, teen... CHAAR kutte!", "Aur sab hamein GHOOR rahe hain!"], "teen boy, terrified, voice cracking"),
                ("sunny", "Sunny", "भाग राहुल! साइकिल पे चढ़, तेज़ पैडल मार!", ["BHAAG Rahul!", "Cycle pe chadh, TEZ PEDAL maar!"], "teen boy, panicking, shouting")]),
    dict(kind="choice", hold=2.8, a=("TEZ PEDAL MAARO", "kutton se aage nikal jaao"), b=("RUKO, CYCLE BEECH MEIN", "ped jaise khade raho"),
         lines=[("narr", "", "आप क्या करते? साइकिल पे चढ़कर तेज़ पैडल... या रुककर, साइकिल को अपने और कुत्तों के बीच रखते?",
                 ["Aap kya karte?", "Cycle pe chadhkar TEZ PEDAL...", "ya RUKKAR, cycle ko BEECH mein rakhte?"], ASK)]),
    # 4 - Rahul freezes, side-on, the cycle as a wall
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("actor", "beta", 760, 600, 0.62, "worried", (1, 0.4), {"pose": "clasp"}),
                               ("prop", "a-cycle", 920, 1070, 1.0, {}),
                               *dogs(near=True)],
         tint=GALI, cam=(1.04, 1.14, 0.55, 0.55), chips=[("RUKA · NAZAR NEECHE · CYCLE BEECH MEIN", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं! भागने वाली चीज़ के पीछे कुत्ते ज़रूर दौड़ते हैं। मैं पेड़ बनकर खड़ा रहूँगा।", ["NAHI! BHAAGNE wali cheez ke peeche", "kutte zaroor DAUDTE hain.", "Main PED bankar khada rahunga."], "young man, tense whisper, very still"),
                ("sunny", "Sunny", "तू पागल है! मैं जा रहा हूँ!", ["Tu PAAGAL hai!", "Main JA raha hoon!"], "teen boy, off screen, panicking")]),
    # 5 - reveal: Sunny pedals, the pack gives chase, he crashes in a pothole
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("prop", "a-cycle", 700, 1060, 0.9, {"fallen": True, "colour": "#c0392b"}),
                               ("actor", "sunny", 760, 860, 0.55, "pain", (1, 0.2), {"rot": 70, "still": True}),
                               ("prop", "a-dog", 1150, 1000, 1.15, {"flip": True, "run": True, "bark": True}),
                               ("prop", "a-dog", 1450, 980, 1.0, {"flip": True, "run": True, "colour": "#3a3030"}),
                               ("prop", "a-dog", 380, 990, 1.0, {"run": True, "colour": "#d9c7a0", "bark": True})],
         tint=GALI, red=True, shake=(10, 1.0), cam=(1.0, 1.2, 0.5, 0.7), chips=[("BHAAGA, TO JHUND PEECHE · GADDHA", RED, "white", 0.3)],
         fx=[("crash", 0.3)],
         lines=[("sunny", "Sunny", "आह! गड्ढा! राहुल... ये मुझे घेर रहे हैं!", ["AAH! GADDHA!", "Rahul... ye mujhe GHER rahe hain!"], "teen boy, crying out in pain and fear")]),
    # 6 - Rahul talks him through it: be still, curl up, protect the neck
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("actor", "beta", 1260, 600, 0.6, "worried", (-1, 0.4), {"pose": "stop"}),
                               ("prop", "a-cycle", 1130, 1070, 0.95, {"flip": True}),
                               ("actor", "sunny", 560, 860, 0.55, "shock", (1, 0.2), {"rot": 70, "still": True, "pose": "cover"}),
                               ("prop", "a-dog", 980, 1000, 1.1, {"flip": True, "bark": True}),
                               ("prop", "a-dog", 300, 990, 1.0, {"colour": "#d9c7a0"})],
         tint=GALI, cam=(1.1, 1.42, 0.32, 0.62), chips=[("GIRE HO? GATHRI BANO · GARDAN DHAKO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "सनी, हिलना मत! गठरी बन जा, घुटने अंदर, दोनों हाथों से गर्दन और चेहरा ढक!", ["Sunny, HILNA mat!", "GATHRI ban ja, ghutne andar,", "haathon se GARDAN aur chehra dhak!"], "young man, calm, low and steady"),
                ("beta", "Rahul", "आँख में मत घूर, नज़र नीचे। मैं धीरे-धीरे आ रहा हूँ।", ["AANKH mein mat ghoor, NAZAR neeche.", "Main DHEERE-dheere aa raha hoon."], "young man, soothing, slow")]),
    # 7 - Sunny's hand finds a stone
    dict(kind="story", layers=[("bg", "a-gali-raat:blur"),
                               ("actor", "sunny", 900, 520, 0.8, "angry", (1, 0.2), {"pose": "point", "dir": 1, "sit": True})],
         tint=GALI, cam=(1.0, 1.12, 0.5, 0.45), chips=[("HAATH MEIN PATTHAR", RED, "white", 0)],
         lines=[("sunny", "Sunny", "बस! हाथ में पत्थर आ गया। मारता हूँ इन्हें, और ज़ोर से चिल्लाता हूँ, भाग जाएँगे!", ["BAS! Haath mein PATTHAR aa gaya.", "MAARTA hoon inhe, aur zor se CHILLAATA hoon,", "bhaag jaayenge!"], "teen boy, desperate, furious")]),
    dict(kind="choice", hold=2.6, a=("PATTHAR MAARO, CHILLAAO", "dara ke bhagao"), b=("SHAANT, DHEERE PEECHE HATO", "cycle ko dhaal banao"),
         lines=[("narr", "", "आप क्या करते? पत्थर मारकर, चिल्लाकर डराते... या शांत रहकर, धीरे-धीरे पीछे हटते?",
                 ["Aap kya karte?", "PATTHAR maarkar, chillaakar daraate...", "ya SHAANT rehkar, DHEERE peeche hat-te?"], ASK)]),
    # 9 - reveal: the raised arm sets one off; a nip on the leg. Rahul's cycle wall holds the rest back
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("actor", "sunny", 640, 640, 0.58, "pain", (1, 0.2), {"pose": "clutch", "tear": True}),
                               ("prop", "a-dog", 1010, 1000, 1.15, {"flip": True, "bark": True}),
                               ("prop", "a-cycle", 1260, 1070, 0.95, {"flip": True}),
                               ("actor", "beta", 1440, 600, 0.6, "worried", (-1, 0.4), {"pose": "stop", "move": (-80, 0, 0, 1), "walk": True})],
         tint=GALI, red=True, shake=(8, 0.8), cam=(1.0, 1.14, 0.45, 0.6), chips=[("PATTHAR UTHAAYA · KUTTA JHAPTA", RED, "white", 0.2)],
         lines=[("sunny", "Sunny", "आह! मेरी टाँग! हाथ उठाया और वो झपट पड़ा!", ["AAH! Meri TAANG!", "Haath UTHAAYA aur wo JHAPAT pada!"], "teen boy, crying out in pain"),
                ("beta", "Rahul", "पत्थर गिरा, सनी! मेरे पीछे आ, धीरे। साइकिल हमारे और उनके बीच रहेगी।", ["PATTHAR gira, Sunny! Mere peeche aa, DHEERE.", "CYCLE hamare aur unke BEECH rahegi."], "young man, steady, edging backwards")]),
    # 10 - the guard's whistle and torch; the pack drifts off
    dict(kind="story", layers=[("bg", "a-gali-raat"),
                               ("actor", "kaka", 1400, 600, 0.6, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("prop", "torch", 1220, 700, 1.0, {"aim": -1}),
                               ("actor", "beta", 820, 610, 0.6, "relief", (1, 0.2)),
                               ("actor", "sunny", 560, 640, 0.58, "pain", (1, 0.2), {"pose": "clutch"}),
                               ("prop", "a-dog", 180, 760, 0.5, {"angry": False})],
         tint=GALI, cam=(1.06, 1.0, 0.6, 0.5), chips=[("CHOWKIDAAR KAKA AAYE", "white", "#111", 0)],
         lines=[("kaka", "Chowkidaar Kaka", "शाबाश राहुल, जो भागा नहीं। रात में ये झुंड अपनी गली बचाते हैं। भागो या मारो, तो हमला।", ["SHAABAASH Rahul, jo BHAAGA nahi.", "Raat mein ye JHUND apni gali bachaate hain.", "BHAAGO ya MAARO, to hamla."], "old guard, gruff, kind"),
                ("kaka", "Chowkidaar Kaka", "इस झुंड की शिकायत कल नगर निगम को करेंगे। अब चलो, ज़ख़्म देखो।", ["Is jhund ki SHIKAAYAT kal", "NAGAR NIGAM ko karenge.", "Ab chalo, ZAKHM dekho."], "old guard, practical")]),
    # 11 - home: the haldi-mirchi-mitti advice
    dict(kind="story", layers=[("bg", "kitchen-night"),
                               ("actor", "dadi", 1300, 600, 0.6, "worried", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "sunny", 900, 640, 0.58, "pain", (1, 0.2), {"pose": "clutch", "sit": True}),
                               ("actor", "aurat", 560, 600, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.5), chips=[("GHAR · RAAT 10:05", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "हल्दी और लाल मिर्च भर दो ज़ख़्म में, ज़हर जल जाएगा। फिर कपड़ा कसके बाँधो।", ["HALDI aur LAAL MIRCH bhar do zakhm mein,", "zeher jal jaayega.", "Phir KAPDA kaske baandho."], "grandmother, sure of herself, worried"),
                ("aurat", "Padosan", "हमारे गाँव में तो गीली मिट्टी लगाते थे, सब खींच लेती है।", ["Hamare gaon mein to GEELI MITTI lagaate the,", "sab KHEENCH leti hai."], "neighbour woman, helpful, confident")]),
    dict(kind="choice", hold=2.6, a=("HALDI-MIRCHI-MITTI", "gharelu nuskha"), b=("15 MINUTE SAABUN-PAANI", "phir turant teeka"),
         lines=[("narr", "", "कुत्ते के काटे ज़ख़्म पर आप क्या करते? हल्दी, मिर्च, मिट्टी... या साबुन और बहते पानी से पंद्रह मिनट, फिर टीका?",
                 ["Kutte ke kaate zakhm par aap kya karte?", "HALDI, MIRCH, MITTI...", "ya SAABUN-PAANI pandrah minute, phir TEEKA?"], ASK)]),
    # 13 - the right way: soap and running water, fifteen minutes on the clock
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "sunny", 760, 620, 0.58, "pain", (1, 0.2), {"sit": True}),
                               ("prop", "balti", 980, 960, 1.0, {"splash": True}),
                               ("actor", "beta", 1200, 600, 0.6, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.04, 1.14, 0.55, 0.5), chips=[("SAABUN + BEHTA PAANI · 15 MINUTE", YEL, "#111", 0)], fx=[("splash", 0.5)],
         lines=[("beta", "Rahul", "दादी, हल्दी-मिर्च से वायरस नहीं मरता, ज़ख़्म जलेगा और सड़ेगा। नल के बहते पानी और साबुन से, पूरे पंद्रह मिनट।", ["Dadi, HALDI-MIRCH se virus nahi marta,", "zakhm JALEGA aur sadega.", "BEHTE paani aur SAABUN se, poore PANDRAH minute."], "young man, gentle but firm"),
                ("beta", "Rahul", "और पट्टी कसके नहीं बाँधनी। धोकर सीधे अस्पताल, आज ही टीका।", ["Aur patti KASKE nahi baandhni.", "Dhokar seedhe HOSPITAL, aaj hi TEEKA."], "young man, clear")]),
    # 14 - light beat: the longest fifteen minutes
    dict(kind="story", layers=[("bg", "bathroom"),
                               ("actor", "sunny", 760, 620, 0.58, "sad", (1, 0.2), {"sit": True}),
                               ("prop", "balti", 980, 960, 1.0, {"splash": True}),
                               ("actor", "mummy", 1240, 600, 0.6, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.2, 1.3, 0.62, 0.42), chips=[("TIMER: 3 MINUTE", "white", "#111", 0)],
         lines=[("sunny", "Sunny", "मम्मी, कितने मिनट हुए? पंद्रह हो गए ना?", ["Mummy, kitne MINUTE hue?", "PANDRAH ho gaye na?"], "teen boy, whining"),
                ("mummy", "Mummy", "तीन।", ["TEEN."], "mother, deadpan"),
                ("sunny", "Sunny", "सिर्फ़ तीन?! ये पंद्रह मिनट तो ट्यूशन से भी लंबे हैं!", ["Sirf TEEN?!", "Ye pandrah minute to TUITION se bhi lambe hain!"], "teen boy, outraged, comic")]),
    # 15 - hospital: anti-rabies vaccine, and immunoglobulin for a deep bite
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1100, 600, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 720, 640, 0.58, "sad", (1, 0.2), {"sit": True}),
                               ("actor", "papa", 400, 610, 0.62, "worried", (1, 0.2))],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("ANTI-RABIES TEEKA · AAJ HI", "white", "#2e7d32", 0)],
         lines=[("doctor", "Dr. Mehta", "बहुत अच्छा, पंद्रह मिनट धोकर आए। खून निकला है, तो आज पहला एंटी-रेबीज़ टीका, और ज़ख़्म में इम्यूनोग्लोबुलिन भी।", ["Bahut ACCHA, pandrah minute DHOKAR aaye.", "Khoon nikla hai, to aaj pehla ANTI-RABIES teeka,", "aur zakhm mein IMMUNOGLOBULIN bhi."], "doctor, calm, kind"),
                ("doctor", "Dr. Mehta", "बाक़ी टीके कार्ड पर लिखी तारीख़ों पर। कोर्स बीच में मत छोड़ना। रेबीज़ के लक्षण आ गए तो इलाज नहीं, पर टीका समय पे, तो पूरा बचाव।", ["Baaki teeke card ki TAAREEKHON pe. Course mat CHHODNA.", "Rabies ke LAKSHAN aaye to ilaaj nahi,", "par teeka SAMAY pe, to poora BACHAAV."], "doctor, serious")]),
    # 16 - close: a promise on the main road
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "papa", 600, 610, 0.62, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 900, 620, 0.6, "happy", (-1, 0.2)),
                               ("prop", "a-cycle", 1260, 1060, 0.9, {"flip": True}),
                               ("actor", "beta", 1180, 610, 0.6, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.5), chips=[("AGLI SUBAH · MAIN ROAD", "white", "#111", 0)],
         lines=[("papa", "Papa", "आज से ट्यूशन के बाद मेन रोड से, चाहे पाँच मिनट ज़्यादा लगें।", ["Aaj se tuition ke baad MAIN ROAD se,", "chahe PAANCH minute zyada lagein."], "father, warm, firm"),
                ("sunny", "Sunny", "और कुत्ते दिखें तो पैडल नहीं, पेड़! है ना राहुल?", ["Aur kutte dikhein to PEDAL nahi, PED!", "Hai na Rahul?"], "teen boy, sheepish grin"),
                ("beta", "Rahul", "बिल्कुल। और पत्थर भी नहीं, स्टार बल्लेबाज़!", ["Bilkul. Aur PATTHAR bhi nahi,", "STAR ballebaaz!"], "young man, teasing, both laugh")]),
    dict(kind="steps", steps_title="KUTTON KA JHUND: YAAD RAKHO",
         steps=["BHAAGO MAT · TEZ PEDAL NAHI", "RUKO, PED JAISE KHADE RAHO", "AANKH MEIN MAT GHOORO", "CYCLE/BAG BEECH MEIN, DHEERE HATO",
                "PATTHAR NAHI · HADBADAO MAT", "GIRE? GATHRI BANO, GARDAN DHAKO", "KAATA? 15 MIN SAABUN + BEHTA PAANI", "HALDI-MIRCHI NAHI · AAJ HI TEEKA"],
         lines=[("narr", "", "कुत्तों का झुंड पीछे पड़े तो भागो मत, तेज़ पैडल मत मारो। रुको, पेड़ की तरह खड़े रहो, आँख में मत घूरो। साइकिल या बैग को अपने और कुत्तों के बीच रखो, और धीरे-धीरे पीछे हटो। पत्थर मत उठाओ, हड़बड़ाओ मत। गिर जाओ तो गठरी बनो, हाथों से गर्दन और चेहरा ढको। काट ले तो साबुन और बहते पानी से पंद्रह मिनट धोओ। हल्दी, मिर्च, मिट्टी कुछ नहीं। उसी दिन एंटी-रेबीज़ टीका, और कोर्स पूरा।",
                 ["BHAAGO mat, tez PEDAL nahi.", "RUKO, PED jaise khade raho.", "AANKH mein mat ghooro.", "CYCLE beech mein, DHEERE hato.",
                  "PATTHAR nahi, hadbadao MAT.", "Gire? GATHRI bano, gardan DHAKO.", "Kaata? 15 minute SAABUN-PAANI.", "Haldi-mirchi NAHI. Aaj hi TEEKA."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("actor", "kaka", 420, 610, 0.58, "happy", (1, 0.2)),
                               ("actor", "papa", 660, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 900, 620, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1140, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "dadi", 1380, 610, 0.58, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("PEDAL YA PED?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपकी गली में भी रात को कुत्तों का झुंड होता है? कमेंट में बताओ, और ये वीडियो हर साइकिल वाले बच्चे को दिखाओ।",
                 ["Aapki gali mein bhi raat ko JHUND hota hai?", "COMMENT mein batao, aur ye video", "har CYCLE wale bachche ko dikhao."], None)]),
], seo=dict(
    title="Raat Ki Gali Mein Kutton Ka Jhund! Tez Pedal Maaroge Ya Ruk Jaoge? 😱🐕 | Raat Ki Kahaani",
    description=("रात 9:40, ट्यूशन से लौटते राहुल और सनी शॉर्टकट वाली अँधेरी गली में। आगे से चार कुत्तों का झुंड घूरता हुआ आया। "
                 "सनी चिल्लाया 'भाग! तेज़ पैडल मार!' आप क्या करते?\n\n"
                 "✅ कुत्तों का झुंड पीछे पड़े तो:\n"
                 "1. भागो मत, तेज़ पैडल मत मारो\n"
                 "2. रुको, पेड़ की तरह शांत खड़े रहो\n"
                 "3. आँख में मत घूरो, नज़र नीचे\n"
                 "4. साइकिल या बैग अपने और कुत्तों के बीच, धीरे-धीरे पीछे हटो\n"
                 "5. पत्थर मत उठाओ, हड़बड़ाओ मत\n"
                 "6. गिर जाओ तो गठरी बनो, गर्दन और चेहरा ढको\n"
                 "7. काटे तो साबुन और बहते पानी से 15 मिनट धोओ\n"
                 "8. हल्दी, मिर्च, मिट्टी नहीं; उसी दिन एंटी-रेबीज़ टीका, कोर्स पूरा\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #straydogs #dogsafety #2danimation"),
    tags=["stray dog attack", "raat ki kahani", "hindi animated story", "kutton ka jhund", "dog chase cycle",
          "wound washing 15 minutes", "teenager story hindi", "suspense story hindi", "moral story hindi", "family story hindi"]))

STORY = JHUND
