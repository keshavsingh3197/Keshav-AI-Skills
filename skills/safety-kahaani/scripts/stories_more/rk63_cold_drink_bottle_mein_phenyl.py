"""RK-63  phenyl poured into an old cold-drink bottle under the sink (storyboard: storyboards/rk63_cold_drink_bottle_mein_phenyl.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice (MoHFW / AIIMS poison first aid, Red Cross): keep chemicals only in their original labelled containers, high up
# and locked; if a child swallows one, do NOT make them vomit, do not give milk / salt water / anything by mouth unless a
# doctor says so, rinse the mouth and spit, call 108 at once, take the container or label to the hospital, watch for
# coughing or breathing trouble even if the child looks fine.
SINK = ("bg", "f-sink")
DAY = (255, 230, 190, 0.05)
F_AD, F_KID = 985, 1000     # feet lines in f-sink for adults / Gudiya


def ad(style, x, mood, look, opts=None, feet=F_AD, s=0.62):
    return ("actor", style, x, feet - 905 * s, s, mood, look, opts or {})


def kid(x, mood, look, opts=None, feet=F_KID, s=0.46):
    return ("actor", "beti", x, feet - 905 * s, s, mood, look, opts or {})


STORY = dict(slug="rk63_cold_drink_bottle_mein_phenyl",
             thumb=dict(scene=4, face=("beti", "shock", 1620, 560, 1.0),
                        text=[("COLD DRINK... YA PHENYL?", "white", 110), ("ULTI KARWAOGE?", RED, 140)]),
             scenes=[
    # 1 - hook: Mummy pours phenyl into an old cola bottle
    dict(kind="story", layers=[SINK,
                               ("prop", "f-phenyl", 1100, 562, 0.55, {}),
                               ("prop", "f-cola", 1300, 562, 0.6, {"liquid": "#2e170c", "level": (0.1, 0.8, 1.0, 5.0)}),
                               ad("mummy", 1540, "happy", (-1, 0.2), {"pose": "gesture"})],
         tint=DAY, cam=(1.0, 1.08, 0.66, 0.45), chips=[("DOPAHAR 2:40 · RASOI", "white", "#111", 0)],
         title=[("PURAANI BOTTLE...", "white", 110), ("NAYA KHATRA", YEL, 120)],
         lines=[("mummy", "Mummy", "इतनी भारी कैन से रोज़ पोछा... इस पुरानी कोल्ड ड्रिंक की बोतल में थोड़ा फ़िनाइल डाल लेती हूँ।",
                 ["Itni BHAARI can se roz pochha...", "is puraani COLD DRINK ki bottle mein", "thoda PHENYL daal leti hoon."], "mother, practical, to herself"),
                ("mummy", "Mummy", "सिंक के नीचे रख देती हूँ, वहाँ कौन देखेगा।", ["SINK ke neeche rakh deti hoon,", "wahan KAUN dekhega."], "mother, casual, unaware")]),
    # 2 - light beat: rooftop cricket, a 'no ball' fight, and thirst
    dict(kind="story", layers=[("bg", "rooftop"),
                               ("prop", "balti", 1700, 905, 0.6, {"colour": "#2f7fd1"}),
                               ("actor", "beta", 1300, 905 - 905 * 0.6, 0.6, "angry", (-1, 0.1), {"pose": "open"}),
                               ("actor", "beti", 620, 925 - 905 * 0.46, 0.46, "happy", (1, 0.1), {"pose": "cheeks"})],
         cam=(1.0, 1.08, 0.5, 0.5), chips=[("CHHAT · SHAAM 5:30 · GARMI", "white", "#111", 0)],
         lines=[("beta", "Rahul", "वो नो बॉल थी! तेरा पैर लाइन के बाहर था!", ["Wo NO BALL thi!", "Tera PAIR line ke baahar tha!"], "college boy, mock outrage"),
                ("beti", "Gudiya", "हार मानो भैया, हार मानो! उफ़्फ़, कितनी प्यास लगी है, अभी आई!",
                 ["HAAR maano Bhaiya, haar maano!", "Uff, kitni PYAAS lagi hai,", "abhi aayi!"], "little girl, triumphant, then panting, running off")]),
    # 3 - the ball rolls under the sink; the 'hidden' cold drink
    dict(kind="story", layers=[SINK,
                               ("prop", "f-cola", 910, 832, 0.5, {"liquid": "#2e170c", "level": 0.8}),
                               ("glow", 940, 760, 160, "#ffe9b0", 0.25),
                               kid(1250, "happy", (-1, 0.5), {"pose": "point", "dir": -1})],
         tint=DAY, cam=(1.1, 1.25, 0.5, 0.65), chips=[("SINK KE NEECHE", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "मेरी बॉल सिंक के नीचे... अरे! ये तो कोल्ड ड्रिंक है! मम्मी ने छुपा के रखी है!",
                 ["Meri BALL sink ke neeche...", "Arre! Ye to COLD DRINK hai!", "Mummy ne CHHUPA ke rakhi hai!"], "little girl, delighted, sneaky whisper"),
                ("beti", "Gudiya", "बस दो घूँट... किसी को पता नहीं चलेगा।", ["Bas DO GHOONT...", "kisi ko pata nahi chalega."], "little girl giggling")]),
    # 4 - she drinks: burning, coughing; Rahul smells it
    dict(kind="story", layers=[SINK,
                               ("prop", "f-cola", 1060, 925, 0.5, {"liquid": "#2e170c", "level": 0.6, "tipped": 1.0, "cap": False}),
                               kid(820, "pain", (1, 0.3), {"pose": "clutch", "tear": True}),
                               ad("beta", 1450, "shock", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=DAY, red=True, shake=(8, 1.0), cam=(1.0, 1.12, 0.35, 0.5), chips=[("KADWA · GALA JAL RAHA HAI", RED, "white", 0.2)],
         fx=[("cough", 0.2), ("cough", 1.4)],
         lines=[("beti", "Gudiya", "छी! ये कड़वा है! भैया... गला जल रहा है!", ["CHHI! Ye KADWA hai!", "Bhaiya... GALA jal raha hai!"], "little girl coughing, crying"),
                ("beta", "Rahul", "ये बदबू... ये कोल्ड ड्रिंक नहीं, फ़िनाइल है! मम्मी! जल्दी आओ!",
                 ["Ye BADBOO...", "ye cold drink nahi, PHENYL hai!", "MUMMY! Jaldi aao!"], "college boy, horrified, shouting")]),
    # 5 - Mummy's instinct: make her vomit
    dict(kind="story", layers=[SINK,
                               kid(700, "pain", (1, 0.3), {"pose": "clutch", "tear": True}),
                               ad("mummy", 980, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ad("beta", 1500, "worried", (-1, 0.2), {"pose": "stop"})],
         tint=DAY, cam=(1.08, 1.18, 0.62, 0.42), chips=[("MAINE HI DAALA THA...", RED, "white", 0)],
         lines=[("mummy", "Mummy", "हे भगवान, ये तो मैंने ही डाला था! गले में उँगली डालके उल्टी करवाती हूँ, सब निकल जाएगा!",
                 ["Hey Bhagwan, ye to MAINE hi daala tha!", "Gale mein UNGLI daalke ULTI karwaati hoon,", "sab NIKAL jaayega!"], "mother, panicking, guilty")]),
    dict(kind="choice", hold=2.8, a=("ULTI KARWAO", "ungli daalo, sab nikal jaaye"), b=("ULTI MAT KARWAO", "sirf kulla, phir 108"),
         lines=[("narr", "", "आप क्या करते? उँगली डालकर उल्टी करवाते... या उल्टी बिल्कुल नहीं?",
                 ["Aap kya karte?", "UNGLI daalkar ulti karwaate...", "ya ulti BILKUL nahi?"], ASK)]),
    # 7 - reveal: why vomiting is dangerous
    dict(kind="story", layers=[SINK,
                               kid(820, "sad", (1, 0.3), {"pose": "clutch"}),
                               ad("mummy", 560, "shock", (1, 0.2), {"pose": "clasp"}),
                               ad("beta", 1100, "worried", (-1, 0.2), {"pose": "stop"})],
         tint=(120, 20, 20, 0.08), cam=(1.0, 1.1, 0.42, 0.5), chips=[("ULTI = DOOSRI BAAR JALAN + PHEPHDE MEIN", RED, "white", 0)],
         lines=[("beta", "Rahul", "नहीं मम्मी! उल्टी में फ़िनाइल दोबारा गले को जलाएगा, और साँस की नली में जा सकता है। फेफड़े जल सकते हैं।",
                 ["NAHI Mummy! Ulti mein phenyl DOBAARA gale ko jalaayega,", "aur SAANS ki nali mein ja sakta hai.", "PHEPHDE jal sakte hain."], "college boy, urgent, firm"),
                ("beta", "Rahul", "गुड़िया, बस पानी से कुल्ला कर, और थूक दे। निगलना मत।", ["Gudiya, bas paani se KULLA kar,", "aur THOOK de. NIGALNA mat."], "college boy, gentle now")]),
    # 8 - Dadi's remedy: milk or salt water
    dict(kind="story", layers=[("bg", "kitchen"),
                               ad("dadi", 600, "worried", (1, 0.2), {"pose": "gesture"}, feet=960, s=0.58),
                               ad("mummy", 900, "worried", (-1, 0.2), feet=960),
                               kid(1150, "sad", (-1, 0.3), {"pose": "clutch"}, feet=975)],
         cam=(1.0, 1.1, 0.4, 0.5), chips=[("DADI KA NUSKHA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "अरे, दूध पिलाओ! या नमक वाला पानी, ज़हर काट देता है। हमारे ज़माने में यही करते थे।",
                 ["Arre, DOODH pilao!", "Ya NAMAK wala paani, zehar kaat deta hai.", "Humare ZAMAANE mein yahi karte the."], "grandmother, worried, insistent")]),
    dict(kind="choice", hold=2.6, a=("DOODH / NAMAK PAANI", "zehar kaat dega"), b=("KUCH MAT PILAO · 108", "doctor ki salah ke bina nahi"),
         lines=[("narr", "", "आप क्या करते? दूध या नमक का पानी पिलाते... या बिना डॉक्टर के कुछ नहीं, सीधे एक सौ आठ?",
                 ["Aap kya karte?", "DOODH ya NAMAK ka paani pilaate...", "ya kuch NAHI, seedhe 108?"], ASK)]),
    # 10 - reveal: 108 on the phone
    dict(kind="story", layers=[("bg", "kitchen"),
                               ad("beta", 1250, "worried", (-1, 0.1), {"pose": "phone"}, feet=960),
                               ad("dadi", 600, "sad", (1, 0.2), {"pose": "clasp"}, feet=960, s=0.58),
                               kid(880, "sad", (1, 0.3), feet=975)],
         cam=(1.08, 1.0, 0.62, 0.45), chips=[("108 · AMBULANCE", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("beta", "Rahul", "एक सौ आठ? मेरी बहन ने फ़िनाइल पी लिया है। उल्टी नहीं करवाई, बस कुल्ला। दूध भी नहीं? ठीक है, आइए जल्दी!",
                 ["108? Meri behen ne PHENYL pee liya hai.", "ULTI nahi karwaayi, bas KULLA.", "DOODH bhi nahi? Theek hai, jaldi aaiye!"], "college boy on the phone, fast, steady"),
                ("beta", "Rahul", "दादी, दूध या नमक से उल्टी आ सकती है, वही ख़तरा। डॉक्टर के बिना कुछ नहीं।",
                 ["Dadi, doodh ya namak se ULTI aa sakti hai,", "WAHI khatra.", "DOCTOR ke bina kuch nahi."], "college boy, kind but firm")]),
    # 11 - the twist: the bottle lies about what is inside
    dict(kind="story", layers=[SINK,
                               ("prop", "f-cola", 1250, 562, 0.6, {"liquid": "#2e170c", "level": 0.55}),
                               ("prop", "f-phenyl", 1560, 562, 0.55, {}),
                               ad("mummy", 980, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                               ad("beta", 1820, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         tint=DAY, cam=(1.0, 1.14, 0.72, 0.4), chips=[("BOTTLE PE LIKHA: COLA", RED, "white", 0)],
         lines=[("mummy", "Mummy", "बोतल साथ ले चलूँ? पर इस पे तो कोला लिखा है... डॉक्टर को क्या पता चलेगा कि क्या पिया?",
                 ["BOTTLE saath le chaloon?", "Par is pe to COLA likha hai...", "doctor ko kya pata chalega kya piya?"], "mother, realising, voice cracking"),
                ("beta", "Rahul", "इसीलिए असली फ़िनाइल का डिब्बा भी ले चलो, उसका लेबल। उससे पता चलेगा अंदर क्या है।",
                 ["Isiliye ASLI phenyl ka dabba bhi le chalo,", "uska LABEL.", "Usse pata chalega andar kya hai."], "college boy, decisive")]),
    # 12 - Gudiya feels better and doesn't want to go
    dict(kind="story", layers=[("bg", "street-day"),
                               ("glow", 1750, 760, 260, "#ff5a5a", 0.3, True),
                               kid(820, "sad", (1, 0.1), {"pose": "clasp"}, feet=1010, s=0.44),
                               ad("mummy", 1060, "worried", (-1, 0.1), {"pose": "clasp"}, feet=1000, s=0.56),
                               ad("beta", 1320, "worried", (-1, 0.1), feet=1000, s=0.56)],
 cam=(1.0, 1.1, 0.5, 0.7), chips=[("AMBULANCE AA GAYI", "white", "#111", 0)], fx=[("siren", 0.0, -12)],
         lines=[("beti", "Gudiya", "मम्मी, अब मैं ठीक हूँ, जलन भी कम है। अस्पताल मत ले चलो, वहाँ इंजेक्शन लगेगा!",
                 ["Mummy, ab main THEEK hoon,", "jalan bhi KAM hai.", "Aspataal mat le chalo, INJECTION lagega!"], "little girl, pleading, sniffling"),
                ("mummy", "Mummy", "ठीक तो लग रही है... क्या करूँ?", ["THEEK to lag rahi hai...", "kya karoon?"], "mother, torn, hesitant")]),
    dict(kind="choice", hold=2.6, a=("THEEK HAI, GHAR PE RAHO", "jalan kam ho gayi"), b=("PHIR BHI ASPATAAL", "asar baad mein bhi aata hai"),
         lines=[("narr", "", "आप क्या करते? बच्ची ठीक लग रही है तो घर पर रुकते... या फिर भी अस्पताल ले जाते?",
                 ["Aap kya karte?", "Theek lag rahi hai to GHAR pe rukte...", "ya phir bhi ASPATAAL le jaate?"], ASK)]),
    # 14 - reveal at the hospital: the cough that comes later
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 390, 0.44, "sad", (-1, 0.1), {"sit": True}),
                               ("prop", "f-phenyl", 1150, 905, 0.45, {}),
                               ("actor", "doctor", 920, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "open"}),
                               ("actor", "mummy", 560, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "clasp"})],
         cam=(1.0, 1.08, 0.55, 0.45), chips=[("KHAANSI BAAD MEIN BHI AA SAKTI HAI", YEL, "#111", 0)], fx=[("cough", 2.0)],
         lines=[("doctor", "Doctor", "अच्छा किया लाए। ऐसे केमिकल का असर कई बार घंटों बाद दिखता है: खाँसी, साँस फूलना। कुछ घंटे निगरानी में रखेंगे।",
                 ["Achha kiya laaye. Aise CHEMICAL ka asar", "kai baar GHANTON baad dikhta hai:", "KHAANSI, saans phoolna. Kuch ghante NIGRAANI mein."], "woman doctor, calm, clear"),
                ("doctor", "Doctor", "और ये लेबल वाला डिब्बा लाए, इससे तुरंत पता चला क्या है। सबसे अच्छी बात, उल्टी नहीं करवाई।",
                 ["Aur ye LABEL wala dabba laaye,", "isse turant pata chala kya hai.", "Sabse achhi baat, ULTI nahi karwaayi."], "woman doctor, approving")]),
    # 15 - light beat on the hospital bed
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 390, 0.44, "happy", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1220, 905 - 905 * 0.6, 0.6, "happy", (1, 0.1), {"pose": "point", "dir": 1})],
         cam=(1.1, 1.22, 0.72, 0.42), chips=[("SIRF NIGRAANI", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "डॉक्टर दीदी, इंजेक्शन लगेगा?", ["Doctor didi, INJECTION lagega?"], "little girl, scared, small voice"),
                ("doctor", "Doctor", "नहीं, बस निगरानी। और अब से कोल्ड ड्रिंक सिर्फ़ दुकान वाली, सील बंद!",
                 ["Nahi, bas NIGRAANI.", "Aur ab se cold drink sirf dukaan wali,", "SEAL band!"], "woman doctor, warm, teasing"),
                ("beti", "Gudiya", "और फ़िनाइल वाली बोतल... कभी नहीं!", ["Aur phenyl wali bottle...", "KABHI nahi!"], "little girl giggling")]),
    # 16 - home: the chemicals go up and under lock
    dict(kind="story", layers=[SINK,
                               ("prop", "f-phenyl", 1530, 340, 0.4, {}),
                               ad("mummy", 1250, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ad("dadi", 520, "happy", (1, 0.2), {"pose": "clasp"}, s=0.58),
                               ad("beta", 820, "happy", (1, 0.2), {"pose": "gesture"})],
         tint=(255, 170, 110, 0.08), cam=(1.06, 1.0, 0.6, 0.45), chips=[("ASLI DABBA · UPAR · TAALE MEIN", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "आज से हर केमिकल अपने असली डिब्बे में, ऊपर, ताले में। और ख़ाली बोतलें सीधे कबाड़ी को।",
                 ["Aaj se har CHEMICAL apne ASLI dabbe mein,", "UPAR, TAALE mein.", "Aur khaali bottlen seedhe KABAADI ko."], "mother, resolute"),
                ("dadi", "Dadi", "और मैं भी सीख गई, दूध हर ज़हर का इलाज नहीं।", ["Aur main bhi seekh gayi,", "DOODH har zehar ka ilaaj NAHI."], "grandmother, smiling, humble")]),
    dict(kind="steps", steps_title="ZEHRILI CHEEZ: YAAD RAKHO",
         steps=["CHEMICAL SIRF ASLI LABEL WALE DABBE MEIN", "COLD DRINK / PAANI KI BOTTLE MEIN KABHI NAHI", "UPAR RAKHO, TAALE MEIN",
                "PEE LIYA? ULTI MAT KARWAO", "DOODH, NAMAK PAANI NAHI · SIRF KULLA", "TURANT 108 · DABBA / LABEL SAATH",
                "THEEK LAGE TAB BHI ASPATAAL"],
         lines=[("narr", "", "फ़िनाइल, केरोसिन, एसिड जैसी चीज़ें सिर्फ़ अपने असली लेबल वाले डिब्बे में रखो, कोल्ड ड्रिंक या पानी की बोतल में कभी नहीं। ऊपर रखो, ताले में। बच्चा पी ले तो उल्टी मत करवाओ, दूध या नमक का पानी भी नहीं, बस कुल्ला करवाओ। तुरंत एक सौ आठ बुलाओ, और डिब्बा या लेबल साथ ले जाओ। बच्चा ठीक लगे तब भी अस्पताल में जाँच ज़रूरी है, खाँसी या साँस की दिक़्क़त बाद में भी आ सकती है।",
                 ["Chemical sirf ASLI label wale dabbe mein.", "COLD DRINK ki bottle mein kabhi NAHI.", "UPAR rakho, TAALE mein.", "Pee liya? ULTI mat karwao.",
                  "DOODH, namak NAHI. Sirf KULLA.", "Turant 108, DABBA saath le jao.", "Theek lage tab bhi ASPATAAL."], None)]),
    dict(kind="outro", layers=[SINK,
                               ad("dadi", 480, "happy", (1, 0.1), {"pose": "clasp"}, s=0.5),
                               ad("mummy", 760, "happy", (1, 0.1), {"pose": "open"}, s=0.52),
                               kid(1000, "happy", (1, 0.1), s=0.4),
                               ad("beta", 1250, "happy", (-1, 0.1), {"pose": "stop"}, s=0.52)],
         tint=DAY, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAPKE GHAR MEIN AISI BOTTLE?", "white", 92), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में भी कोई पुरानी बोतल में फ़िनाइल या केरोसिन रखता है? कमेंट में बताओ, और आज ही उसे असली डिब्बे में डालो।",
                 ["Aapke ghar mein bhi koi puraani bottle mein", "PHENYL ya KEROSENE rakhta hai?", "COMMENT mein batao, aur aaj hi ASLI dabbe mein daalo."], None)]),
], seo=dict(
    title="Cold Drink Ki Bottle Mein Phenyl! Gudiya Ne Pee Liya 😱🧴 Ulti Karwaoge Ya 108? | Raat Ki Kahaani",
    description=("मम्मी ने भारी कैन से थोड़ा फ़िनाइल एक पुरानी कोल्ड ड्रिंक की बोतल में डालकर सिंक के नीचे रख दिया। "
                 "धूप में क्रिकेट खेलकर प्यासी गुड़िया को लगा, 'मम्मी ने कोल्ड ड्रिंक छुपाई है!' दो घूँट... और गला जलने लगा। आप क्या करते?\n\n"
                 "✅ ज़हरीली चीज़ पी ले तो (प्राथमिक उपचार):\n"
                 "1. फ़िनाइल, केरोसिन, एसिड सिर्फ़ असली लेबल वाले डिब्बे में रखो\n"
                 "2. कोल्ड ड्रिंक या पानी की बोतल में कभी नहीं\n"
                 "3. ऊँचाई पर, ताले में रखो\n"
                 "4. पी लिया हो तो उल्टी मत करवाओ\n"
                 "5. दूध, नमक का पानी या कोई घरेलू नुस्खा नहीं; बस कुल्ला करवाओ\n"
                 "6. तुरंत 108; डिब्बा या लेबल अस्पताल साथ ले जाओ\n"
                 "7. बच्चा ठीक लगे तब भी जाँच; खाँसी या साँस की दिक़्क़त बाद में आ सकती है\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #poisoning #childsafety #2danimation"),
    tags=["child swallowed phenyl", "chemical in cold drink bottle", "poisoning first aid hindi", "do not induce vomiting",
          "raat ki kahani", "hindi animated story", "kerosene poisoning child", "108 ambulance", "suspense story hindi", "moral story hindi"]))
