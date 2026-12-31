"""RK-74  summer diarrhoea in a toddler: "stop milk, give cola" vs ORS + feeding + danger signs (storyboard: storyboards/rk74_dast_aur_ors.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice follows MoHFW (Stop Diarrhoea Campaign / IDCF), WHO and IAP: ORS made exactly as the packet says with clean
# water, small frequent sips (if the child vomits, wait about 10 minutes and go on slowly), keep breastfeeding and
# feeding, zinc as the doctor advises, no cola / packaged juice; danger signs (very sleepy, cannot drink, sunken eyes,
# no urine for many hours, blood in stool) = hospital now; hand washing, clean water. No doses invented.

PARI = dict(rot=80, still=True)  # Pari (about 1.5 years) lying down


def sofa_pari(mood="sad", opts=None):
    return ("actor", "beti", 420, 650, 0.32, mood, (1, 0.2), {**PARI, **(opts or {})})


DAST = dict(slug="rk74_dast_aur_ors", thumb=dict(scene=2, face=("mummy", "worried", 1660, 600, 1.0),
                                                 text=[("DAST MEIN COLA?", "white", 130), ("DOODH BAND?", RED, 150)]),
            scenes=[
    # 1 - hook: the fifth loose motion since morning, in the June heat
    dict(kind="story", layers=[("bg", "flat-day"), sofa_pari(),
                               ("actor", "mummy", 900, 610, 0.6, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "dadi", 1300, 610, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.08, 0.4, 0.55), chips=[("JUNE · DOPAHAR 2 BAJE · 44°C", "white", "#111", 0)],
         title=[("JUNE KI DOPAHAR", "white", 110), ("SUBAH SE PAANCH BAAR...", YEL, 100)],
         lines=[("mummy", "Mummy", "माँजी, सुबह से ये पाँचवीं बार है। परी की पॉटी फिर से पानी जैसी।", ["Maaji, subah se ye PAANCHVI baar hai.", "Pari ki potty phir se PAANI jaisi."], "young mother, anxious, changing a nappy"),
                ("dadi", "Dadi", "गर्मी लग गई है बहू। दूध और खाना बंद करो, पेट को आराम दो।", ["GARMI lag gayi hai bahu.", "DOODH aur KHAANA band karo,", "pet ko aaraam do."], "grandmother, sure of herself")]),
    # 2 - the neighbour's cure: cola
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "aurat", 1500, 610, 0.6, "happy", (-1, 0.2), {"pose": "gesture"}),
                               ("prop", "h-cola", 1300, 900, 0.9, {}),
                               ("actor", "mummy", 1040, 610, 0.6, "worried", (1, 0.2)),
                               ("actor", "beta", 700, 620, 0.58, "worried", (1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.1, 0.7, 0.55), chips=[("PADOSAN KA NUSKHA", "white", "#111", 0)], fx=[("door_open", 0.0, -10)],
         lines=[("aurat", "Sharma Aunty", "ये लो, ठंडी कोला। दो घूँट में पेट ठीक! मेरे बंटी को भी यही दी थी।", ["Ye lo, THANDI cola.", "Do ghoont mein pet THEEK!", "Mere Bunty ko bhi YAHI di thi."], "neighbour aunty, cheerful, confident"),
                ("beta", "Rahul", "आंटी, कोला? इतनी छोटी बच्ची को?", ["Aunty, COLA?", "Itni CHHOTI bachchi ko?"], "teenager, doubtful")]),
    dict(kind="choice", hold=2.8, a=("DOODH-KHAANA BAND, COLA", "pet ko aaraam, thanda"), b=("ORS + KHAANA JAARI", "doctor se poochho"),
         lines=[("narr", "", "आप क्या करते? दूध-खाना बंद करके कोला पिलाते... या ओ आर एस, और खाना जारी रखते?",
                 ["Aap kya karte?", "Doodh-khaana BAND karke COLA pilaate...", "ya ORS, aur khaana JAARI?"], ASK)]),
    # 4 - reveal 1: the doctor on a video call
    dict(kind="story", layers=S.close("doctor", "worried", "hospital:blur", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("VIDEO CALL · DR. MEHTA (BACHCHON KI DOCTOR)", "white", "#111", 0), ("COLA / JUICE: DAST BADHAATE HAIN", RED, "white", 1.5)],
         fx=[("phone_ring", 0.0, -8)],
         lines=[("doctor", "Dr. Mehta", "कोला बिल्कुल नहीं! उसमें बहुत चीनी है, वो आँतों से और पानी खींचती है, दस्त और बढ़ते हैं। डिब्बे वाला जूस भी नहीं।", ["COLA bilkul nahi! Usmein bahut CHEENI hai,", "wo aanton se aur PAANI kheenchti hai,", "dast aur BADHTE hain. Dibbe waala JUICE bhi nahi."], "paediatrician, calm but firm, on a video call"),
                ("doctor", "Dr. Mehta", "और दूध, माँ का दूध, खाना, कुछ बंद नहीं करना। भूखा बच्चा जल्दी कमज़ोर होता है।", ["Aur DOODH, maa ka doodh, KHAANA,", "kuch BAND nahi karna.", "BHOOKHA bachcha jaldi kamzor hota hai."], "paediatrician, kind, clear")]),
    # 5 - what she wants instead (ORS + zinc), cola goes back
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "h-cola", 1300, 900, 0.9, {"crossed": True}),
                               ("actor", "aurat", 1560, 610, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 760, 620, 0.58, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "dadi", 420, 610, 0.6, "worried", (1, 0.2))],
         cam=(1.04, 1.12, 0.6, 0.5), chips=[("ORS + ZINC (DOCTOR KI SALAH SE)", YEL, "#111", 0.4)],
         lines=[("beta", "Rahul", "डॉक्टर कह रही हैं: ओ आर एस, थोड़ा-थोड़ा बार-बार। और ज़िंक की दवा, जितनी और जितने दिन वो बताएँगी।", ["Doctor keh rahi hain: ORS, thoda-thoda BAAR-BAAR.", "Aur ZINC ki dawa,", "jitni aur jitne din WO batayengi."], "teenager, relaying carefully"),
                ("aurat", "Sharma Aunty", "अरे बाप रे... और मैं तो बंटी को हर बार कोला देती थी!", ["Arre BAAP re...", "Aur main to Bunty ko HAR BAAR cola deti thi!"], "neighbour aunty, embarrassed")]),
    # 6 - kitchen: Dadi's shortcut for the ORS
    dict(kind="story", layers=[("bg", "kitchen"),
                               ("prop", "h-ors", 1500, 630, 0.9, {"glass": False}),
                               ("actor", "dadi", 1000, 610, 0.6, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "mummy", 640, 610, 0.6, "worried", (1, 0.2))],
         cam=(1.0, 1.1, 0.65, 0.5), chips=[("ORS BANAANA HAI", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "आधा पैकेट आधे गिलास पानी में घोल दो। गाढ़ा होगा तो जल्दी असर करेगा।", ["AADHA packet aadhe GILAAS paani mein ghol do.", "GAADHA hoga to jaldi asar karega."], "grandmother, practical, confident"),
                ("mummy", "Mummy", "और नल का पानी चलेगा? उबालने में तो देर लगेगी।", ["Aur NAL ka paani chalega?", "UBAALNE mein to der lagegi."], "mother, hurried")]),
    dict(kind="choice", hold=2.6, a=("ANDAAZE SE, GAADHA", "aadha packet, thoda paani"), b=("PACKET PE LIKHA, BILKUL WAISA", "poora packet, utna saaf paani"),
         lines=[("narr", "", "ओ आर एस कैसे घोलते? अंदाज़े से, गाढ़ा... या पैकेट पर जैसा लिखा है, बिल्कुल वैसा, साफ़ पानी में?",
                 ["ORS kaise gholte?", "ANDAAZE se, gaadha...", "ya PACKET pe jaisa likha hai, bilkul WAISA?"], ASK)]),
    # 8 - reveal 2: Rahul reads the packet aloud (close on the packet)
    dict(kind="story", layers=[("bg", "kitchen:blur"),
                               ("prop", "h-ors", 960, 860, 2.6, {"glass": False, "jug": False}),
                               ("actor", "beta", 1500, 620, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.1, 0.5, 0.55), chips=[("1 POORA PACKET · JITNA PAANI LIKHA HAI", YEL, "#111", 0.3)],
         lines=[("beta", "Rahul", "रुको दादी! यहाँ लिखा है: पूरा एक पैकेट, ठीक उतने पानी में जितना लिखा है, यानी एक लीटर।", ["Ruko Dadi! Yahan likha hai:", "POORA ek packet, theek utne paani mein", "jitna LIKHA hai, yaani ek LITRE."], "teenager, reading the packet aloud"),
                ("beta", "Rahul", "गाढ़ा ओ आर एस नमक ज़्यादा कर देता है, बच्चे को नुकसान। और पानी उबालकर ठंडा किया हुआ, या पीने का साफ़ पानी।", ["GAADHA ORS namak zyada kar deta hai,", "bachche ko NUKSAAN.", "Paani UBAALKAR thanda, ya peene ka SAAF paani."], "teenager, firm, careful")]),
    # 9 - making it right; 24-hour rule
    dict(kind="story", layers=[("bg", "kitchen"),
                               ("prop", "h-ors", 1500, 630, 0.9, {}),
                               ("actor", "mummy", 1060, 610, 0.6, "happy", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "dadi", 620, 610, 0.6, "relief", (1, 0.2), {"pose": "clasp"})],
         cam=(1.06, 1.0, 0.7, 0.5), chips=[("BANA HUA ORS: 24 GHANTE TAK · PHIR NAYA", "white", "#111", 0.4)],
         lines=[("mummy", "Mummy", "साफ़ हाथ, साफ़ जग, पूरा पैकेट, पूरा लीटर। और चौबीस घंटे बाद बचा हुआ फेंककर नया।", ["SAAF haath, saaf jug,", "POORA packet, poora LITRE.", "24 GHANTE baad bacha hua phenkkar NAYA."], "mother, repeating it to remember"),
                ("dadi", "Dadi", "ठीक है बाबा, हमारे ज़माने में तो सब अंदाज़े से चलता था।", ["Theek hai baba,", "hamaare ZAMAANE mein to sab andaaze se chalta tha."], "grandmother, grumbling, half smiling")]),
    # 10 - light beat: the taste test
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 860, 740, 0.3, "angry", (1, 0.2)),
                               ("actor", "beta", 1120, 620, 0.58, "pain", (-1, 0.2), {"pose": "clutch"}),
                               ("actor", "dadi", 1440, 610, 0.6, "happy", (-1, 0.2), {"pose": "clasp"}),
                               ("prop", "h-spoon", 990, 760, 0.6, {"angle": -20})],
         cam=(1.0, 1.1, 0.55, 0.6), chips=[("CHAMMACH SE · THODA THODA", "white", "#111", 0)],
         lines=[("beti", "Pari", "छी! गंदा! नहीं!", ["CHHI! Ganda! NAHI!"], "toddler, about one and a half, scrunching her face"),
                ("beta", "Rahul", "अच्छा? मैं चखता हूँ... उफ़! नमकीन नींबू पानी, बिना नींबू के!", ["Achha? Main CHAKHTA hoon...", "UFF! NAMKEEN nimbu paani,", "bina NIMBU ke!"], "teenager tasting, pulling a funny face"),
                ("dadi", "Dadi", "हा हा! अब बहन के साथ भाई भी मुँह बना रहा है।", ["Ha ha! Ab BEHEN ke saath", "BHAI bhi munh bana raha hai."], "grandmother laughing")]),
    # 11 - Pari throws up; Mummy wants to give up on ORS
    dict(kind="story", layers=[("bg", "flat-day"), sofa_pari("pain"),
                               ("actor", "mummy", 860, 610, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "beta", 1200, 620, 0.58, "worried", (-1, 0.2), {"pose": "stop"})],
         cam=(1.0, 1.1, 0.4, 0.55), chips=[("ULTI HO GAYI", RED, "white", 0.2)],
         lines=[("mummy", "Mummy", "उल्टी कर दी! सारा ओ आर एस बाहर! बेकार है, रहने दो।", ["ULTI kar di! Saara ORS BAAHAR!", "BEKAAR hai, rehne do."], "mother, frustrated, near tears"),
                ("beta", "Rahul", "डॉक्टर ने कहा था: उल्टी हो तो दस मिनट रुको, फिर और धीरे, एक-एक चम्मच। बंद नहीं करना।", ["Doctor ne kaha tha: ulti ho to DAS MINUTE ruko,", "phir aur DHEERE, ek-ek chammach.", "BAND nahi karna."], "teenager, calm, reassuring")]),
    # 12 - night: Pari is too quiet; Dadi says let her sleep
    dict(kind="story", layers=[("bg", "flat-midnight"), sofa_pari("sad"),
                               ("actor", "mummy", 860, 610, 0.6, "worried", (-1, 0.2), {"pose": "clutch"}),
                               ("actor", "dadi", 1260, 610, 0.6, "worried", (-1, 0.2)),
                               ("glow", 900, 300, 300, "#ffcf7a", 0.25)],
         tint=NIGHT, cam=(1.0, 1.12, 0.35, 0.55), chips=[("RAAT 11:30 · DOPAHAR SE NAPPY SOOKHA", RED, "white", 0.3)],
         lines=[("mummy", "Mummy", "माँजी, दोपहर से इसकी नैपी सूखी है। आँखें अंदर धँसी लग रही हैं, और ये उठ ही नहीं रही।", ["Maaji, DOPAHAR se iski nappy SOOKHI hai.", "AANKHEIN andar dhansi lag rahi hain,", "aur ye UTH hi nahi rahi."], "mother whispering, frightened"),
                ("dadi", "Dadi", "थक गई है बेचारी, सोने दो। सुबह डॉक्टर को दिखा देंगे।", ["THAK gayi hai bechaari, sone do.", "SUBAH doctor ko dikha denge."], "grandmother, tired, soothing")]),
    dict(kind="choice", hold=2.6, a=("SUBAH TAK RUKO", "thaki hai, sone do"), b=("ABHI HOSPITAL", "ye khatre ke nishaan hain"),
         lines=[("narr", "", "आप क्या करते? सुबह तक सोने देते... या अभी, इसी वक़्त अस्पताल?",
                 ["Aap kya karte?", "SUBAH tak sone dete...", "ya ABHI, isi waqt HOSPITAL?"], ASK)]),
    # 14 - reveal 3: emergency, the doctor confirms the danger signs
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 640, 0.32, "sad", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1000, 600, 0.62, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 640, 600, 0.62, "worried", (1, 0.2)),
                               ("actor", "mummy", 420, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True})],
         tint=NIGHT, cam=(1.0, 1.08, 0.6, 0.5), chips=[("EMERGENCY · RAAT 12:05", "white", RED, 0)], fx=[("siren", 0.0, -14)],
         lines=[("doctor", "Doctor", "अच्छा किया अभी ले आए। इसके शरीर में पानी बहुत कम हो गया है, सुबह तक बहुत देर हो सकती थी।", ["ACHHA kiya abhi le aaye.", "Iske sharir mein PAANI bahut kam ho gaya hai,", "SUBAH tak bahut der ho sakti thi."], "emergency doctor, urgent, kind"),
                ("papa", "Papa", "डॉक्टर साहब, कैसे पता चले कि अब घर पर नहीं संभलेगा?", ["Doctor saahab, kaise PATA chale", "ki ab ghar pe nahi SANBHLEGA?"], "father, shaken")]),
    # 15 - the danger signs, from the doctor (close-up)
    dict(kind="story", layers=S.close("doctor", "worried", "hospital:blur", {"pose": "open"}), tint=(10, 20, 60, 0.15), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("KHATRE KE NISHAAN = TURANT HOSPITAL", RED, "white", 0.3)],
         lines=[("doctor", "Doctor", "बहुत सुस्त हो, पी न पाए, आँखें धँसी हों, छह-आठ घंटे पेशाब न हो, या पॉटी में खून हो, तो तुरंत अस्पताल।", ["Bahut SUST ho, PEE na paaye, aankhein DHANSI hon,", "chhah-aath ghante PESHAAB na ho,", "ya potty mein KHOON ho, to TURANT hospital."], "doctor, slow and clear"),
                ("doctor", "Doctor", "और दस्त रोकने की कोई दवा अपने से नहीं। जो भी दवा, डॉक्टर की सलाह से।", ["Aur dast ROKNE ki koi dawa apne se NAHI.", "Jo bhi dawa, DOCTOR ki salah se."], "doctor, firm")]),
    # 16 - next morning, recovering; Dadi's apology; hand washing
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 640, 0.32, "happy", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "dadi", 1080, 600, 0.62, "sad", (1, 0.2), {"pose": "clasp", "tear": True}),
                               ("actor", "mummy", 760, 600, 0.62, "relief", (1, 0.2)),
                               ("actor", "beta", 480, 610, 0.6, "happy", (1, 0.2))],
         cam=(1.06, 1.0, 0.6, 0.5), chips=[("AGLI SUBAH · PARI MUSKURAAYI", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "मेरी वजह से... मैंने ही कहा था दूध बंद करो, सोने दो।", ["Meri WAJAH se...", "Maine hi kaha tha doodh BAND karo, SONE do."], "grandmother, crying softly"),
                ("mummy", "Mummy", "नहीं माँजी, अब हम सब ने सीख लिया। और आज से खाने से पहले, पॉटी के बाद, सबके हाथ साबुन से।", ["Nahi Maaji, ab hum SAB ne seekh liya.", "Aur aaj se khaane se pehle, potty ke baad,", "sabke haath SAABUN se."], "mother, warm, holding her hand"),
                ("beti", "Pari", "दादी! दूधू!", ["DAADI! DOODHU!"], "toddler, cheerful, reaching out")]),
    dict(kind="steps", steps_title="BACHCHE KO DAST: YAAD RAKHO",
         steps=["ORS: PACKET PE LIKHA, BILKUL WAISA", "SAAF / UBLA PAANI · 24 GHANTE BAAD NAYA", "BAAR-BAAR · ULTI? 10 MIN RUKO",
                "DOODH / MAA KA DOODH / KHAANA JAARI", "ZINC: DOCTOR KI SALAH SE", "COLA, JUICE, APNE SE DAWA NAHI",
                "SUST · PESHAAB NAHI · KHOON: HOSPITAL", "SAABUN SE HAATH · SAAF PAANI"],
         lines=[("narr", "", "बच्चे को दस्त हों तो ओ आर एस दो, पैकेट पर जैसा लिखा है बिल्कुल वैसा, साफ़ या उबालकर ठंडे पानी में, और चौबीस घंटे बाद नया। थोड़ा-थोड़ा बार-बार पिलाओ, उल्टी हो तो दस मिनट रुककर फिर धीरे। माँ का दूध, दूध और खाना जारी रखो। ज़िंक डॉक्टर की सलाह से। कोला, जूस, और अपने से दस्त रोकने की दवा नहीं। बहुत सुस्त हो, पी न पाए, आँखें धँसी हों, घंटों पेशाब न हो, या खून आए, तो तुरंत अस्पताल। और साबुन से हाथ, साफ़ पानी।",
                 ["ORS: packet pe LIKHA, bilkul waisa.", "SAAF paani, 24 ghante baad NAYA.", "THODA-thoda, ulti? 10 MIN ruko.", "DOODH aur KHAANA jaari.",
                  "ZINC: doctor ki salah se.", "COLA, juice, apne se DAWA nahi.", "Khatre ke NISHAAN: turant HOSPITAL.", "SAABUN se haath, saaf paani."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 420, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "papa", 680, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 940, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "beti", 1120, 740, 0.3, "happy", (1, 0.2)),
                               ("actor", "beta", 1360, 620, 0.58, "happy", (-1, 0.2), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKE GHAR MEIN ORS HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में ओ आर एस के पैकेट रखे हैं? कमेंट में बताओ, और ये वीडियो हर माँ और दादी को भेजो।",
                 ["Aapke ghar mein ORS ke PACKET rakhe hain?", "COMMENT karo, aur ye video har MAA aur DAADI ko bhejo."], None)]),
], seo=dict(
    title="Garmi Mein Bachche Ko Dast! Doodh Band Karoge, Cola Piloge? 😨🥤 | Raat Ki Kahaani",
    description=("जून की दोपहर, डेढ़ साल की परी को सुबह से पाँच बार पानी जैसे दस्त। दादी: 'दूध-खाना बंद करो।' "
                 "पड़ोसन: 'ठंडी कोला पिलाओ, पेट ठीक!' आप क्या करते?\n\n"
                 "✅ बच्चे को दस्त हों तो:\n"
                 "1. ओ आर एस: पैकेट पर जैसा लिखा है, बिल्कुल वैसा (पूरा पैकेट, उतना ही पानी); गाढ़ा कभी नहीं\n"
                 "2. साफ़ या उबालकर ठंडा पानी; बना ORS 24 घंटे बाद फेंककर नया\n"
                 "3. थोड़ा-थोड़ा, बार-बार; उल्टी हो तो 10 मिनट रुककर फिर धीरे\n"
                 "4. माँ का दूध, दूध और खाना जारी रखें\n"
                 "5. ज़िंक: डॉक्टर की सलाह से, जितने दिन वो बताएँ\n"
                 "6. कोला, डिब्बे का जूस, और अपने से दस्त रोकने की दवा नहीं\n"
                 "7. बहुत सुस्त, पी न पाए, आँखें धँसी, 6-8 घंटे पेशाब नहीं, पॉटी में खून: तुरंत अस्पताल\n"
                 "8. खाने से पहले और पॉटी के बाद साबुन से हाथ, पीने का साफ़ पानी\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #diarrhoea #ors #2danimation"),
    tags=["diarrhoea in children", "raat ki kahani", "hindi animated story", "ors kaise banaye", "dehydration signs baby",
          "zinc and ors", "summer health tips hindi", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = DAST
