"""RK-54  school pickup: a friendly stranger says "your Papa is in hospital, he sent me" (storyboard: storyboards/rk54_papa_ne_bheja_hai.md)
Lesson: a family code word only the family knows; never go with anyone who doesn't know it, go back to the teacher /
guard; schools release children only to listed people; parents tell the school in advance about any change; change the
code once it has been used; keep the school's name and uniform out of public photos."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

NOON = (255, 230, 180, 0.04)


def gate(*actors, extra=()):
    return [("bg", "d-school-gate"), *extra, *actors]


def phone_close(style, mood, bg, scr, x=560, opts=None):
    return [("bg", bg), ("actor", style, x, 430, 1.15, mood, (1, 0.2), dict({"pose": "phone"}, **(opts or {}))),
            ("prop", "d-phone", 1360, 560, 0.86, scr)]


NO_PLATE_BIKE = ("prop", "d-bike", 1560, 1010, 0.8, {"colour": "#1d1f24"})

STORY = dict(slug="rk54_papa_ne_bheja_hai", thumb=dict(scene=1, face=("beti", "shock", 1660, 620, 1.1),
                                                       text=[("'PAPA NE BHEJA HAI'", "white", 110), ("JAAOGI?", RED, 160)]),
             scenes=[
    # 1 - hook: a stranger knows her name and says Papa is in hospital
    dict(kind="story", layers=gate(("actor", "beti", 820, 480, 0.42, "worried", (1, 0.2), {"pose": "clasp"}),
                                   ("actor", "ajnabi", 1080, 404, 0.51, "worried", (-1, 0.2), {"pose": "gesture", "move": (-60, 0, 0.0, 0.4), "walk": True}),
                                   extra=[NO_PLATE_BIKE]),
         tint=NOON, cam=(1.0, 1.1, 0.5, 0.55), chips=[("DOPAHAR 1:30 · CHHUTTI", "white", "#111", 0)],
         title=[("CHHUTTI 1:30", "white", 110), ("'PAPA HOSPITAL MEIN HAIN!'", YEL, 96)],
         lines=[("ajnabi", "Anjaan Aadmi", "गुड़िया बेटा! मैं तुम्हारे पापा के ऑफ़िस से, सुनील अंकल। पापा का एक्सीडेंट हो गया, हॉस्पिटल में हैं। जल्दी चलो!",
                 ["GUDIYA beta! Main Papa ke OFFICE se, Sunil uncle.", "Papa ka ACCIDENT ho gaya, HOSPITAL mein hain.", "JALDI chalo!"], "man in his thirties, breathless, kind-sounding, hurried"),
                ("beti", "Gudiya", "पापा... हॉस्पिटल में? मम्मी कहाँ हैं?", ["Papa... HOSPITAL mein?", "MUMMY kahaan hain?"], "little girl, scared, voice shaking")]),
    # 2 - he knows too much
    dict(kind="story", layers=[("bg", "d-school-gate:blur"), ("actor", "ajnabi", 960, 560, 1.4, "happy", (-1, 0.2), {"pose": "open"})],
         tint=NOON, cam=(1.0, 1.08, 0.5, 0.45), chips=[("NAAM, SCHOOL, CLASS... SAB PATA? KAISE?", RED, "white", 0.5)],
         lines=[("ajnabi", "Anjaan Aadmi", "मम्मी वहीं हैं, उन्होंने ही भेजा। नीला बैग, क्लास फ़ोर, देखो मुझे सब पता है। चलो, बाइक बाहर है।",
                 ["MUMMY wahin hain, unhone hi bheja.", "NEELA bag, CLASS FOUR, dekho mujhe sab pata hai.", "Chalo, BIKE bahar hai."], "smooth, too sweet, slightly impatient")]),
    dict(kind="choice", hold=2.8, a=("UNCLE KE SAATH JAAO", "Papa hospital mein hain!"), b=("CODE WORD POOCHO", "ghar ka secret shabd"),
         lines=[("narr", "", "आप गुड़िया होते तो? पापा के लिए अंकल के साथ चले जाते... या पहले घर का कोड वर्ड पूछते?",
                 ["Aap Gudiya hote to?", "Papa ke liye UNCLE ke saath chale jaate...", "ya pehle CODE WORD poochhte?"], ASK)]),
    # 4 - Gudiya asks for the code word; he fumbles
    dict(kind="story", layers=gate(("actor", "beti", 780, 480, 0.42, "worried", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "ajnabi", 1000, 404, 0.51, "angry", (-1, 0.2), {"pose": "gesture"}),
                                   extra=[NO_PLATE_BIKE]),
         tint=NOON, cam=(1.15, 1.25, 0.46, 0.5), chips=[("CODE WORD?", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "अगर पापा ने भेजा है, तो हमारा कोड वर्ड बताओ।", ["Agar Papa ne bheja hai,", "to hamara CODE WORD batao."], "little girl, small voice but firm"),
                ("ajnabi", "Anjaan Aadmi", "कोड... वर्ड? अरे बेटा, अभी टाइम नहीं है, पापा वहाँ...", ["CODE... word?", "Arre beta, abhi TIME nahi hai, Papa wahaan..."], "man, caught off guard, irritated"),
                ("beti", "Gudiya", "जो कोड वर्ड नहीं जानता, उसके साथ नहीं जाना। मम्मी ने कहा था!", ["Jo CODE WORD nahi jaanta,", "uske saath NAHI jaana.", "MUMMY ne kaha tha!"], "little girl, stepping back, louder")]),
    # 5 - reveal: he reaches for her, she runs to the guard; he escapes on a bike with no plate
    dict(kind="story", layers=gate(("actor", "beti", 800, 480, 0.42, "shock", (-1, 0.2), {"move": (-150, 0, 0.0, 0.5), "walk": True}),
                                   ("actor", "kaka", 420, 406, 0.51, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "ajnabi", 1150, 404, 0.51, "shock", (1, 0.2), {"move": (300, 0, 0.1, 0.8), "walk": True}),
                                   extra=[NO_PLATE_BIKE]),
         tint=NOON, shake=(6, 0.8), red=True, cam=(1.0, 1.08, 0.5, 0.6), chips=[("BIKE PE NUMBER PLATE NAHI!", RED, "white", 0.8)],
         lines=[("beti", "Gudiya", "चौकीदार काका! ये अंकल मुझे ले जा रहे थे!", ["CHOWKIDAAR Kaka!", "Ye uncle mujhe LE JA rahe the!"], "little girl, running, shouting"),
                ("kaka", "Chowkidaar Kaka", "ऐ! रुको! ... भाग गया। और देखो, बाइक पे नंबर प्लेट भी नहीं!", ["AE! RUKO! ...bhaag gaya.", "Aur dekho, bike pe NUMBER PLATE bhi nahi!"], "old school watchman, shouting, then grim")]),
    # 6 - inside the gate: the teacher and the pickup list
    dict(kind="story", layers=[("bg", "d-school-gate"),
                               ("actor", "teacher", 900, 330, 0.48, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 1080, 402, 0.4, "sad", (-1, 0.2), {"tear": True}),
                               ("actor", "kaka", 1500, 406, 0.51, "worried", (-1, 0.2), {"pose": "phone"})],
         tint=NOON, cam=(1.25, 1.32, 0.55, 0.45), chips=[("PICKUP LIST: MUMMY · PAPA · DADI", "white", "#1f4e8c", 0)],
         lines=[("beti", "Gudiya", "अगर मैं चली जाती तो...?", ["AGAR main chali jaati to...?"], "little girl, crying quietly"),
                ("teacher", "Meena Ma'am", "पर तुम नहीं गईं, यही बहादुरी है। स्कूल सिर्फ़ लिस्ट वालों को बच्चा देता है: मम्मी, पापा और दादी।",
                 ["Par tum NAHI gayin, yahi BAHADURI hai.", "School sirf LIST walon ko bachcha deta hai:", "Mummy, Papa aur DADI."], "teacher, kind, steady, dialling"),
                ("kaka", "Chowkidaar Kaka", "मैं सी सी टी वी निकालता हूँ, और एक सौ बारह पे बता दिया है।", ["Main CCTV nikaalta hoon,", "aur 112 pe bata diya hai."], "old watchman, serious")]),
    # 7 - Mummy on the phone: Papa is fine
    dict(kind="story", layers=phone_close("mummy", "shock", "flat-day:blur", {"screen": "call", "name": "Meena Ma'am (School)", "number": "Class teacher, 4-B"}),
         cam=(1.0, 1.06, 0.45, 0.5), chips=[("PAPA OFFICE MEIN, BILKUL THEEK", "white", "#111", 0.8)],
         lines=[("mummy", "Mummy", "पापा? पापा तो ऑफ़िस में बिल्कुल ठीक हैं, अभी बात हुई! मैंने किसी को नहीं भेजा। मैं दस मिनट में आ रही हूँ।",
                 ["Papa? Papa to OFFICE mein bilkul theek hain!", "Maine KISI ko nahi bheja.", "Main DAS minute mein aa rahi hoon."], "mother, shocked, then shaking with relief")]),
    # 8 - evening, light beat: Papa's "accident" and the silly code word
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "papa", 1100, 520, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 900, 590, 0.46, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 640, 520, 0.56, "relief", (1, 0.2)),
                               ("actor", "beta", 1360, 525, 0.55, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=NIGHT, cam=(1.04, 1.1, 0.5, 0.55), chips=[("SHAAM 7:00 · GHAR", "white", "#111", 0)],
         lines=[("papa", "Papa", "मेरा एक्सीडेंट? मैं तो कैंटीन में समोसा खा रहा था!", ["Mera ACCIDENT?", "Main to CANTEEN mein SAMOSA kha raha tha!"], "father, hugging her, half laughing"),
                ("beti", "Gudiya", "और पता है, उसको हमारा कोड वर्ड 'मोटा पांडा' नहीं पता था!", ["Aur pata hai, use hamara code word", "'MOTA PANDA' nahi pata tha!"], "little girl, proud"),
                ("papa", "Papa", "जो घर में मेरा ही नाम है...", ["Jo ghar mein MERA hi naam hai..."], "father, mock offended"),
                ("beta", "Rahul", "और अब तूने सबके सामने बोल दिया। नया कोड रखना पड़ेगा!", ["Aur ab tune SABKE saamne bol diya.", "NAYA code rakhna padega!"], "teenager laughing")]),
    # 9 - the police visit: how he knew her name
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "police", 1150, 520, 0.56, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 820, 520, 0.56, "sad", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 600, 590, 0.46, "worried", (1, 0.2))],
         cam=(1.0, 1.06, 0.6, 0.5), chips=[("AGLE DIN · POLICE", "white", "#111", 0)],
         lines=[("police", "Inspector", "सी सी टी वी में बाइक दिख गई, हम ढूँढ रहे हैं। ये लोग बच्चे का नाम, स्कूल, क्लास अक्सर सोशल मीडिया से निकालते हैं।",
                 ["CCTV mein BIKE dikh gayi, hum dhoondh rahe hain.", "Ye log bachche ka NAAM, SCHOOL, CLASS", "aksar SOCIAL MEDIA se nikaalte hain."], "inspector, calm, firm"),
                ("mummy", "Mummy", "मैंने ही उसकी स्कूल ड्रेस वाली फ़ोटो डाली थी... नाम और क्लास के साथ।", ["Maine hi uski SCHOOL DRESS wali photo daali thi...", "NAAM aur CLASS ke saath."], "mother, realising, guilty")]),
    # 10 - a week later: Mummy is stuck and sends neighbour Vicky, but forgot to tell the school
    dict(kind="story", layers=gate(("actor", "dost", 1060, 404, 0.51, "happy", (-1, 0.2), {"pose": "gesture"}),
                                   ("actor", "beti", 860, 480, 0.42, "worried", (1, 0.2)),
                                   ("actor", "teacher", 640, 404, 0.5, "worried", (1, 0.2), {"pose": "stop"})),
         tint=NOON, cam=(1.12, 1.2, 0.48, 0.52), chips=[("EK HAFTE BAAD · PADOSI VICKY BHAIYA", "white", "#111", 0)],
         lines=[("dost", "Vicky Bhaiya", "गुड़िया, चलो! मम्मी ट्रैफ़िक में फँसी हैं, मुझे भेजा। कोड वर्ड भी पता है: 'जलेबी जेट'!",
                 ["Gudiya, chalo! Mummy TRAFFIC mein phansi hain,", "mujhe bheja. CODE WORD bhi pata hai:", "'JALEBI JET'!"], "neighbour college boy, cheerful, loud"),
                ("teacher", "Meena Ma'am", "माफ़ कीजिए, आपका नाम पिकअप लिस्ट में नहीं है।", ["Maaf kijiye,", "aapka naam PICKUP LIST mein nahi hai."], "teacher, polite but firm")]),
    dict(kind="choice", hold=2.8, a=("VICKY KO DE DO", "code word sahi, jaan-pehchaan"), b=("PEHLE MUMMY SE PAKKA", "list mein naam nahi"),
         lines=[("narr", "", "कोड वर्ड सही है, विकी भैया जाने-पहचाने हैं। टीचर गुड़िया को भेज दें... या पहले मम्मी से पक्का करें?",
                 ["Code word SAHI hai, Vicky bhaiya jaane-pehchaane hain.", "Teacher bhej dein...", "ya pehle MUMMY se PAKKA karein?"], ASK)]),
    # 12 - the teacher checks with Mummy (and checks his ID)
    dict(kind="story", layers=[("bg", "d-school-gate:blur"), ("actor", "teacher", 960, 560, 1.4, "worried", (1, 0.2), {"pose": "phone"})],
         tint=NOON, cam=(1.0, 1.08, 0.5, 0.45), chips=[("SCHOOL CALL KARKE PAKKA KARTA HAI", YEL, "#111", 0)],
         lines=[("teacher", "Meena Ma'am", "मैम, विकी नाम के लड़के लिस्ट में नहीं हैं। आपने भेजा है? उनका आई डी भी देख रही हूँ।", ["Ma'am, VICKY naam ke ladke LIST mein nahi hain.", "Aapne BHEJA hai?", "Unka ID bhi dekh rahi hoon."], "teacher on the phone, precise")]),
    # 13 - Mummy owns the mistake
    dict(kind="story", layers=phone_close("mummy", "sad", "cabin-day:blur", {"screen": "call", "name": "Meena Ma'am (School)", "number": "Class teacher, 4-B"}),
         cam=(1.04, 1.1, 0.5, 0.5), chips=[("BADLAAV? SCHOOL KO PEHLE BATAO", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "हाँ, मैंने ही भेजा है। ग़लती मेरी, स्कूल को पहले बताना चाहिए था। अभी डायरी ऐप पे लिखकर भेज देती हूँ।",
                 ["Haan, maine hi bheja hai.", "GALTI meri, school ko PEHLE batana chahiye tha.", "Abhi DIARY APP pe likhkar bhejti hoon."], "mother, apologetic, from a car in traffic")]),
    # 14 - walking home: a laugh
    dict(kind="story", layers=[("bg", "street-day"),
                               ("actor", "dost", 760, 520, 0.55, "happy", (1, 0.2), {"move": (120, 0, 0.0, 1.0), "walk": True}),
                               ("actor", "beti", 980, 590, 0.46, "happy", (-1, 0.2), {"move": (120, 0, 0.0, 1.0), "walk": True})],
         cam=(1.0, 1.08, 0.5, 0.55), chips=[("GHAR WAAPAS · SAB PAKKA", "white", "#111", 0)],
         lines=[("dost", "Vicky Bhaiya", "बाप रे, तुम्हारी टीचर तो पूरी सी बी आई है! मेरा आई डी तक देखा!", ["Baap re, tumhari teacher to poori CBI hai!", "Mera ID tak dekha!"], "neighbour college boy, laughing"),
                ("beti", "Gudiya", "इसीलिए तो हम सेफ़ हैं, विकी भैया!", ["Isiliye to hum SAFE hain, Vicky bhaiya!"], "little girl, giggling")]),
    # 15 - night: a new code word only the four of them know
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "mummy", 820, 520, 0.58, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1060, 590, 0.48, "happy", (-1, 0.2), {"pose": "clasp"}),
                               ("glow", 940, 300, 380, "#ffd58a", 0.18)],
         tint=NIGHT, cam=(1.1, 1.18, 0.5, 0.45), chips=[("NAYA CODE WORD · SHHH!", YEL, "#111", 0.6)],
         lines=[("mummy", "Mummy", "आज से हर बदलाव पहले स्कूल को। और नया कोड वर्ड सिर्फ़ हम चार जानेंगे, किसी दोस्त को भी नहीं।",
                 ["Aaj se har BADLAAV pehle SCHOOL ko.", "Aur NAYA code word sirf HUM CHAAR jaanenge,", "kisi DOST ko bhi nahi."], "mother, tender, at bedtime"),
                ("beti", "Gudiya", "ठीक है... (कान में) ...शश्श! सीक्रेट!", ["Theek hai... *kaan mein*...", "SHHH! SECRET!"], "little girl whispering, giggling")]),
    dict(kind="steps", steps_title="SCHOOL PICKUP: YAAD RAKHO",
         steps=["GHAR KA CODE WORD: SIRF PARIVAAR", "CODE NAHI PATA? SAATH MAT JAAO", "'PAPA HOSPITAL MEIN, JALDI' = JAAL",
                "WAAPAS TEACHER YA GUARD KE PAAS", "SCHOOL SIRF LIST WALON KO DE", "BADLAAV? SCHOOL KO PEHLE BATAO",
                "CODE BOLA GAYA? NAYA RAKHO", "PHOTO MEIN SCHOOL KA NAAM NAHI"],
         lines=[("narr", "", "घर में एक कोड वर्ड रखो जो सिर्फ़ परिवार जाने। जो कोड वर्ड न जाने, उसके साथ कभी मत जाओ, चाहे वो कितनी भी जल्दी मचाए या कहे कि पापा हॉस्पिटल में हैं। तुरंत टीचर या गार्ड के पास वापस जाओ। स्कूल बच्चे को सिर्फ़ लिस्ट वाले लोगों को देता है, और माता-पिता कोई भी बदलाव स्कूल को पहले बताएँ। कोड एक बार इस्तेमाल हो जाए, तो नया रखो। और बच्चों की फ़ोटो में स्कूल का नाम, यूनिफ़ॉर्म और क्लास मत दिखाओ।",
                 ["Ghar ka CODE WORD: sirf parivaar.", "Code nahi pata? SAATH mat jaao.", "'Papa hospital mein, JALDI' = JAAL.",
                  "Waapas TEACHER ya GUARD ke paas.", "School sirf LIST walon ko de.", "Badlaav? School ko PEHLE batao.",
                  "Code bola gaya? NAYA rakho.", "Photo mein SCHOOL ka naam nahi."], None)]),
    dict(kind="outro", layers=[("bg", "d-school-gate"),
                               ("actor", "mummy", 560, 404, 0.51, "happy", (1, 0.2)),
                               ("actor", "beti", 760, 480, 0.42, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "teacher", 980, 404, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 1460, 406, 0.51, "happy", (-1, 0.2))],
         tint=NOON, cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("AAPKE GHAR KA CODE WORD HAI?", "white", 92), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में कोड वर्ड है? कोड मत बताना, बस हाँ या ना कमेंट करो, और ये वीडियो हर माता-पिता को भेजो।",
                 ["Aapke ghar mein CODE WORD hai?", "Code mat batana, bas HAAN ya NA comment karo,", "aur ye video har MAATA-PITA ko bhejo."], None)]),
], seo=dict(
    title="'Papa Hospital Mein Hain, Jaldi Chalo!' School Ke Gate Pe Anjaan Uncle 😨🏫 | Raat Ki Kahaani",
    description=("छुट्टी के वक़्त स्कूल के गेट पर एक अंकल दौड़कर आए: 'गुड़िया, तुम्हारे पापा का एक्सीडेंट हो गया, "
                 "मुझे उन्होंने भेजा है, जल्दी चलो!' उन्हें उसका नाम, क्लास, बैग का रंग सब पता था... आप क्या करते?\n\n"
                 "✅ स्कूल पिकअप सुरक्षा:\n"
                 "1. घर में एक कोड वर्ड रखो जो सिर्फ़ परिवार जाने\n"
                 "2. जो कोड वर्ड न जाने, उसके साथ कभी मत जाओ\n"
                 "3. 'पापा हॉस्पिटल में हैं, जल्दी चलो' जैसी जल्दी = जाल\n"
                 "4. तुरंत टीचर या गार्ड के पास वापस जाओ\n"
                 "5. स्कूल बच्चे को सिर्फ़ लिस्ट वाले लोगों को दे\n"
                 "6. माता-पिता कोई भी बदलाव स्कूल को पहले बताएँ\n"
                 "7. कोड एक बार इस्तेमाल हो जाए तो नया रखो\n"
                 "8. बच्चों की फ़ोटो में स्कूल का नाम, यूनिफ़ॉर्म, क्लास मत दिखाओ · ख़तरा: 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #schoolsafety #2danimation"),
    tags=["school pickup safety", "raat ki kahani", "hindi animated story", "family code word", "stranger danger hindi",
          "child kidnapping awareness", "parents safety tips", "112 helpline", "suspense story hindi", "moral story hindi"]))
