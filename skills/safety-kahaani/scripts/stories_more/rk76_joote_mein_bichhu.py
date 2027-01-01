"""RK-76  scorpion in a shoe left outside overnight; blade, rope and jhaad-phoonk vs hospital (storyboard: storyboards/rk76_joote_mein_bichhu.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Scorpion-sting first aid as in MoHFW / ICMR guidance and the WHO advice on venomous bites and stings: prevent
# (shake shoes and clothes, torch at night, footwear); after a sting keep calm and still, wash with soap and water,
# cold compress, no cutting / sucking / tight bands / tantra-mantra, go quickly to the nearest PHC / hospital
# (especially children), call 108. Treatment at the hospital, as the doctor decides; no medicines named.

AANGAN = ("bg", "h-aangan")
CHARPAI = ("prop", "h-charpai", 1560, 1010, 1.15, {"w": 700})
KX, KY = 1270, 690  # Kaka lying on the charpai (head at the left end)


def ad(style, x, mood, look, opts=None):
    """A standing person in the courtyard (feet on the floor at about y = 1003)."""
    sc = {"beti": 0.46, "beta": 0.58}.get(style, 0.6)
    return ("actor", style, x, 1003 - 905 * sc, sc, mood, look, opts or {})


BICHHU = dict(slug="rk76_joote_mein_bichhu", thumb=dict(scene=2, face=("kaka", "pain", 1660, 600, 1.0),
                                                        text=[("JOOTE MEIN BICHHU!", "white", 120), ("CHEERA LAGAOGE?", RED, 140)]),
              scenes=[
    # 1 - hook: dawn, Kaka reaches for the shoes that stayed outside all night (we see the tail)
    dict(kind="story", layers=[AANGAN,
                               ("prop", "h-juti", 1380, 850, 0.8, {}),
                               ("prop", "h-scorpion", 1440, 800, 0.5, {"angry": False}),
                               ad("kaka", 1000, "happy", (1, 0.3), {"pose": "point", "dir": 1}),
                               ad("beti", 620, "happy", (1, 0.2), {"pose": "gesture"})],
         cam=(1.0, 1.12, 0.6, 0.65), chips=[("SUBAH 5:30 · GAON · JOOTE RAAT BHAR AANGAN MEIN", "white", "#111", 0)],
         title=[("SUBAH 5:30", "white", 110), ("JOOTE RAAT BHAR BAAHAR THE...", YEL, 92)],
         lines=[("beti", "Gudiya", "काका, जल्दी! आपने कहा था सुबह खेत पर ट्यूबवेल दिखाओगे!", ["KAKA, jaldi!", "Aapne kaha tha subah KHET pe", "TUBEWELL dikhaoge!"], "little girl, excited, on holiday in the village"),
                ("kaka", "Kaka", "हाँ हाँ गुड़िया रानी, बस जूता डाल लूँ...", ["Haan haan Gudiya rani,", "bas JOOTA daal loon..."], "old villager, warm, stepping into his shoe")]),
    # 2 - the sting; the scorpion falls out
    dict(kind="story", layers=[AANGAN,
                               ("prop", "h-juti", 1200, 830, 0.8, {"tipped": True}),
                               ("prop", "h-scorpion", 1330, 880, 0.9, {"angry": True}),
                               ad("kaka", 1000, "pain", (1, 0.3), {"pose": "clutch"}),
                               ad("beti", 620, "shock", (1, 0.2), {"pose": "cheeks"})],
         shake=(10, 1.0), red=True, cam=(1.04, 1.2, 0.62, 0.7), chips=[("BICHHU!", RED, "white", 0.4)], fx=[("thud", 0.2)],
         lines=[("kaka", "Kaka", "आह! पैर में आग लग गई! कुछ काट लिया!", ["AAH! Pair mein AAG lag gayi!", "Kuch KAAT liya!"], "old man crying out in sharp pain"),
                ("beti", "Gudiya", "बिच्छू! जूते में से काला बिच्छू निकला! भैया!", ["BICHHU! Joote mein se KAALA bichhu nikla!", "BHAIYA!"], "little girl screaming")]),
    # 3 - the neighbourhood arrives with blade, rope and the ojha
    dict(kind="story", layers=[AANGAN,
                               ad("papa", 560, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ad("dadi", 800, "worried", (1, 0.2), {"pose": "pray"}),
                               ad("kaka", 1220, "pain", (-1, 0.2), {"pose": "clutch", "sweat": True}),
                               ad("beta", 1480, "shock", (-1, 0.2))],
         cam=(1.0, 1.1, 0.45, 0.55), chips=[("PADOSI AA GAYE", "white", "#111", 0)],
         lines=[("papa", "Ramesh Chacha", "जल्दी! ब्लेड से चीरा लगाओ, ज़हर बाहर निकालो! और ऊपर रस्सी कसकर बाँधो!", ["JALDI! BLADE se cheera lagao,", "zeher BAAHAR nikaalo!", "Aur upar RASSI kaskar baandho!"], "village neighbour, loud, in charge"),
                ("dadi", "Kaki", "ओझा बाबा को बुलाओ! झाड़-फूँक से उतरेगा, डॉक्टर क्या करेगा।", ["OJHA BABA ko bulao!", "JHAAD-PHOONK se utrega,", "doctor kya karega."], "old village woman, frightened, praying")]),
    dict(kind="choice", hold=2.8, a=("CHEERA + RASSI + OJHA", "zeher nikaalo, jhaad-phoonk"), b=("SAABUN-PAANI, THANDA SEK", "shaant rakho, seedhe hospital"),
         lines=[("narr", "", "आप क्या करते? ब्लेड से चीरा, कसी रस्सी और झाड़-फूँक... या साबुन-पानी, ठंडा सेक, और सीधे अस्पताल?",
                 ["Aap kya karte?", "BLADE se cheera, kasi RASSI aur jhaad-phoonk...", "ya SAABUN-paani, THANDA sek, aur HOSPITAL?"], ASK)]),
    # 5 - reveal 1: Rahul blocks the blade (close-up)
    dict(kind="story", layers=S.close("beta", "worried", "h-aangan:blur", {"pose": "stop"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("CHEERA NAHI · CHOOSNA NAHI · RASSI NAHI", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "चाचा, ब्लेड नहीं! चीरे से ज़हर नहीं निकलता, खून बहता है और ज़ख्म सड़ता है। चूसना भी नहीं।", ["Chacha, BLADE nahi! Cheere se zeher NAHI nikalta,", "KHOON behta hai aur zakhm SADTA hai.", "CHOOSNA bhi nahi."], "teenager, urgent, firm"),
                ("beta", "Rahul", "और कसी रस्सी से पैर में खून रुकता है, दर्द और नुकसान बढ़ता है। काका को लिटाओ, शांत रखो।", ["Aur kasi RASSI se pair mein khoon RUKTA hai,", "dard aur nuksaan BADHTA hai.", "Kaka ko LITAO, SHAANT rakho."], "teenager, calmer, taking charge")]),
    # 6 - the right first aid on the charpai: soap, water, cold compress
    dict(kind="story", layers=[AANGAN,
                               CHARPAI, ("actor", "kaka", KX, KY, 0.6, "pain", (-1, 0.2), {"rot": 78, "still": True}),
                               ("prop", "balti", 1130, 1060, 0.7, {"colour": "#2f7fd1"}),
                               ad("beta", 940, "worried", (1, 0.3), {"pose": "gesture"}),
                               ad("beti", 700, "worried", (1, 0.2), {"pose": "clasp"})],
         cam=(1.04, 1.14, 0.75, 0.55), chips=[("SAABUN-PAANI SE DHOYA · KAPDE MEIN BARF / THANDA SEK", YEL, "#111", 0.3)],
         lines=[("beta", "Rahul", "गुड़िया, साबुन और साफ़ पानी। काका, पैर हिलाना नहीं। ये कपड़े में बर्फ़, सीधे बर्फ़ नहीं।", ["Gudiya, SAABUN aur saaf paani.", "Kaka, pair HILAANA nahi.", "Ye KAPDE mein barf, seedhe barf nahi."], "teenager, gentle, working quickly"),
                ("kaka", "Kaka", "बड़ा जल रहा है बेटा... पर ठंडक से थोड़ा आराम है।", ["Bada JAL raha hai beta...", "par THANDAK se thoda aaraam hai."], "old man, in pain, trying to be brave")]),
    # 7 - the ojha arrives with his rate card
    dict(kind="story", layers=[AANGAN,
                               ad("nakli", 700, "happy", (1, 0.2), {"pose": "pray"}),
                               ad("dadi", 460, "relief", (1, 0.2), {"pose": "pray"}),
                               ad("beta", 980, "angry", (-1, 0.2), {"pose": "stop"}),
                               CHARPAI, ("actor", "kaka", KX, KY, 0.6, "pain", (-1, 0.2), {"rot": 78, "still": True, "sweat": True})],
         cam=(1.0, 1.1, 0.45, 0.55), chips=[("OJHA BABA PADHAARE", "white", "#111", 0)],
         lines=[("nakli", "Ojha Baba", "चिंता मत करो। एक घंटे का मंत्र है, ज़हर पैर से उतरकर ज़मीन में। बस ग्यारह सौ रुपये और एक नारियल।", ["Chinta mat karo. Ek GHANTE ka mantra hai,", "zeher pair se utarkar ZAMEEN mein.", "Bas GYAARAH SAU rupaye aur ek NAARIYAL."], "village quack, smooth, overconfident"),
                ("dadi", "Kaki", "देखा! बाबा आ गए, अब सब ठीक होगा।", ["DEKHA! Baba aa gaye,", "ab sab THEEK hoga."], "old woman, relieved")]),
    dict(kind="choice", hold=2.6, a=("BABA KA MANTRA, EK GHANTA", "phir dekhenge"), b=("ABHI PHC / 108", "ek ghanta bhi nahi"),
         lines=[("narr", "", "अब आप क्या करते? बाबा का एक घंटे का मंत्र... या अभी, इसी वक़्त अस्पताल?",
                 ["Ab aap kya karte?", "Baba ka EK GHANTE ka mantra...", "ya ABHI, isi waqt HOSPITAL?"], ASK)]),
    # 9 - reveal 2: Kaka sweats, throws up, hands go cold; the clock was the danger
    dict(kind="story", layers=[AANGAN,
                               CHARPAI, ("actor", "kaka", KX, KY, 0.6, "pain", (-1, 0.2), {"rot": 74, "sweat": True}),
                               ad("beta", 960, "shock", (1, 0.3), {"pose": "phone"}),
                               ad("nakli", 680, "shock", (1, 0.2), {"pose": "cheeks", "move": (-260, 0, 0.3, 0.9), "walk": True})],
         red=True, tilt=(0, -3), cam=(1.04, 1.16, 0.75, 0.5), chips=[("PASEENA · ULTI · THANDE HAATH", RED, "white", 0.2)],
         lines=[("beta", "Rahul", "देखो, काका को पसीना आ रहा है, उल्टी हुई, हाथ ठंडे हैं। ज़हर असर कर रहा है। एक घंटा? एक मिनट भी नहीं!", ["Dekho, Kaka ko PASEENA aa raha hai, ULTI hui,", "haath THANDE hain. Zeher ASAR kar raha hai.", "Ek ghanta? Ek MINUTE bhi nahi!"], "teenager, alarmed, dialling"),
                ("nakli", "Ojha Baba", "अरे... मैं ज़रा... नारियल लेकर आता हूँ।", ["Arre... main zara...", "NAARIYAL lekar aata hoon."], "quack, nervous, backing away")]),
    # 10 - the 108 call
    dict(kind="story", layers=S.close("beta", "worried", "h-aangan:blur", {"pose": "phone"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("108", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("beta", "Rahul", "हैलो, एक सौ आठ? बिच्छू ने काटा है, साठ साल के आदमी को। पसीना और उल्टी हो रही है। गाँव रामपुर, पंचायत भवन के पीछे।", ["Hello 108? BICHHU ne kaata hai, saath saal ke aadmi ko.", "PASEENA aur ULTI ho rahi hai.", "Gaon RAAMPUR, panchayat bhavan ke peeche."], "teenager on the phone, fast but clear"),
                ("operator", "108", "एम्बुलेंस निकल रही है। गाड़ी पास हो तो तुरंत सबसे पास के पी एच सी ले जाइए, देर मत कीजिए।", ["AMBULANCE nikal rahi hai.", "GAADI paas ho to turant sabse paas ke PHC le jaiye,", "DER mat kijiye."], None)]),
    # 11 - light beat: Kaka's first ride in the village auto
    dict(kind="story", layers=[("bg", "khet-dusk"),
                               ("prop", "auto", 520, 960, 1.0, {"moving": True, "move": (900, 0)})],
         tint=(255, 220, 160, 0.08), cam=(1.0, 1.06, 0.5, 0.6), chips=[("SUBAH 6:05 · PHC KI TARAF", "white", "#111", 0)],
         lines=[("kaka", "Kaka", "सत्तर साल में पहली बार ऑटो में बैठा हूँ, और वो भी एक बिच्छू की वजह से!", ["SATTAR saal mein pehli baar AUTO mein baitha hoon,", "aur wo bhi ek BICHHU ki wajah se!"], "old man, weak but joking"),
                ("beti", "Gudiya", "काका, बिच्छू को थैंक यू मत बोलना!", ["Kaka, BICHHU ko thank you", "mat BOLNA!"], "little girl, giggling through tears")]),
    # 12 - PHC: the doctor on time and on the ojha's hour
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "kaka", 1520, 620, 0.6, "sad", (-1, 0.2), {"rot": 78, "still": True}),
                               ("actor", "doctor", 1060, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 720, 610, 0.6, "worried", (1, 0.2)),
                               ("actor", "beti", 480, 690, 0.46, "sad", (1, 0.2))],
         cam=(1.0, 1.08, 0.6, 0.5), chips=[("PRATHMIK SWASTHYA KENDRA (PHC)", "white", "#1f6f4a", 0)],
         lines=[("doctor", "Doctor", "सही वक़्त पर लाए। कुछ बिच्छुओं का ज़हर दिल और साँस पर असर करता है, इसका इलाज अस्पताल में है, निगरानी में।", ["SAHI waqt pe laaye.", "Kuch bichhuon ka zeher DIL aur SAANS pe asar karta hai,", "iska ilaaj HOSPITAL mein hai, nigraani mein."], "rural doctor, calm, serious"),
                ("doctor", "Doctor", "बच्चों के लिए ये और भी खतरनाक है। झाड़-फूँक में जो एक घंटा जाता, वही सबसे कीमती था।", ["BACHCHON ke liye ye aur bhi khatarnaak hai.", "JHAAD-PHOONK mein jo ek ghanta jaata,", "wahi sabse KEEMTI tha."], "rural doctor, kind, firm")]),
    # 13 - that night: Gudiya needs to go out, barefoot in the dark
    dict(kind="story", layers=[("bg", "h-aangan-night"),
                               ad("beti", 1100, "worried", (-1, 0.2), {"move": (-120, 0, 0.0, 0.6), "walk": True}),
                               ("glow", 1300, 470, 120, "#ffcf7a", 0.4, True)],
         tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.65), chips=[("USI RAAT 11:20 · ANDHERA AANGAN", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "बस दो कदम पर तो नल है... चप्पल कौन ढूँढे, अँधेरे में ही चली जाती हूँ।", ["Bas DO KADAM pe to nal hai...", "CHAPPAL kaun dhoondhe,", "ANDHERE mein hi chali jaati hoon."], "little girl, sleepy, whispering")]),
    dict(kind="choice", hold=2.4, a=("NANGE PAIR, ANDHERE MEIN", "bas do kadam hai"), b=("TORCH + CHAPPAL JHAADKAR", "pehle dekho, phir pehno"),
         lines=[("narr", "", "आप क्या करते? अँधेरे में नंगे पैर... या टॉर्च जलाकर, चप्पल झाड़कर?",
                 ["Aap kya karte?", "ANDHERE mein nange pair...", "ya TORCH jalaakar, CHAPPAL jhaadkar?"], ASK)]),
    # 15 - reveal 3: the torch finds another one by the matka
    dict(kind="story", layers=[("bg", "h-aangan-night"),
                               ("prop", "h-scorpion", 1430, 790, 0.8, {"angry": True}),
                               ("glow", 1430, 760, 180, "#fff2c0", 0.55),
                               ("prop", "torch", 1180, 640, 1.0, {"aim": 1}),
                               ad("beta", 1000, "shock", (1, 0.3), {"pose": "point", "dir": 1}),
                               ad("beti", 760, "shock", (1, 0.2), {"pose": "cheeks"})],
         tint=NIGHT, red=True, cam=(1.0, 1.14, 0.62, 0.65), chips=[("MATKE KE PAAS EK AUR!", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "रुक! टॉर्च देख, मटके के पास एक और! बिच्छू रात में निकलते हैं, नमी और पत्थरों के बीच छिपते हैं।", ["RUK! TORCH dekh, matke ke paas EK AUR!", "Bichhu RAAT mein nikalte hain,", "NAMI aur pattharon ke beech chhipte hain."], "teenager, sharp whisper"),
                ("beti", "Gudiya", "मैं ठीक वहीं नंगे पैर जा रही थी...", ["Main THEEK wahin", "NANGE pair ja rahi thi..."], "little girl, frozen, scared")]),
    # 16 - emotional close: shoes go inside, upside down; everyone shakes them out
    dict(kind="story", layers=[AANGAN,
                               ("prop", "h-juti", 1180, 820, 0.8, {"tipped": True}),
                               ad("kaka", 900, "happy", (1, 0.3), {"pose": "open"}),
                               ad("beti", 1400, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ad("dadi", 620, "relief", (1, 0.2), {"pose": "clasp"})],
         cam=(1.06, 1.0, 0.55, 0.6), chips=[("AGLE DIN · NAYA NIYAM: JOOTA JHAADO", "white", "#111", 0)],
         lines=[("kaka", "Kaka", "आज से जूते रात को अंदर, और पहनने से पहले तीन बार ठक-ठक-ठक!", ["Aaj se joote RAAT ko andar,", "aur pehenne se pehle TEEN baar", "thak-thak-THAK!"], "old man, cheerful, demonstrating"),
                ("dadi", "Kaki", "और मैं भी ओझा के चक्कर में फँसी थी... बच्चों ने बचा लिया।", ["Aur main bhi OJHA ke chakkar mein phansi thi...", "BACHCHON ne bacha liya."], "old woman, sheepish, grateful"),
                ("beti", "Gudiya", "काका, रज़ाई भी झाड़ना!", ["Kaka, RAZAAI bhi jhaadna!"], "little girl, bossy, smiling")]),
    dict(kind="steps", steps_title="BICHHU: YAAD RAKHO",
         steps=["JOOTE, KAPDE, BISTAR JHAADKAR", "RAAT MEIN TORCH + CHAPPAL", "KAATE TO: SHAANT, HILAO MAT",
                "SAABUN-PAANI · KAPDE MEIN THANDA SEK", "CHEERA, CHOOSNA, RASSI NAHI", "JHAAD-PHOONK NAHI",
                "TURANT PHC / HOSPITAL · 108", "BACHCHE KO KAATE: AUR JALDI"],
         lines=[("narr", "", "जूते, कपड़े और बिस्तर झाड़कर पहनो, खासकर गाँव में और बरसात में। रात में टॉर्च और चप्पल के बिना मत निकलो। बिच्छू काटे तो शांत रहो, उस हिस्से को हिलाओ मत। साबुन और पानी से धोओ, कपड़े में लपेटकर ठंडा सेक करो। चीरा, चूसना, कसी रस्सी, और झाड़-फूँक नहीं। तुरंत सबसे पास के पी एच सी या अस्पताल जाओ, एक सौ आठ बुलाओ। बच्चे को काटे तो और भी जल्दी।",
                 ["JOOTE, kapde, bistar JHAADKAR.", "Raat mein TORCH + CHAPPAL.", "Kaate to: SHAANT, hilao mat.", "SAABUN-paani, THANDA sek.",
                  "CHEERA, choosna, RASSI nahi.", "JHAAD-PHOONK nahi.", "Turant PHC / hospital, 108.", "BACHCHE ko kaate: aur JALDI."], None)]),
    dict(kind="outro", layers=[AANGAN,
                               ad("dadi", 420, "happy", (1, 0.2)),
                               ad("kaka", 680, "happy", (1, 0.2), {"pose": "open"}),
                               ad("beta", 940, "happy", (1, 0.2), {"pose": "stop"}),
                               ad("beti", 1140, "happy", (1, 0.2))],
         cam=(1.04, 1.0, 0.45, 0.6), outro_title=[("GAON MEIN BICHHU DEKHA HAI?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके गाँव में बिच्छू काटे तो लोग क्या करते हैं? कमेंट में बताओ, और ये वीडियो गाँव के हर घर तक भेजो।",
                 ["Aapke GAON mein bichhu kaate to log kya karte hain?", "COMMENT karo, aur video har GHAR tak bhejo."], None)]),
], seo=dict(
    title="Joote Mein Bichhu! Cheera Lagaoge Ya Hospital? 😱🦂 | Raat Ki Kahaani",
    description=("सुबह 5:30, गाँव का आँगन। काका ने रात भर बाहर पड़ा जूता पहना… और पैर में आग! जूते से काला बिच्छू निकला। "
                 "पड़ोसी बोले: 'ब्लेड से चीरा, कसी रस्सी, और ओझा बाबा!' आप क्या करते?\n\n"
                 "✅ बिच्छू से बचाव और काटने पर:\n"
                 "1. जूते, कपड़े, बिस्तर झाड़कर पहनो; जूते रात को अंदर रखो\n"
                 "2. रात में टॉर्च और चप्पल के बिना मत निकलो\n"
                 "3. काटे तो शांत रहो, उस हिस्से को हिलाओ मत\n"
                 "4. साबुन और पानी से धोओ; कपड़े में लपेटकर ठंडा सेक\n"
                 "5. चीरा, चूसना, कसी रस्सी नहीं\n"
                 "6. झाड़-फूँक / मंत्र में वक़्त मत गँवाओ\n"
                 "7. तुरंत सबसे पास के PHC या अस्पताल; 108 बुलाओ\n"
                 "8. बच्चे को काटे, या पसीना, उल्टी, ठंडे हाथ, साँस में दिक्कत हो: और भी जल्दी\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #scorpionsting #villagesafety #2danimation"),
    tags=["scorpion sting first aid", "raat ki kahani", "hindi animated story", "bichhu ne kaata", "jhaad phoonk andhvishwas",
          "village health hindi", "phc hospital", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = BICHHU
