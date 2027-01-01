"""RK-48  a toddler pulls the tablecloth and hot tea pours on her arm; Dadi reaches for ice and butter (storyboard: storyboards/rk48_garam_chai_mez_posh.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# flat-day: floor from y 760, sofa x 180-980 (seat ~700). The tea table ('c-tea-table', x 980, base 1000) has its
# lace corner hanging at the left edge, at toddler height. Pari is the toddler: style beti at scale 0.32.
TABLE = ("prop", "c-tea-table", 1000, 1000, 1.0, {})


def table(**o):
    return ("prop", "c-tea-table", 1000, 1000, 1.0, o)


def pari(x, y, mood, **o):
    return ("actor", "beti", x, y, 0.32, mood, (1, 0.1), o)


# kitchen: the sink ('c-sink', x 480, base 1000) has its tap stream at x ~446, y 510-660; Pari stands on a stool so her
# arm (pose point, dir -1) is under it.
SINK = [("prop", "c-sink", 480, 1000, 1.0, {}), ("prop", "stool", 560, 1000, 1.2, {"colour": "#e0662f"})]
PARI_TAP = ("actor", "beti", 560, 548, 0.32, "pain", (-1, 0.2), {"pose": "point", "dir": -1})

CHAI = dict(slug="rk48_garam_chai_mez_posh", thumb=dict(scene=2, face=("dadi", "shock", 1660, 600, 1.0),
                                                       text=[("GARAM CHAI GIRI!", "white", 120), ("BARF LAGAOGE?", RED, 140)]),
            scenes=[
    # 1 - hook: hot tea on a new tablecloth whose corner hangs right at Pari's height
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beta", 330, 350, 0.5, "happy", (1, 0.2), {"sit": True, "pose": "phone"}),
                               ("actor", "dadi", 1130, 470, 0.55, "happy", (-1, 0.2), {"pose": "gesture"}),
                               table(ext=0.0),
                               pari(600, 720, "happy", pose="point", dir=1, move=(40, 0, 0.2, 0.9), walk=True)],
         cam=(1.0, 1.08, 0.5, 0.55), chips=[("SHAAM 5:15 · CHAI TIME", "white", "#111", 0)],
         title=[("GARAM CHAI...", "white", 110), ("LATAKTA MEZ-POSH", YEL, 100)],
         lines=[("dadi", "Dadi", "पारी, दूर रहना, चाय बहुत गरम है! देखो, नया मेज़पोश, कितना सुंदर लटक रहा है।", ["PARI, door rehna, chai bahut GARAM hai!", "Dekho, naya MEZ-POSH,", "kitna sundar LATAK raha hai."], "grandmother, proud, pouring tea"),
                ("beti", "Pari", "दादी... चाय! मैं भी!", ["Dadi... CHAI! Main bhi!"], "two-year-old girl, babbling, toddling closer"),
                ("beta", "Rahul", "हम्म, सुंदर है दादी...", ["Hmm, SUNDAR hai Dadi..."], "teenager, distracted, eyes on his phone")]),
    # 2 - she tugs the corner: the cup tips onto her arm
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 1130, 470, 0.55, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               table(ext=(0.2, 1.0), spill=True),
                               pari(640, 720, "pain", pose="cheeks", tear=True)],
         shake=(8, 1.0), red=True, cam=(1.0, 1.25, 0.36, 0.62), chips=[("GARAM CHAI BAANH PE!", RED, "white", 0.3)],
         fx=[("glass", 0.5)],
         lines=[("beti", "Pari", "आआआ! दादी! जल गया!", ["AAAAA! DADI! JAL gaya!"], "toddler screaming and crying"),
                ("mummy", "Mummy", "पारी! क्या हुआ? हे भगवान, चाय गिर गई!", ["PARI! Kya hua?", "Hey Bhagwan, CHAI gir gayi!"], "mother running in from the kitchen, terrified")]),
    # 3 - Dadi's remedy: ice and butter
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 1260, 470, 0.55, "worried", (-1, 0.2), {"pose": "open"}),
                               ("prop", "c-ice-butter", 1100, 640, 0.9, {}),
                               ("actor", "mummy", 760, 470, 0.55, "shock", (1, 0.2), {"pose": "clasp"}),
                               pari(560, 720, "pain", pose="clutch", tear=True)],
         cam=(1.14, 1.0, 0.62, 0.45), chips=[("DADI KA NUSKHA", YEL, "#111", 0)],
         lines=[("dadi", "Dadi", "जल्दी, बर्फ़ रगड़ो! और ऊपर से मक्खन, जलन तुरंत ठंडी!", ["JALDI, BARF ragdo!", "Aur upar se MAKKHAN,", "jalan TURANT thandi!"], "grandmother, frantic, holding out a bowl"),
                ("mummy", "Mummy", "बर्फ़? पर... पता नहीं, कुछ तो सुना था...", ["BARF? Par...", "pata nahi, kuchh to SUNA tha..."], "mother, panicking, unsure")]),
    dict(kind="choice", hold=2.8, a=("BARF + MAKKHAN", "turant thandak"), b=("NAL KA PAANI 20 MIN", "halka behta, saada paani"),
         lines=[("narr", "", "आप क्या करते? जली बाँह पर बर्फ़ और मक्खन... या नल का बहता पानी, पूरे बीस मिनट?",
                 ["Aap kya karte?", "Jali baanh pe BARF aur MAKKHAN...", "ya nal ka BEHTA paani, poore BEES minute?"], ASK)]),
    # 5 - the right move: arm under gently running tap water, a timer for 20 minutes
    dict(kind="story", layers=[("bg", "kitchen"), *SINK, PARI_TAP,
                               ("actor", "mummy", 790, 512, 0.55, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1180, 520, 0.54, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.1, 0.4, 0.55), chips=[("NAL KA BEHTA PAANI · 20 MINUTE", YEL, "#111", 0)], fx=[("splash", 0.2, -14)],
         lines=[("mummy", "Mummy", "नल के नीचे, हल्का बहता सादा पानी। पूरे बीस मिनट, बेटा।", ["NAL ke neeche, halka BEHTA saada paani.", "Poore BEES minute, beta."], "mother, calm now, holding the arm gently"),
                ("beta", "Rahul", "बीस मिनट का टाइमर लगा दिया। पारी, बस थोड़ी देर, बहादुर बच्ची!", ["BEES minute ka TIMER laga diya.", "Pari, bas thodi der, BAHAADUR bachchi!"], "teenager, phone down at last, soothing")]),
    # 6 - reveal: what ice and butter would have done
    dict(kind="story", layers=[("bg", "kitchen"), *SINK, PARI_TAP,
                               ("actor", "mummy", 790, 512, 0.55, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "dadi", 1300, 520, 0.55, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("prop", "c-ice-butter", 1500, 640, 0.9, {})],
         cam=(1.0, 1.15, 0.72, 0.5), chips=[("BARF · MAKKHAN = AUR NUKSAAN", RED, "white", 0.3)],
         lines=[("mummy", "Mummy", "माँ जी, बर्फ़ से जली चमड़ी और ख़राब होती है। और मक्खन गर्मी को अंदर बंद कर देता है, इन्फ़ेक्शन अलग।", ["Maa ji, BARF se jali chamdi aur KHARAAB hoti hai.", "MAKKHAN garmi ko ANDAR band kar deta hai,", "INFECTION alag."], "mother, gentle but firm"),
                ("dadi", "Dadi", "हाय राम... हम तो यही करते आए। अच्छा हुआ तूने रोक लिया।", ["Haay Raam... hum to YAHI karte aaye.", "ACHHA hua tune rok liya."], "grandmother, guilty, softly")]),
    # 7 - the bangle comes off before the swelling; light beat on old remedies
    dict(kind="story", layers=[("bg", "kitchen"), *SINK, PARI_TAP,
                               ("actor", "mummy", 760, 512, 0.55, "worried", (-1, 0.3), {"pose": "clasp"}),
                               ("actor", "dadi", 1040, 520, 0.55, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "beta", 1320, 520, 0.54, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.12, 1.0, 0.5, 0.5), chips=[("KANGAN ABHI UTAARO", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "ये चाँदी का कंगन अभी उतारती हूँ, सूजन आई तो फँस जाएगा। पर कपड़ा चिपका हो, तो खींचना नहीं।", ["Ye chaandi ka KANGAN abhi utaarti hoon,", "SOOJAN aayi to phans jaayega.", "Par kapda CHIPKA ho, to kheenchna nahi."], "mother, careful, slipping off the bangle"),
                ("dadi", "Dadi", "हमारे ज़माने में तो टूथपेस्ट, आलू, घी, सब लगा देते थे!", ["Hamare ZAMAANE mein to", "TOOTHPASTE, aaloo, GHEE, sab laga dete the!"], "grandmother, half laughing"),
                ("beta", "Rahul", "दादी, आपके ज़माने में गूगल भी नहीं था!", ["Dadi, aapke zamaane mein", "GOOGLE bhi nahi tha!"], "teenager, teasing"),
                ("dadi", "Dadi", "और तुम्हारे ज़माने में चाय भी फ़ोन देखते-देखते पीते हो!", ["Aur tumhaare zamaane mein CHAI bhi", "PHONE dekhte-dekhte peete ho!"], "grandmother, quick comeback, everyone laughs")]),
    # 8 - after 20 minutes: keep her warm; Dadi brings cotton wool and a tight bandage
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 900, 350, 0.5, "worried", (1, 0.2), {"sit": True, "pose": "clasp"}),
                               ("actor", "beti", 640, 450, 0.32, "sad", (1, 0.2), {"sit": True}),
                               ("actor", "dadi", 1360, 470, 0.55, "worried", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.08, 0.5, 0.45), chips=[("20 MINUTE BAAD", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "बीस मिनट हो गए। ठंड लग रही है? चलो, बाक़ी शरीर पर शॉल, बाँह खुली।", ["BEES minute ho gaye. THAND lag rahi hai?", "Chalo, baaki shareer pe SHAWL, baanh khuli."], "mother, tender, wrapping the toddler"),
                ("dadi", "Dadi", "अब ढेर सारी रूई रखकर पट्टी कसके बाँध दो, धूल न लगे।", ["Ab dher saari RUI rakhkar", "PATTI kaske baandh do, dhool na lage."], "grandmother, eager to help, holding cotton wool")]),
    dict(kind="choice", hold=2.6, a=("RUI + KASI PATTI", "dhool na lage"), b=("CLING FILM, DHEELI", "ya saaf kapda, halka sa"),
         lines=[("narr", "", "जली जगह को कैसे ढकते? रूई और कसी पट्टी से... या क्लिंग फ़िल्म या साफ़ कपड़े से, ढीला?",
                 ["Jali jagah ko kaise dhakte?", "RUI aur kasi PATTI se...", "ya CLING FILM ya saaf kapde se, DHEELA?"], ASK)]),
    # 10 - reveal: cotton fibres stick in the burn; cling film laid on loosely
    dict(kind="story", layers=[("bg", "kitchen"),
                               ("prop", "c-clingfilm", 1300, 560, 1.0, {}),
                               ("actor", "beta", 980, 520, 0.54, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "mummy", 620, 512, 0.55, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 380, 711, 0.32, "sad", (1, 0.2))],
         cam=(1.0, 1.1, 0.6, 0.5), chips=[("RUI CHIPAKTI HAI · FILM HALKE SE", YEL, "#111", 0.3)],
         lines=[("beta", "Rahul", "दादी, रूई के रेशे घाव में चिपक जाते हैं, और कसी पट्टी सूजन में दबाती है।", ["Dadi, RUI ke reshe ghaav mein chipak jaate hain,", "aur KASI patti soojan mein dabaati hai."], "teenager, explaining gently"),
                ("mummy", "Mummy", "क्लिंग फ़िल्म बस ऊपर से हल्का सा रखो, बाँह पर लपेटना नहीं। अब डॉक्टर के पास।", ["CLING FILM bas upar se halka sa rakho,", "baanh pe LAPETNA nahi.", "Ab DOCTOR ke paas."], "mother, decisive, picking up her keys")]),
    # 11 - doctor: children's burns always get checked; no medicine without advice
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1480, 384, 0.32, "relief", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1100, 520, 0.56, "happy", (1, 0.1), {"pose": "open"}),
                               ("actor", "mummy", 760, 512, 0.55, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "dadi", 470, 520, 0.55, "sad", (1, 0.1), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("CLINIC · BURN CHECK", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "बीस मिनट पानी, कंगन उतारा, ढीला ढका। बिल्कुल सही किया।", ["BEES minute paani, KANGAN utaara,", "DHEELA dhaka. Bilkul SAHI kiya."], "doctor, warm, approving"),
                ("doctor", "Doctor", "बच्चों का जला, छाला, चेहरा, हाथ या बड़ी जगह, हमेशा डॉक्टर को दिखाओ। दर्द की दवा भी सिर्फ़ डॉक्टर की सलाह से।", ["Bachchon ka JALA, chhala, chehra ya haath:", "HAMESHA doctor ko dikhao.", "DARD ki dawa bhi sirf DOCTOR ki salah se."], "doctor, clear, kind"),
                ("dadi", "Dadi", "डॉक्टर साहब, बर्फ़ वाली ग़लती मेरी थी...", ["Doctor sahab,", "BARF wali galti MERI thi..."], "grandmother, ashamed")]),
    # 12 - evening: the tablecloth goes, mats and cups in the middle; warm close
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 1240, 470, 0.55, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 780, 470, 0.55, "relief", (1, 0.2), {"pose": "clasp"}),
                               table(cloth=False),
                               pari(560, 720, "happy", pose="point", dir=1)],
         cam=(1.04, 1.0, 0.5, 0.5), chips=[("SHAAM · NAYA NIYAM", "white", "#111", 0)],
         lines=[("papa", "Papa", "मेज़पोश गया। अब छोटे मैट, और चाय हमेशा बीच में, बच्चों की पहुँच से दूर।", ["MEZ-POSH gaya. Ab chhote MAT,", "aur chai hamesha BEECH mein,", "bachchon ki PAHUNCH se door."], "father, setting the table, cheerful"),
                ("dadi", "Dadi", "और पारी गोद में हो, तो हाथ में गरम कप कभी नहीं।", ["Aur Pari GOD mein ho,", "to haath mein GARAM cup kabhi nahi."], "grandmother, firm, a lesson learned"),
                ("beti", "Pari", "दादी... चाय नहीं! गरम!", ["Dadi... CHAI nahi! GARAM!"], "toddler, serious, wagging a finger, everyone laughs")]),
    dict(kind="steps", steps_title="GARAM CHAI SE JALE: YAAD RAKHO",
         steps=["TURANT NAL KA BEHTA PAANI · 20 MIN", "BARF, MAKKHAN, TOOTHPASTE, TEL NAHI", "KANGAN, TANG KAPDA JALDI UTAARO", "CHIPKA KAPDA MAT KHEENCHO",
                "BAAKI SHAREER GARAM RAKHO", "CLING FILM / SAAF KAPDA, DHEELA · RUI NAHI", "BACHCHE KA JALA: DOCTOR", "MEZ-POSH NAHI · CHAI BEECH MEIN"],
         lines=[("narr", "", "गरम चाय या पानी से जले, तो तुरंत नल के हल्के बहते पानी में बीस मिनट ठंडा करो। बर्फ़, मक्खन, टूथपेस्ट या तेल नहीं। जली जगह के पास का कंगन, अँगूठी या तंग कपड़ा जल्दी उतारो, पर चिपका कपड़ा मत खींचो। बाक़ी शरीर गरम रखो। फिर क्लिंग फ़िल्म या साफ़ कपड़े से ढीला ढको, रूई नहीं। बच्चे का जला हमेशा डॉक्टर को दिखाओ। और घर में लटकते मेज़पोश नहीं, गरम चाय मेज़ के बीच में।",
                 ["Turant nal ka BEHTA paani, 20 minute.", "BARF, makkhan, toothpaste, tel NAHI.", "KANGAN, tang kapda jaldi utaaro.", "CHIPKA kapda mat kheencho.",
                  "Baaki shareer GARAM rakho.", "CLING FILM ya saaf kapda, dheela. RUI nahi.", "Bachche ka jala: DOCTOR.", "Mez-posh NAHI, chai BEECH mein."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "beta", 360, 350, 0.5, "happy", (1, 0.2), {"sit": True}),
                               ("actor", "dadi", 760, 470, 0.55, "happy", (1, 0.2)),
                               ("actor", "beti", 960, 711, 0.32, "happy", (1, 0.2)),
                               ("actor", "mummy", 1160, 470, 0.55, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 1400, 470, 0.55, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("BARF YA BEHTA PAANI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में जलने पर क्या लगाते थे? कमेंट में बताओ, और ये वीडियो हर दादी-नानी तक पहुँचाओ।",
                 ["Aapke ghar mein jalne pe kya lagaate the?", "COMMENT mein batao, aur ye video har DADI-NANI tak pahunchao."], None)]),
], seo=dict(
    title="Mez-Posh Kheencha, Garam Chai Gudiya Pe Giri! Barf Lagaoge? 😱☕ | Raat Ki Kahaani",
    description=("शाम की चाय, नया लटकता मेज़पोश, और दो साल की पारी ने उसका कोना खींच लिया। गरम चाय सीधे बाँह पर! "
                 "दादी दौड़ीं, 'बर्फ़ रगड़ो, ऊपर से मक्खन!' आप क्या करते?\n\n"
                 "✅ गरम चाय/पानी से जले तो:\n"
                 "1. तुरंत नल के हल्के बहते सादे पानी में 20 मिनट ठंडा करो\n"
                 "2. बर्फ़, मक्खन, घी, टूथपेस्ट, तेल कुछ नहीं\n"
                 "3. जली जगह के पास कंगन, अँगूठी, तंग कपड़ा जल्दी उतारो\n"
                 "4. चमड़ी से चिपका कपड़ा मत खींचो\n"
                 "5. ठंडा करते वक़्त बाक़ी शरीर गरम रखो (बच्चे जल्दी ठिठुरते हैं)\n"
                 "6. क्लिंग फ़िल्म या साफ़ कपड़े से ढीला ढको; रूई या कसी पट्टी नहीं\n"
                 "7. बच्चे का जला, छाला, चेहरा/हाथ या बड़ी जगह: हमेशा डॉक्टर; दवा सिर्फ़ डॉक्टर की सलाह से\n"
                 "8. लटकते मेज़पोश हटाओ, गरम कप मेज़ के बीच, बच्चा गोद में हो तो हाथ में गरम कप नहीं\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #burnfirstaid #scald #2danimation"),
    tags=["hot tea scald child", "raat ki kahani", "hindi animated story", "tablecloth danger toddler", "ice on burn myth",
          "cling film burn", "garam chai se jala", "grandparents story", "suspense story hindi", "moral story hindi"]))

STORY = CHAI
