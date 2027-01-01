"""RK-58  A classmate has a seizure (fits) at the school annual function; people push a spoon into his mouth and hold a
shoe to his nose (storyboard: storyboards/rk58_function_mein_mirgi_ka_daura.md). Advice: seizure first aid as taught by
the Indian Red Cross / St John / WHO epilepsy guidance (time it, clear hard things, cushion the head, nothing in the
mouth, do not hold down, recovery position after, stay till fully awake; 108 for >5 min, repeat, injury, first fit)."""
import stories as S
from stories import YEL, RED, ASK

HALL = "e-school-hall"


def kabir(jerk=8, mood="pain", x=640, y=880, s=0.55, rot=90):
    """Kabir on the hall floor: jerking (jerk>0) or lying still on his side (jerk=0)."""
    return ("prop", "e-fits", x, y, s, {"style": "sunny", "mood": mood, "rot": rot, "jerk": jerk, "look": (1, -0.3)})


def stage_lights(k=0.4):
    return [("glow", 420, 140, 260, "#ff4fd8", k, True), ("glow", 1160, 140, 260, "#4fd2ff", k, True),
            ("glow", 760, 140, 240, "#fff07a", k * 0.8, True), ("glow", 1500, 140, 240, "#7aff8a", k * 0.8, True)]


