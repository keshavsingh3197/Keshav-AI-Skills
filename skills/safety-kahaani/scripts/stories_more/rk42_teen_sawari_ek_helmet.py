"""RK-42  Three on one bike to a birthday, one helmet, a pothole at night (storyboard: storyboards/rk42_teen_sawari_ek_helmet.md)
Safety lines: MoRTH / Motor Vehicles Act (ISI helmet with the strap fastened for rider and pillion, one pillion only),
first aid for road crashes (do not move a person with neck pain, do not pull a helmet off, call 108/112, protect the
scene), and the Good Samaritan rules (Sec. 134A MVA): a helper cannot be forced to give their name or be held liable."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

JEANS = "#2b3550"


def bike_ride(cx, by, rider="happy", pillion="happy", bunty_strap=True, move=None, s=1.35, rider_opts=None, pil_opts=None,
              lights=True, moving=False):
    """Sunny (rider, helmet) and Bunty (pillion, helmet) on the bike; legs drawn by the bike so they sit astride."""
    mv = {"move": move} if move else {}
    ry, py = by - 610, by - 590
    rx, px = cx + 50, cx - 120
    lay = [("actor", "dost", px, py, 0.48, pillion, (1, 0.2), {"sit": True, "helmet": True, **mv, **(pil_opts or {})}),
           ("actor", "sunny", rx, ry, 0.5, rider, (1, 0.2), {"sit": True, "helmet": True, "pose": "wheel", **mv, **(rider_opts or {})}),
           ("prop", "b-bike", cx, by, s, {"legs": [(rx, ry + 270, JEANS), (px, py + 262, JEANS)], "lights": lights, "moving": moving, **mv})]
    return lay


STORY = dict(slug="rk42_teen_sawari_ek_helmet", thumb=dict(scene=9, face=("dost", "pain", 1660, 600, 1.0),
                                                           text=[("TEEN SAWARI, EK GADDHA", "white", 110), ("HELMET KHEENCHOGE?", RED, 130)]),
             scenes=[
    # 1 - hook: three boys, one bike, one helmet
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("prop", "b-bike", 1080, 1000, 1.2, {"lights": False}),
                               ("actor", "sunny", 1160, 700, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 760, 700, 0.5, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "beta", 480, 700, 0.5, "worried", (1, 0.2)),
                               ("prop", "b-helmet", 1460, 1000, 0.55, {"strap": "open"})],
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.62), chips=[("RAAT 9:30 · KABIR KA BIRTHDAY", "white", "#111", 0)],
         title=[("RAAT 9:30", "white", 110), ("TEEN LADKE, EK BIKE...", YEL, 100)],
         lines=[("sunny", "Sunny", "चलो चलो! तीनों आ जाएँगे, बस थोड़ा पीछे खिसको!", ["Chalo chalo! TEENO aa jaayenge,", "bas thoda PEECHHE khisko!"], "teenage boy, excited, patting the bike seat"),
                ("beta", "Rahul", "तीन लोग? और हेलमेट? यहाँ तो एक ही पड़ा है।", ["TEEN log? Aur HELMET?", "Yahan to EK hi pada hai."], "teenager, doubtful, pointing at the helmet")]),
    # 2 - Bunty's logic (light beat with a sting)
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "dost", 900, 560, 0.85, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "beta", 380, 640, 0.75, "worried", (1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.14, 0.6, 0.45), chips=[("'BAS 5 MINUTE KA RAASTA'", YEL, "#111", 0)],
         lines=[("dost", "Bunty", "भाई, हेलमेट से मेरा हेयरस्टाइल ख़राब! आज फ़ोटो खिंचेंगी।", ["Bhai, helmet se mera HAIRSTYLE kharab!", "Aaj PHOTO khinchengi."], "teenage boy, vain, joking, fixing his hair"),
                ("dost", "Bunty", "और पाँच मिनट का रास्ता है, रात को पुलिस भी नहीं होती।", ["Aur PAANCH minute ka raasta hai,", "raat ko POLICE bhi nahi hoti."], "careless, laughing")]),
    dict(kind="choice", hold=2.8, a=("TEENO EK BIKE PE", "5 minute ka raasta hai"), b=("EK PILLION, BAAKI AUTO", "do helmet, do log"),
         lines=[("narr", "", "आप क्या करते? तीनों एक बाइक पर... या एक पीछे, और बाक़ी ऑटो से?",
                 ["Aap kya karte?", "TEENO ek bike pe...", "ya EK peechhe, baaki AUTO se?"], ASK)]),
    # 4 - Rahul's call: one pillion, and he hands over his own helmet
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("prop", "b-bike", 1080, 1000, 1.2, {"lights": False}),
                               ("actor", "beta", 640, 690, 0.52, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "dost", 860, 700, 0.5, "sad", (-1, 0.2)),
                               ("actor", "sunny", 1180, 700, 0.5, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("prop", "b-helmet", 760, 860, 0.45, {"strap": "open", "colour": "#2e7d4f"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.6), chips=[("SIRF EK PILLION · HAR SIR PE HELMET", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "तीन लोग हों तो बाइक का बैलेंस और ब्रेक दोनों बिगड़ते हैं। क़ानून भी एक ही पीछे बिठाने देता है।", ["TEEN log ho to bike ka BALANCE aur BRAKE dono bigadte hain.", "Kaanoon bhi EK hi pillion allow karta hai."], "teenager, firm, calm"),
                ("beta", "Rahul", "बंटी, ये मेरा हेलमेट पहन। मैं ऑटो से पीछे-पीछे आता हूँ।", ["Bunty, ye mera HELMET pehen.", "Main AUTO se peechhe-peechhe aata hoon."], "teenager, handing over his helmet")]),
    # 5 - reveal 1: the auto driver has seen what a third rider does
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "auto", 420, 980, 1.3, {"moving": True, "move": (900, 0)})],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.65), chips=[("AUTO MEIN RAHUL · PEECHHE-PEECHHE", "white", "#111", 0)], fx=[("horn", 0.3, -10)],
         lines=[("driver", "Auto wale Bhaiya", "अच्छा किया जो तीसरे नहीं बैठे। पिछले हफ़्ते इसी मोड़ पर तीन लड़के फिसले थे, पीछे वाला सीधा डिवाइडर पर।", ["Achha kiya jo TEESRE nahi baithe.", "Pichhle hafte isi MOD pe teen ladke fisle the,", "peechhe wala seedha DIVIDER pe."], "auto driver, gruff, matter-of-fact"),
                ("beta", "Rahul", "तीसरा सबसे पीछे बैठता है, न पकड़ने को कुछ, न पैर रखने की जगह।", ["Teesra sabse PEECHHE baithta hai,", "na PAKADNE ko kuch, na PAIR rakhne ki jagah."], "teenager, quiet, thinking")]),
    # 6 - red light: Bunty's strap is open
    dict(kind="story", layers=[("bg", "road-night")] + bike_ride(900, 960, "worried", "happy"),
         tint=NIGHT, cam=(1.06, 1.22, 0.5, 0.42), chips=[("RED LIGHT · BUNTY KA STRAP KHULA", RED, "white", 0)],
         lines=[("sunny", "Sunny", "बंटी, स्ट्रैप बंद कर! लटक रहा है।", ["Bunty, STRAP band kar!", "LATAK raha hai."], "teen rider, turning his head back"),
                ("dost", "Bunty", "अरे स्ट्रैप से गला चुभता है यार। हेलमेट सर पे है ना, बस काफ़ी है।", ["Arre strap se GALA chubhta hai yaar.", "Helmet SAR pe hai na, bas KAAFI hai."], "teen pillion, lazy, dismissive")]),
    dict(kind="choice", hold=2.6, a=("STRAP KHULA CHALEGA", "helmet sar pe to hai"), b=("CLICK KARO, TABHI CHALO", "bina strap helmet ud jaata hai"),
         lines=[("narr", "", "आप क्या कहते? खुला स्ट्रैप चलेगा... या पहले क्लिक, फिर बाइक?",
                 ["Aap kya kehte?", "KHULA strap chalega...", "ya pehle CLICK, phir bike?"], ASK)]),
    # 8 - the click (light beat)
    dict(kind="story", layers=[("bg", "road-night:blur"),
                               ("actor", "dost", 760, 560, 1.15, "angry", (1, 0.1), {"helmet": True, "pose": "gesture"}),
                               ("actor", "sunny", 1480, 600, 1.0, "happy", (-1, 0.1), {"helmet": True, "pose": "point", "dir": -1})],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.4), chips=[("CLICK!", YEL, "#111", 1.6)],
         lines=[("sunny", "Sunny", "जब तक क्लिक की आवाज़ नहीं, बाइक नहीं चलेगी। बत्ती हरी हो जाए तो भी।", ["Jab tak CLICK ki awaaz nahi,", "bike NAHI chalegi. Batti hari ho jaaye to bhi."], "teen rider, stubborn, half joking"),
                ("dost", "Bunty", "क्लिक! ले, ख़ुश? अब तू मेरी मम्मी बन गया है।", ["CLICK! Le, khush?", "Ab tu meri MUMMY ban gaya hai."], "teen pillion, grumbling, everyone laughs")]),
    # 9 - the pothole
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "b-pothole", 1380, 940, 1.1, {}),
                               ("prop", "b-bike", 1300, 990, 1.0, {"fallen": True, "lights": False}),
                               ("actor", "sunny", 900, 860, 0.42, "pain", (1, 0.2), {"helmet": True, "rot": 60}),
                               ("actor", "dost", 520, 900, 0.42, "pain", (1, 0.2), {"helmet": True, "rot": 85, "still": True})],
         tint=NIGHT, shake=(14, 1.2), red=True, cut=True, cam=(1.0, 1.1, 0.55, 0.75), chips=[("ANDHERE MEIN GADDHA!", RED, "white", 0)],
         fx=[("brakes", 0.0), ("crash", 0.5)],
         lines=[("sunny", "Sunny", "आह! गड्ढा... दिखा ही नहीं! बंटी? बंटी!", ["Aah! GADDHA... dikha hi nahi!", "BUNTY? Bunty!"], "teen boy, groaning, scared"),
                ("dost", "Bunty", "मेरी गर्दन... बहुत दर्द हो रहा है...", ["Meri GARDAN...", "bahut DARD ho raha hai..."], "teen boy lying on the road, weak, in pain")]),
    # 10 - a passer-by wants to pull the helmet off and lift him
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "auto", 1640, 990, 1.1, {}),
                               ("actor", "dost", 760, 900, 0.42, "pain", (1, 0.2), {"helmet": True, "rot": 85, "still": True}),
                               ("actor", "papa", 1100, 680, 0.52, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1360, 690, 0.5, "shock", (-1, 0.2), {"move": (-60, 0, 0, 0.4), "walk": True})],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.7), chips=[("RAAHGIR KI 'MADAD'", YEL, "#111", 0)],
         lines=[("papa", "Raahgir Uncle", "अरे हेलमेट खींच के उतारो, साँस लेने दो! उठाओ इसे, बाइक पे बिठा के अस्पताल ले चलो!", ["Arre HELMET kheench ke utaaro, saans lene do!", "UTHAAO ise, bike pe bitha ke HOSPITAL le chalo!"], "middle-aged passer-by, loud, panicky, meaning well")]),
    dict(kind="choice", hold=2.8, a=("HELMET KHEENCHO, UTHAAO", "jaldi hospital"), b=("HILAAO MAT, 108", "gardan seedhi, saans dekho"),
         lines=[("narr", "", "गर्दन में दर्द है। आप क्या करते? हेलमेट खींचकर उसे उठाते... या हिलाए बिना एक सौ आठ?",
                 ["Gardan mein DARD hai. Aap kya karte?", "Helmet KHEENCH ke uthaate...", "ya HILAAYE bina 108?"], ASK)]),
    # 12 - Rahul takes over: don't move, keep the head still, 108
    dict(kind="story", layers=[("bg", "road-night"),
                               ("actor", "dost", 820, 900, 0.42, "pain", (1, 0.2), {"helmet": True, "rot": 85, "still": True}),
                               ("actor", "beta", 640, 700, 0.52, "worried", (1, 0.2), {"pose": "stop"}),
                               ("actor", "sunny", 1240, 690, 0.5, "pain", (-1, 0.2), {"helmet": True, "pose": "phone"}),
                               ("glow", 1290, 700, 180, "#e8f2ff", 0.4)],
         tint=NIGHT, cam=(1.05, 1.18, 0.45, 0.62), chips=[("108 PAR CALL · GARDAN HILAANI NAHI", YEL, "#111", 0)], fx=[("phone_ring", 2.0, -12)],
         lines=[("beta", "Rahul", "नहीं अंकल! गर्दन में दर्द है तो हिलाना नहीं। हेलमेट खींचा तो गर्दन मुड़ जाएगी। साँस चल रही है।", ["NAHI Uncle! Gardan mein dard hai to HILAANA nahi.", "Helmet KHEENCHA to gardan mud jaayegi.", "SAANS chal rahi hai."], "teenager, urgent, firm"),
                ("beta", "Rahul", "बंटी, बिलकुल हिलना मत, मैं हूँ। सनी, एक सौ आठ लगा!", ["Bunty, bilkul HILNA mat, main hoon.", "Sunny, 108 laga!"], "teenager, steady, kneeling by his friend")]),
    # 13 - protect the scene; the passer-by fears the police (Good Samaritan)
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "auto", 1500, 990, 1.1, {}),
                               ("glow", 1720, 900, 200, "#ffb43d", 0.5, True),
                               ("actor", "driver", 1180, 690, 0.5, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 880, 690, 0.52, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 600, 700, 0.5, "worried", (1, 0.2), {"pose": "open"})],
         tint=NIGHT, cam=(1.04, 1.12, 0.62, 0.6), chips=[("AUTO KI LIGHT SE PEECHHE KA TRAFFIC ROKA", "white", "#111", 0)],
         lines=[("driver", "Auto wale Bhaiya", "मैं ऑटो पीछे लगा के लाइट जला देता हूँ, कोई गाड़ी इन पर न चढ़े।", ["Main auto PEECHHE laga ke LIGHT jala deta hoon,", "koi gaadi in pe na CHADHE."], "auto driver, practical, quick"),
                ("papa", "Raahgir Uncle", "मैं तो चलूँ भाई, पुलिस आएगी, गवाही, थाने के चक्कर...", ["Main to chaloon bhai, POLICE aayegi,", "gawaahi, THAANE ke chakkar..."], "passer-by, nervous, backing off"),
                ("beta", "Rahul", "अंकल, गुड समैरिटन क़ानून है। मदद करने वाले से न नाम ज़बरदस्ती पूछा जाता, न कोई केस।", ["Uncle, GOOD SAMARITAN kaanoon hai.", "Madad karne wale se na NAAM zabardasti,", "na koi CASE."], "teenager, reassuring")]),
    # 14 - ambulance; the medics take the helmet off the right way
    dict(kind="story", layers=[("bg", "highway-dark"),
                               ("actor", "doctor", 980, 690, 0.52, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 640, 900, 0.42, "pain", (1, 0.2), {"helmet": True, "rot": 85, "still": True}),
                               ("actor", "beta", 1260, 700, 0.5, "worried", (-1, 0.2), {"pose": "clasp"})],
         tint=NIGHT, police=True, cam=(1.0, 1.08, 0.5, 0.6), chips=[("108 AMBULANCE · 11 MINUTE MEIN", "white", "#111", 0)], fx=[("siren", 0.0, -8)],
         lines=[("doctor", "Paramedic", "शाबाश, किसी ने हिलाया नहीं। गर्दन को सहारा देकर, दो लोग मिलकर हेलमेट उतारेंगे, फिर कॉलर।", ["SHAABAASH, kisi ne hilaaya nahi.", "Gardan ko SAHAARA deke, DO log milkar helmet utaarenge,", "phir COLLAR."], "paramedic, calm, quick")]),
    # 15 - hospital: reveals 2 and 3 (the strap, and what lifting would have done)
    dict(kind="story", layers=[("bg", "hospital"),
                               ("prop", "b-helmet", 960, 1010, 0.75, {"strap": "buckled", "colour": "#2e7d4f", "scratched": True}),
                               ("actor", "doctor", 1260, 640, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "sunny", 520, 660, 0.58, "sad", (1, 0.2)),
                               ("actor", "beta", 300, 670, 0.56, "worried", (1, 0.2))],
         cam=(1.0, 1.1, 0.55, 0.6), chips=[("HELMET PE GEHRI KHAROCH · STRAP BANDH THA", YEL, "#111", 0)],
         lines=[("doctor", "Doctor", "ये खरोंच देखो। स्ट्रैप खुला होता, तो हेलमेट पहले उड़ता, और सर सीधा सड़क पर।", ["Ye KHAROCH dekho. Strap KHULA hota,", "to helmet pehle UDTA, aur sar seedha SADAK pe."], "doctor, serious, tapping the helmet"),
                ("doctor", "Doctor", "गर्दन की हड्डी में चोट है। खींचकर उठाते या बाइक पर बिठाते, तो नस दब सकती थी।", ["Gardan ki HADDI mein chot hai.", "Kheench ke UTHAATE ya bike pe BITHAATE,", "to NAS dab sakti thi."], "doctor, grave, then softer")]),
    # 16 - police at the hospital: Good Samaritan, and the pothole
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "police", 700, 640, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1060, 670, 0.56, "relief", (-1, 0.2)),
                               ("actor", "sunny", 1320, 660, 0.58, "sad", (-1, 0.2))],
         cam=(1.04, 1.16, 0.45, 0.55), chips=[("POLICE: 'MADADGAAR PARESHAAN NAHI HONGE'", "white", "#111", 0)],
         lines=[("police", "Inspector", "मदद करने वाले को कोई परेशानी नहीं होगी, न अस्पताल पैसे माँगेगा। तुमने सही किया।", ["Madad karne wale ko koi PARESHAANI nahi hogi,", "na hospital PAISE maangega. Tumne SAHI kiya."], "police inspector, warm, firm"),
                ("police", "Inspector", "और वो गड्ढा? उसकी शिकायत आज ही जाएगी।", ["Aur wo GADDHA?", "Uski SHIKAYAT aaj hi jaayegi."], "inspector, nodding")]),
    # 17 - warm close with a laugh
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "dost", 760, 690, 0.54, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "sunny", 1020, 690, 0.54, "relief", (-1, 0.2)),
                               ("actor", "beta", 1260, 700, 0.52, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.1, 0.55, 0.55), chips=[("TEEN HAFTE BAAD · KABIR KI PARTY PHIR SE", "white", "#111", 0)],
         lines=[("dost", "Bunty", "गर्दन भी बच गई, और देखो, हेयरस्टाइल भी!", ["GARDAN bhi bach gayi,", "aur dekho, HAIRSTYLE bhi!"], "teen boy, cheeky, everyone laughs"),
                ("sunny", "Sunny", "आज से नियम: दो लोग, दो हेलमेट, दो क्लिक।", ["Aaj se niyam: DO log,", "DO helmet, DO click."], "teen rider, proud, grinning")]),
    dict(kind="steps", steps_title="BIKE PE: YAAD RAKHO",
         steps=["ISI HELMET · RIDER + PILLION", "STRAP BANDH · CLICK SUNO", "SIRF EK PILLION · TRIPLE NAHI", "RAAT MEIN DHEERE · GADDHE DEKHO",
                "GIRE? GARDAN DARD = HILAO MAT", "HELMET MAT KHEENCHO", "108 / 112 · PEECHHE LIGHT LAGAO", "MADADGAAR KO KAANOON BACHATA HAI"],
         lines=[("narr", "", "बाइक पर चलाने वाला और पीछे बैठने वाला, दोनों आई-एस-आई हेलमेट पहनें, और स्ट्रैप बंद, क्लिक सुनो। पीछे सिर्फ़ एक सवारी, ट्रिपल नहीं। रात में धीरे चलो, गड्ढे दिखते नहीं। गिरने के बाद गर्दन या पीठ में दर्द हो, तो उसे हिलाओ मत, और हेलमेट खींचकर मत उतारो। एक सौ आठ या एक सौ बारह बुलाओ, और पीछे से आती गाड़ियों को लाइट से रोको। मदद करने वाले को गुड समैरिटन क़ानून बचाता है।",
                 ["ISI helmet: rider + PILLION.", "STRAP bandh, CLICK suno.", "Sirf EK pillion, TRIPLE nahi.", "Raat mein DHEERE, gaddhe dekho.",
                  "Gardan dard? HILAO mat.", "HELMET mat kheencho.", "108 / 112, peechhe LIGHT lagao.", "MADADGAAR ko kaanoon bachata hai."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("prop", "b-bike", 960, 1010, 1.1, {"lights": False}),
                               ("actor", "dost", 560, 700, 0.52, "happy", (1, 0.2), {"helmet": True}),
                               ("actor", "sunny", 1360, 700, 0.52, "happy", (-1, 0.2), {"helmet": True, "pose": "open"}),
                               ("actor", "beta", 1600, 710, 0.5, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKA STRAP BANDH HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके पीछे बैठने वाले के सर पर हेलमेट होता है? कमेंट में बताओ, और ये वीडियो हर बाइक वाले दोस्त को भेजो।",
                 ["Aapke PILLION ke sar pe helmet hota hai?", "COMMENT mein batao, aur har BIKE wale dost ko bhejo."], None)]),
], seo=dict(
    title="Teen Sawari, Ek Helmet, Raat Ka Gaddha! Helmet Kheench Ke Utaaroge? 😱🏍️ | Raat Ki Kahaani",
    description=("कबीर के बर्थडे पर जाना है: सनी की बाइक, तीन दोस्त, और हेलमेट सिर्फ़ एक। बंटी का स्ट्रैप खुला है, "
                 "और अँधेरी सड़क पर एक गड्ढा इंतज़ार कर रहा है। गिरने के बाद एक राहगीर चिल्लाता है 'हेलमेट खींचो, उठाओ इसे!' आप क्या करते?\n\n"
                 "✅ बाइक पर (MoRTH / मोटर वाहन क़ानून):\n"
                 "1. चलाने वाला और पीछे बैठने वाला, दोनों ISI हेलमेट पहनें\n"
                 "2. स्ट्रैप बंद, क्लिक की आवाज़ सुनो; खुला स्ट्रैप = हेलमेट उड़ जाता है\n"
                 "3. पीछे सिर्फ़ एक सवारी; ट्रिपल राइडिंग नहीं\n"
                 "4. रात में धीरे चलो, गड्ढे और स्पीड ब्रेकर दिखते नहीं\n"
                 "5. गिरने के बाद गर्दन या पीठ में दर्द: व्यक्ति को हिलाओ मत, बिठाओ मत\n"
                 "6. हेलमेट खींचकर मत उतारो; साँस देखो, ये काम ट्रेंड लोगों का है\n"
                 "7. 108 / 112 बुलाओ; पीछे से आती गाड़ियों को लाइट/हैज़र्ड से रोको\n"
                 "8. गुड समैरिटन क़ानून: मदद करने वाले से नाम ज़बरदस्ती नहीं, कोई केस या ख़र्चा नहीं\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #helmet #bikesafety #2danimation"),
    tags=["bike helmet safety", "raat ki kahani", "hindi animated story", "triple riding", "pillion helmet",
          "good samaritan law", "road accident first aid", "108 ambulance", "road safety hindi", "moral story hindi"]))
