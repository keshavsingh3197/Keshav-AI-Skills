"""RK-59  Asthma attack at sports day: Gudiya wheezes after the race, her inhaler is in her bag upstairs, and someone
tells her to lie down (storyboard: storyboards/rk59_khel_diwas_par_saans_phooli.md). Advice: asthma attack first aid as
taught by the Indian Red Cross / St John / GINA action plans (sit upright leaning slightly forward, keep calm, use her
own reliever inhaler with a spacer as her doctor's asthma plan says, 108 if no better, worse, or lips turn blue; carry
the inhaler; school must know). No doses are given: 'as written on her plan'."""
import stories as S
from stories import YEL, RED, ASK

GROUND = "e-sports-ground"


def wheeze(x=760, y=560, s=0.46, mood="pain", pose="clutch"):
    """Gudiya sitting upright on a low bench at the track side, leaning a little forward, fighting for breath.
    (x, y) is where she would stand; the bench sits on that floor line."""
    floor = y + 905 * s
    return [("actor", "beti", x, floor - 110 - 700 * s, s, mood, (1, 0.4), {"pose": pose, "sit": True, "sweat": True}),
            ("prop", "e-bench", x, floor, 1.0, {})]


STORY = dict(slug="rk59_khel_diwas_par_saans_phooli",
             thumb=dict(scene=3, face=("beti", "pain", 1660, 600, 1.0),
                        text=[("SAANS NAHI AA RAHI!", "white", 110), ("LITA DOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: dust, a cold morning, a cough, and the inhaler left in the classroom
    dict(kind="story", layers=[("bg", GROUND),
                               ("actor", "beti", 700, 560, 0.46, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1000, 500, 0.52, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("smoke", 820, 1000, 0.25, False)],
         cam=(1.0, 1.1, 0.45, 0.6), fx=[("cough", 0.1)],
         chips=[("KHEL DIWAS · SUBAH 9:40 · THANDI HAWA, DHOOL", "white", "#111", 0)],
         title=[("KHEL DIWAS", "white", 110), ("400 METER RACE", YEL, 100)],
         lines=[("beti", "Gudiya", "खों खों... ये धूल! कोई बात नहीं भैया, आज चार सौ मीटर मैं ही जीतूँगी!", ["Khon khon... ye DHOOL!", "Koi baat nahi Bhaiya,", "aaj 400 meter MAIN hi jeetungi!"], "little girl coughing, then excited"),
                ("beta", "Rahul", "तेरा इनहेलर कहाँ है? मम्मी ने जेब में रखने को बोला था।", ["Tera INHALER kahaan hai?", "Mummy ne JEB mein rakhne ko bola tha."], "teenager, a little worried"),
                ("beti", "Gudiya", "बैग में, क्लास में! रेस में इनहेलर लेकर कौन दौड़ता है!", ["BAG mein, CLASS mein!", "Race mein inhaler lekar KAUN daudta hai!"], "little girl, cheeky, running off")]),
    # 2 - the race
    dict(kind="story", layers=[("bg", GROUND),
                               ("actor", "driver", 1640, 500, 0.52, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beti", 300, 470, 0.42, "happy", (1, 0.2), {"move": (1100, 0, 0.1, 1.0), "walk": True}),
                               ("smoke", 820, 960, 0.3, False)],
         cam=(1.12, 1.22, 0.62, 0.62), angle="low",
         chips=[("400 M · LANE 3", YEL, "#111", 0)],
         lines=[("driver", "PT Sir", "शाबाश गुड़िया! आखिरी चक्कर, तेज़, और तेज़!", ["SHAABAASH Gudiya!", "AAKHRI chakkar, TEZ, aur tez!"], "PT teacher, loud, cheering, whistle"),
                ("beti", "Gudiya", "बस... थोड़ा... और...", ["Bas... THODA... aur..."], "little girl running, out of breath")]),
    # 3 - past the line: the wheeze; she cannot finish a sentence; Bunty says lie down
    dict(kind="story", layers=[("bg", GROUND),
                               ("actor", "beti", 860, 560, 0.46, "pain", (1, 0.4), {"pose": "clutch", "sweat": True}),
                               ("actor", "dost", 1180, 500, 0.52, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 520, 500, 0.52, "shock", (1, 0.2), {"move": (120, 0, 0, 0.4), "walk": True})],
         cam=(1.04, 1.16, 0.45, 0.55), red=True, fx=[("cough", 0.4)],
         chips=[("SEETI JAISI AAWAAZ · SEENA KAS GAYA", RED, "white", 0)],
         lines=[("beti", "Gudiya", "भैया... साँस... नहीं... आ...", ["Bhaiya... SAANS...", "nahi... aa..."], "little girl wheezing hard, can't finish the sentence"),
                ("dost", "Bunty", "अरे, घास पर लेट जा! लेटने से आराम मिलेगा, चल लिटाओ इसे!", ["Arre, GHAAS par let ja!", "LETNE se aaraam milega,", "chal LITAO ise!"], "loud teen boy, meaning well, pushing her down")]),
    dict(kind="choice", hold=2.8, a=("LITA DO", "ghaas pe aaraam"), b=("SEEDHA BITHAAO", "thoda aage jhuk ke"),
         lines=[("narr", "", "आप क्या करते? घास पर लिटा देते... या सीधा बिठाते, थोड़ा आगे झुकाकर?",
                 ["Aap kya karte? Ghaas par LITA dete...", "ya SEEDHA bithaate, thoda aage JHUKAAKAR?"], ASK)]),
    # 5 - Rahul sits her upright, leaning a little forward; crowd back; calm
    dict(kind="story", layers=[("bg", GROUND), *wheeze(820, 560),
                               ("actor", "beta", 1100, 500, 0.52, "worried", (-1, 0.3), {"pose": "open"}),
                               ("actor", "dost", 1440, 500, 0.52, "shock", (-1, 0.2), {"pose": "cheeks"})],
         cam=(1.0, 1.12, 0.5, 0.6),
         chips=[("LETNE SE SEENA DABTA · SAANS AUR MUSHKIL", RED, "white", 0), ("SEEDHA BAITHO · THODA AAGE JHUKO", YEL, "#111", 0.8)],
         lines=[("beta", "Rahul", "नहीं बंटी! लेटने से सीना दबता है, साँस और मुश्किल होती है। गुड़िया, सीधी बैठ, थोड़ा आगे झुक।", ["NAHI Bunty! LETNE se seena dabta hai,", "saans aur MUSHKIL hoti hai.", "Gudiya, SEEDHI baith, thoda aage JHUK."], "teenager, firm then gentle"),
                ("beta", "Rahul", "सब पीछे हटो, हवा आने दो। मेरी तरफ़ देख, धीरे-धीरे साँस, मैं हूँ।", ["Sab PEECHHE hato, HAWA aane do.", "Meri taraf dekh, DHEERE-dheere saans,", "main HOON."], "teenager, calm, slow, holding her hand")]),
    # 6 - escalation: chai and Vicks, while the inhaler is upstairs
    dict(kind="story", layers=[("bg", GROUND), *wheeze(820, 560),
                               ("actor", "dost", 1180, 500, 0.52, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "aurat", 1460, 510, 0.52, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.06, 1.14, 0.62, 0.55),
         chips=[("INHALER: DOOSRI MANZIL, CLASS 5-A", RED, "white", 0)],
         lines=[("dost", "Bunty", "मेरे पास आइडिया है! कैंटीन से गरम चाय, और विक्स सुँघा दो, सब खुल जाएगा!", ["Mere paas IDEA hai!", "Canteen se GARAM CHAI,", "aur VICKS sungha do, sab khul jaayega!"], "loud teen boy, proud of his idea"),
                ("aurat", "Ek Mummy", "हमारे ज़माने में तो अजवाइन की भाप देते थे...", ["Hamare zamaane mein to", "AJWAIN ki bhaap dete the..."], "parent woman, helpful, old-fashioned")]),
    dict(kind="choice", hold=2.6, a=("CHAI / VICKS", "jo paas hai, wahi"), b=("USKA APNA INHALER", "daud ke lao, abhi"),
         lines=[("narr", "", "आप क्या करते? चाय, विक्स या भाप... या दौड़कर उसका अपना इनहेलर लाते?",
                 ["Aap kya karte? CHAI, VICKS ya bhaap...", "ya daudkar uska APNA INHALER laate?"], ASK)]),
    # 8 - Rahul sprints to the empty classroom; the bag (light beat)
    dict(kind="story", layers=[("bg", "e-classroom"),
                               ("prop", "e-schoolbag", 1000, 1000, 0.8, {"colour": "#e85d75", "open": True}),
                               ("actor", "beta", 700, 480, 0.56, "worried", (1, 0.3), {"pose": "point", "dir": 1}),
                               ("actor", "dost", 1380, 480, 0.56, "shock", (-1, 0.2), {"pose": "cheeks", "move": (-80, 0, 0, 0.3), "walk": True})],
         cam=(1.0, 1.12, 0.5, 0.65), tilt=(-3, 0),
         chips=[("CLASS 5-A · KHAALI", "white", "#111", 0)],
         lines=[("beta", "Rahul", "टिफ़िन, तीन रबड़, मेंढक वाला पेंसिल बॉक्स... मिल गया! इनहेलर और स्पेसर!", ["TIFFIN, teen RABAD, MENDHAK wala pencil box...", "MIL gaya! INHALER aur SPACER!"], "teenager, digging through a bag, breathless"),
                ("dost", "Bunty", "इतना भारी बैग? इसमें तो पूरा घर शिफ़्ट हो जाए!", ["Itna BHAARI bag?", "Isme to poora GHAR shift ho jaaye!"], "loud teen boy, panting, comic")]),
    # 9 - her own reliever, through the spacer, exactly as her asthma plan says
    dict(kind="story", layers=[("bg", GROUND), *wheeze(820, 560, mood="worried", pose="rest"),
                               ("prop", "e-inhaler", 900, 640, 0.5, {"spacer": True}),
                               ("actor", "teacher", 1180, 510, 0.52, "worried", (-1, 0.3), {"pose": "phone"}),
                               ("actor", "beta", 500, 500, 0.52, "worried", (1, 0.3), {"pose": "clasp"})],
         cam=(1.04, 1.18, 0.48, 0.5),
         chips=[("APNA INHALER · SPACER · ASTHMA PLAN", YEL, "#111", 0)],
         lines=[("teacher", "Teacher", "इसके डायरी में डॉक्टर का अस्थमा प्लान है। स्पेसर लगाओ, और जितने पफ़ इसमें लिखे हैं, बस उतने।", ["Iski DIARY mein doctor ka ASTHMA PLAN hai.", "SPACER lagao,", "jitne PUFF isme likhe hain, bas utne."], "teacher, reading a card, calm and exact"),
                ("beta", "Rahul", "हिला लिया। गुड़िया, होंठ स्पेसर पर, अब धीरे, लंबी साँस... शाबाश।", ["HILA liya. Gudiya, HONTH spacer par,", "ab DHEERE, lambi saans...", "SHAABAASH."], "teenager, gentle, coaching")]),
    # 10 - a little better; the danger signs; PT Sir wants her in the relay
    dict(kind="story", layers=[("bg", GROUND), *wheeze(820, 560, mood="sad", pose="rest"),
                               ("actor", "teacher", 1120, 510, 0.52, "worried", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("actor", "driver", 1460, 500, 0.52, "happy", (-1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.08, 0.58, 0.55),
         chips=[("AARAAM NAHI? HONTH NEELE? BOL NAHI PAA RAHI? → 108", RED, "white", 0)],
         lines=[("teacher", "Teacher", "थोड़ा आराम है। पर आराम न मिले, होंठ या नाख़ून नीले पड़ें, या बोल न पाए, तो तुरंत एक सौ आठ।", ["THODA aaraam hai.", "Par aaraam na mile, HONTH ya nakhoon NEELE padein,", "ya BOL na paaye, to turant 108."], "teacher, watching her closely"),
                ("driver", "PT Sir", "अरे अब तो ठीक लग रही है! चलो गुड़िया, रिले भी दौड़ लो, टीम हार जाएगी!", ["Arre ab to THEEK lag rahi hai!", "Chalo Gudiya, RELAY bhi daud lo,", "TEAM haar jaayegi!"], "PT teacher, eager, not understanding")]),
    dict(kind="choice", hold=2.6, a=("RELAY DAUD LO", "ab theek lag rahi hai"), b=("AAJ AARAAM", "aaj hi doctor se jaanch"),
         lines=[("narr", "", "आप क्या करते? अब ठीक लग रही है तो रिले दौड़ने देते... या आज आराम और डॉक्टर?",
                 ["Aap kya karte? Ab theek lag rahi hai to RELAY...", "ya aaj AARAAM aur DOCTOR?"], ASK)]),
    # 12 - the teacher says no; Mummy arrives
    dict(kind="story", layers=[("bg", GROUND),
                               ("actor", "teacher", 700, 510, 0.52, "angry", (1, 0.2), {"pose": "stop"}),
                               ("actor", "driver", 1000, 500, 0.52, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 1500, 500, 0.52, "worried", (-1, 0.2), {"move": (-200, 0, 0, 0.5), "walk": True}),
                               ("actor", "beti", 1260, 570, 0.44, "sad", (-1, 0.2))],
         cam=(1.06, 1.12, 0.45, 0.55),
         chips=[("ATTACK KE BAAD: AARAAM + DOCTOR", YEL, "#111", 0)],
         lines=[("teacher", "Teacher", "नहीं सर! अटैक के बाद दौड़ नहीं, आराम। आज ही डॉक्टर देखेंगे, और बिगड़ा तो एक सौ आठ।", ["NAHI Sir! Attack ke baad DAUD nahi, AARAAM.", "Aaj hi DOCTOR dekhenge,", "aur bigda to 108."], "teacher, firm, protective"),
                ("mummy", "Mummy", "गुड़िया! मैं आ गई बेटा। इनहेलर कहाँ था?", ["GUDIYA! Main aa gayi beta.", "INHALER kahaan tha?"], "mother, rushing in, frightened")]),
    # 13 - clinic: the doctor confirms, and the school rules
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1100, 450, 0.58, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 820, 560, 0.46, "relief", (1, 0.2)),
                               ("actor", "mummy", 560, 460, 0.58, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 320, 460, 0.58, "relief", (1, 0.2))],
         cam=(1.0, 1.08, 0.5, 0.5),
         chips=[("SHAAM 4:30 · CLINIC", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "सही किया: सीधा बिठाया, अपना इनहेलर, स्पेसर, और प्लान के हिसाब से। लिटाते या चाय-विक्स में वक़्त गँवाते, तो अटैक बढ़ सकता था।", ["SAHI kiya: seedha bithaaya, APNA inhaler, SPACER.", "LITAATE ya chai-vicks mein waqt gavaate,", "to attack BADH sakta tha."], "doctor, kind, clear"),
                ("doctor", "Doctor", "इनहेलर हमेशा जेब में। स्कूल को अस्थमा प्लान दो, और पीटी टीचर को भी बताओ।", ["INHALER hamesha JEB mein.", "School ko ASTHMA PLAN do,", "aur PT teacher ko bhi batao."], "doctor, firm, smiling")]),
    # 14 - home, warm close
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 760, 560, 0.46, "happy", (1, 0.2), {"pose": "open"}),
                               ("prop", "e-inhaler", 860, 700, 0.35, {}),
                               ("actor", "beta", 1060, 460, 0.58, "happy", (-1, 0.2))],
         cam=(1.04, 1.12, 0.5, 0.55),
         chips=[("INHALER JEB MEIN · MEDAL GALE MEIN", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "भैया, सिल्वर मेडल मिला! और अब इनहेलर मेरी जेब में, मेडल के साथ।", ["Bhaiya, SILVER medal mila!", "Aur ab INHALER meri JEB mein,", "medal ke saath."], "little girl, proud, happy"),
                ("beta", "Rahul", "अगले साल गोल्ड, इनहेलर के साथ। और बंटी को चाय पिलाना, उसी ने तो इतना दौड़ाया।", ["Agle saal GOLD, inhaler ke saath.", "Aur BUNTY ko chai pilaana,", "usi ne to itna DAUDAAYA."], "teenager, teasing, laughing")]),
    dict(kind="steps", steps_title="ASTHMA ATTACK: YAAD RAKHO",
         steps=["SEEDHA BITHAAO · THODA AAGE JHUKAO", "LITAO MAT · BHEED HATAO", "SHAANT · DHEERE SAANS", "APNA RELIEVER INHALER + SPACER",
                "PUFF UTNE, JITNE ASTHMA PLAN MEIN", "AARAAM NAHI / HONTH NEELE → 108", "INHALER HAMESHA PAAS · SCHOOL KO BATAAO"],
         lines=[("narr", "", "अस्थमा का अटैक हो तो सीधा बिठाओ, थोड़ा आगे झुकाकर। लिटाओ मत, भीड़ हटाओ, हवा आने दो। शांत रहो और धीरे साँस लेने में मदद करो। उसका अपना रिलीवर इनहेलर दो, स्पेसर हो तो उसके साथ, और उतने ही पफ़ जितने डॉक्टर के अस्थमा प्लान में लिखे हैं। आराम न मिले, बोल न पाए, या होंठ और नाख़ून नीले पड़ें, तो तुरंत एक सौ आठ। इनहेलर हमेशा पास रखो, और स्कूल व टीचर को अस्थमा प्लान दो।",
                 ["SEEDHA bithaao, thoda aage JHUKAAO.", "LITAAO mat, bheed HATAAO.", "SHAANT raho, DHEERE saans.", "APNA reliever inhaler, SPACER ke saath.",
                  "PUFF utne, jitne ASTHMA PLAN mein.", "Aaraam nahi ya honth NEELE: 108.", "Inhaler hamesha PAAS, school ko BATAAO."], None)]),
    dict(kind="outro", layers=[("bg", GROUND),
                               ("actor", "teacher", 560, 510, 0.52, "happy", (1, 0.2)),
                               ("actor", "beta", 800, 500, 0.52, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1020, 570, 0.44, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dost", 1240, 500, 0.52, "happy", (-1, 0.2)),
                               ("actor", "driver", 1480, 500, 0.52, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("LITAATE YA BITHAATE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर या क्लास में किसी को अस्थमा है? उसका इनहेलर कहाँ रहता है? कमेंट में बताओ, और ये वीडियो टीचर्स तक पहुँचाओ।",
                 ["Aapke ghar ya class mein kisi ko ASTHMA hai?", "COMMENT mein batao, aur ye video TEACHERS tak pahunchao."], None)]),
], seo=dict(
    title="Khel Diwas Pe Saans Phooli, Inhaler Class Mein! Lita Doge Ya Bithaoge? 😨🏃‍♀️ | Raat Ki Kahaani",
    description=("400 मीटर रेस के बाद गुड़िया की साँस सीटी जैसी चलने लगी, वो एक वाक्य भी पूरा नहीं कर पा रही। "
                 "इनहेलर दूसरी मंज़िल पर बैग में है, और बंटी कह रहा है 'लिटा दो, आराम मिलेगा!' आप क्या करते?\n\n"
                 "✅ अस्थमा अटैक में (फ़र्स्ट-एड सलाह):\n"
                 "1. सीधा बिठाओ, थोड़ा आगे झुकाकर; लिटाओ मत\n"
                 "2. भीड़ हटाओ, हवा आने दो, शांत रखो, धीरे साँस\n"
                 "3. उसका अपना रिलीवर इनहेलर, स्पेसर हो तो उसके साथ\n"
                 "4. पफ़ उतने ही, जितने डॉक्टर के अस्थमा प्लान में लिखे हैं\n"
                 "5. आराम न मिले, बोल न पाए, होंठ या नाख़ून नीले: तुरंत 108\n"
                 "6. अटैक के बाद दौड़ नहीं, आराम और डॉक्टर से जाँच\n"
                 "7. इनहेलर हमेशा पास; स्कूल और पीटी टीचर को अस्थमा प्लान दो\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #asthma #inhaler #2danimation"),
    tags=["asthma attack first aid", "saans phoolna", "inhaler spacer", "asthma in children hindi", "raat ki kahani",
          "hindi animated story", "sports day story", "asthma action plan", "suspense story hindi", "moral story hindi"]))
