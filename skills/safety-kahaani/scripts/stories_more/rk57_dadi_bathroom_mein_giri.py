"""RK-57  Dadi falls in a bathroom locked from inside at 2:40 a.m.; the family wants to break in and lift her at once
(storyboard: storyboards/rk57_dadi_bathroom_mein_giri.md). Advice: St John / Indian Red Cross first aid for a fall in
an older person (talk first, check head, neck, hip, confusion; if hurt do not move, keep warm, call 108, nothing to
eat or drink; if unhurt let her get up slowly with support) and fall prevention."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

DOOR = "e-bath-door"
BATH = "e-bathroom-night"


def dadi_down(x=480, y=880, mood="pain", s=0.55):
    """Dadi lying on the bathroom floor, head towards the door (e-fits with jerk=0: a lying actor drawn whole)."""
    return ("prop", "e-fits", x, y, s, {"style": "dadi", "mood": mood, "rot": 88, "jerk": 0, "look": (1, -0.2), "opts": {"still": True}})


STORY = dict(slug="rk57_dadi_bathroom_mein_giri",
             thumb=dict(scene=7, face=("papa", "shock", 1660, 600, 1.0),
                        text=[("DADI GIR GAYI!", "white", 120), ("UTHA LOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: a thud from behind the bathroom door at 2:40 a.m.
    dict(kind="story", layers=[("bg", DOOR),
                               ("actor", "beti", 560, 520, 0.5, "worried", (1, 0.1)),
                               ("glow", 960, 800, 260, "#fff3c4", 0.35)],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.55), fx=[("thud", 0.3)],
         chips=[("RAAT 2:40 · BATHROOM KA DARWAZA BAND", "white", "#111", 0)],
         title=[("RAAT 2:40", "white", 110), ("DHAMM...!", YEL, 120)],
         lines=[("beti", "Gudiya", "दादी? मैं पानी पीने उठी थी... ये धम्म की आवाज़ कैसी थी?", ["Dadi? Main PAANI peene uthi thi...", "ye DHAMM ki awaaz kaisi thi?"], "little girl, sleepy, then alarmed"),
                ("dadi", "Dadi", "गुड़िया... मैं गिर गई बेटा... उठा नहीं जा रहा...", ["Gudiya... main GIR gayi beta...", "UTHA nahi jaa raha..."], "old woman behind a door, weak, in pain, muffled")]),
    # 2 - the family rushes in; the door is latched from inside; Papa wants to break it
    dict(kind="story", layers=[("bg", DOOR),
                               ("actor", "beti", 420, 520, 0.5, "sad", (1, 0.1), {"pose": "cheeks"}),
                               ("actor", "mummy", 600, 470, 0.56, "shock", (1, 0.1), {"move": (60, 0, 0, 0.4), "walk": True}),
                               ("actor", "papa", 1300, 460, 0.58, "shock", (-1, 0.1), {"pose": "stop", "move": (-120, 0, 0, 0.4), "walk": True}),
                               ("actor", "beta", 1560, 470, 0.56, "worried", (-1, 0.1), {"move": (-80, 0, 0.1, 0.5), "walk": True}),
                               ("glow", 960, 800, 260, "#fff3c4", 0.35)],
         tint=NIGHT, cam=(1.04, 1.14, 0.6, 0.5), shake=(5, 1.2), fx=[("knock", 0.6)],
         chips=[("KUNDI ANDAR SE LAGI HAI", RED, "white", 0.3)],
         lines=[("papa", "Papa", "माँ! दरवाज़ा अंदर से बंद है! हटो, मैं धक्का मारकर तोड़ता हूँ!", ["MAA! Darwaza ANDAR se band hai!", "Hato, main DHAKKA maarke todta hoon!"], "son, panicking, shoulder to the door"),
                ("mummy", "Mummy", "जल्दी कीजिए! माँजी की आवाज़ बहुत धीमी है!", ["JALDI kijiye!", "Maaji ki AWAAZ bahut dheemi hai!"], "woman, frightened")]),
    dict(kind="choice", hold=2.8, a=("DHAKKA MAARO", "darwaza todo, jaldi andar"), b=("PEHLE BAAT KARO", "Dadi kahaan giri hain?"),
         lines=[("narr", "", "आप क्या करते? सीधा धक्का मारकर दरवाज़ा तोड़ते... या पहले दादी से पूछते कि वो कहाँ गिरी हैं?",
                 ["Aap kya karte? Seedha DHAKKA maarke todte...", "ya pehle Dadi se POOCHHTE", "ki woh KAHAAN giri hain?"], ASK)]),
    # 4 - Rahul stops him and talks through the door
    dict(kind="story", layers=[("bg", DOOR + ":blur"),
                               ("actor", "beta", 960, 330, 1.0, "worried", (1, 0.0), {"pose": "stop"})],
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("PEHLE BAAT KARO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "रुको पापा! दादी, आप दरवाज़े से कितनी दूर हो? हाथ-पैर हिल रहे हैं?", ["RUKO Papa! Dadi, aap darwaze se", "KITNI door ho?", "Haath-pair HIL rahe hain?"], "teenager, firm, then gentle, ear to the door"),
                ("dadi", "Dadi", "बिल्कुल दरवाज़े से लगी हूँ बेटा... सिर यहीं है... कूल्हे में बहुत दर्द है...", ["Bilkul DARWAZE se lagi hoon beta...", "SIR yahin hai...", "KULHE mein bahut dard hai..."], "old woman, weak, muffled, in pain")]),
    # 5 - reveal (inside): Dadi lies right behind the door; a kick would have slammed it into her head
    dict(kind="story", layers=[("bg", BATH), dadi_down(),
                               ("glow", 160, 460, 300, "#ff5a4a", 0.25)],
         tint=(60, 0, 0, 0.25), red=True, cam=(1.0, 1.18, 0.22, 0.75), fx=[("thud", 0.9, -4)],
         chips=[("DARWAZE KE THEEK PEECHHE DADI", RED, "white", 0), ("AGAR DHAKKA MAARTE...", "white", "#111", 0.8)],
         lines=[("beta", "Rahul", "धक्का मारते तो दरवाज़ा सीधा दादी के सिर पर लगता!", ["DHAKKA maarte to darwaza", "seedha DADI ke sir par lagta!"], "teenager, horrified, voice from outside"),
                ("dadi", "Dadi", "मत तोड़ना... बस आराम से खोलो।", ["Mat TODNA...", "bas AARAAM se kholo."], "old woman, faint")]),
    # 6 - opening the latch from outside with a thin steel scale
    dict(kind="story", layers=[("bg", DOOR),
                               ("actor", "papa", 600, 460, 0.58, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "beta", 1240, 520, 0.5, "worried", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 1460, 470, 0.56, "worried", (-1, 0.1), {"pose": "pray"})],
         tint=NIGHT, cam=(1.0, 1.12, 0.6, 0.6), fx=[("door_open", 2.6)],
         chips=[("PATLI STEEL SCALE SE KUNDI KHISKAAO", "white", "#111", 0)],
         lines=[("beta", "Rahul", "कुंडी पतली है। स्टील की स्केल दरार से डालकर धीरे-धीरे खिसका रहा हूँ... बस!", ["KUNDI patli hai. STEEL ki scale", "daraar se daalke dheere KHISKA raha hoon...", "BAS!"], "teenager, concentrating, then relieved"),
                ("papa", "Papa", "खुल गया! माँ, हम आ गए!", ["KHUL gaya!", "MAA, hum aa gaye!"], "son, breathless")]),
    # 7 - inside: Papa wants to lift her straight up to the bed
    dict(kind="story", layers=[("bg", BATH), dadi_down(),
                               ("actor", "papa", 900, 440, 0.6, "shock", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("actor", "mummy", 1150, 450, 0.58, "worried", (-1, 0.3), {"pose": "cheeks"}),
                               ("actor", "beti", 1380, 560, 0.46, "sad", (-1, 0.2), {"pose": "clasp"})],
         tint=NIGHT, cam=(1.04, 1.1, 0.45, 0.6),
         chips=[("GEELA FARSH · ANDHERA", RED, "white", 0)],
         lines=[("papa", "Papa", "चलो माँ, उठिए! राहुल, पैर पकड़, सीधा बिस्तर पर ले चलते हैं!", ["Chalo Maa, UTHIYE!", "Rahul, PAIR pakad,", "seedha BISTAR par le chalte hain!"], "son, urgent, bending to lift her"),
                ("dadi", "Dadi", "आह... धीरे...!", ["Aah... DHEERE...!"], "old woman crying out in pain")]),
    dict(kind="choice", hold=2.8, a=("TURANT UTHAO", "bistar pe litao"), b=("PEHLE JAANCHO", "sir, gardan, kulha, hosh"),
         lines=[("narr", "", "आप क्या करते? दादी को तुरंत उठाकर बिस्तर पर ले जाते... या पहले जाँचते कि चोट कहाँ है?",
                 ["Aap kya karte? Turant UTHAAKE bistar pe...", "ya pehle JAANCHTE ki chot kahaan hai?"], ASK)]),
    # 9 - Mummy checks: head, neck, confusion, hip; the leg is short and turned out
    dict(kind="story", layers=[("bg", BATH), dadi_down(mood="sad"),
                               ("actor", "mummy", 900, 525, 0.46, "worried", (-1, 0.2), {"sit": "floor", "pose": "open"}),
                               ("actor", "beta", 1240, 450, 0.58, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=NIGHT, cam=(1.0, 1.12, 0.35, 0.7),
         chips=[("SIR? GARDAN? KULHA? HOSH?", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "माँजी, सिर पर चोट लगी? गर्दन में दर्द? अच्छा बताइए, आज कौन सा दिन है?", ["Maaji, SIR par chot lagi? GARDAN mein dard?", "Achha bataiye, aaj KAUN sa din hai?"], "woman kneeling, calm, slow"),
                ("dadi", "Dadi", "बुधवार... सिर ठीक है। पर ये दायाँ कूल्हा... हाथ मत लगाना।", ["BUDHWAAR... sir theek hai.", "Par ye daayaan KULHA... haath mat lagana."], "old woman, clear but in pain"),
                ("beta", "Rahul", "देखो, दायाँ पैर छोटा लग रहा है और बाहर को मुड़ा है। ये कूल्हे की हड्डी हो सकती है।", ["Dekho, daayaan pair CHHOTA lag raha hai,", "BAAHAR ko muda hai.", "Ye KULHE ki haddi ho sakti hai."], "teenager, quiet, serious")]),
    # 10 - reveal + right move: lifting would have shifted the broken bone; keep still, warm, call 108
    dict(kind="story", layers=[("bg", BATH + ":blur"),
                               ("actor", "papa", 960, 330, 1.0, "sad", (1, 0.0), {"pose": "clutch"})],
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.45), red=True,
         chips=[("JHATKE SE UTHAATE TO TOOTI HADDI KHISAKTI", RED, "white", 0)],
         lines=[("papa", "Papa", "और मैं इसे झटके से खड़ा करने वाला था... टूटी हड्डी और खिसक जाती।", ["Aur main JHATKE se khada karne wala tha...", "TOOTI haddi aur khisak jaati."], "son, shaken, quiet"),
                ("beta", "Rahul", "अब हिलाना नहीं। कंबल ओढ़ाओ, फ़र्श ठंडा है। मैं एक सौ आठ लगाता हूँ।", ["Ab HILAANA nahi.", "KAMBAL odhaao, farsh thanda hai.", "Main 108 lagata hoon."], "teenager, steady, dialling")]),
    # 11 - light beat: Dadi's priorities
    dict(kind="story", layers=[("bg", BATH), dadi_down(mood="happy"),
                               ("prop", "e-blanket", 770, 880, 1.0, {"w": 420}),
                               ("actor", "beti", 980, 560, 0.46, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "mummy", 1240, 450, 0.58, "relief", (-1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.16, 0.3, 0.62),
         chips=[("KAMBAL · HILAANA NAHI · 108 AA RAHI HAI", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "एम्बुलेंस आ रही है? पहले मेरा दाँत का सेट लाओ! बिना दाँत के सब क्या सोचेंगे?", ["AMBULANCE aa rahi hai?", "Pehle mera DAANT ka set lao!", "Bina daant ke sab kya SOCHENGE?"], "old woman, comic, fussy despite the pain"),
                ("beti", "Gudiya", "दादी, एम्बुलेंस में कोई सेल्फ़ी नहीं लेता!", ["Dadi, AMBULANCE mein", "koi SELFIE nahi leta!"], "little girl giggling"),
                ("mummy", "Mummy", "हा हा... ला देती हूँ माँजी, बस आप हिलना मत।", ["Ha ha... la deti hoon Maaji,", "bas aap HILNA mat."], "woman laughing softly")]),
    # 12 - escalation: Papa brings a painkiller and hot haldi-doodh
    dict(kind="story", layers=[("bg", "kitchen-night"),
                               ("prop", "pills", 1250, 760, 1.0, {}),
                               ("actor", "papa", 900, 450, 0.6, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "beta", 1500, 460, 0.58, "worried", (-1, 0.2), {"pose": "phone"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.55),
         chips=[("DARD KI GOLI? HALDI-DOODH?", RED, "white", 0)],
         lines=[("papa", "Papa", "माँ को बहुत दर्द है। ये दर्द की गोली और गरम हल्दी वाला दूध दे देता हूँ।", ["Maa ko bahut DARD hai.", "Ye DARD ki goli aur garam", "HALDI wala doodh de deta hoon."], "son, caring, hurried")]),
    dict(kind="choice", hold=2.6, a=("GOLI + DOODH DO", "dard kam hoga"), b=("KUCH MAT DO", "108 aane tak"),
         lines=[("narr", "", "आप क्या करते? दर्द की गोली और दूध देते... या एम्बुलेंस आने तक कुछ भी नहीं?",
                 ["Aap kya karte? Dard ki GOLI aur doodh...", "ya ambulance aane tak KUCH nahi?"], ASK)]),
    # 14 - the 108 call-taker's advice: nothing by mouth; surgery may be needed
    dict(kind="story", layers=[("bg", "kitchen-night"),
                               ("actor", "beta", 760, 460, 0.58, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 1180, 450, 0.6, "sad", (-1, 0.2), {"pose": "clasp"})],
         tint=NIGHT, cam=(1.06, 1.12, 0.35, 0.5),
         chips=[("108: KUCH KHILAANA-PILAANA NAHI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा रुको! एक सौ आठ वाले कह रहे हैं, कुछ खिलाना-पिलाना नहीं। ऑपरेशन लग सकता है, पेट खाली चाहिए।", ["Papa RUKO! 108 wale keh rahe hain,", "kuch KHILAANA-PILAANA nahi.", "OPERATION lag sakta hai, pet KHAALI chahiye."], "teenager, phone at ear, urgent"),
                ("papa", "Papa", "ठीक है... दवाई वही, जो डॉक्टर देंगे।", ["Theek hai...", "DAWAI wahi, jo DOCTOR denge."], "son, putting the glass down")]),
    # 15 - hospital: the doctor confirms a broken hip, and why the family did right
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "dadi", 1520, 620, 0.55, "sad", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1020, 450, 0.58, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 620, 450, 0.6, "worried", (1, 0.2)),
                               ("actor", "mummy", 380, 460, 0.58, "worried", (1, 0.2), {"pose": "pray"})],
         cam=(1.0, 1.08, 0.5, 0.5), fx=[("siren", 0.0, -14)],
         chips=[("SUBAH 4:10 · HOSPITAL", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "कूल्हे की हड्डी टूटी है। अच्छा किया जो खींचकर उठाया नहीं, और कुछ खिलाया नहीं।", ["KULHE ki haddi tooti hai.", "Achha kiya jo KHEENCHKE uthaya nahi,", "aur kuch KHILAYA nahi."], "doctor, calm, kind"),
                ("doctor", "Doctor", "आज ही ऑपरेशन हो सकता है। बुज़ुर्ग गिरें और दर्द न हो, तब भी धीरे, कुर्सी के सहारे उठने दें।", ["Aaj hi OPERATION ho sakta hai.", "Dard NA ho, tab bhi DHEERE,", "KURSI ke sahare uthne dein."], "doctor, clear")]),
    # 16 - the doctor asks why she fell; the real causes
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "doctor", 1100, 450, 0.58, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 760, 460, 0.58, "sad", (1, 0.2)),
                               ("actor", "beti", 540, 560, 0.46, "sad", (1, 0.2))],
         cam=(1.08, 1.16, 0.45, 0.45),
         chips=[("ANDHERA · GEELA FARSH · ANDAR KI KUNDI", RED, "white", 0)],
         lines=[("doctor", "Doctor", "रात को अँधेरा, गीला फ़र्श, और अंदर की कुंडी। बुज़ुर्गों के लिए ये तीनों ख़तरनाक हैं।", ["Raat ko ANDHERA, GEELA farsh,", "aur andar ki KUNDI.", "Buzurgon ke liye ye teenon KHATARNAAK hain."], "doctor, serious, kind"),
                ("beti", "Gudiya", "तो दादी अब दरवाज़ा बंद ही न करें?", ["To Dadi ab darwaza", "BAND hi na karein?"], "little girl, curious")]),
    # 17 - three weeks later: the bathroom made safe (light beat)
    dict(kind="story", layers=[("bg", "e-bathroom-safe"),
                               ("actor", "dadi", 1000, 470, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 720, 450, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 1460, 560, 0.46, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.55, 0.55),
         chips=[("TEEN HAFTE BAAD", "white", "#111", 0), ("MAT · GRAB BAR · NIGHT LIGHT · GHANTI", YEL, "#111", 0.6)],
         lines=[("papa", "Papa", "फिसलन वाली चटाई, पकड़ने को रॉड, रात की बत्ती, घंटी, और ताला जो बाहर से भी खुलता है।", ["ANTI-SKID mat, pakadne ko ROD,", "raat ki BATTI, GHANTI,", "aur taala jo BAAHAR se bhi khulta hai."], "son, proud, showing it off"),
                ("dadi", "Dadi", "मेरा बाथरूम तो फ़ाइव स्टार होटल बन गया!", ["Mera bathroom to", "FIVE STAR hotel ban gaya!"], "old woman, delighted"),
                ("beti", "Gudiya", "पर घंटी सिर्फ़ ज़रूरत पर, दादी! चाय मँगवाने के लिए नहीं!", ["Par GHANTI sirf zaroorat par, Dadi!", "CHAI mangwaane ke liye nahi!"], "little girl, teasing, laughing")]),
    # 18 - warm close in the living room
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "dadi", 760, 470, 0.56, "happy", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1060, 460, 0.58, "relief", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.12, 0.45, 0.5),
         chips=[("PHONE JEB MEIN · DARWAZA SIRF BHIDAAO", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "उस रात तू न रोकता, तो दरवाज़ा मेरे सिर पर लगता। अब फ़ोन जेब में, और दरवाज़ा बस भिड़ाऊँगी।", ["Us raat tu na ROKTA, to darwaza mere sir pe lagta.", "Ab PHONE jeb mein,", "aur darwaza bas BHIDAAUNGI."], "grandmother, warm, emotional"),
                ("beta", "Rahul", "और गिरो तो चिल्लाना, हम आ जाएँगे, पर उठाएँगे सोच-समझकर।", ["Aur giro to CHILLAANA, hum aa jaayenge,", "par uthaayenge SOCH-SAMAJHKAR."], "teenager, smiling, hugging her")]),
    dict(kind="steps", steps_title="BUZURG GIRE TO: YAAD RAKHO",
         steps=["UTHAANE KI JALDI MAT", "PEHLE BAAT: SIR · GARDAN · KULHA · HOSH", "DARD? HILAO MAT · KAMBAL · 108", "KUCH KHILAO-PILAO MAT",
                "DARD NAHI? DHEERE, KURSI KE SAHARE", "ANTI-SKID MAT · GRAB BAR · NIGHT LIGHT", "KUNDI JO BAAHAR SE KHULE", "PHONE / GHANTI HAMESHA PAAS"],
         lines=[("narr", "", "बुज़ुर्ग गिर जाएँ तो उठाने की जल्दी मत करो। पहले बात करो: सिर पर चोट, गर्दन या कूल्हे में दर्द, या उलझन तो नहीं? दर्द हो, पैर मुड़ा हो, या होश ठीक न हो, तो उन्हें हिलाओ मत, कंबल से गरम रखो और एक सौ आठ पर कॉल करो। एम्बुलेंस आने तक कुछ खिलाओ-पिलाओ मत। चोट न हो तो धीरे-धीरे, कुर्सी के सहारे खुद उठने दो। घर में फिसलन रोकने वाली चटाई, पकड़ने को रॉड और रात की बत्ती लगाओ। बाथरूम में ऐसा ताला हो जो बाहर से खुल सके, और फ़ोन या घंटी हमेशा पास रहे।",
                 ["Uthaane ki JALDI mat.", "Pehle BAAT: sir, gardan, kulha, hosh.", "Dard? HILAAO mat, kambal, 108.", "Kuch KHILAAO-PILAAO mat.",
                  "Dard nahi? DHEERE, kursi ke sahare.", "ANTI-SKID mat, grab bar, night light.", "Kundi jo BAAHAR se khule.", "PHONE ya ghanti hamesha PAAS."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 560, 470, 0.56, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 800, 450, 0.6, "happy", (1, 0.2)),
                               ("actor", "mummy", 1020, 460, 0.58, "happy", (-1, 0.2)),
                               ("actor", "beta", 1240, 460, 0.58, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1440, 560, 0.46, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAP UTHAATE YA JAANCHTE?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर के बाथरूम में कुंडी कैसी है? कमेंट में बताओ, और ये वीडियो घर के बुज़ुर्गों तक पहुँचाओ।",
                 ["Aapke bathroom mein KUNDI kaisi hai?", "COMMENT mein batao, aur ye video BUZURGON tak pahunchao."], None)]),
], seo=dict(
    title="Raat 2:40, Dadi Bathroom Mein Giri! Darwaza Todoge Ya Pehle Baat? 😨🚿 | Raat Ki Kahaani",
    description=("रात के 2:40 बजे बाथरूम से 'धम्म' की आवाज़... दादी गिर गईं और दरवाज़ा अंदर से बंद है! "
                 "पापा धक्का मारकर दरवाज़ा तोड़ना चाहते हैं, फिर दादी को झट से उठाना चाहते हैं। आप क्या करते?\n\n"
                 "✅ बुज़ुर्ग गिर जाएँ तो (फ़र्स्ट-एड सलाह):\n"
                 "1. उठाने की जल्दी मत करो, पहले बात करो\n"
                 "2. जाँचो: सिर पर चोट, गर्दन या कूल्हे में दर्द, उलझन\n"
                 "3. दर्द, मुड़ा पैर या होश ठीक नहीं? हिलाओ मत, कंबल से गरम रखो, 108 पर कॉल\n"
                 "4. एम्बुलेंस आने तक कुछ खिलाओ-पिलाओ मत\n"
                 "5. चोट नहीं? धीरे-धीरे, कुर्सी के सहारे खुद उठने दो\n"
                 "6. फिसलन रोकने वाली चटाई, ग्रैब बार, रात की बत्ती\n"
                 "7. बाथरूम का ताला ऐसा जो बाहर से खुल सके; बंद दरवाज़े के पीछे कोई गिरा हो तो धक्का मत मारो\n"
                 "8. फ़ोन या घंटी हमेशा पास\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #elderlycare #fallprevention #2danimation"),
    tags=["fall in elderly", "dadi gir gayi", "hip fracture first aid", "bathroom safety elderly", "raat ki kahani",
          "hindi animated story", "grab bar anti skid mat", "108 ambulance", "suspense story hindi", "moral story hindi"]))
