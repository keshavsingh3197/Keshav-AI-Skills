"""RK-71  Drunk driving after a wedding: Chacha swears he is fine to drive the family home; Rahul has to say no to an elder
(storyboard: storyboards/rk71_shaadi_ke_baad_chacha_ki_chaabi.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

CAR = ("prop", "car", 1420, 1000, 1.05, {"lights": False, "colour": "#e8e8ea", "view": "three_quarter"})


def lawn(*actors, car=True):
    """Wedding lawn at 1 a.m.; the family's white car on the gravel drive."""
    return [("bg", "g-shaadi-lawn"), *([CAR] if car else []), *actors]


STORY = dict(slug="rk71_shaadi_ke_baad_chacha_ki_chaabi", thumb=dict(scene=1, face=("papa", "happy", 1660, 600, 1.0),
                                                                     text=[("'MAIN THEEK HOON!'", "white", 130), ("CHACHA KI GAADI MEIN BAITHOGE?", RED, 90)]),
             scenes=[
    # 1 - hook: Chacha jingling the keys, a little too loud
    dict(kind="story", layers=lawn(("actor", "papa", 600, 600, 0.62, "happy", (1, 0.2), {"pose": "gesture", "rot": 6}),
                                   ("prop", "g-keys", 700, 640, 0.6, {}),
                                   ("actor", "beta", 960, 610, 0.6, "worried", (-1, 0.2))),
         tint=NIGHT, cam=(1.0, 1.08, 0.4, 0.5), chips=[("RAAT 1:10 · SHAADI KE BAAD", "white", "#111", 0)],
         title=[("RAAT 1:10", "white", 110), ("'MAIN THEEK HOON!'", YEL, 110)],
         lines=[("papa", "Chacha", "चलो चलो, सब गाड़ी में! मैं चलाऊँगा, आधे घंटे में घर! मुझे कुछ नहीं हुआ है।", ["Chalo chalo, sab GAADI mein!", "MAIN chalaunga, aadhe ghante mein ghar!", "Mujhe KUCHH nahi hua hai."], "uncle, loud and jolly, words slightly slurred"),
                ("beta", "Rahul", "चाचा, आप डीजे के पीछे वाली 'कोल्ड ड्रिंक' पी रहे थे ना? तीन ग्लास?", ["Chacha, aap DJ ke peechhe wali", "'COLD DRINK' pi rahe the na? TEEN glass?"], "nephew, quiet, uneasy")]),
    # 2 - Mummy is tired, Chacha is persuasive
    dict(kind="story", layers=lawn(("actor", "mummy", 420, 600, 0.62, "worried", (1, 0.2), {"pose": "clasp"}),
                                   ("actor", "beti", 680, 680, 0.5, "sad", (1, 0.2), {"pose": "clasp"}),
                                   ("actor", "papa", 1040, 600, 0.62, "angry", (-1, 0.2), {"pose": "gesture", "rot": -5})),
         tint=NIGHT, cam=(1.04, 1.1, 0.45, 0.5), chips=[("GUDIYA KO NEEND · MUMMY THAKI", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "राहुल, चाचा ठीक ही लग रहे हैं। गुड़िया सो रही है, चलो निकलते हैं।", ["Rahul, Chacha THEEK hi lag rahe hain.", "GUDIYA so rahi hai, chalo nikalte hain."], "mother, exhausted, wants to go home"),
                ("papa", "Chacha", "दो पेग से क्या होता है! बीस साल से गाड़ी चला रहा हूँ। तू मुझे सिखाएगा?", ["DO PEG se kya hota hai!", "BEES SAAL se gaadi chala raha hoon.", "Tu mujhe SIKHAAYEGA?"], "uncle, offended, chest out")]),
    dict(kind="choice", hold=2.8, a=("CHACHA KE SAATH CHALO", "bade hain, bura maanenge"), b=("MANA KARO, CHAABI LO", "izzat se, par pakka"),
         lines=[("narr", "", "आप राहुल की जगह होते तो? बड़ों का लिहाज़ करके गाड़ी में बैठ जाते... या मना करके चाबी ले लेते?",
                 ["Aap Rahul ki jagah hote to?", "LIHAAZ karke baith jaate...", "ya mana karke CHAABI le lete?"], ASK)]),
    # 4 - the 'what if': inside the car, eyes closing, a lorry's lights
    dict(kind="story", layers=S.car(papa="sad", mummy="shock", beta="shock", beti="sad", popts={"rot": 8})
         + [("prop", "glare", 960, 360, 1.2, {})],
         tint=(60, 0, 0, 0.25), shake=(7, None), tilt=(0, -6), red=True, cam=(1.0, 1.1, 0.5, 0.45),
         chips=[("AGAR BAITH JAATE...", RED, "white", 0)], fx=[("horn", 1.2), ("brakes", 2.6)],
         lines=[("mummy", "Mummy", "भाई साहब! आँखें खोलिए! सामने ट्रक! आप दूसरी लेन में हैं!", ["Bhai sahab! AANKHEIN kholiye!", "Saamne TRUCK! Aap DOOSRI lane mein hain!"], "mother screaming, grabbing the dashboard"),
                ("beti", "Gudiya", "मम्मी!", ["MUMMY!"], "little girl, waking up screaming")]),
    # 5 - back on the lawn: Rahul takes the keys
    dict(kind="story", layers=lawn(("actor", "beta", 620, 610, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                                   ("prop", "g-keys", 720, 620, 0.6, {}),
                                   ("actor", "papa", 1020, 600, 0.62, "shock", (-1, 0.2), {"pose": "cheeks", "rot": -4})),
         tint=NIGHT, cut=True, cam=(1.06, 1.12, 0.5, 0.5), chips=[("CHAABI RAHUL KE PAAS", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "चाचा, माफ़ करना, पर आज आप नहीं चलाओगे। चाबी मेरे पास रहेगी। आप मेरे लिए बहुत ज़रूरी हो।", ["Chacha, MAAF karna, par aaj aap NAHI chalaoge.", "CHAABI mere paas rahegi.", "Aap mere liye bahut ZAROORI ho."], "nephew, respectful but firm, holding the keys"),
                ("papa", "Chacha", "अरे! मेरी चाबी! मैं नशे में नहीं हूँ, समझा!", ["Arre! Meri CHAABI!", "Main NASHE mein nahi hoon, samjha!"], "uncle, angry, swaying")]),
    # 6 - why 'I'm fine' means nothing (close on Rahul)
    dict(kind="story", layers=S.close("beta", "worried", "g-shaadi-lawn:blur", {"pose": "open"}), tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("SHARAAB PEHLE SAMAJH CHHEENTI HAI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "शराब सबसे पहले यही समझ छीनती है कि मैं ठीक नहीं हूँ। इसीलिए पीने वाला कभी नहीं मानता। आँखें धीमी, ब्रेक देर से।", ["Sharaab sabse pehle yahi SAMAJH chheenti hai.", "Isiliye peene wala kabhi nahi MAANTA.", "AANKHEIN dheemi, BRAKE der se."], "nephew, calm, sincere")]),
    # 7 - light beat: the straight-line test
    dict(kind="story", layers=lawn(("actor", "papa", 760, 600, 0.62, "happy", (1, 0.2), {"move": (260, 0, 0.0, 0.8), "walk": True, "rot": 10}),
                                   ("actor", "beti", 520, 680, 0.5, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "mummy", 320, 600, 0.62, "happy", (1, 0.2), {"pose": "cheeks"}), car=False),
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5), chips=[("GUDIYA KA 'TEST'", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "चाचा, अगर आप ठीक हो, तो इस लाइन पर सीधे चलकर दिखाओ!", ["Chacha, agar aap THEEK ho,", "to is LINE pe SEEDHE chal ke dikhao!"], "little girl, mischievous, pointing at the kerb"),
                ("papa", "Chacha", "ये लो! एकदम सीधा... अरे, ये लाइन ही टेढ़ी है!", ["Ye lo! EKDUM seedha...", "Arre, ye LINE hi TEDHI hai!"], "uncle wobbling sideways, comic"),
                ("mummy", "Mummy", "लाइन टेढ़ी है? और गाड़ी आप सीधी चलाते?", ["LINE tedhi hai?", "Aur GAADI aap seedhi chalaate?"], "mother laughing, everyone laughs")]),
    # 8 - cousin Bunty offers a lift: 'sirf beer'
    dict(kind="story", layers=lawn(("actor", "dost", 1060, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 680, 610, 0.6, "worried", (1, 0.2)),
                                   ("actor", "mummy", 340, 600, 0.62, "worried", (1, 0.2))),
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.5), chips=[("BUNTY BHAIYA · 'SIRF BEER'", RED, "white", 0)],
         lines=[("dost", "Bunty", "भाभी, मैं छोड़ देता हूँ! मैंने तो सिर्फ़ बीयर पी है, बीयर में क्या रखा है!", ["Bhabhi, MAIN chhod deta hoon!", "Maine to SIRF BEER pi hai,", "beer mein kya rakha hai!"], "young cousin, cheerful, careless")]),
    dict(kind="choice", hold=2.8, a=("BUNTY KE SAATH", "sirf beer hi to hai"), b=("CAB YA YAHIN RUKO", "sharaab = sharaab"),
         lines=[("narr", "", "अब क्या करें? 'सिर्फ़ बीयर' वाले बंटी के साथ चले जाएँ... या कैब बुलाएँ, या रात यहीं रुक जाएँ?",
                 ["Ab kya karein?", "'Sirf BEER' wale Bunty ke saath...", "ya CAB bulaayein, ya YAHIN ruk jaayein?"], ASK)]),
    # 10 - beer is alcohol; book the cab
    dict(kind="story", layers=[("bg", "g-shaadi-lawn:blur"), ("prop", "g-phone", 960, 480, 0.94, {"screen": "cab"}),
                               ("glow", 960, 480, 520, "#cfe0ff", 0.2)],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.45), chips=[("CAB BOOK · TRIP PAPA KE SAATH SHARE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बीयर में भी शराब है, बंटी भैया, गाड़ी को फ़र्क़ नहीं पड़ता कौन सी। कैब बुक कर दी, छह मिनट में आएगी।", ["BEER mein bhi SHARAAB hai, Bunty bhaiya.", "CAB book kar di, CHHAH minute mein."], "nephew, calm, showing his phone"),
                ("beta", "Rahul", "और ट्रिप पापा के साथ शेयर कर दी, वो रास्ता देखते रहेंगे।", ["Aur TRIP Papa ke saath SHARE kar di,", "wo RAASTA dekhte rahenge."], "nephew, reassuring")]),
    # 11 - Chacha stays the night; the car stays parked
    dict(kind="story", layers=lawn(("actor", "kaka", 1100, 600, 0.62, "happy", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "papa", 760, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp", "rot": 4}),
                                   ("actor", "beta", 400, 610, 0.6, "happy", (1, 0.2))),
         tint=NIGHT, cam=(1.06, 1.0, 0.5, 0.5), chips=[("DULHAN KE NANA JI · 'YAHIN SO JAO'", "white", "#111", 0)],
         lines=[("kaka", "Nana Ji", "शाबाश बेटा। भाई साहब, आज रात यहीं सो जाइए, कमरा तैयार है। गाड़ी सुबह ले जाना।", ["SHAABAASH beta. Bhai sahab, aaj raat YAHIN so jaaiye.", "GAADI subah le jaana."], "old host, warm and firm"),
                ("papa", "Chacha", "ठीक है, ठीक है... तुम सब कहते हो तो।", ["Theek hai, theek hai...", "tum SAB kehte ho to."], "uncle, giving in, grumbling softly")]),
    # 12 - on the road: a police checkpoint
    dict(kind="story", layers=[("bg", "road-night"),
                               ("prop", "barrier", 900, 1000, 1.0, {}),
                               ("prop", "car", 1380, 1000, 0.95, {"lights": True, "colour": "#f2f2f2"}),
                               ("actor", "police", 560, 600, 0.62, "worried", (1, 0.2), {"pose": "stop"})],
         police=True, tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.5), chips=[("RAAT 1:45 · NAAKA · BREATH TEST", YEL, "#111", 0)], fx=[("siren", 0.0, -14)],
         lines=[("police", "Inspector", "ब्रेथ टेस्ट, ड्राइवर साहब। ... ज़ीरो, ठीक है, जाइए। आज रात दस गाड़ी वाले पकड़े, सब कहते थे 'मैं ठीक हूँ'।", ["BREATH TEST, driver sahab... ZERO, jaaiye.", "Aaj raat DAS pakde,", "sab kehte the 'main THEEK hoon'."], "police inspector, firm, tired")]),
    dict(kind="story", layers=[("bg", "road-night"),
                               ("actor", "police", 760, 600, 0.62, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "beta", 1080, 610, 0.6, "worried", (-1, 0.2), {"pose": "clasp"})],
         police=True, tint=NIGHT, cam=(1.04, 1.12, 0.45, 0.45), chips=[("PEEKAR GAADI = JURM · JURMANA · JAIL · LICENCE", RED, "white", 0)],
         lines=[("police", "Inspector", "पीकर गाड़ी चलाना जुर्म है, भारी जुर्माना, जेल तक, लाइसेंस भी जाता है। और साथ बैठे लोगों की जान, उसका कोई जुर्माना नहीं।", ["PEEKAR gaadi chalana JURM hai:", "JURMANA, JAIL tak, LICENCE bhi.", "Aur saath baithe logon ki JAAN?"], "police inspector, serious, leaning to the cab window"),
                ("beta", "Rahul", "इसीलिए आज हम कैब में हैं, सर।", ["ISILIYE aaj hum CAB mein hain, sir."], "nephew, quiet, relieved")]),
    # 14 - next morning: Chacha calls
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beta", 700, 610, 0.6, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1040, 600, 0.62, "happy", (-1, 0.2))],
         cam=(1.0, 1.08, 0.45, 0.5), chips=[("AGLI SUBAH · CHACHA KA PHONE", "white", "#111", 0)], fx=[("phone_ring", 0.0)],
         lines=[("papa", "Chacha", "राहुल... रात को बहुत बुरा लगा था। पर सुबह उठा तो सिर भारी था, और सोचा, अगर गाड़ी चलाई होती... गुड़िया पीछे सो रही थी।", ["Rahul... raat ko bahut BURA laga tha.", "Subah SIR bhaari tha, socha agar GAADI chalaayi hoti...", "GUDIYA peechhe so rahi thi."], "uncle on the phone, sober, voice thick with emotion"),
                ("papa", "Chacha", "शुक्रिया बेटा। अगली शादी में चाबी पहले ही तुझे दे दूँगा।", ["SHUKRIYA beta.", "Agli shaadi mein CHAABI pehle hi tujhe de doonga."], "uncle, warm, half laughing"),
                ("beta", "Rahul", "और मैं कोल्ड ड्रिंक असली वाली लाऊँगा, चाचा!", ["Aur main COLD DRINK asli wali laaunga, Chacha!"], "nephew, laughing")]),
    dict(kind="steps", steps_title="PEEKAR GAADI: KABHI NAHI",
         steps=["PIYA HAI? GAADI MAT CHALAO", "PEENE WALE KI GAADI MEIN MAT BAITHO", "'MAIN THEEK HOON' PE BHAROSA NAHI", "BEER BHI SHARAAB HAI",
                "IZZAT SE CHAABI LE LO", "PEHLE SE EK SOBER DRIVER", "CAB BULAO YA WAHIN RUKO", "JURM HAI: JURMANA, JAIL, LICENCE"],
         lines=[("narr", "", "शराब पी है, तो गाड़ी मत चलाओ, और जिसने पी है उसकी गाड़ी में कभी मत बैठो, चाहे वो कितने भी बड़े हों। 'मैं ठीक हूँ' पर भरोसा मत करो; शराब सबसे पहले यही समझ छीनती है। बीयर भी शराब है। इज़्ज़त से, पर पक्के से चाबी ले लो। पार्टी से पहले ही तय करो कि कौन नहीं पिएगा और गाड़ी चलाएगा। नहीं तो कैब बुलाओ, या रात वहीं रुक जाओ। पीकर गाड़ी चलाना जुर्म है: जुर्माना, जेल, और लाइसेंस भी जा सकता है।",
                 ["Piya hai? Gaadi MAT chalao.", "Peene wale ki gaadi mein MAT baitho.", "'Main THEEK hoon' pe bharosa nahi.", "BEER bhi sharaab hai.",
                  "IZZAT se CHAABI le lo.", "Pehle se ek SOBER driver.", "CAB bulao ya WAHIN ruko.", "JURM hai: jurmana, JAIL, licence."], None)]),
    dict(kind="outro", layers=lawn(("actor", "papa", 380, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 720, 600, 0.62, "happy", (1, 0.2)),
                                   ("actor", "beta", 1020, 610, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 1320, 680, 0.5, "happy", (1, 0.2)), car=False),
         tint=NIGHT, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAP CHAABI LETE YA BAITH JAATE?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपने कभी किसी बड़े को गाड़ी चलाने से रोका है? कमेंट में बताओ, और ये वीडियो शादी के सीज़न में हर परिवार तक पहुँचाओ।",
                 ["Aapne kabhi kisi BADE ko gaadi chalaane se roka?", "COMMENT karo, har PARIVAAR tak pahunchao."], None)]),
], seo=dict(
    title="Shaadi Ke Baad Chacha Bole 'Main Theek Hoon!' Gaadi Mein Baithoge? 😱🚗 Drunk Driving | Raat Ki Kahaani",
    description=("रात 1:10, शादी ख़त्म। चाचा चाबी घुमाते हुए बोले, 'सब गाड़ी में, मैं चलाऊँगा, मुझे कुछ नहीं हुआ!' "
                 "मम्मी थकी हैं, गुड़िया सो रही है... और राहुल को एक बड़े को 'ना' कहना है। आप क्या करते?\n\n"
                 "✅ पीकर गाड़ी: कभी नहीं (सड़क सुरक्षा और मोटर वाहन क़ानून):\n"
                 "1. शराब पी है तो गाड़ी मत चलाओ\n"
                 "2. पीने वाले की गाड़ी में कभी मत बैठो, चाहे वो बड़े हों\n"
                 "3. 'मैं ठीक हूँ' पर भरोसा मत करो; शराब पहले समझ छीनती है\n"
                 "4. बीयर भी शराब है\n"
                 "5. इज़्ज़त से, पर पक्के से चाबी ले लो\n"
                 "6. पार्टी से पहले तय करो कौन नहीं पिएगा और गाड़ी चलाएगा\n"
                 "7. कैब बुलाओ (ट्रिप घरवालों से शेयर करो) या रात वहीं रुको\n"
                 "8. पीकर गाड़ी चलाना जुर्म है: जुर्माना, जेल, लाइसेंस निलंबन · आपात स्थिति: 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #drunkdriving #roadsafety #2danimation"),
    tags=["drunk driving", "peekar gaadi mat chalao", "designated driver", "wedding night driving", "raat ki kahani",
          "hindi animated story", "breath test naka", "road safety hindi", "suspense story hindi", "moral story hindi"]))
