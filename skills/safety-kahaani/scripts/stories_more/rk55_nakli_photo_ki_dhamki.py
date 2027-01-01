"""RK-55  a morphed photo and a blackmail demand at midnight (storyboard: storyboards/rk55_nakli_photo_ki_dhamki.md)
Handled gently: the edited photo is never shown (blurred and stamped). Lesson: it is not her fault; don't pay or reply;
don't delete, take screenshots; tell parents / a trusted adult; report on the platform, then block; report at
cybercrime.gov.in (Women/Child section, anonymous allowed) and 1930; StopNCII.org (18+) helps stop the image spreading;
a "hacker" who wants money to delete it is a second scam."""
import stories as S
from stories import YEL, RED, NIGHT, ASK


def flat(*actors, bg="flat-midnight"):
    return [("bg", bg), ("glow", 520, 560, 360, "#bcd4ff", 0.12), *actors]


def phone_close(style, mood, scr, bg="flat-midnight:blur", x=560, opts=None, at=(1360, 560, 0.86)):
    return [("bg", bg), ("actor", style, x, 430, 1.15, mood, (1, 0.2), dict({"pose": "phone"}, **(opts or {}))),
            ("prop", "d-phone", *at, scr), ("glow", at[0], at[1], 420, "#bcd4ff", 0.16)]


THREAT = {"screen": "chat", "title": "+91 7XXXX XXX43", "msgs": [("img", "NAKLI · EDITED"), ("in", "Kal 10 baje tak 10,000 bhejo"),
                                                                ("in", "Warna ye photo college group mein")]}
MORE = {"screen": "chat", "title": "+91 7XXXX XXX43", "msgs": [("out", "Bhej diye 8,000"), ("in", "Shabaash. Ab 20,000 aur"),
                                                               ("in", "Warna...")]}
HACKER = {"screen": "chat", "title": "'Cyber Expert' +91 8XXXX", "msgs": [("in", "Main hacker hoon. Rs 5,000 do"),
                                                                         ("in", "Uska phone hack karke photo hata dunga")]}
REPORT = {"screen": "report", "title": "cybercrime.gov.in", "msgs": [("off", "Financial fraud"), ("on", "Women / Child related crime"),
                                                                     ("on", "Report anonymously (naam chhupa ke)"), ("off", "Track your complaint")]}

