"""RK-77  exam stress: Rahul's best friend's 1:40 a.m. messages sound like goodbyes (storyboard: storyboards/rk77_dost_ke_alvida_message.md)

Handled with care (Tele-MANAS / WHO guidance): no method, no self-harm shown; the choices are about Rahul's response
(joke it off vs ask directly and stay; keep the secret vs tell an adult); hopeful ending; marks are not your worth."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

CALM = (20, 30, 70, 0.22)

MSGS = [("Kal ka chapter ho gaya?", True),
        ("Bhai, sab mujhse thak gaye hain", False),
        ("Meri cycle aur books tu rakh lena", False),
        ("Thanks for everything. Bye", False)]


def study(*actors, phone_glow=True):
    """Rahul's room at 1:40 a.m.: desk lamp pool, optional phone glow on his face."""
    lay = [("bg", "i-study-room"), ("glow", 1050, 470, 330, "#fff1c4", 0.45)]
    if phone_glow:
        lay.append(("glow", 600, 520, 200, "#8fbfff", 0.35))
    return lay + list(actors)


def aman_room(*actors):
    return [("bg", "flat-midnight"), ("glow", 700, 560, 260, "#8fbfff", 0.3)] + list(actors)


STORY = dict(slug="rk77_dost_ke_alvida_message", thumb=dict(scene=2, face=("beta", "shock", 1660, 600, 1.0),
                                                            text=[("DOST KA 'BYE'", "white", 120), ("MAZAAK YA MADAD?", RED, 130)]),
             scenes=[
    # 1 - hook: 1:40 a.m., revising, and his best friend is online
    dict(kind="story", layers=study(("actor", "beta", 560, 560, 0.56, "worried", (1, 0.2), {"pose": "phone"})),
         tint=NIGHT, cam=(1.0, 1.08, 0.35, 0.5), chips=[("RAAT 1:40 · PRE-BOARDS SE 3 DIN PEHLE", "white", "#111", 0)],
         title=[("RAAT 1:40", "white", 110), ("DOST KA MESSAGE...", YEL, 100)],
         lines=[("beta", "Rahul", "पौने दो बजे अमन ऑनलाइन? ये तो दस बजे सो जाता है...", ["Paune do baje AMAN online?", "Ye to DUS baje so jaata hai..."], "teenage boy, tired, puzzled, whispering at night"),
                ("beta", "Rahul", "ये क्या लिखा है इसने?", ["Ye KYA likha hai isne?"], "teenage boy, voice dropping, uneasy")]),
    # 2 - the messages, big on screen
    dict(kind="story", layers=[("bg", "i-study-room:blur"), ("prop", "i-chat", 960, 470, 0.86, {"name": "Aman", "msgs": MSGS, "time": "1:42 AM"})],
         tint=CALM, cam=(1.0, 1.12, 0.5, 0.45), chips=[("AMAN · 1:42 AM", "white", "#111", 0)],
         lines=[("beta", "Rahul", "'सब मुझसे थक गए हैं'... 'मेरी साइकिल और किताबें तू रख लेना'...", ["'Sab mujhse THAK gaye hain'...", "'Meri CYCLE aur books tu rakh lena'..."], "teenage boy reading slowly, worried"),
                ("beta", "Rahul", "'थैंक्स फ़ॉर एवरीथिंग, बाय'? ये अलविदा जैसा क्यों लग रहा है?", ["'Thanks for everything, BYE'?", "Ye ALVIDA jaisa kyun lag raha hai?"], "teenage boy, a chill in his voice")]),
    # 3 - the temptation: it's just exam drama
    dict(kind="story", layers=study(("actor", "beta", 760, 600, 0.6, "worried", (-1, 0.1), {"pose": "phone"})),
         tint=NIGHT, cam=(1.06, 1.0, 0.45, 0.5), angle="high",
         lines=[("beta", "Rahul", "शायद पेपर का टेंशन है, ड्रामा कर रहा है। 'हाहा, सो जा' लिख देता हूँ...", ["Shayad PAPER ka tension hai, DRAMA kar raha hai.", "'Haha, SO JA' likh deta hoon..."], "teenage boy, trying to brush it off, unsure"),
                ("beta", "Rahul", "सुबह तक ठीक हो जाएगा... है ना?", ["SUBAH tak theek ho jaayega...", "hai na?"], "teenage boy, doubtful, quiet")]),
    dict(kind="choice", hold=2.8, a=("MAZAAK SAMJHO", "'haha, so ja' likh do"), b=("ABHI BAAT KARO", "call karo, seedha poochho"),
         lines=[("narr", "", "आप राहुल होते तो क्या करते? इसे मज़ाक समझकर सो जाते... या अभी फ़ोन करके सीधे पूछते?",
                 ["Aap Rahul hote to kya karte?", "Ise MAZAAK samajhkar so jaate...", "ya ABHI phone karke seedhe POOCHHTE?"], ASK)]),
    # 5 - reveal: the joke, typed and deleted
    dict(kind="story", layers=[("bg", "i-study-room:blur"),
                               ("prop", "i-chat", 960, 470, 0.86, {"name": "Aman", "msgs": MSGS[1:] + [("haha drama mat kar, so ja", True)], "time": "1:44 AM", "status": "last seen 1:43 AM"})],
         tint=(60, 0, 0, 0.25), red=True, cam=(1.1, 1.0, 0.5, 0.45), chips=[("MAZAAK = WOH CHUP HO JAATA", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "नहीं... अगर मैं हँसा, तो वो फिर कभी किसी को कुछ नहीं बताएगा।", ["Nahi... agar main HANSA,", "to woh phir kabhi KISI ko kuch nahi batayega."], "teenage boy, stopping himself, firm whisper"),
                ("beta", "Rahul", "डिलीट। ऐसी बातें मज़ाक नहीं होतीं। फ़ोन करता हूँ।", ["DELETE. Aisi baatein MAZAAK nahi hotin.", "PHONE karta hoon."], "teenage boy, decided, dialling")]),
    # 6 - the call: ask directly, kindly
    dict(kind="story", layers=study(("actor", "beta", 620, 600, 0.62, "worried", (1, 0.1), {"pose": "phone"})),
         tint=NIGHT, cam=(1.0, 1.1, 0.3, 0.45), chips=[("SEEDHA, PYAAR SE POOCHHO", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -12)],
         lines=[("beta", "Rahul", "अमन, मैंने तेरे मैसेज पढ़े। मैं सीधे पूछूँगा, बुरा मत मानना।", ["Aman, maine tere MESSAGE padhe.", "Main SEEDHE poochhunga, bura mat maanna."], "teenage boy on the phone, gentle, steady"),
                ("beta", "Rahul", "क्या तू ख़ुद को नुकसान पहुँचाने की सोच रहा है?", ["Kya tu KHUD ko nuksaan pahunchane", "ki SOCH raha hai?"], "teenage boy, soft, serious, not afraid of the question")]),
    # 7 - Aman in the dark: he says it
    dict(kind="story", layers=aman_room(("actor", "sunny", 520, 520, 0.5, "sad", (1, 0.3), {"pose": "phone", "tear": True, "sit": True})),
         tint=NIGHT, cam=(1.12, 1.02, 0.3, 0.55), chips=[("AMAN KA GHAR · 1:46 AM", "white", "#111", 0)],
         lines=[("sunny", "Aman", "...पता नहीं यार। बस लगता है सब ख़त्म हो जाए। मॉक में इकसठ आए।", ["...Pata nahi yaar. Bas lagta hai", "sab KHATAM ho jaaye.", "MOCK mein iksath aaye."], "teenage boy, crying quietly, exhausted"),
                ("sunny", "Aman", "पापा ने दो दिन से बात नहीं की। मैं किसी काम का नहीं।", ["Papa ne do din se BAAT nahi ki.", "Main kisi KAAM ka nahi."], "teenage boy, broken voice")]),
    # 8 - listen, don't judge, don't lecture
    dict(kind="story", layers=study(("actor", "beta", 900, 600, 0.6, "sad", (-1, 0.15), {"pose": "phone"})),
         tint=NIGHT, cam=(1.0, 1.1, 0.6, 0.5), chips=[("SUNO · JUDGE MAT KARO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "मैं सुन रहा हूँ, अमन। तू बोलता रह। तू जैसा महसूस कर रहा है, वो सच्चा है।", ["Main SUN raha hoon, Aman. Tu bolta reh.", "Tu jaisa MEHSOOS kar raha hai, woh sachcha hai."], "teenage boy, calm, warm, unhurried"),
                ("beta", "Rahul", "पर सुन, मार्क्स तेरा नंबर हैं, तू नहीं। तू मेरा सबसे अच्छा दोस्त है।", ["Par sun, MARKS tera number hain, TU nahi.", "Tu mera sabse ACHCHHA dost hai."], "teenage boy, gentle, with feeling")]),
    # 9 - the second trap: "promise you won't tell"
    dict(kind="story", layers=aman_room(("actor", "sunny", 760, 520, 0.5, "shock", (1, 0.2), {"pose": "phone", "sit": True})),
         tint=NIGHT, cam=(1.0, 1.15, 0.42, 0.5), angle="low",
         lines=[("sunny", "Aman", "किसी को मत बताना, राहुल! प्रॉमिस कर। पापा और ग़ुस्सा होंगे।", ["KISI ko mat batana, Rahul! PROMISE kar.", "Papa aur GUSSA honge."], "teenage boy, panicking, pleading"),
                ("beta", "Rahul", "अमन...", ["Aman..."], "teenage boy, torn, a long breath")]),
    dict(kind="choice", hold=2.8, a=("PROMISE NIBHAO", "raaz rakho, chup raho"), b=("BADON KO BATAO", "Mummy-Papa ko jagao"),
         lines=[("narr", "", "दोस्त ने वादा माँगा है। आप राज़ रखते... या अभी किसी बड़े को बताते?",
                 ["Dost ne WAADA maanga hai.", "Aap RAAZ rakhte...", "ya ABHI kisi bade ko batate?"], ASK)]),
    # 11 - he stays on the line and wakes his parents (light beat: Papa wakes up "revising")
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "beta", 760, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1060, 610, 0.62, "shock", (-1, 0.2)),
                               ("actor", "papa", 1320, 620, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})],
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.5), chips=[("FONE CHALU · AMAN LINE PE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "मम्मी, पापा, उठो! अमन लाइन पे है, उसने वादा माँगा था, पर ये वादा तोड़ना पड़ेगा।", ["Mummy, Papa, UTHO! Aman LINE pe hai.", "Usne WAADA maanga tha,", "par ye waada TODNA padega."], "teenage boy, urgent but quiet, holding the phone"),
                ("papa", "Papa", "हँ? क्या? मैं... मैं तो पढ़ रहा था!", ["Hanh? KYA? Main...", "main to PADH raha tha!"], "father jolting awake, confused, comic"),
                ("mummy", "Mummy", "आप पढ़ नहीं, खर्राटे ले रहे थे। बोल बेटा, क्या हुआ?", ["Aap padh nahi, KHARRAATE le rahe the.", "Bol beta, kya HUA?"], "mother, brisk, then instantly serious")]),
    # 12 - the parents take it seriously
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "mummy", 820, 610, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1080, 610, 0.6, "sad", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 560, 620, 0.62, "worried", (1, 0.2), {"pose": "phone"})],
         tint=NIGHT, cam=(1.08, 1.0, 0.45, 0.5), chips=[("AISA RAAZ, RAAZ NAHI HOTA", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "तूने बिल्कुल सही किया। ऐसी बात राज़ नहीं होती, ये मदद माँगने की आवाज़ है।", ["Tune bilkul SAHI kiya. Aisi baat RAAZ nahi hoti,", "ye MADAD maangne ki awaaz hai."], "mother, calm, proud, serious"),
                ("papa", "Papa", "मैं अमन की मम्मी को फ़ोन करता हूँ। तू उससे बात करता रह, उसे अकेला मत छोड़ना।", ["Main Aman ki MUMMY ko phone karta hoon.", "Tu usse BAAT karta reh,", "use AKELA mat chhodna."], "father, fully awake now, steady")]),
    # 13 - reveal: Aman's mother had no idea; she reaches him
    dict(kind="story", layers=aman_room(("actor", "sunny", 600, 520, 0.5, "sad", (1, 0.2), {"tear": True, "sit": True}),
                                        ("actor", "aurat", 1100, 560, 0.5, "shock", (-1, 0.2), {"pose": "open", "move": (-130, 0, 0, 0.6), "walk": True})),
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.5), chips=[("CHUP REHTA TO AMAN AKELA REHTA", RED, "white", 0.2)], fx=[("door_open", 0.0, -8)],
         lines=[("aurat", "Aman ki Mummy", "अमन! बेटा... तू अकेले ये सब सह रहा था? मुझे बताया क्यों नहीं?", ["AMAN! Beta... tu AKELE ye sab seh raha tha?", "Mujhe BATAYA kyun nahi?"], "mother, rushing in, frightened, loving"),
                ("sunny", "Aman", "सॉरी मम्मी... मुझे लगा आप सब मुझसे थक गए हो।", ["SORRY Mummy...", "mujhe laga aap sab mujhse THAK gaye ho."], "teenage boy sobbing, relieved"),
                ("aurat", "Aman ki Mummy", "पागल! मार्क्स से कुछ नहीं होता। तू है, तो सब है।", ["Paagal! MARKS se kuch nahi hota.", "TU hai, to SAB hai."], "mother hugging her son, crying, firm")]),
    # 14 - Tele-MANAS: the counsellor on the line
    dict(kind="story", layers=[("bg", "office-night"),
                               ("actor", "doctor", 960, 600, 0.62, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("glow", 900, 560, 260, "#cfe2ff", 0.3)],
         tint=CALM, cam=(1.0, 1.1, 0.5, 0.45), chips=[("TELE-MANAS 14416 · MUFT · 24x7", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -14)],
         lines=[("doctor", "Tele-MANAS Counsellor", "टेली-मानस, मैं सुन रही हूँ। आपने बिल्कुल सही समय पर फ़ोन किया।", ["TELE-MANAS, main SUN rahi hoon.", "Aapne bilkul SAHI samay pe phone kiya."], "calm kind counsellor on a helpline, slow and reassuring"),
                ("doctor", "Tele-MANAS Counsellor", "आज रात उसे अकेला मत छोड़िए, पास बैठिए। कल हम मिलकर आगे की मदद तय करेंगे।", ["Aaj raat use AKELA mat chhodiye, PAAS baithiye.", "Kal hum milkar aage ki MADAD tay karenge."], "counsellor, gentle, clear"),
                ("doctor", "Tele-MANAS Counsellor", "और अगर कभी तुरंत ख़तरा लगे, तो एक सौ बारह।", ["Aur agar kabhi TURANT khatra lage,", "to EK SAU BAARAH."], "counsellor, firm and calm")]),
    # 15 - next morning, classroom: a teacher who gets it (light beat: the cycle)
    dict(kind="story", layers=[("bg", "i-classroom"),
                               ("actor", "teacher", 1380, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "sunny", 760, 620, 0.58, "relief", (1, 0.2)),
                               ("actor", "beta", 1000, 620, 0.58, "happy", (-1, 0.2))],
         cam=(1.0, 1.08, 0.6, 0.5), chips=[("AGLI SUBAH · CLASS 10-B", "white", "#111", 0)],
         lines=[("teacher", "Rekha Ma'am", "अमन, प्री-बोर्ड एक प्रैक्टिस है, ज़िंदगी का फ़ैसला नहीं। मन भारी हो, तो मुझसे बात करना।", ["Aman, PRE-BOARD ek practice hai,", "zindagi ka FAISLA nahi.", "Mann bhaari ho, to mujhse BAAT karna."], "kind schoolteacher, warm, a little strict"),
                ("sunny", "Aman", "राहुल, वो साइकिल वाली बात भूल जा।", ["Rahul, woh CYCLE wali baat bhool ja."], "teenage boy, shy, a small smile"),
                ("beta", "Rahul", "भूल गया। वैसे भी उसकी चेन टूटी हुई है। मुझे साइकिल नहीं, तू चाहिए।", ["Bhool gaya. Waise bhi uski CHAIN tooti hui hai.", "Mujhe cycle nahi, TU chahiye."], "teenage boy, teasing, then warm; both laugh")]),
    # 16 - emotional close at home: the parents' promise
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "papa", 760, 610, 0.62, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1020, 620, 0.6, "happy", (-1, 0.2)),
                               ("actor", "mummy", 1260, 610, 0.62, "happy", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.06, 1.0, 0.5, 0.5), chips=[("SHAAM · GHAR", "white", "#111", 0)],
         lines=[("papa", "Papa", "राहुल, एक बात सुन। तेरे नंबर जो भी आएँ, हम तेरे साथ हैं। मन भारी हो, तो रात के तीन बजे भी जगा देना।", ["Rahul, ek baat sun. Tere NUMBER jo bhi aayein,", "hum tere SAATH hain.", "Mann bhaari ho, to raat TEEN baje bhi jaga dena."], "father, warm, emotional, sincere"),
                ("beta", "Rahul", "...खर्राटों के बीच में भी?", ["...KHARRAATON ke beech mein bhi?"], "teenage boy, teasing gently"),
                ("papa", "Papa", "हाँ, खर्राटों के बीच में भी।", ["Haan, KHARRAATON ke beech mein bhi."], "father laughing, hugging his son")]),
    dict(kind="steps", steps_title="DOST KI AWAAZ SUNO",
         steps=["'BYE' JAISE MESSAGE? SERIOUSLY LO", "SEEDHA, PYAAR SE POOCHHO", "SUNO · JUDGE YA LECTURE NAHI", "USE AKELA MAT CHHODO",
                "RAAZ NAHI: BADE KO BATAO", "TELE-MANAS 14416 · MUFT · 24x7", "TURANT KHATRA? 112", "MARKS TUMHARI KEEMAT NAHI"],
         lines=[("narr", "", "अगर कोई दोस्त कहे कि सब उससे थक गए हैं, या अपनी चीज़ें बाँटने लगे, तो इसे मज़ाक मत समझो। सीधे और प्यार से पूछो कि क्या वो ख़ुद को नुकसान पहुँचाने की सोच रहा है; पूछने से ख़तरा नहीं बढ़ता। बिना टोके, बिना भाषण दिए सुनो। उसे अकेला मत छोड़ो, और ये बात राज़ मत रखो: माता-पिता, टीचर या किसी भरोसेमंद बड़े को तुरंत बताओ। टेली-मानस एक चार चार एक छह पर मुफ़्त, चौबीसों घंटे बात हो सकती है, और तुरंत ख़तरा हो तो एक सौ बारह। और माता-पिता, बच्चों से दबाव की बात कीजिए: नंबर उनकी कीमत नहीं।",
                 ["'Bye' jaise message? SERIOUSLY lo.", "SEEDHA, pyaar se POOCHHO.", "SUNO, judge ya lecture NAHI.", "Use AKELA mat chhodo.",
                  "RAAZ nahi: BADE ko batao.", "TELE-MANAS 14416, muft, 24x7.", "Turant KHATRA? 112.", "MARKS tumhari keemat NAHI."], None)]),
    dict(kind="outro", layers=[("bg", "i-classroom"),
                               ("actor", "teacher", 1400, 600, 0.6, "happy", (-1, 0.2)),
                               ("actor", "sunny", 820, 620, 0.58, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1060, 620, 0.58, "happy", (-1, 0.2), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKA DOST KAISA HAI?", "white", 100), ("AAJ POOCHHO", YEL, 130)],
         lines=[("narr", "", "आज अपने किसी दोस्त से पूछिए: तू सच में ठीक है? और ये वीडियो उन सबको भेजिए जिनके घर में बोर्ड एग्ज़ाम हैं।",
                 ["Aaj apne kisi dost se poochhiye: tu SACH mein theek hai?", "Ye video BOARD EXAM wale gharon ko bhejiye."], None)]),
], seo=dict(
    title="Raat 1:40, Dost Ka 'Bye' Message! Mazaak Samjhoge Ya Baat Karoge? 📱💙 | Raat Ki Kahaani",
    description=("प्री-बोर्ड से तीन दिन पहले, रात 1:40 बजे राहुल के सबसे अच्छे दोस्त अमन के मैसेज आते हैं: 'सब मुझसे थक गए हैं', "
                 "'मेरी साइकिल तू रख लेना', 'थैंक्स फ़ॉर एवरीथिंग, बाय'। मज़ाक समझकर सो जाएँ... या अभी बात करें? "
                 "और जब दोस्त कहे 'किसी को मत बताना', तब?\n\n"
                 "✅ जब कोई दोस्त अलविदा जैसी बातें करे (Tele-MANAS / WHO की सलाह):\n"
                 "1. 'सब थक गए', चीज़ें बाँटना, 'बाय' जैसे मैसेज: इन्हें गंभीरता से लो\n"
                 "2. सीधे और प्यार से पूछो कि क्या वो ख़ुद को नुकसान पहुँचाने की सोच रहा है; पूछने से ख़तरा नहीं बढ़ता\n"
                 "3. बिना टोके, बिना भाषण दिए सुनो\n"
                 "4. उसे अकेला मत छोड़ो; बात करते रहो\n"
                 "5. ये राज़ नहीं: माता-पिता, टीचर या भरोसेमंद बड़े को तुरंत बताओ\n"
                 "6. Tele-MANAS 14416 (या 1-800-891-4416): मुफ़्त, 24x7, कई भाषाओं में\n"
                 "7. तुरंत ख़तरा हो तो 112\n"
                 "8. माता-पिता: बच्चों से दबाव की बात करें; नंबर उनकी कीमत नहीं\n\n"
                 "अगर आप ख़ुद ऐसा महसूस कर रहे हैं, तो अभी 14416 पर बात करें। आप अकेले नहीं हैं।\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #examstress #telemanas #2danimation"),
    tags=["exam stress friend help", "raat ki kahani", "hindi animated story", "tele manas 14416", "board exam pressure",
          "mental health hindi", "help a friend in distress", "suspense story hindi", "moral story hindi", "student wellbeing"]))
