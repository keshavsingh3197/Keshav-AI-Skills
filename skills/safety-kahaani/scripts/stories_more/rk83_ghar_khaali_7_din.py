"""RK-83  Holiday posts: "ghar khaali, 7 din masti" and burglars are watching (storyboard: storyboards/rk83_ghar_khaali_7_din.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

PAPERS = ("prop", "j-papers", 1700, 850, 0.9, {"n": 7, "milk": 3})
LOCK = ("prop", "j-padlock", 1700, 470, 0.55, {})
LOCK_CUT = ("prop", "j-padlock", 1700, 470, 0.55, {"broken": True})

STORY = dict(slug="rk83_ghar_khaali_7_din", thumb=dict(scene=2, face=("beta", "shock", 1660, 600, 1.0),
                                                       text=[("GHAR KHAALI, 7 DIN!", "white", 120), ("CHOR DEKH RAHE HAIN", RED, 120)]),
             scenes=[
    # 1 - hook: the post goes up, with the building in it
    dict(kind="story", layers=[("bg", "j-goa"),
                               ("actor", "papa", 300, 560, 0.5, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 520, 560, 0.5, "happy", (1, 0.2)),
                               ("actor", "beta", 980, 550, 0.52, "happy", (1, 0.1), {"pose": "phone"}),
                               ("actor", "beti", 1180, 610, 0.42, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.55, 0.55), chips=[("GOA · DIN 1 · SUBAH 11:00", "white", "#111", 0)],
         title=[("GOA, DIN 1", "white", 110), ("'GHAR KHAALI, 7 DIN MASTI!'", YEL, 90)],
         lines=[("beta", "Rahul", "स्टोरी डाल रहा हूँ: 'घर ख़ाली, सात दिन मस्ती!' साथ में अपनी बिल्डिंग की फ़ोटो, सब जलेंगे!", ["Story daal raha hoon:", "'GHAR KHAALI, saat din MASTI!'", "Saath mein apni BUILDING ki photo!"], "teenager, excited, typing fast"),
                ("beti", "Gudiya", "भैया, गोवा में बिल्डिंग की फ़ोटो क्यों?", ["Bhaiya, GOA mein BUILDING ki photo kyun?"], "little girl, puzzled"),
                ("beta", "Rahul", "स्वैग, गुड़िया, स्वैग!", ["SWAG, Gudiya, SWAG!"], "teenager, showing off")]),
    # 2 - the story itself, views climbing
    dict(kind="story", layers=[("bg", "j-goa:blur"), ("prop", "j-story-phone", 760, 540, 1.0, {"views": "1.2K views"}),
                               ("actor", "beta", 1420, 470, 1.0, "happy", (-1, 0.2), {"pose": "open"})],
         cam=(1.0, 1.1, 0.42, 0.5), chips=[("PUBLIC ACCOUNT", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "बारह सौ व्यूज़! पब्लिक अकाउंट का यही तो मज़ा है!", ["BAARAH SAU views!", "PUBLIC account ka yahi to MAZA hai!"], "teenager, thrilled")]),
    # 3 - back in the city, someone else is watching
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "nakli", 760, 540, 0.55, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "ajnabi", 1000, 540, 0.55, "angry", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("glow", 800, 500, 160, "#7fb7ff", 0.4)],
         tint=NIGHT, cam=(1.08, 1.16, 0.45, 0.6), chips=[("SHAHAR · RAAT 11:30", "white", "#111", 0)],
         lines=[("nakli", "Pappu", "शांति अपार्टमेंट्स, बी विंग। और ये लड़का ख़ुद बता रहा है: सात दिन घर ख़ाली।", ["SHANTI APARTMENTS, B-wing.", "Aur ye ladka KHUD bata raha hai:", "SAAT DIN ghar khaali."], "thief, low, amused"),
                ("ajnabi", "Kallu", "पहले देख आते हैं। अख़बार जमा हो रहे हों, तो पक्का।", ["Pehle DEKH aate hain.", "AKHBAAR jama ho rahe hon, to PAKKA."], "second thief, menacing whisper")]),
    # 4 - the door gives it away: papers, milk, a padlock
    dict(kind="story", layers=[("bg", "corridor5"), LOCK, PAPERS,
                               ("actor", "ajnabi", 1380, 600, 0.6, "happy", (1, 0.3), {"pose": "point", "dir": 1}),
                               ("actor", "nakli", 900, 600, 0.6, "worried", (-1, 0.2), {"back": False})],
         tint=NIGHT, cam=(1.0, 1.16, 0.82, 0.62), chips=[("FLAT 504 · BAAHAR SE TAALA", RED, "white", 0.4)],
         lines=[("ajnabi", "Kallu", "तीन दिन के अख़बार, दूध के पैकेट, बाहर से ताला। कोई नहीं है।", ["TEEN din ke akhbaar, DOODH ke packet,", "baahar se TAALA. Koi NAHI hai."], "thief whispering, pleased"),
                ("nakli", "Pappu", "कल रात दो बजे। औज़ार लेकर।", ["KAL raat do baje.", "AUZAAR lekar."], "thief, cold")]),
    # 5 - Goa sunset: Mummy sees the post; light beat
    dict(kind="story", layers=[("bg", "j-goa-sunset"),
                               ("actor", "mummy", 760, 560, 0.52, "angry", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beta", 1000, 560, 0.52, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 1240, 560, 0.52, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.5, 0.5), chips=[("GOA · SHAAM 6:30", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "राहुल! 'घर ख़ाली, सात दिन'? और बिल्डिंग का नाम भी साफ़ दिख रहा है!", ["RAHUL! 'Ghar KHAALI, saat din'?", "Aur BUILDING ka naam bhi saaf dikh raha hai!"], "mother, shocked and angry"),
                ("beta", "Rahul", "मम्मी, सिर्फ़ दोस्त देखते हैं।", ["Mummy, sirf DOST dekhte hain."], "teenager, defensive"),
                ("papa", "Papa", "बारह सौ दोस्त? इतने तो मेरे पूरे स्कूल में नहीं थे!", ["BAARAH SAU dost?", "Itne to mere poore SCHOOL mein nahi the!"], "father, dry humour")]),
    dict(kind="choice", hold=2.8, a=("RAHNE DO", "bas ek story hai"), b=("ABHI DELETE + ALERT", "private karo, padosi ko phone"),
         lines=[("narr", "", "आप क्या करते? एक स्टोरी है, रहने देते... या अभी हटाकर घर की तरफ़ ख़बर करते?",
                 ["Aap kya karte?", "Ek story hai, RAHNE dete...", "ya abhi HATA ke ghar ki taraf KHABAR karte?"], ASK)]),
    # 7 - delete, private, call the neighbour
    dict(kind="story", layers=[("bg", "j-goa-sunset:blur"), ("actor", "beta", 700, 470, 1.0, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "papa", 1300, 470, 1.0, "worried", (-1, 0.2), {"pose": "phone"})],
         cam=(1.0, 1.06, 0.5, 0.45), chips=[("STORY DELETE · ACCOUNT PRIVATE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "डिलीट किया, अकाउंट प्राइवेट। अब फ़ोटो घर आकर डालूँगा।", ["DELETE kiya, account PRIVATE.", "Ab photo GHAR aake daalunga."], "teenager, quiet, guilty"),
                ("papa", "Papa", "वर्मा भाभी, अख़बार और दूध उठवा दीजिए, और रात में ज़रा नज़र रखिए। मैं बीट पुलिस को भी बताता हूँ।", ["Verma Bhabhi, AKHBAAR aur doodh uthwa dijiye,", "raat mein zara NAZAR rakhiye.", "Main BEAT POLICE ko bhi batata hoon."], "father on the phone, calm and quick")]),
    # 8 - beat police
    dict(kind="story", layers=[("bg", "chowki"),
                               ("actor", "police", 1080, 600, 0.52, "happy", (-1, 0.2), {"pose": "phone"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.55, 0.55), chips=[("BEAT POLICE · LOCKED HOUSE SUCHNA", YEL, "#111", 0)],
         lines=[("police", "Beat Officer", "अच्छा किया बताया। आज से रात की गश्त आपकी बिल्डिंग से होकर जाएगी।", ["ACHHA kiya bataya.", "Aaj se raat ki GASHT", "aapki building se hokar jaayegi."], "police officer, calm"),
                ("police", "Beat Officer", "और अगली बार जाने से पहले थाने में या पुलिस ऐप पर बंद घर की जानकारी दे दीजिए।", ["Agli baar JAANE se pehle THAANE mein", "ya police APP pe", "BAND GHAR ki jaankari de dijiye."], "police officer, advising")]),
    # 9 - reveal: the thieves were already at the door
    dict(kind="story", layers=[("bg", "corridor5"), LOCK,
                               ("actor", "nakli", 1560, 600, 0.6, "shock", (1, 0.2), {"move": (700, 0, 0.3, 0.9), "walk": True}),
                               ("actor", "ajnabi", 1300, 600, 0.6, "shock", (-1, 0.2), {"move": (800, 0, 0.4, 0.95), "walk": True}),
                               ("actor", "aurat", 380, 600, 0.6, "angry", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=NIGHT, cam=(1.0, 1.06, 0.5, 0.55), shake=(4, 1.0),
         chips=[("AUNTY NA HOTI TO TAALA TOOT CHUKA HOTA", RED, "white", 0.4)],
         lines=[("aurat", "Verma Aunty", "कौन हो तुम लोग? ये शर्मा जी का घर है! गार्ड!", ["KAUN ho tum log?", "Ye Sharma ji ka ghar hai! GAARD!"], "neighbour woman, loud and fierce"),
                ("nakli", "Pappu", "वो... कूरियर, मैडम! भाग!", ["Wo... COURIER, madam! BHAAG!"], "thief, caught off guard, running")]),
    # 10 - two nights later: the lock is cut
    dict(kind="story", layers=[("bg", "corridor5"), LOCK_CUT,
                               ("actor", "kaka", 1180, 600, 0.6, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("prop", "stick", 1270, 860, 0.9, {}),
                               ("actor", "aurat", 880, 600, 0.6, "worried", (1, 0.2), {"pose": "cheeks"})],
         tint=(0, 0, 0, 0.4), cam=(1.04, 1.12, 0.7, 0.5), fx=[("thud", 0.3, -6)],
         chips=[("2 DIN BAAD · RAAT 2:10 · TAALA KATA", RED, "white", 0)],
         lines=[("kaka", "Verma Uncle", "ताला कटा हुआ है! मैं डंडा लेकर अंदर देखता हूँ, चोर भाग गए होंगे।", ["TAALA kata hua hai!", "Main DANDA lekar andar dekhta hoon,", "chor bhaag gaye honge."], "old neighbour, angry, brave"),
                ("aurat", "Verma Aunty", "और अगर कोई अभी भी अंदर हुआ तो?", ["Aur agar koi abhi bhi ANDAR hua to?"], "neighbour woman, frightened whisper")]),
    dict(kind="choice", hold=2.8, a=("DANDA LEKAR ANDAR", "chor bhaag gaye honge"), b=("BAAHAR RUKO, 112", "kuchh mat chhuo"),
         lines=[("narr", "", "आप क्या करते? डंडा लेकर अंदर जाते... या बाहर रुककर एक सौ बारह बुलाते?",
                 ["Aap kya karte?", "DANDA lekar andar jaate...", "ya BAAHAR ruk ke 112 bulaate?"], ASK)]),
    # 12 - they stay out and call 112
    dict(kind="story", layers=[("bg", "corridor5:blur"), ("actor", "aurat", 760, 470, 1.0, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "kaka", 1300, 470, 1.0, "worried", (-1, 0.2), {"pose": "clasp"})],
         tint=(0, 0, 0, 0.3), cam=(1.0, 1.06, 0.5, 0.45), chips=[("112", YEL, "#111", 0)],
         lines=[("aurat", "Verma Aunty", "हैलो, एक सौ बारह? शांति अपार्टमेंट्स, बी पाँच सौ चार, ताला कटा है, घर वाले बाहर गए हैं।", ["Hello, 112? Shanti Apartments, B-504,", "TAALA kata hai,", "ghar wale BAAHAR gaye hain."], "woman on the phone, whispering fast"),
                ("aurat", "Verma Aunty", "हम अंदर नहीं जा रहे, कुछ छू भी नहीं रहे।", ["Hum ANDAR nahi ja rahe,", "kuchh CHHOO bhi nahi rahe."], "woman, steady")]),
    # 13 - reveal: one thief was still inside
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("actor", "police", 760, 540, 0.55, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "nakli", 1000, 540, 0.55, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "kaka", 1300, 540, 0.55, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               ("actor", "aurat", 1480, 540, 0.55, "relief", (-1, 0.2))],
         tint=NIGHT, police=True, cam=(1.0, 1.08, 0.5, 0.6), fx=[("siren", 0.0, -8)],
         chips=[("ANDAR ALMARI KE PEECHE CHHUPA THA", RED, "white", 0.3)],
         lines=[("police", "Inspector", "ये अलमारी के पीछे छिपा था, हाथ में पेचकस। आप डंडा लेकर घुसते, तो आमने-सामने।", ["Ye ALMARI ke peeche chhipa tha,", "haath mein PECHKAS.", "Aap andar ghuste, to AAMNE-SAAMNE."], "police inspector, firm"),
                ("kaka", "Verma Uncle", "बाप रे... मैं तो अकेले जाने वाला था!", ["Baap re...", "Main to AKELE jaane wala tha!"], "old man, shaken")]),
    # 14 - home again: what saved them
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "police", 1300, 600, 0.58, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 1040, 600, 0.6, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 820, 600, 0.6, "worried", (1, 0.2)),
                               ("actor", "beta", 600, 600, 0.58, "sad", (1, 0.2))],
         cam=(1.04, 1.0, 0.55, 0.55), chips=[("GHAR WAAPSI · SAB SALAAMAT", "white", "#111", 0)],
         lines=[("police", "Inspector", "कुछ नहीं गया। और किसी ने अंदर कुछ छुआ नहीं, इसलिए उंगलियों के निशान मिले, दूसरा भी पकड़ा गया।", ["KUCHH nahi gaya.", "Kisi ne andar kuchh CHHUA nahi,", "isliye UNGLIYON ke nishaan mile."], "police inspector, pleased"),
                ("mummy", "Mummy", "अब से जाते वक़्त अख़बार और दूध बंद, और एक टाइमर वाली लाइट जलेगी।", ["Ab se jaate waqt AKHBAAR aur doodh band,", "aur ek TIMER wali light jalegi."], "mother, decisive")]),
    # 15 - emotional close + a laugh
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("actor", "beta", 680, 470, 1.0, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "papa", 1180, 470, 1.0, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 1560, 560, 0.85, "happy", (-1, 0.2), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.05, 0.5, 0.45),
         lines=[("beta", "Rahul", "सॉरी पापा। मेरी एक स्टोरी ने पूरा घर दिखा दिया।", ["SORRY Papa.", "Meri ek STORY ne poora ghar dikha diya."], "teenager, ashamed, soft"),
                ("papa", "Papa", "ग़लती मान ली, यही बड़ी बात है। अब गोवा की फ़ोटो डालो, घर से।", ["Galti MAAN li, yahi badi baat hai.", "Ab Goa ki photo daalo, GHAR se."], "father, warm"),
                ("beti", "Gudiya", "और मेरी अच्छी वाली डालना, आँखें बंद वाली नहीं!", ["Aur meri ACHHI wali daalna,", "AANKHEIN BAND wali nahi!"], "little girl, bossy, everyone laughs")]),
    dict(kind="steps", steps_title="CHHUTTI PE GHAR: YAAD RAKHO",
         steps=["TRIP KI PHOTO: GHAR AAKE", "ACCOUNT PRIVATE RAKHO", "GHAR, BUILDING, PATA MAT DIKHAO", "BHAROSEMAND PADOSI KO BATAO",
                "BEAT POLICE: BAND GHAR KI SUCHNA", "AKHBAAR-DOODH BAND · TIMER LIGHT", "TAALA TOOTA? ANDAR MAT JAAO", "TURANT 112 · KUCHH MAT CHHUO"],
         lines=[("narr", "", "छुट्टी की फ़ोटो घर लौटकर डालो, लाइव नहीं। अकाउंट प्राइवेट रखो, और घर, बिल्डिंग या पता कभी मत दिखाओ। जाने से पहले किसी भरोसेमंद पड़ोसी को बताओ, और अपने इलाक़े की पुलिस को बंद घर की जानकारी दो; कई शहरों में इसकी सुविधा है। अख़बार और दूध बंद करवाओ, और एक टाइमर वाली लाइट लगाओ। ताला टूटा मिले तो अंदर मत जाओ, कुछ मत छुओ, और तुरंत एक सौ बारह बुलाओ।",
                 ["Trip ki photo GHAR aake.", "Account PRIVATE rakho.", "Ghar, building, PATA mat dikhao.", "Bharosemand PADOSI ko batao.",
                  "Beat POLICE ko band ghar ki suchna.", "Akhbaar-doodh BAND, TIMER light.", "Taala toota? ANDAR mat jaao.", "Turant 112, kuchh mat CHHUO."], None)]),
    dict(kind="outro", layers=[("bg", "flat-day"),
                               ("actor", "aurat", 420, 600, 0.58, "happy", (1, 0.2)),
                               ("actor", "papa", 640, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 860, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1080, 600, 0.58, "happy", (-1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 1280, 660, 0.48, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAP PHOTO KAB DAALTE HO?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप छुट्टी की फ़ोटो कब डालते हो, वहीं से या लौटकर? कमेंट में बताओ, और ये वीडियो घूमने वाले दोस्तों को भेजो।",
                 ["Aap chhutti ki photo KAB daalte ho?", "COMMENT mein batao, aur ye video DOSTON ko bhejo."], None)]),
], seo=dict(
    title="'Ghar Khaali, 7 Din Masti!' Story Daali, Chor Dekh Rahe The 😱🏠 | Raat Ki Kahaani",
    description=("गोवा में पहले ही दिन राहुल ने पब्लिक स्टोरी डाली: 'घर ख़ाली, सात दिन मस्ती!', साथ में अपनी बिल्डिंग की फ़ोटो। "
                 "शहर में दो लोग वही स्टोरी देख रहे हैं... आप क्या करते?\n\n"
                 "✅ छुट्टी पर जाते समय घर की सुरक्षा:\n"
                 "1. ट्रिप की फ़ोटो घर लौटकर डालो, लाइव नहीं\n"
                 "2. सोशल मीडिया अकाउंट प्राइवेट रखो\n"
                 "3. घर, बिल्डिंग का नाम या पता कभी मत दिखाओ\n"
                 "4. किसी भरोसेमंद पड़ोसी को बताओ\n"
                 "5. इलाक़े की पुलिस को बंद घर की जानकारी दो (कई शहरों में थाने या पुलिस ऐप पर सुविधा)\n"
                 "6. अख़बार और दूध बंद करवाओ, टाइमर वाली लाइट लगाओ\n"
                 "7. ताला टूटा मिले तो अंदर मत जाओ, कुछ मत छुओ\n"
                 "8. तुरंत 112 बुलाओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #homesafety #socialmedia #2danimation"),
    tags=["holiday home burglary", "social media oversharing", "locked house police", "empty house safety tips", "raat ki kahani",
          "hindi animated story", "112 helpline", "safety tips hindi", "suspense story hindi", "moral story hindi"]))