STORY = dict(slug="rk55_nakli_photo_ki_dhamki", thumb=dict(scene=1, face=("beti", "sad", 1660, 620, 1.1),
                                                           text=[("NAKLI PHOTO,", "white", 130), ("ASLI DHAMKI!", RED, 150)]),
             scenes=[
    # 1 - hook: an unknown number sends Riya an edited photo of herself
    dict(kind="story", layers=phone_close("beti", "shock", THREAT, opts={"tear": True}, at=(1500, 650, 0.78)), tint=NIGHT, cam=(1.0, 1.07, 0.55, 0.5),
         chips=[("RAAT 11:50 · ANJAAN NUMBER", "white", "#111", 0)],
         title=[("RAAT 11:50", "white", 110), ("ANJAAN NUMBER SE PHOTO...", YEL, 96)],
         lines=[("beti", "Riya", "ये... ये मैं नहीं हूँ। चेहरा मेरी डी पी वाला है, पर ये फ़ोटो... किसने बनाई?",
                 ["Ye... ye MAIN nahi hoon.", "Chehra meri DP wala hai,", "par ye photo... KISNE banayi?"], "eighteen-year-old girl, whispering, shaking")]),
    # 2 - the blackmailer's voice note
    dict(kind="story", layers=[("bg", "office-night:blur"), ("actor", "nakli", 960, 560, 1.45, "angry", (-1, 0.2), {"pose": "phone"})],
         tint=(0, 0, 0, 0.45), red=True, cam=(1.0, 1.08, 0.5, 0.45), chips=[("VOICE NOTE · DHAMKI", RED, "white", 0)],
         lines=[("nakli", "Anjaan Number", "कल सुबह दस बजे तक दस हज़ार भेजो, वरना ये फ़ोटो तुम्हारे कॉलेज ग्रुप और रिश्तेदारों को। किसी को बताया, तो अभी भेज दूँगा।",
                 ["Kal subah DAS baje tak DAS HAZAAR bhejo,", "warna ye photo tumhare COLLEGE group mein.", "Kisi ko BATAYA, to abhi bhej dunga."], "man in a voice note, cold, slow, threatening")]),
    # 3 - alone with it: the piggy-bank plan
    dict(kind="story", layers=flat(("prop", "pillow", 480, 790, 0.55, {}),
                                   ("actor", "beti", 680, 462, 0.5, "sad", (1, 0.2), {"sit": True, "pose": "clutch", "tear": True})),
         tint=NIGHT, cam=(1.12, 1.22, 0.38, 0.52), chips=[("AKELI · DARI HUI", "white", "#111", 0)],
         lines=[("beti", "Riya", "गुल्लक में आठ हज़ार हैं... चुपचाप दे देती हूँ, बात ख़त्म। मम्मी-पापा को पता चला तो क्या सोचेंगे...",
                 ["GULLAK mein AATH hazaar hain...", "chupchaap de deti hoon, baat KHATAM.", "MUMMY-PAPA ko pata chala to kya sochenge..."], "girl, crying softly, talking to herself")]),
    dict(kind="choice", hold=2.8, a=("CHUPKE SE PAISE DE DO", "baat yahin khatam"), b=("GHAR PE BATAO", "Mummy-Papa ko sab"),
         lines=[("narr", "", "आप रिया होते तो? चुपके से पैसे देकर बात ख़त्म करते... या घर पर सब बता देते?",
                 ["Aap Riya hote to?", "CHUPKE se paise dekar baat khatam...", "ya GHAR pe sab bata dete?"], ASK)]),
    # 5 - Rahul finds her crying
    dict(kind="story", layers=flat(("actor", "beti", 800, 590, 0.48, "sad", (1, 0.2), {"pose": "phone", "tear": True}),
                                   ("actor", "beta", 1080, 520, 0.56, "worried", (-1, 0.2), {"pose": "stop"})),
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5), chips=[("BHAIYA JAAGA", "white", "#111", 0)],
         lines=[("beta", "Rahul", "रिया? रो क्यों रही है? ...दिखा। पैसे मत देना! एक बार दिए तो ये हर हफ़्ते माँगेगा।",
                 ["Riya? Ro kyun rahi hai? ...DIKHA.", "PAISE mat dena!", "Ek baar diye to ye HAR HAFTE maangega."], "older brother, gentle, then firm"),
                ("beti", "Riya", "पर सबको भेज देगा तो?", ["Par SABKO bhej dega to?"], "girl, sobbing")]),
    # 6 - reveal: what paying would have bought
    dict(kind="story", layers=[("bg", "flat-midnight:blur"), ("prop", "d-phone", 960, 560, 0.95, MORE)],
         tint=(0, 0, 0, 0.35), red=True, cam=(1.0, 1.1, 0.5, 0.45), chips=[("PAISE DIYE TO? AUR MAANG", RED, "white", 0)],
         lines=[("beta", "Rahul", "मेरे कॉलेज में एक लड़के ने दिए थे। पहले आठ, फिर बीस, फिर पचास। फ़ोटो फिर भी नहीं हटी।",
                 ["Mere college mein ek ladke ne DIYE the.", "Pehle AATH, phir BEES, phir PACHAAS.", "Photo phir bhi NAHI hati."], "brother, quiet, serious"),
                ("beta", "Rahul", "इसीलिए अकेले नहीं। चल, मम्मी-पापा के पास।", ["Isiliye AKELE nahi.", "Chal, MUMMY-PAPA ke paas."], "brother, holding out his hand")]),
    # 7 - parents: it is not your fault
    dict(kind="story", layers=flat(("actor", "beti", 820, 590, 0.48, "sad", (1, 0.2), {"tear": True}),
                                   ("actor", "mummy", 1040, 520, 0.56, "sad", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "papa", 1290, 520, 0.56, "worried", (-1, 0.2)),
                                   ("actor", "beta", 560, 520, 0.55, "worried", (1, 0.2)), bg="flat-night"),
         tint=NIGHT, cam=(1.08, 1.14, 0.58, 0.5), chips=[("TERI GALTI NAHI", YEL, "#111", 0.6)],
         lines=[("beti", "Riya", "ग़लती मेरी है... मैंने डी पी पब्लिक रखी थी।", ["GALTI meri hai...", "maine DP PUBLIC rakhi thi."], "girl, ashamed, barely audible"),
                ("mummy", "Mummy", "तेरी ग़लती बिल्कुल नहीं। ग़लती उस मुजरिम की है जिसने फ़ोटो बिगाड़ी। तू बताने आई, यही सबसे बड़ी बात है।",
                 ["Teri galti BILKUL nahi.", "Galti us MUJRIM ki hai jisne photo bigaadi.", "Tu BATAANE aayi, yahi sabse badi baat hai."], "mother, hugging her, fierce and tender"),
                ("papa", "Papa", "हम तेरे साथ हैं। अब इसे हम सब मिलकर संभालेंगे।", ["Hum TERE SAATH hain.", "Ab ise hum sab MILKAR sambhalenge."], "father, steady")]),
    # 8 - Papa's first instinct: delete it all
    dict(kind="story", layers=flat(("actor", "papa", 1100, 520, 0.58, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "beti", 840, 590, 0.48, "worried", (1, 0.2), {"pose": "phone"}), bg="flat-night"),
         tint=NIGHT, cam=(1.18, 1.26, 0.55, 0.45), chips=[("DELETE KAREIN?", "white", "#111", 0)],
         lines=[("papa", "Papa", "अभी के अभी सब डिलीट कर, नंबर ब्लॉक कर, और भूल जा। गंदगी फ़ोन में रखनी ही क्यों?",
                 ["Abhi ke abhi sab DELETE kar,", "number BLOCK kar, aur BHOOL ja.", "Gandagi phone mein rakhni hi kyun?"], "father, angry at the criminal, protective")]),
    dict(kind="choice", hold=2.8, a=("DELETE KARO, BHOOL JAAO", "jaldi khatam"), b=("SABOOT RAKHO, REPORT", "screenshot, phir block"),
         lines=[("narr", "", "आप क्या करते? सब डिलीट करके भूल जाते... या पहले सबूत बचाकर रिपोर्ट करते?",
                 ["Aap kya karte?", "Sab DELETE karke bhool jaate...", "ya pehle SABOOT bachaakar REPORT?"], ASK)]),
    # 10 - Rahul: evidence first
    dict(kind="story", layers=[("bg", "flat-night:blur"), ("actor", "beta", 960, 560, 1.4, "worried", (1, 0.2), {"pose": "stop"})],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.45), chips=[("PEHLE SCREENSHOT · JAWAB NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "डिलीट मत करो पापा! पहले स्क्रीनशॉट: नंबर, प्रोफ़ाइल, हर मैसेज, टाइम। जवाब बिल्कुल नहीं। यही सबूत पुलिस के काम आएँगे।",
                 ["DELETE mat karo Papa! Pehle SCREENSHOT:", "number, profile, har message, TIME.", "JAWAB bilkul nahi. Yahi SABOOT kaam aayenge."], "brother, urgent, clear")]),
    # 11 - light beat: Papa's screenshot
    dict(kind="story", layers=flat(("actor", "papa", 900, 520, 0.58, "shock", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 1150, 590, 0.48, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "mummy", 640, 520, 0.56, "happy", (1, 0.2)),
                                   ("glow", 930, 420, 200, "#ffffff", 0.5), bg="flat-night"),
         tint=NIGHT, cam=(1.0, 1.06, 0.55, 0.5), chips=[("KLIK!", "white", "#111", 0.3)],
         lines=[("papa", "Papa", "स्क्रीनशॉट... ये बटन? ...ये फ़्लैश क्यों चमका?", ["SCREENSHOT... ye button?", "...ye FLASH kyun chamka?"], "father, fumbling, confused"),
                ("beti", "Riya", "पापा! ये आपकी नाक की सेल्फ़ी है!", ["Papa! Ye aapki NAAK ki selfie hai!"], "girl, laughing through tears for the first time"),
                ("papa", "Papa", "अरे, ये भी सबूत है, कि मैं कोशिश कर रहा हूँ!", ["Arre, ye bhi SABOOT hai,", "ki main KOSHISH kar raha hoon!"], "father, joking, relieved to see her laugh")]),
    # 12 - reporting: platform, then cybercrime.gov.in Women/Child section, 1930
    dict(kind="story", layers=phone_close("beta", "worried", REPORT, bg="flat-night:blur", opts={"pose": "point", "dir": 1}),
         tint=NIGHT, cam=(1.0, 1.06, 0.6, 0.5), chips=[("REPORT · PHIR BLOCK", "white", "#0b3d6e", 0)],
         lines=[("beta", "Rahul", "पहले ऐप में अकाउंट रिपोर्ट, फिर ब्लॉक। और साइबरक्राइम डॉट गॉव डॉट इन पर 'विमेन-चाइल्ड' वाला हिस्सा, नाम छुपाकर भी रिपोर्ट होती है।",
                 ["Pehle APP mein account REPORT, phir BLOCK.", "Aur cybercrime.gov.in pe 'WOMEN-CHILD' wala hissa,", "NAAM chhupa ke bhi report hoti hai."], "brother, typing, calm"),
                ("papa", "Papa", "और उन्नीस सौ तीस पर कॉल भी कर देता हूँ।", ["Aur 1930 par CALL bhi kar deta hoon."], "father, dialling")]),
    # 13 - StopNCII
    dict(kind="story", layers=flat(("actor", "mummy", 860, 520, 0.58, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "beti", 1100, 590, 0.48, "relief", (-1, 0.2)), bg="flat-midnight"),
         tint=NIGHT, cam=(1.14, 1.2, 0.52, 0.48), chips=[("STOPNCII.ORG (18+)", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "स्टॉप एन सी आई आई: फ़ोटो की एक डिजिटल पहचान बनती है, फ़ोटो ख़ुद कहीं नहीं जाती। फिर बड़े प्लेटफ़ॉर्म उसे फैलने से रोकते हैं।",
                 ["StopNCII: photo ki ek DIGITAL PEHCHAAN banti hai,", "photo KHUD kahin nahi jaati.", "Phir bade PLATFORM use phailne se rokte hain."], "mother, reading carefully, relieved"),
                ("beti", "Riya", "मैं अठारह की हूँ, तो मैं ख़ुद कर सकती हूँ।", ["Main ATHAARAH ki hoon,", "to main KHUD kar sakti hoon."], "girl, steadier now")]),
    # 14 - a second trap: the "hacker"
    dict(kind="story", layers=phone_close("beti", "worried", HACKER, bg="flat-day:blur"), cam=(1.0, 1.07, 0.55, 0.5),
         chips=[("AGLI SUBAH · NAYA NUMBER", RED, "white", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("nakli", "'Cyber Expert'", "मैडम, मैं हैकर हूँ। पाँच हज़ार दो, उस आदमी का फ़ोन हैक करके फ़ोटो हमेशा के लिए हटा दूँगा।",
                 ["Madam, main HACKER hoon.", "PAANCH hazaar do,", "uska phone hack karke photo HATA dunga."], "smooth man on a call, overly confident")]),
    dict(kind="choice", hold=2.8, a=("HACKER KO PAISE", "photo hata dega"), b=("OFFICIAL RAASTA", "police, platform: muft"),
         lines=[("narr", "", "अब क्या? 'हैकर' को पैसे देकर फ़ोटो हटवाते... या सिर्फ़ सरकारी और प्लेटफ़ॉर्म के रास्ते?",
                 ["Ab kya?", "'HACKER' ko paise dekar photo hatwaate...", "ya sirf OFFICIAL raaste?"], ASK)]),
    # 16 - Riya calls it out herself
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 820, 590, 0.48, "angry", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1080, 520, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 560, 520, 0.56, "relief", (1, 0.2))],
         cam=(1.0, 1.08, 0.5, 0.5), chips=[("PAISE MAANGNE WALA 'HACKER' = DOOSRA FRAUD", YEL, "#111", 0)],
         lines=[("beti", "Riya", "ये भी फ़्रॉड है। फ़ोटो हटाने के सही रास्ते मुफ़्त हैं: प्लेटफ़ॉर्म, स्टॉप एन सी आई आई, पुलिस। इसका भी स्क्रीनशॉट, और ब्लॉक।",
                 ["Ye bhi FRAUD hai.", "Photo hataane ke sahi raaste MUFT hain:", "platform, StopNCII, POLICE.", "Iska bhi SCREENSHOT, aur BLOCK."], "girl, firm, in control"),
                ("beta", "Rahul", "वाह! कल रात वाली रिया कहाँ गई?", ["WAAH! Kal raat wali Riya kahaan gayi?"], "brother, proud, teasing")]),
    # 17 - police: the case is strong; shame belongs to the criminal
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               ("actor", "police", 1080, 520, 0.56, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 820, 590, 0.48, "relief", (1, 0.2)),
                               ("actor", "papa", 580, 520, 0.56, "worried", (1, 0.2))],
         cam=(1.04, 1.1, 0.5, 0.55), chips=[("CYBER CELL · SHIKAYAT DARJ", "white", "#111", 0)],
         lines=[("police", "Inspector", "शिकायत दर्ज हो गई, नंबर ट्रेस हो रहा है। आपने पैसे नहीं दिए, कुछ डिलीट नहीं किया, इसलिए केस मज़बूत है।",
                 ["SHIKAYAT darj ho gayi, number TRACE ho raha hai.", "Aapne PAISE nahi diye, kuch DELETE nahi kiya,", "isliye case MAZBOOT hai."], "inspector, calm, reassuring"),
                ("police", "Inspector", "और बेटी, शर्म उस आदमी को आनी चाहिए, तुम्हें नहीं।", ["Aur beti, SHARM us aadmi ko aani chahiye,", "TUMHE nahi."], "inspector, kind, firm")]),
    # 18 - warm close at home
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 1240, 520, 0.56, "happy", (-1, 0.2)),
                               ("actor", "mummy", 1020, 520, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 780, 590, 0.48, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 540, 520, 0.55, "happy", (1, 0.2))],
         cam=(1.06, 1.12, 0.6, 0.5), chips=[("TEEN DIN BAAD · GROUP MEIN KUCH NAHI AAYA", "white", "#111", 0)],
         lines=[("beti", "Riya", "थैंक यू... आप लोगों ने डाँटा नहीं।", ["THANK YOU...", "aap logon ne DAANTA nahi."], "girl, emotional, smiling"),
                ("mummy", "Mummy", "तू कुछ भी हो, कभी भी, हमें बता सकती है। हम हमेशा तेरे साथ हैं।", ["Tu kuch bhi ho, KABHI bhi, humein bata sakti hai.", "Hum HAMESHA tere saath hain."], "mother, warm")]),
    dict(kind="steps", steps_title="NAKLI PHOTO DHAMKI: YAAD RAKHO",
         steps=["TUMHAARI GALTI NAHI · GALTI MUJRIM KI", "PAISE MAT DO · JAWAB MAT DO", "DELETE NAHI · PEHLE SCREENSHOT",
                "GHAR PE YA BHAROSEMAND BADE KO BATAO", "PLATFORM PE REPORT · PHIR BLOCK", "CYBERCRIME.GOV.IN (WOMEN/CHILD) · 1930",
                "STOPNCII.ORG SE PHOTO ROKO", "PAISE MAANGNE WALA 'HACKER' = FRAUD"],
         lines=[("narr", "", "किसी ने आपकी फ़ोटो बिगाड़कर धमकी दी है, तो याद रखो, ग़लती आपकी नहीं, मुजरिम की है। पैसे मत दो, जवाब मत दो, एक बार देने से माँग बढ़ती ही है। कुछ डिलीट मत करो, पहले नंबर, प्रोफ़ाइल और मैसेज के स्क्रीनशॉट लो। घर पर या किसी भरोसेमंद बड़े को बताओ। ऐप में अकाउंट रिपोर्ट करो, फिर ब्लॉक। साइबरक्राइम डॉट गॉव डॉट इन पर विमेन-चाइल्ड वाले हिस्से में रिपोर्ट करो, नाम छुपाकर भी, और उन्नीस सौ तीस पर कॉल करो। अठारह से ऊपर हो तो स्टॉप एन सी आई आई फ़ोटो को फैलने से रोकने में मदद करता है। और जो 'हैकर' पैसे लेकर फ़ोटो हटाने का वादा करे, वो भी फ़्रॉड है।",
                 ["Tumhaari GALTI nahi, galti MUJRIM ki.", "PAISE mat do, JAWAB mat do.", "DELETE nahi, pehle SCREENSHOT.",
                  "GHAR pe ya bharosemand BADE ko batao.", "Platform pe REPORT, phir BLOCK.", "cybercrime.gov.in (Women/Child) · 1930.",
                  "STOPNCII.org se photo roko.", "Paise maangne wala 'HACKER' = FRAUD."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "beta", 520, 520, 0.55, "happy", (1, 0.2)),
                               ("actor", "beti", 760, 590, 0.48, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "mummy", 1000, 520, 0.56, "happy", (-1, 0.2)),
                               ("actor", "papa", 1240, 520, 0.56, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("BACHCHE BATA SAKEN, AISA GHAR BANAO", "white", 84), ("SHARE KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपके बच्चे आपसे कुछ भी बता सकते हैं? ये वीडियो हर परिवार और हर कॉलेज ग्रुप में भेजो, और कमेंट में अपनी राय लिखो।",
                 ["Kya aapke bachche aapse KUCH BHI bata sakte hain?", "Ye video har PARIVAAR tak bhejo,", "aur COMMENT mein apni raay likho."], None)]),
], seo=dict(
    title="Nakli Photo, Asli Dhamki! 'Paise Bhejo Warna Sabko Bhej Dunga' 😨📱 | Raat Ki Kahaani",
    description=("रात 11:50, रिया के फ़ोन पर अनजान नंबर से उसकी ही बिगाड़ी हुई फ़ोटो आई: 'कल दस बजे तक दस हज़ार भेजो, "
                 "वरना कॉलेज ग्रुप में डाल दूँगा।' वो चुपचाप पैसे देने वाली थी... आप क्या करते?\n\n"
                 "✅ मॉर्फ़्ड / नकली फ़ोटो से ब्लैकमेल हो तो:\n"
                 "1. आपकी ग़लती नहीं, ग़लती मुजरिम की है\n"
                 "2. पैसे मत दो, जवाब मत दो; देने से माँग बढ़ती है\n"
                 "3. कुछ डिलीट मत करो: नंबर, प्रोफ़ाइल, मैसेज के स्क्रीनशॉट लो\n"
                 "4. घर पर या किसी भरोसेमंद बड़े को बताओ\n"
                 "5. ऐप/प्लेटफ़ॉर्म पर अकाउंट रिपोर्ट करो, फिर ब्लॉक\n"
                 "6. cybercrime.gov.in पर 'Women/Child related crime' में रिपोर्ट (नाम छुपाकर भी) · हेल्पलाइन 1930\n"
                 "7. StopNCII.org (18+) फ़ोटो को बड़े प्लेटफ़ॉर्म पर फैलने से रोकता है; 18 से कम हो तो Take It Down (takeitdown.ncmec.org)\n"
                 "8. पैसे लेकर फ़ोटो हटाने वाला 'हैकर' भी फ़्रॉड है\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #cybersafety #sextortion #2danimation"),
    tags=["morphed photo blackmail", "raat ki kahani", "hindi animated story", "sextortion awareness", "stopncii",
          "cyber safety for girls", "cybercrime.gov.in", "1930 helpline", "suspense story hindi", "moral story hindi"]))