STORY = dict(slug="rk58_function_mein_mirgi_ka_daura",
             thumb=dict(scene=3, face=("teacher", "shock", 1660, 600, 1.0),
                        text=[("MUNH MEIN CHAMMACH?", "white", 110), ("YA KUCH NAHI?", RED, 140)]),
             scenes=[
    # 1 - hook: Kabir has not slept, the flashing lights hurt his eyes
    dict(kind="story", layers=[("bg", HALL), *stage_lights(0.45),
                               ("actor", "sunny", 820, 300, 0.42, "worried", (1, 0.1), {"pose": "cheeks"}),
                               ("actor", "beta", 1100, 300, 0.42, "happy", (-1, 0.1), {"pose": "open"})],
         cam=(1.0, 1.1, 0.5, 0.42),
         chips=[("SUBAH 10:15 · SCHOOL HALL", "white", "#111", 0)],
         title=[("VAARSHIK UTSAV", "white", 110), ("PARDA UTHNE WALA HAI...", YEL, 90)],
         lines=[("sunny", "Kabir", "यार राहुल, रात भर लाइनें रटीं, सोया ही नहीं... ये चमकती लाइट आँखों में चुभ रही है।", ["Yaar Rahul, raat bhar LINES ratin,", "SOYA hi nahi...", "ye chamakti LIGHT aankhon mein chubh rahi hai."], "teen boy, tired, rubbing his eyes"),
                ("beta", "Rahul", "बस पाँच मिनट का नाटक, फिर कैंटीन के समोसे!", ["Bas PAANCH minute ka natak,", "phir canteen ke SAMOSE!"], "teenager, cheerful, nudging him")]),
    # 2 - Kabir freezes mid-line, stares, and goes down
    dict(kind="story", layers=[("bg", HALL), *stage_lights(0.7),
                               ("actor", "sunny", 900, 300, 0.42, "shock", (0, 0.4), {"still": True, "move": (40, 30, 0.5, 0.9)}),
                               ("actor", "beta", 1180, 300, 0.42, "shock", (-1, 0.1), {"pose": "stop"}),
                               ("actor", "teacher", 300, 500, 0.55, "shock", (1, 0.1), {"pose": "cheeks"})],
         cam=(1.0, 1.2, 0.5, 0.4), tilt=(0, -4), fx=[("thud", 2.6)],
         chips=[("KABIR KI AANKHEIN THAHAR GAYIN...", RED, "white", 0.4)],
         lines=[("sunny", "Kabir", "भारत... की... आज़ादी... की... कहानी...", ["Bhaarat... ki...", "AAZAADI... ki... kahaani..."], "teen boy, words slowing down, blank, trailing off"),
                ("teacher", "Ma'am", "कबीर? कबीर! अरे, गिर गया!", ["KABIR? Kabir!", "Arre, GIR gaya!"], "teacher shouting, alarmed")]),
    # 3 - hall floor: the fit; Ma'am calls for a spoon
    dict(kind="story", layers=[("bg", HALL), kabir(9),
                               ("prop", "stool", 470, 1010, 1.0, {"colour": "#c0392b"}),
                               ("prop", "stool", 1380, 1010, 1.0, {"colour": "#c0392b"}),
                               ("actor", "teacher", 1180, 500, 0.55, "shock", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("actor", "aurat", 1560, 500, 0.55, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 300, 490, 0.56, "shock", (1, 0.3), {"pose": "stop"})],
         cam=(1.04, 1.16, 0.45, 0.7), shake=(6, None), red=True,
         chips=[("DAURA! HAATH-PAIR JHATAK RAHE HAIN", RED, "white", 0)],
         lines=[("teacher", "Ma'am", "मिर्गी का दौरा! चम्मच लाओ! मुँह में डालो, वरना जीभ कट जाएगी!", ["MIRGI ka daura! CHAMMACH lao!", "Munh mein daalo,", "warna JEEBH kat jaayegi!"], "teacher panicking, shouting"),
                ("aurat", "Ek Mummy", "हाँ हाँ, मेरे टिफ़िन में स्टील का चम्मच है!", ["Haan haan, mere TIFFIN mein", "STEEL ka chammach hai!"], "parent woman, frantic, digging in her bag")]),
    dict(kind="choice", hold=2.8, a=("MUNH MEIN CHAMMACH", "jeebh bachegi"), b=("MUNH MEIN KUCH NAHI", "na chammach, na ungli"),
         lines=[("narr", "", "आप क्या करते? मुँह में चम्मच डालते... या मुँह में कुछ भी नहीं?",
                 ["Aap kya karte?", "Munh mein CHAMMACH daalte...", "ya munh mein KUCH bhi nahi?"], ASK)]),
    # 5 - Rahul stops the spoon: what it would have done
    dict(kind="story", layers=[("bg", HALL + ":blur"),
                               ("actor", "beta", 960, 330, 1.0, "worried", (1, 0.0), {"pose": "stop"})],
         cam=(1.0, 1.06, 0.5, 0.45), red=True,
         chips=[("CHAMMACH = TOOTE DAANT · ATKI SAANS", RED, "white", 0.5)],
         lines=[("beta", "Rahul", "नहीं मैम! मुँह में कुछ नहीं! दाँत टूट सकते हैं, टुकड़ा साँस की नली में अटक सकता है।", ["NAHI Ma'am! Munh mein KUCH nahi!", "DAANT toot sakte hain,", "tukda SAANS ki nali mein atak sakta hai."], "teenager, loud, firm, arm out"),
                ("beta", "Rahul", "और जीभ कोई निगलता नहीं। ज़्यादा से ज़्यादा थोड़ी कटेगी, वो ठीक हो जाती है।", ["Aur JEEBH koi nigalta nahi.", "Zyada se zyada thodi KATEGI,", "woh THEEK ho jaati hai."], "teenager, calmer, explaining fast")]),
    # 6 - escalation: Chowkidar kaka with a shoe; hold him down
    dict(kind="story", layers=[("bg", HALL), kabir(9),
                               ("prop", "stool", 470, 1010, 1.0, {"colour": "#c0392b"}),
                               ("actor", "kaka", 1240, 490, 0.56, "angry", (-1, 0.3), {"pose": "point", "dir": -1, "move": (-160, 0, 0, 0.5), "walk": True}),
                               ("actor", "teacher", 1560, 500, 0.55, "worried", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.1, 0.6, 0.65), shake=(5, None),
         chips=[("JOOTA SUNGHAAO? PAKAD KE DABAAO?", RED, "white", 0)],
         lines=[("kaka", "Chowkidar Kaka", "हटो! जूता सुँघाओ, होश आ जाएगा! और दो लोग हाथ-पैर दबाकर पकड़ो, झटके रोको!", ["HATO! JOOTA sunghaao, hosh aa jaayega!", "Aur do log HAATH-PAIR dabaakar pakdo,", "JHATKE roko!"], "old school guard, loud, sure of himself")]),
    dict(kind="choice", hold=2.8, a=("JOOTA + DABAAO", "jhatke roko, hosh lao"), b=("JAGAH DO, SAMAY DEKHO", "sakht cheezen door, sir naram"),
         lines=[("narr", "", "आप क्या करते? जूता सुँघाकर, हाथ-पैर दबाकर रोकते... या जगह खाली करके समय देखते?",
                 ["Aap kya karte? JOOTA sunghaakar, DABAAKAR rokte...", "ya jagah KHAALI karke SAMAY dekhte?"], ASK)]),
    # 8 - the right move: clear hard things, soft under the head, time it, don't restrain
    dict(kind="story", layers=[("bg", HALL), kabir(8),
                               ("prop", "pillow", 560, 905, 0.5, {}),
                               ("prop", "stool", 150, 1010, 1.0, {"colour": "#c0392b"}),
                               ("actor", "beta", 330, 490, 0.56, "worried", (1, 0.3), {"pose": "phone"}),
                               ("actor", "kaka", 1360, 490, 0.56, "shock", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 1600, 600, 0.45, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.08, 0.4, 0.66), shake=(3, None),
         chips=[("SIR KE NEECHE JACKET · KURSIYAAN DOOR", YEL, "#111", 0), ("SAMAY: 0:52", "white", "#111", 0)],
         lines=[("beta", "Rahul", "काका, दबाना नहीं! हड्डी खिसक सकती है। जूते से कुछ नहीं होता, दौरा अपने आप रुकता है।", ["Kaka, DABAANA nahi! HADDI khisak sakti hai.", "JOOTE se kuch nahi hota,", "daura APNE AAP rukta hai."], "teenager, firm, folding his jacket under the head"),
                ("beta", "Rahul", "कुर्सियाँ दूर करो, कॉलर ढीला करो। गुड़िया, फ़ोन में टाइम देख!", ["KURSIYAAN door karo, COLLAR dheela karo.", "Gudiya, phone mein TIME dekh!"], "teenager, quick instructions")]),
    # 9 - light beat: Kaka sniffs his own shoe; Gudiya counts
    dict(kind="story", layers=[("bg", HALL + ":blur"),
                               ("actor", "kaka", 760, 360, 0.9, "sad", (1, 0.1), {"pose": "cheeks"}),
                               ("actor", "beti", 1320, 520, 0.7, "happy", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.08, 0.5, 0.45),
         chips=[("SAMAY: 1:40", "white", "#111", 0)],
         lines=[("kaka", "Chowkidar Kaka", "छी... ये जूता तो मुझे ही बेहोश कर देगा। ठीक है बेटा, नहीं सुँघाता।", ["Chhi... ye JOOTA to mujhe hi", "BEHOSH kar dega.", "Theek hai beta, NAHI sunghaata."], "old guard, sniffing his shoe, comic disgust"),
                ("beti", "Gudiya", "भैया, एक मिनट चालीस सेकंड! झटके धीमे हो रहे हैं!", ["Bhaiya, ek minute CHAALIS second!", "JHATKE dheeme ho rahe hain!"], "little girl, holding a phone, brave")]),
    # 10 - the jerking stops; Ma'am wants to sit him up and give water
    dict(kind="story", layers=[("bg", HALL), kabir(0, "sad"),
                               ("prop", "pillow", 560, 905, 0.5, {}),
                               ("actor", "teacher", 1180, 500, 0.55, "relief", (-1, 0.3), {"pose": "gesture"}),
                               ("actor", "aurat", 1440, 500, 0.55, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 300, 490, 0.56, "worried", (1, 0.3))],
         cam=(1.06, 1.12, 0.55, 0.62),
         chips=[("SAMAY: 2:10 · JHATKE RUKE", YEL, "#111", 0)],
         lines=[("teacher", "Ma'am", "रुक गया! अब बिठाओ इसे, पानी पिलाओ, होश आ जाएगा।", ["RUK gaya!", "Ab BITHAAO ise,", "PAANI pilao, hosh aa jaayega."], "teacher, relieved, hurried"),
                ("aurat", "Ek Mummy", "ये लो, पानी की बोतल!", ["Ye lo, PAANI ki bottle!"], "parent woman, holding out a bottle")]),
    dict(kind="choice", hold=2.6, a=("BITHAAO, PAANI DO", "hosh jaldi aayega"), b=("KARWAT PE LITAO", "poora hosh aane tak"),
         lines=[("narr", "", "झटके रुक गए। अब आप क्या करते? बिठाकर पानी पिलाते... या करवट पर लिटाते?",
                 ["Jhatke ruk gaye. Ab aap kya karte?", "BITHAAKAR paani pilaate...", "ya KARWAT par litaate?"], ASK)]),
    # 12 - recovery position; crowd back; nothing by mouth till fully awake
    dict(kind="story", layers=[("bg", HALL), kabir(0, "sad", x=700, y=890, rot=82),
                               ("prop", "pillow", 640, 920, 0.5, {}),
                               ("actor", "beta", 420, 490, 0.56, "worried", (1, 0.3), {"pose": "open"}),
                               ("actor", "teacher", 1500, 500, 0.55, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.1, 0.35, 0.7),
         chips=[("KARWAT PE · SAANS KHULI · SAATH RAHO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पानी अभी नहीं, गले में जा सकता है। करवट पर, ताकि थूक बाहर आए और साँस खुली रहे।", ["PAANI abhi nahi, gale mein ja sakta hai.", "KARWAT par, taaki thook baahar aaye", "aur SAANS khuli rahe."], "teenager, gently rolling him onto his side"),
                ("teacher", "Ma'am", "सब पीछे हटो! बच्चे को जगह और थोड़ी इज़्ज़त दो, ये तमाशा नहीं है।", ["Sab PEECHHE hato!", "Bachche ko JAGAH aur thodi IZZAT do,", "ye TAMAASHA nahi hai."], "teacher, now calm and commanding")]),
    # 13 - Kabir wakes confused; first ever fit -> 108
    dict(kind="story", layers=[("bg", HALL + ":blur"),
                               ("actor", "sunny", 760, 420, 0.85, "sad", (1, 0.1), {"sit": True}),
                               ("actor", "beta", 1240, 380, 0.85, "relief", (-1, 0.1), {"pose": "phone"})],
         cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("PEHLA DAURA · 108", RED, "white", 1.0)],
         lines=[("sunny", "Kabir", "मैं... ज़मीन पर क्यों हूँ? सब मुझे क्यों देख रहे हैं...?", ["Main... ZAMEEN par kyun hoon?", "Sab mujhe kyun DEKH rahe hain...?"], "teen boy, groggy, confused, embarrassed"),
                ("beta", "Rahul", "तू ठीक है, मैं यहीं हूँ। तुझे पहले कभी दौरा पड़ा? नहीं? तो एक सौ आठ, पहली बार में जाँच ज़रूरी है।", ["Tu THEEK hai, main YAHIN hoon.", "Pehle kabhi DAURA pada? Nahi?", "To 108, PEHLI baar mein jaanch zaroori hai."], "teenager, warm, then dialling")]),
    # 14 - hospital: the doctor on when to call 108 and on triggers
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "sunny", 1520, 620, 0.55, "sad", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1040, 450, 0.58, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 640, 460, 0.58, "worried", (1, 0.2)),
                               ("actor", "teacher", 400, 470, 0.55, "worried", (1, 0.2), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.5, 0.5), fx=[("siren", 0.0, -14)],
         chips=[("108: 5 MIN+ · BAAR-BAAR · CHOT · PEHLA DAURA", YEL, "#111", 0)],
         lines=[("doctor", "Doctor", "पहला दौरा था, एक सौ आठ सही किया। दौरा पाँच मिनट से लंबा हो, बार-बार आए, चोट लगे या साँस में दिक़्क़त हो, तब भी तुरंत।", ["PEHLA daura tha, 108 sahi kiya.", "PAANCH minute se lamba, BAAR-BAAR,", "CHOT ya SAANS mein dikkat: turant 108."], "doctor, calm, clear"),
                ("doctor", "Doctor", "नींद पूरी न होना और तेज़ चमकती रोशनी भी किसी-किसी में दौरा ला सकती है। जाँच के बाद इलाज होगा।", ["NEEND poori na hona,", "tez CHAMAKTI roshni bhi daura la sakti hai.", "JAANCH ke baad ilaaj hoga."], "doctor, kind")]),
    # 15 - next week, classroom: the 'bhoot' teasing, and the warm close
    dict(kind="story", layers=[("bg", "e-classroom-science"),
                               ("actor", "dost", 1300, 480, 0.56, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 860, 480, 0.56, "angry", (1, 0.2), {"pose": "stop"}),
                               ("actor", "sunny", 600, 480, 0.56, "sad", (1, 0.2))],
         cam=(1.0, 1.08, 0.5, 0.5),
         chips=[("EK HAFTE BAAD · CLASS 10-B", "white", "#111", 0)],
         lines=[("dost", "Bunty", "ओए, सुना है कबीर पे स्टेज पर भूत आ गया था!", ["Oye, suna hai KABIR pe", "stage par BHOOT aa gaya tha!"], "loud careless teen boy, laughing"),
                ("beta", "Rahul", "भूत नहीं, मिर्गी। एक बीमारी है, इलाज होता है। और अगली बार तू भी जानेगा क्या करना है।", ["BHOOT nahi, MIRGI.", "Ek BIMAARI hai, ILAAJ hota hai.", "Agli baar tu bhi JAANEGA kya karna hai."], "teenager, firm, protective"),
                ("sunny", "Kabir", "थैंक्स यार। उस दिन तूने चम्मच नहीं डालने दिया... और मुझे अकेला नहीं छोड़ा।", ["THANKS yaar. Us din tune CHAMMACH nahi daalne diya...", "aur mujhe AKELA nahi chhoda."], "teen boy, quiet, grateful, smiling")]),
    dict(kind="steps", steps_title="DAURA (FITS) PADE TO: YAAD RAKHO",
         steps=["SHAANT RAHO · SAMAY DEKHO", "SAKHT CHEEZEN DOOR · SIR KE NEECHE NARAM", "MUNH MEIN KUCH NAHI", "PAKDO-DABAAO MAT · JOOTA-PYAAZ BEKAAR",
                "JHATKE RUKE: KARWAT PE LITAO", "POORA HOSH AANE TAK SAATH · KUCH KHILAO MAT", "108: 5 MIN+ · BAAR-BAAR · CHOT · PEHLA DAURA"],
         lines=[("narr", "", "किसी को दौरा पड़े तो शांत रहो और समय देखो। आस-पास की सख़्त चीज़ें हटाओ, सिर के नीचे कुछ नरम रखो, कॉलर ढीला करो। मुँह में कुछ मत डालो, न चम्मच, न उँगली, न पानी। हाथ-पैर पकड़कर मत दबाओ, जूता या प्याज़ सुँघाना बेकार है। झटके रुकें तो करवट पर लिटाओ और पूरा होश आने तक साथ रहो। दौरा पाँच मिनट से लंबा हो, बार-बार आए, चोट लगे, साँस में दिक़्क़त हो, या पहला दौरा हो, तो एक सौ आठ पर कॉल करो।",
                 ["Shaant raho, SAMAY dekho.", "SAKHT cheezen door, sir ke neeche NARAM.", "Munh mein KUCH nahi.", "PAKDO-dabaao mat, JOOTA-pyaaz bekaar.",
                  "Jhatke ruke: KARWAT pe litao.", "Poora HOSH aane tak saath raho.", "108: paanch minute+, baar-baar, chot, PEHLA daura."], None)]),
    dict(kind="outro", layers=[("bg", HALL),
                               ("actor", "teacher", 560, 500, 0.55, "happy", (1, 0.2)),
                               ("actor", "sunny", 800, 490, 0.56, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 1040, 490, 0.56, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1260, 600, 0.45, "happy", (-1, 0.2)),
                               ("actor", "kaka", 1480, 490, 0.56, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("CHAMMACH YA KUCH NAHI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपने कभी किसी को दौरा पड़ते देखा है? लोगों ने क्या किया था? कमेंट में बताओ, और ये वीडियो अपने स्कूल ग्रुप में भेजो।",
                 ["Aapne kabhi kisi ko DAURA padte dekha hai?", "COMMENT mein batao, aur ye video SCHOOL group mein bhejo."], None)]),
], seo=dict(
    title="School Function Mein Dost Ko Mirgi Ka Daura! Munh Mein Chammach Daaloge? 😨🎭 | Raat Ki Kahaani",
    description=("वार्षिक उत्सव के स्टेज पर कबीर अचानक गिर गया और हाथ-पैर झटकने लगे। मैम चिल्लाईं 'चम्मच डालो!', "
                 "चौकीदार काका जूता लेकर दौड़े। आप क्या करते?\n\n"
                 "✅ दौरा (फ़िट्स/मिर्गी) पड़े तो (फ़र्स्ट-एड सलाह):\n"
                 "1. शांत रहो, घड़ी देखकर समय नोट करो\n"
                 "2. सख़्त चीज़ें दूर, सिर के नीचे कुछ नरम, कॉलर ढीला\n"
                 "3. मुँह में कुछ नहीं: न चम्मच, न उँगली, न पानी\n"
                 "4. हाथ-पैर पकड़कर मत दबाओ; जूता या प्याज़ सुँघाना बेकार है\n"
                 "5. झटके रुकें तो करवट पर लिटाओ (रिकवरी पोज़िशन)\n"
                 "6. पूरा होश आने तक साथ रहो, कुछ खिलाओ-पिलाओ मत\n"
                 "7. 108: दौरा 5 मिनट से लंबा, बार-बार दौरे, चोट, साँस में दिक़्क़त, या पहला दौरा\n\n"
                 "मिर्गी भूत-प्रेत नहीं, एक बीमारी है जिसका इलाज होता है।\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #epilepsy #seizurefirstaid #2danimation"),
    tags=["seizure first aid", "mirgi ka daura", "epilepsy awareness hindi", "fits mein kya karein", "raat ki kahani",
          "hindi animated story", "recovery position", "school safety story", "suspense story hindi", "moral story hindi"]))
