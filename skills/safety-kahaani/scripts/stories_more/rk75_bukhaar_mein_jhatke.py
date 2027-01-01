"""RK-75  febrile seizure: a toddler with high fever starts jerking; cold water and a spoon in the mouth? (storyboard: storyboards/rk75_bukhaar_mein_jhatke.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# First aid follows Indian Red Cross / AIIMS-IAP febrile-seizure advice: lay the child on the side on a safe surface,
# nothing in the mouth, do not restrain, no cold water bath, time it, stay; see a doctor the same day after it stops
# (a first seizure needs a check); call 108 if it lasts over 5 minutes, breathing is difficult, the child does not
# wake, or it is the first one; fever medicine only as the doctor advises (it does not always prevent a seizure).

SEIZE = (5, None)  # constant small shake while the child is fitting
MISHTI_BED = ("actor", "beti", 520, 640, 0.34, "pain", (1, 0.2), {"rot": 80, "jerk": 8})


def flat(*actors, night=True):
    return [("bg", "flat-midnight" if night else "flat-day"), ("glow", 900, 260, 320, "#ffcf7a", 0.25)] + list(actors)


JHATKE = dict(slug="rk75_bukhaar_mein_jhatke", thumb=dict(scene=2, face=("mummy", "shock", 1660, 600, 1.0),
                                                          text=[("BUKHAAR MEIN JHATKE!", "white", 110), ("CHAMMACH DOGE?", RED, 140)]),
              scenes=[
    # 1 - hook: the fever is very high, Papa wants to wait till morning
    dict(kind="story", layers=flat(("actor", "beti", 520, 640, 0.34, "sad", (1, 0.2), {"rot": 80, "still": True}),
                                   ("actor", "mummy", 900, 610, 0.6, "worried", (-1, 0.2), {"pose": "clutch"}),
                                   ("actor", "papa", 1300, 610, 0.6, "sad", (-1, 0.2))),
         tint=NIGHT, cam=(1.0, 1.08, 0.4, 0.55), chips=[("RAAT 1:15 · MISHTI (2 SAAL) · TEZ BUKHAAR", "white", "#111", 0)],
         title=[("RAAT 1:15", "white", 110), ("BADAN TAWE JAISA GARAM...", YEL, 96)],
         lines=[("mummy", "Mummy", "सुनिए, मिष्टी का बदन तवे जैसा गरम है। और ये कुछ अजीब तरह से घूर रही है।", ["Suniye, Mishti ka badan TAWE jaisa garam hai.", "Aur ye kuch AJEEB tarah se ghoor rahi hai."], "young mother whispering, scared"),
                ("papa", "Papa", "शाम को दवा दी थी ना। सुबह डॉक्टर को दिखा देंगे, सो जाओ।", ["Shaam ko DAWA di thi na.", "SUBAH doctor ko dikha denge, so jaao."], "father, half asleep")]),
    # 2 - it starts: stiff, then jerking; Mummy's panic plan
    dict(kind="story", layers=flat(MISHTI_BED,
                                   ("actor", "mummy", 860, 610, 0.6, "shock", (-1, 0.2), {"pose": "cheeks"}),
                                   ("actor", "papa", 1200, 610, 0.6, "shock", (-1, 0.2), {"pose": "stop"})),
         tint=NIGHT, shake=SEIZE, red=True, tilt=(0, 4), cam=(1.04, 1.16, 0.35, 0.55), chips=[("JHATKE!", RED, "white", 0.2)],
         lines=[("mummy", "Mummy", "मिष्टी! इसके हाथ-पैर झटके मार रहे हैं! आँखें ऊपर चढ़ गईं!", ["MISHTI! Iske haath-pair JHATKE maar rahe hain!", "AANKHEIN upar chadh gayin!"], "mother screaming"),
                ("mummy", "Mummy", "ठंडे पानी की बाल्टी लाओ, इसे पानी में डालो! और चम्मच, मुँह में फँसाओ, जीभ कट जाएगी!", ["THANDE paani ki baalti lao, ise paani mein daalo!", "Aur CHAMMACH, munh mein phansao,", "JEEBH kat jaayegi!"], "mother, hysterical, giving orders"),
                ("papa", "Papa", "पकड़ो इसे कसकर! रोको इसे!", ["PAKDO ise kaskar! ROKO ise!"], "father shouting, grabbing")]),
    dict(kind="choice", hold=2.8, a=("THANDA PAANI + CHAMMACH", "kaskar pakdo, jeebh bachao"), b=("KARWAT PE LITAO", "munh mein kuch nahi, pakdo mat"),
         lines=[("narr", "", "आप क्या करते? ठंडे पानी में डालकर मुँह में चम्मच... या करवट पर लिटाकर, मुँह में कुछ नहीं?",
                 ["Aap kya karte?", "THANDE paani mein daalkar munh mein CHAMMACH...", "ya KARWAT pe litaakar, munh mein KUCH nahi?"], ASK)]),
    # 4 - reveal 1: Rahul stops the spoon (close on it), explains
    dict(kind="story", layers=[("bg", "flat-midnight:blur"),
                               ("prop", "h-spoon", 760, 600, 2.4, {"angle": -30}),
                               ("actor", "beta", 1360, 620, 0.66, "worried", (-1, 0.2), {"pose": "stop"})],
         tint=NIGHT, red=True, cam=(1.0, 1.1, 0.55, 0.5), chips=[("MUNH MEIN KUCH NAHI!", RED, "white", 0.2)],
         lines=[("beta", "Rahul", "मम्मी, चम्मच नहीं! दाँत टूटेंगे, टुकड़ा गले में जा सकता है। जीभ गले में नहीं जाती, मुँह में कुछ मत डालो!", ["Mummy, CHAMMACH nahi! DAANT tootenge,", "tukda GALE mein ja sakta hai.", "Jeebh gale mein NAHI jaati, munh mein kuch mat daalo!"], "teenager rushing in, firm, urgent"),
                ("beta", "Rahul", "और ठंडा पानी झटके नहीं रोकता। बच्ची काँपेगी, पानी नाक-मुँह में जा सकता है।", ["Aur THANDA paani jhatke nahi rokta.", "Bachchi KAANPEGI,", "paani NAAK-MUNH mein ja sakta hai."], "teenager, quick and clear")]),
    # 5 - the right moves, on the floor
    dict(kind="story", layers=flat(("prop", "pillow", 760, 950, 0.5, {}),
                                   ("actor", "beti", 820, 900, 0.34, "pain", (1, 0.2), {"rot": 90, "jerk": 6}),
                                   ("actor", "beta", 1120, 640, 0.6, "worried", (-1, 0.3), {"pose": "stop"}),
                                   ("actor", "mummy", 460, 610, 0.6, "sad", (1, 0.3), {"pose": "clasp", "tear": True})),
         tint=NIGHT, shake=(3, None), cam=(1.04, 1.14, 0.45, 0.7), chips=[("ZAMEEN PE · KARWAT PE · ASPAAS SE SAMAAN HATAO", YEL, "#111", 0.3)],
         lines=[("beta", "Rahul", "बिस्तर से नीचे, ज़मीन पर, करवट पर। सिर के नीचे कुछ नरम। आसपास से चीज़ें हटाओ, कपड़े ढीले।", ["Bistar se neeche, ZAMEEN pe, KARWAT pe.", "Sir ke neeche kuch NARAM.", "Aaspaas se cheezein HATAO, kapde DHEELE."], "teenager, calm and steady, kneeling"),
                ("beta", "Rahul", "पकड़ना नहीं, बस पास रहो। पापा, घड़ी देखो, कितनी देर चला, नोट करो।", ["PAKADNA nahi, bas PAAS raho.", "Papa, GHADI dekho,", "kitni der chala, NOTE karo."], "teenager, firm")]),
    # 6 - the clock (close on Papa with his phone)
    dict(kind="story", layers=S.close("papa", "worried", "flat-midnight:blur", {"pose": "phone", "sweat": True}), tint=NIGHT,
         cam=(1.0, 1.08, 0.5, 0.45), chips=[("JHATKE: 1 MINUTE 40 SECOND...", "white", RED, 0), ("5 MINUTE SE ZYADA? TURANT 108", YEL, "#111", 1.2)],
         lines=[("papa", "Papa", "एक मिनट चालीस सेकंड... राहुल, कब तक चलेगा ये?", ["Ek minute CHAALIS second...", "Rahul, KAB tak chalega ye?"], "father, voice shaking, watching the phone"),
                ("beta", "Rahul", "ज़्यादातर दो-तीन मिनट में रुक जाते हैं। पाँच मिनट से ज़्यादा चले, या साँस में दिक्कत हो, तो तुरंत एक सौ आठ।", ["Zyaadatar DO-TEEN minute mein ruk jaate hain.", "PAANCH minute se zyada chale, ya SAANS mein dikkat,", "to TURANT 108."], "teenager, steady")]),
    # 7 - it stops: Mishti goes limp and sleepy, Papa relaxes
    dict(kind="story", layers=flat(("prop", "pillow", 760, 950, 0.5, {}),
                                   ("actor", "beti", 820, 900, 0.34, "sad", (1, 0.2), {"rot": 90, "still": True}),
                                   ("actor", "papa", 1200, 610, 0.6, "relief", (-1, 0.2), {"pose": "open"}),
                                   ("actor", "mummy", 460, 610, 0.6, "sad", (1, 0.3), {"pose": "clasp"})),
         tint=NIGHT, cam=(1.0, 1.08, 0.55, 0.62), chips=[("2 MINUTE 10 SECOND · JHATKE RUKE", "white", "#111", 0)],
         lines=[("papa", "Papa", "रुक गया! भगवान का शुक्र है। अब सो रही है, सुबह आराम से डॉक्टर के पास चलेंगे।", ["RUK gaya! Bhagwan ka shukr hai.", "Ab SO rahi hai,", "SUBAH aaraam se doctor ke paas chalenge."], "father, exhausted, relieved"),
                ("mummy", "Mummy", "पर ये पहली बार हुआ है... ये इतनी सुस्त क्यों है?", ["Par ye PEHLI baar hua hai...", "Ye itni SUST kyun hai?"], "mother, uneasy")]),
    dict(kind="choice", hold=2.6, a=("RUK GAYA, SUBAH DIKHAO", "ab so rahi hai"), b=("PEHLI BAAR: ABHI 108", "aaj hi doctor ki jaanch"),
         lines=[("narr", "", "झटके रुक गए। अब आप क्या करते? सुबह तक इंतज़ार... या पहली बार है, तो अभी एक सौ आठ?",
                 ["Jhatke ruk gaye. Ab aap kya karte?", "SUBAH tak intezaar...", "ya PEHLI baar hai, to ABHI 108?"], ASK)]),
    # 9 - reveal 2: Mummy calls 108; the operator agrees
    dict(kind="story", layers=S.close("mummy", "worried", "flat-midnight:blur", {"pose": "phone", "tear": True}), tint=NIGHT,
         cam=(1.0, 1.06, 0.5, 0.45), chips=[("108", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("mummy", "Mummy", "हैलो, एक सौ आठ? दो साल की बच्ची, तेज़ बुखार, दो मिनट झटके आए, पहली बार। अब बहुत सुस्त है।", ["Hello 108? DO SAAL ki bachchi, tez bukhaar,", "do minute JHATKE aaye, PEHLI baar.", "Ab bahut SUST hai."], "mother on the phone, crying but clear"),
                ("operator", "108", "आपने सही किया। करवट पर ही रखिए, मुँह में कुछ मत दीजिए, साँस देखते रहिए। एम्बुलेंस निकल गई है।", ["Aapne SAHI kiya. KARWAT pe hi rakhiye,", "munh mein KUCH mat dijiye, SAANS dekhte rahiye.", "AMBULANCE nikal gayi hai."], None)]),
    # 10 - light beat: the neighbour arrives with a shoe to sniff
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "aurat", 1300, 640, 0.6, "worried", (-1, 0.2), {"pose": "gesture"}),
                               ("prop", "h-juti", 1120, 820, 0.7, {}),
                               ("actor", "beta", 820, 640, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "papa", 560, 640, 0.6, "relief", (1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.08, 0.6, 0.5), chips=[("PADOSAN · HAATH MEIN JOOTA", "white", "#111", 0)],
         lines=[("aurat", "Verma Aunty", "मिर्गी है! ये जूता सुँघाओ, झट से होश आएगा! मेरी सास कहती थीं।", ["MIRGI hai! Ye JOOTA sunghao,", "jhat se HOSH aayega!", "Meri SAAS kehti thin."], "neighbour aunty, flustered, holding a shoe"),
                ("beta", "Rahul", "आंटी, जूते की खुशबू से तो पापा भी बेहोश हो जाते हैं! मिष्टी को जूता नहीं, डॉक्टर चाहिए।", ["Aunty, JOOTE ki khushboo se to", "PAPA bhi behosh ho jaate hain!", "Mishti ko joota nahi, DOCTOR chahiye."], "teenager, gentle teasing, relieved smile"),
                ("papa", "Papa", "अरे! ...पर बात सही है।", ["ARRE! ...par baat SAHI hai."], "father, mock-offended, then laughing")]),
    # 11 - hospital: what it was
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 640, 0.34, "sad", (-1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "doctor", 1040, 600, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 700, 600, 0.62, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 460, 600, 0.62, "worried", (1, 0.2))],
         tint=(10, 20, 60, 0.15), cam=(1.0, 1.08, 0.6, 0.5), chips=[("BUKHAAR KE JHATKE (FEBRILE SEIZURE)", "white", "#111", 0)], fx=[("siren", 0.0, -16)],
         lines=[("doctor", "Doctor", "इसे बुखार के झटके कहते हैं। छह महीने से पाँच साल के बच्चों में तेज़ बुखार के साथ आ सकते हैं, अक्सर खुद रुक जाते हैं।", ["Ise BUKHAAR ke jhatke kehte hain.", "6 mahine se 5 saal ke bachchon mein", "tez bukhaar ke saath aa sakte hain, aksar KHUD ruk jaate hain."], "paediatrician, calm, reassuring"),
                ("doctor", "Doctor", "पर पहली बार में जाँच ज़रूरी है, कि बुखार की वजह कोई गंभीर इन्फ़ेक्शन तो नहीं। अच्छा किया रात में ही ले आए।", ["Par PEHLI baar mein JAANCH zaroori hai,", "ki wajah koi GAMBHEER infection to nahi.", "Achha kiya RAAT mein hi le aaye."], "paediatrician, kind, firm")]),
    # 12 - two days later: fever again, Dadi brings the heavy quilt
    dict(kind="story", layers=[("bg", "room-winter"),
                               ("actor", "beti", 1100, 700, 0.34, "sad", (1, 0.2), {"rot": 80, "still": True}),
                               ("actor", "dadi", 640, 610, 0.6, "worried", (1, 0.2), {"pose": "gesture"}),
                               ("actor", "mummy", 1500, 610, 0.6, "worried", (-1, 0.2))],
         cam=(1.0, 1.1, 0.55, 0.55), chips=[("DO DIN BAAD · PHIR HALKA BUKHAAR", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "मोटी रज़ाई ओढ़ा दो, पसीना निकलेगा तो बुखार भाग जाएगा। और दवा दुगनी दे दो, झटके नहीं आएँगे।", ["MOTI razaai odha do, PASEENA niklega", "to bukhaar bhaag jaayega.", "Aur dawa DUGNI de do, jhatke nahi aayenge."], "grandmother, loving, insistent"),
                ("mummy", "Mummy", "माँजी, फिर से हुआ तो...", ["Maaji, phir se HUA to..."], "mother, anxious")]),
    dict(kind="choice", hold=2.4, a=("RAZAAI + DUGNI DAWA", "paseena, jhatke nahi aayenge"), b=("HALKE KAPDE + DOCTOR KI MATRA", "paani pilao, plan yaad rakho"),
         lines=[("narr", "", "आप क्या करते? मोटी रज़ाई और दुगनी दवा... या हल्के कपड़े, पानी, और दवा बस डॉक्टर की बताई मात्रा में?",
                 ["Aap kya karte?", "MOTI razaai aur DUGNI dawa...", "ya HALKE kapde, aur dawa DOCTOR ki matra mein?"], ASK)]),
    # 14 - reveal 3: the doctor's words on the phone (close-up)
    dict(kind="story", layers=S.close("doctor", "worried", "hospital:blur", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("DUGNI DAWA = KHATRA · RAZAAI = BUKHAAR BADHE", RED, "white", 0.4)], fx=[("phone_ring", 0.0, -12)],
         lines=[("doctor", "Doctor", "रज़ाई में लपेटने से बुखार और चढ़ता है। हल्के कपड़े, पानी, आराम।", ["RAZAAI mein lapetne se bukhaar aur CHADHTA hai.", "HALKE kapde, PAANI, aaraam."], "paediatrician on the phone, firm"),
                ("doctor", "Doctor", "दवा उतनी ही, जितनी मैंने लिखी है, दुगनी कभी नहीं। दवा हर बार झटके नहीं रोकती, इसलिए घबराना नहीं, बस प्लान याद रखना।", ["Dawa UTNI hi, jitni maine likhi hai, DUGNI kabhi nahi.", "Dawa har baar jhatke NAHI rokti,", "isliye ghabrana nahi, bas PLAN yaad rakhna."], "paediatrician, calm, clear")]),
    # 15 - emotional close: the family's plan on the fridge
    dict(kind="story", layers=[("bg", "kitchen"),
                               ("actor", "beti", 980, 760, 0.3, "happy", (1, 0.2)),
                               ("actor", "mummy", 700, 610, 0.6, "relief", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beta", 1260, 620, 0.58, "happy", (-1, 0.2)),
                               ("actor", "dadi", 1520, 610, 0.6, "happy", (-1, 0.2), {"pose": "clasp"})],
         cam=(1.06, 1.0, 0.55, 0.5), chips=[("FRIDGE PE: KARWAT · KUCH NAHI MUNH MEIN · GHADI · 108", YEL, "#111", 0.3)],
         lines=[("mummy", "Mummy", "उस रात मैं चम्मच लेकर दौड़ी थी... राहुल न होता तो।", ["Us raat main CHAMMACH lekar daudi thi...", "RAHUL na hota to."], "mother, emotional, soft"),
                ("beta", "Rahul", "इसलिए फ़्रिज पर लिख दिया: करवट, मुँह में कुछ नहीं, घड़ी, और एक सौ आठ।", ["Isliye FRIDGE pe likh diya:", "KARWAT, munh mein kuch nahi,", "GHADI, aur 108."], "teenager, warm"),
                ("beti", "Mishti", "भैया! चम्मच से खीर!", ["BHAIYA! Chammach se KHEER!"], "toddler, giggling")]),
    dict(kind="steps", steps_title="BUKHAAR KE JHATKE: YAAD RAKHO",
         steps=["GHABRAO MAT · ZAMEEN PE, KARWAT PE", "MUNH MEIN KUCH NAHI · CHAMMACH NAHI", "PAKDO MAT · THANDA PAANI NAHI",
                "SIR KE NEECHE NARAM · SAAMAN HATAO", "GHADI DEKHO · PAAS RAHO", "5 MIN+ / SAANS DIKKAT / PEHLI BAAR: 108",
                "RUKNE KE BAAD: USI DIN DOCTOR", "BUKHAAR KI DAWA: DOCTOR KI MATRA"],
         lines=[("narr", "", "बुखार में बच्चे को झटके आएँ तो घबराओ मत। उसे ज़मीन पर करवट पर लिटाओ। मुँह में कुछ मत डालो, चम्मच या उँगली भी नहीं। पकड़कर रोको मत, ठंडे पानी में मत डालो। सिर के नीचे कुछ नरम रखो, आसपास से चीज़ें हटाओ। घड़ी देखो और पास रहो। पाँच मिनट से ज़्यादा चले, साँस में दिक्कत हो, या पहली बार हो, तो एक सौ आठ। झटके रुकने के बाद उसी दिन डॉक्टर को दिखाओ। और बुखार की दवा सिर्फ़ डॉक्टर की बताई मात्रा में।",
                 ["Ghabrao mat. ZAMEEN pe, KARWAT pe.", "Munh mein KUCH nahi.", "PAKDO mat, THANDA paani nahi.", "Sir ke neeche NARAM, saamaan hatao.",
                  "GHADI dekho, paas raho.", "5 min se zyada / saans / PEHLI baar: 108.", "Rukne ke baad USI DIN doctor.", "Dawa: DOCTOR ki matra."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 420, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "papa", 680, 610, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 940, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "beti", 1120, 740, 0.3, "happy", (1, 0.2)),
                               ("actor", "beta", 1360, 620, 0.58, "happy", (-1, 0.2), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.45, 0.55), outro_title=[("AAPKO PATA THA?", "white", 110), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "क्या आपको पता था कि झटकों में मुँह में चम्मच नहीं डालते? कमेंट में बताओ, और ये वीडियो हर माता-पिता को भेजो।",
                 ["Kya aapko pata tha, jhatkon mein munh mein CHAMMACH nahi?", "COMMENT karo, aur video har MAATA-PITA ko bhejo."], None)]),
], seo=dict(
    title="Raat 1:15, Bukhaar Mein Bachchi Ko Jhatke! Munh Mein Chammach Doge? 😱🤒 | Raat Ki Kahaani",
    description=("रात के 1:15, दो साल की मिष्टी को तेज़ बुखार। अचानक आँखें ऊपर, हाथ-पैर में झटके! "
                 "मम्मी चिल्लाईं: 'ठंडे पानी में डालो, मुँह में चम्मच फँसाओ!' आप क्या करते?\n\n"
                 "✅ बुखार के झटके (Febrile Seizure) में:\n"
                 "1. घबराओ मत; बच्चे को ज़मीन पर करवट पर लिटाओ\n"
                 "2. मुँह में कुछ मत डालो: चम्मच, उँगली, पानी, दवा कुछ नहीं\n"
                 "3. पकड़कर रोको मत; ठंडे पानी में मत डालो\n"
                 "4. सिर के नीचे कुछ नरम, आसपास से चीज़ें हटाओ, कपड़े ढीले\n"
                 "5. घड़ी देखो, कितनी देर चला नोट करो, पास रहो\n"
                 "6. पाँच मिनट से ज़्यादा, साँस में दिक्कत, होश न आए, या पहली बार: तुरंत 108\n"
                 "7. झटके रुकने के बाद उसी दिन डॉक्टर को दिखाओ\n"
                 "8. बुखार की दवा सिर्फ़ डॉक्टर की बताई मात्रा में; मोटी रज़ाई नहीं, हल्के कपड़े\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #febrileseizure #firstaid #2danimation"),
    tags=["febrile seizure first aid", "raat ki kahani", "hindi animated story", "bukhar mein jhatke", "seizure in child hindi",
          "108 ambulance", "fever in toddler", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = JHATKE
