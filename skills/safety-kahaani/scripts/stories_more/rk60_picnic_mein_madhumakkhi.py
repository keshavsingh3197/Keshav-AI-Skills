"""RK-60  Sunday picnic: Papa swats a bee under a hive, gets stung, and twenty minutes later his lips and face swell and
he struggles to breathe (storyboard: storyboards/rk60_picnic_mein_madhumakkhi.md). Advice: insect sting first aid and
anaphylaxis (Indian Red Cross / St John / NHS): walk away calmly, don't swat; scrape the sting out sideways, don't
squeeze; soap and water, cold pack; face/lip/throat swelling, breathing trouble, dizziness = 108 now, use a prescribed
adrenaline auto-injector, lie down with legs raised or sit up if breathing is hard, never stand or walk."""
import stories as S
from stories import YEL, RED, ASK

PARK = "e-picnic-park"
HIVE = ("prop", "e-hive", 640, 280, 0.9, {"n": 8})


def angry_hive():
    return ("prop", "e-hive", 640, 280, 0.9, {"n": 9, "angry": True})


STORY = dict(slug="rk60_picnic_mein_madhumakkhi",
             thumb=dict(scene=12, face=("papa", "pain", 1660, 600, 1.0),
                        text=[("SIRF EK DANK...", "white", 110), ("YA JAAN KA KHATRA?", RED, 130)]),
             scenes=[
    # 1 - hook: picnic under a big tree; a bee on the jalebi, a hive overhead
    dict(kind="story", layers=[("bg", PARK), HIVE,
                               ("actor", "papa", 700, 475, 0.5, "happy", (1, 0.1), {"sit": "floor", "pose": "open"}),
                               ("actor", "mummy", 930, 490, 0.48, "happy", (-1, 0.1), {"sit": "floor"}),
                               ("actor", "beti", 1100, 545, 0.42, "worried", (-1, 0.2), {"sit": "floor", "pose": "point", "dir": 1}),
                               ("prop", "e-bees", 1200, 860, 1.0, {"n": 2, "r": 50}),
                               ("actor", "beta", 1420, 548, 0.5, "happy", (-1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.08, 0.5, 0.55),
         chips=[("RAVIVAAR · DOPAHAR 1:15 · CITY PARK", "white", "#111", 0)],
         title=[("RAVIVAAR PICNIC", "white", 110), ("UPAR DEKHO...", YEL, 100)],
         lines=[("papa", "Papa", "आज कोई फ़ोन नहीं! सिर्फ़ पिकनिक, धूप, और मम्मी के आलू के पराँठे!", ["Aaj koi PHONE nahi!", "Sirf PICNIC, dhoop,", "aur Mummy ke ALOO ke paranthe!"], "father, relaxed, happy"),
                ("beti", "Gudiya", "पापा, जलेबी पर मधुमक्खी! एक, दो... और आ रही हैं!", ["Papa, JALEBI par madhumakkhi!", "Ek, do... aur AA rahi hain!"], "little girl, nervous, pointing")]),
    # 2 - Papa rolls a newspaper; Rahul spots the hive
    dict(kind="story", layers=[("bg", PARK), HIVE,
                               ("prop", "e-bees", 760, 560, 1.0, {"n": 5, "r": 90}),
                               ("actor", "papa", 760, 548, 0.5, "angry", (-1, 0.3), {"pose": "gesture"}),
                               ("actor", "beta", 1180, 548, 0.5, "shock", (-1, 0.4), {"pose": "point", "dir": -1})],
         cam=(1.06, 1.18, 0.4, 0.4), angle="low",
         chips=[("PED PE MADHUMAKKHI KA CHHATTA", RED, "white", 0.4)],
         lines=[("papa", "Papa", "एक मक्खी से क्या डरना! अभी अख़बार से भगाता हूँ!", ["Ek MAKKHI se kya darna!", "Abhi AKHBAAR se bhagaata hoon!"], "father, rolling a newspaper, confident"),
                ("beta", "Rahul", "पापा, ऊपर देखो! पूरा छत्ता है! मारना मत!", ["Papa, UPAR dekho!", "Poora CHHATTA hai! MAARNA mat!"], "teenager, alarmed, whispering loudly")]),
    dict(kind="choice", hold=2.8, a=("AKHBAAR SE MAARO", "bhaga do inhe"), b=("SHAANT, DHEERE DOOR", "haath mat maaro"),
         lines=[("narr", "", "आप क्या करते? अख़बार से मारकर भगाते... या शांति से, धीरे-धीरे दूर चले जाते?",
                 ["Aap kya karte? AKHBAAR se maarkar bhagaate...", "ya SHAANTI se, dheere-dheere DOOR jaate?"], ASK)]),
    # 4 - reveal: Papa swats, gets stung; the hive wakes up; Rahul leads everyone away
    dict(kind="story", layers=[("bg", PARK), angry_hive(),
                               ("actor", "papa", 760, 548, 0.5, "pain", (-1, 0.3), {"pose": "clutch", "move": (380, 0, 0.2, 0.9), "walk": True}),
                               ("actor", "mummy", 1000, 548, 0.5, "shock", (1, 0.2), {"pose": "cover", "move": (420, 0, 0.1, 0.8), "walk": True}),
                               ("actor", "beti", 1150, 610, 0.42, "shock", (1, 0.2), {"pose": "cover", "move": (420, 0, 0.1, 0.8), "walk": True}),
                               ("actor", "beta", 1380, 548, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": 1})],
         cam=(1.0, 1.06, 0.5, 0.5), red=True, shake=(4, 1.0),
         chips=[("MAARI MAKKHI = BAAKI KO BULAAVA", RED, "white", 0)],
         lines=[("papa", "Papa", "आह! हाथ पर काट लिया!", ["AAH! HAATH par kaat liya!"], "father yelping in pain"),
                ("beta", "Rahul", "मरी मक्खी की गंध बाकी को बुलाती है! सब मुँह ढको, छत्ते से दूर चलो, हाथ मत मारो!", ["MARI makkhi ki gandh BAAKI ko bulaati hai!", "Sab MUNH dhako, chhatte se DOOR chalo,", "HAATH mat maaro!"], "teenager, urgent, steering everyone away")]),
    # 5 - away from the tree: the sting is still in Papa's hand; Mummy wants to pinch it out
    dict(kind="story", layers=[("bg", PARK + ":blur"),
                               ("actor", "papa", 760, 360, 0.9, "pain", (1, 0.1), {"pose": "clutch"}),
                               ("actor", "mummy", 1260, 380, 0.85, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.5, 0.45),
         chips=[("DANK ABHI BHI HAATH MEIN", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "रुको, काला डंक अंदर रह गया है। मैं उँगलियों से दबाकर खींच देती हूँ!", ["Ruko, kaala DANK andar reh gaya hai.", "Main UNGLIYON se dabaakar", "KHEENCH deti hoon!"], "mother, worried, reaching"),
                ("papa", "Papa", "जल्दी करो, बहुत जल रहा है!", ["JALDI karo,", "bahut JAL raha hai!"], "father, wincing")]),
    dict(kind="choice", hold=2.6, a=("UNGLI SE NICHODO", "pakad ke kheencho"), b=("CARD SE KHURACHO", "side se, bina dabaaye"),
         lines=[("narr", "", "आप क्या करते? उँगलियों से दबाकर डंक खींचते... या कार्ड की किनारी से बगल में खुरचते?",
                 ["Aap kya karte? UNGLIYON se dabaakar kheenchte...", "ya CARD ki kinaari se KHURACHTE?"], ASK)]),
    # 7 - Rahul scrapes it out sideways; soap, water, cold pack
    dict(kind="story", layers=[("bg", PARK),
                               ("prop", "bottle", 1080, 1000, 1.0, {}),
                               ("actor", "papa", 1240, 548, 0.5, "pain", (-1, 0.2), {"pose": "clutch"}),
                               ("actor", "beta", 1500, 548, 0.5, "worried", (-1, 0.3), {"pose": "phone"}),
                               ("actor", "mummy", 960, 548, 0.5, "worried", (1, 0.2), {"pose": "clasp"})],
         cam=(1.04, 1.14, 0.7, 0.55),
         chips=[("DABAAO MAT · CARD SE BAGAL SE KHURACHO", YEL, "#111", 0), ("SAABUN-PAANI · THANDI PATTI", "white", "#111", 1.5)],
         lines=[("beta", "Rahul", "दबाने से डंक की थैली का बाकी ज़हर अंदर चला जाता है। मेट्रो कार्ड की किनारी से, बगल से खुरचो... निकल गया!", ["DABAANE se thaili ka baaki ZEHAR andar jaata hai.", "Metro CARD ki kinaari se, BAGAL se khurcho...", "NIKAL gaya!"], "teenager, careful, concentrating"),
                ("beta", "Rahul", "अब साबुन-पानी से धोओ, ठंडी बोतल कपड़े में लपेटकर दस मिनट रखो, हाथ ऊपर।", ["Ab SAABUN-paani se dhoao,", "THANDI bottle kapde mein lapetke das minute,", "haath UPAR."], "teenager, steady")]),
    # 8 - light beat
    dict(kind="story", layers=[("bg", PARK + ":blur"),
                               ("actor", "papa", 700, 380, 0.85, "sad", (1, 0.1), {"pose": "clutch"}),
                               ("actor", "beti", 1260, 470, 0.7, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("PICNIC JAARI...", "white", "#111", 0)],
         lines=[("papa", "Papa", "गुड़िया... मैं बच जाऊँगा ना? मेरी वसीयत में जलेबी तेरी।", ["Gudiya... main BACH jaaunga na?", "Meri VASIYAT mein JALEBI teri."], "father, over-dramatic, joking"),
                ("beti", "Gudiya", "पापा, एक मक्खी ने काटा है, शेर ने नहीं!", ["Papa, ek MAKKHI ne kaata hai,", "SHER ne nahi!"], "little girl, laughing")]),
    # 9 - twenty minutes later: lips and face swell, hoarse voice, dizzy
    dict(kind="story", layers=[("bg", PARK),
                               ("actor", "papa", 900, 1000 - 110 - 350, 0.5, "pain", (1, 0.4), {"sit": "chair", "pose": "clutch", "sweat": True}),
                               ("prop", "e-bench", 900, 1000, 1.0, {"w": 460}),
                               ("actor", "mummy", 1130, 548, 0.5, "shock", (-1, 0.3), {"pose": "cheeks"}),
                               ("actor", "beta", 640, 548, 0.5, "shock", (1, 0.3))],
         cam=(1.08, 1.22, 0.45, 0.5), red=True, tilt=(0, 3), fx=[("cough", 1.2)],
         chips=[("20 MINUTE BAAD", "white", "#111", 0), ("HONTH SOOJE · AWAAZ BAITHI · CHAKKAR", RED, "white", 0.6)],
         lines=[("papa", "Papa", "गला... अजीब लग रहा है... होंठ मोटे हो गए... चक्कर...", ["GALA... ajeeb lag raha hai...", "HONTH mote ho gaye...", "CHAKKAR..."], "father, hoarse, wheezy, frightened"),
                ("mummy", "Mummy", "सारे बदन पर लाल चकत्ते! एलर्जी की गोली ले लो, घर चलकर सो जाना।", ["Saare badan par LAAL chakatte!", "ALLERGY ki goli le lo,", "GHAR chalke so jaana."], "mother, scared, trying to stay practical")]),
    dict(kind="choice", hold=2.8, a=("GOLI LO, GHAR CHALO", "aaraam se theek"), b=("ABHI 108", "ye gambhir allergy hai"),
         lines=[("narr", "", "आप क्या करते? एलर्जी की गोली देकर घर ले जाते... या अभी एक सौ आठ?",
                 ["Aap kya karte? Goli dekar GHAR le jaate...", "ya ABHI 108?"], ASK)]),
    # 11 - Rahul: anaphylaxis, 108 now; no auto-injector; lie down legs up, but sit up if breathing is hard
    dict(kind="story", layers=[("bg", PARK + ":blur"),
                               ("actor", "beta", 960, 330, 1.0, "worried", (1, 0.0), {"pose": "phone"})],
         cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("ANAPHYLAXIS: TURANT 108", RED, "white", 0)],
         lines=[("beta", "Rahul", "नहीं मम्मी! चेहरा, होंठ, गला सूजना, साँस और चक्कर, ये एनाफ़िलैक्सिस है, गंभीर एलर्जी। एक सौ आठ, अभी!", ["NAHI Mummy! Chehra, HONTH, GALA soojna,", "saans aur chakkar: ye ANAPHYLAXIS hai.", "108, ABHI!"], "teenager, urgent, dialling"),
                ("beta", "Rahul", "पापा, डॉक्टर ने कभी एड्रेनालिन पेन दिया है? नहीं? तो बस खड़े मत होना, चलना मत।", ["Papa, doctor ne kabhi ADRENALINE PEN diya hai?", "Nahi? To bas KHADE mat hona,", "CHALNA mat."], "teenager, quick, clear")]),
    # 12 - waiting for 108: sitting up because breathing is hard; legs-up explained
    dict(kind="story", layers=[("bg", PARK),
                               ("actor", "papa", 1250, 1000 - 110 - 350, 0.5, "pain", (-1, 0.4), {"sit": "chair", "pose": "rest", "sweat": True}),
                               ("prop", "e-bench", 1250, 1000, 1.0, {"w": 460}),
                               ("actor", "beta", 1500, 548, 0.5, "worried", (-1, 0.3), {"pose": "open"}),
                               ("actor", "mummy", 1000, 548, 0.5, "worried", (1, 0.2), {"pose": "pray"}),
                               ("actor", "beti", 800, 610, 0.42, "sad", (1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.1, 0.68, 0.55), fx=[("siren", 3.0, -10)],
         chips=[("SAANS MUSHKIL? BAITHE RAHO · CHAKKAR? LETO, PAIR UPAR", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "साँस मुश्किल है तो बैठे रहो। चक्कर बढ़े तो लिटाकर पैर ऊपर करेंगे। बिल्कुल खड़े नहीं होना।", ["SAANS mushkil hai to BAITHE raho.", "CHAKKAR badhe to litaakar PAIR upar.", "Bilkul KHADE nahi hona."], "teenager, calm, steady"),
                ("papa", "Papa", "ठीक है बेटा... सायरन... सुनाई दे रहा है...", ["Theek hai beta...", "SIREN... sunaai de raha hai..."], "father, weak, hoarse")]),
    # 13 - hospital: the doctor confirms; the auto-injector plan
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "papa", 1520, 620, 0.55, "relief", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1040, 450, 0.58, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 640, 460, 0.58, "relief", (1, 0.2)),
                               ("actor", "mummy", 400, 460, 0.58, "worried", (1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.5, 0.5),
         chips=[("SHAAM 3:00 · EMERGENCY", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "ये एनाफ़िलैक्सिस था। गला बंद होने में देर नहीं लगती। घर ले जाते, तो रास्ते में बहुत देर हो सकती थी।", ["Ye ANAPHYLAXIS tha.", "GALA band hone mein der nahi lagti.", "Ghar le jaate, to RAASTE mein der ho sakti thi."], "doctor, serious, kind"),
                ("doctor", "Doctor", "अब एलर्जी डॉक्टर से मिलिए। वो एड्रेनालिन ऑटो-इंजेक्टर लिख सकते हैं, फिर वो हमेशा साथ रखना।", ["Ab ALLERGY doctor se miliye.", "Woh ADRENALINE auto-injector likh sakte hain,", "phir woh HAMESHA saath rakhna."], "doctor, clear")]),
    # 14 - home: warm close with a laugh
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 760, 450, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1060, 460, 0.58, "happy", (-1, 0.2)),
                               ("actor", "beti", 1280, 560, 0.46, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.04, 1.12, 0.5, 0.5),
         chips=[("EK HAFTE BAAD", "white", "#111", 0)],
         lines=[("papa", "Papa", "एक मक्खी को मारने चला था, और पूरा छत्ता मेरे पीछे। उस दिन तूने एक सौ आठ न लगाया होता...", ["Ek MAKKHI ko maarne chala tha,", "aur poora CHHATTA mere peechhe.", "Us din tune 108 na lagaya hota..."], "father, grateful, half laughing"),
                ("beta", "Rahul", "अगली पिकनिक में अख़बार सिर्फ़ पढ़ने के लिए, पापा।", ["Agli picnic mein AKHBAAR", "sirf PADHNE ke liye, Papa."], "teenager, teasing"),
                ("beti", "Gudiya", "और जलेबी ढककर!", ["Aur JALEBI dhakkar!"], "little girl, giggling")]),
    dict(kind="steps", steps_title="MADHUMAKKHI KA DANK: YAAD RAKHO",
         steps=["CHHATTA? SHAANT, DOOR CHALO · MAARO MAT", "DANK: CARD SE BAGAL SE KHURACHO", "SAABUN-PAANI · THANDI PATTI · HAATH UPAR",
                "CHEHRA, HONTH, GALA SOOJE? SAANS? CHAKKAR? → 108", "ADRENALINE PEN LIKHA HO TO TURANT", "LITAO, PAIR UPAR · SAANS MUSHKIL TO BITHAAO", "KHADA MAT KARO, CHALAAO MAT"],
         lines=[("narr", "", "छत्ता या मधुमक्खियाँ दिखें तो हाथ मत मारो, शांति से दूर चले जाओ। डंक रह जाए तो उँगलियों से मत दबाओ, कार्ड की किनारी से बगल में खुरचकर निकालो। साबुन-पानी से धोओ, ठंडी पट्टी रखो। चेहरा, होंठ या गला सूजे, साँस फूले, या चक्कर आए, तो ये गंभीर एलर्जी है: तुरंत एक सौ आठ। डॉक्टर ने एड्रेनालिन पेन दिया हो तो फ़ौरन लगाओ। मरीज़ को लिटाकर पैर ऊपर करो, साँस मुश्किल हो तो बिठाओ, पर खड़ा मत करो, चलाओ मत।",
                 ["Chhatta? SHAANT, door chalo, MAARO mat.", "Dank: CARD se bagal se khurcho.", "SAABUN-paani, THANDI patti.",
                  "Chehra, honth, gala SOOJE? Saans? Chakkar? 108.", "ADRENALINE pen likha ho to turant.", "LITAAO, pair upar; saans mushkil to BITHAAO.", "KHADA mat karo, CHALAAO mat."], None)]),
    dict(kind="outro", layers=[("bg", PARK),
                               ("actor", "papa", 760, 548, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 980, 548, 0.5, "happy", (-1, 0.2)),
                               ("actor", "beta", 1200, 548, 0.5, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1400, 610, 0.42, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.55, 0.55), outro_title=[("GOLI YA 108?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपको या घर में किसी को किसी चीज़ से एलर्जी है? कमेंट में बताओ, और ये वीडियो पिकनिक वाले ग्रुप में भेजो।",
                 ["Aapko ya ghar mein kisi ko ALLERGY hai?", "COMMENT mein batao, aur ye video PICNIC group mein bhejo."], None)]),
], seo=dict(
    title="Picnic Mein Madhumakkhi Ka Dank, Phir Papa Ka Gala Soojne Laga! Goli Ya 108? 😱🐝 | Raat Ki Kahaani",
    description=("रविवार की पिकनिक, पेड़ पर मधुमक्खी का छत्ता, और पापा ने अख़बार से एक मक्खी मार दी। पहले सिर्फ़ एक डंक... "
                 "फिर बीस मिनट बाद होंठ और गला सूजने लगे, साँस फूलने लगी। मम्मी बोलीं 'गोली लो, घर चलो।' आप क्या करते?\n\n"
                 "✅ मधुमक्खी/ततैया का डंक और गंभीर एलर्जी (फ़र्स्ट-एड सलाह):\n"
                 "1. छत्ता दिखे तो शांति से दूर जाओ, हाथ मत मारो\n"
                 "2. डंक को उँगलियों से मत दबाओ; कार्ड की किनारी से बगल में खुरचो\n"
                 "3. साबुन-पानी से धोओ, ठंडी पट्टी, हाथ ऊपर\n"
                 "4. चेहरा, होंठ, गला सूजे, साँस फूले, चक्कर आए: तुरंत 108\n"
                 "5. डॉक्टर ने एड्रेनालिन ऑटो-इंजेक्टर दिया हो तो फ़ौरन लगाओ\n"
                 "6. लिटाकर पैर ऊपर; साँस मुश्किल हो तो बिठाओ\n"
                 "7. मरीज़ को खड़ा मत करो, चलाओ मत\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #beesting #anaphylaxis #2danimation"),
    tags=["bee sting allergy", "madhumakkhi ka dank", "anaphylaxis hindi", "adrenaline auto injector", "raat ki kahani",
          "hindi animated story", "picnic safety", "insect sting first aid", "suspense story hindi", "moral story hindi"]))
