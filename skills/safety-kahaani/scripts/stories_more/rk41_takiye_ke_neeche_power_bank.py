"""RK-41  A cheap swollen power bank left charging under the pillow overnight smokes and sets the bedsheet alight (storyboard: storyboards/rk41_takiye_ke_neeche_power_bank.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK, SMOKY

# Safety lines follow fire-service / NDMA home fire guidance and BIS rules for chargers: never charge on a bed or under
# a pillow, use the original or BIS (ISI)-marked charger and power bank, unplug when full, stop using a swollen battery,
# and in a fire switch off at the socket / main first, never throw water on a plugged-in device, get everyone out, shut
# the door on the smoke, and call 101 / 112.

PLUG = dict(x1=1232, y1=540)  # the socket on the bedroom wall


def room(*actors, bg="a-kamra-raat", swell=0.35, smoke=0.0, glow=False, pillow=True, fire=None, smoky=0.0):
    """The bedroom with the power bank on the bed (under the pillow), its cable to the socket, optional fire and smoke."""
    lay = [("bg", bg), ("prop", "a-powerbank", 660, 712, 0.8, dict(swell=swell, smoke=smoke, glow=glow, phone=False, **PLUG))]
    if pillow:
        lay.append(("prop", "pillow", 790, 690, 0.75, {}))
    if fire:
        lay += [("prop", "flames", 860, 790, fire * 1.3, {"w": 320}), ("glow", 860, 700, 380, "#ff7a2a", 0.5, 1.0)]
    lay += list(actors)
    if smoky:
        lay.append(("smoke", 60, 520, smoky))
    return lay


POWERBANK = dict(slug="rk41_takiye_ke_neeche_power_bank",
                 thumb=dict(scene=3, face=("beta", "shock", 1640, 600, 1.0),
                            text=[("TAKIYE KE NEECHE AAG!", "white", 110), ("PAANI DAALOGE?", RED, 150)]),
                 scenes=[
    # 1 - hook: 1:20 a.m., a puffed-up power bank goes under the pillow
    dict(kind="story", layers=room(("actor", "beta", 1000, 420, 0.55, "happy", (-1, 0.2), {"pose": "phone", "sit": True}),
                                   ("glow", 1080, 440, 200, "#7fb7ff", 0.4),
                                   ("actor", "beti", 330, 600, 0.5, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                   pillow=False),
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5), chips=[("RAAT 1:20 · PHONE 9%", "white", "#111", 0)],
         title=[("RAAT 1:20", "white", 110), ("BAS EK EPISODE AUR...", YEL, 100)],
         lines=[("beti", "Gudiya", "भैया, ये पावर बैंक फूला हुआ क्यों है? और कितना गरम है!", ["Bhaiya, ye POWER BANK", "PHOOLA hua kyun hai?", "Aur kitna GARAM hai!"], "little girl, sleepy, suspicious"),
                ("beta", "Rahul", "सेल वाला है, एक सौ निन्यानवे का। चार्ज पे लगाके तकिये के नीचे रखता हूँ, मम्मी को रोशनी नहीं दिखेगी।", ["SALE wala hai, 199 ka.", "Charge pe lagaake TAKIYE ke neeche rakhta hoon,", "Mummy ko ROSHNI nahi dikhegi."], "teenager, whispering, sly grin")]),
    # 2 - 3:40 a.m.: asleep; the pillow is smoking
    dict(kind="story", layers=room(("actor", "beta", 800, 640, 0.48, "relief", (1, 0.2), {"rot": 90, "still": True}),
                                   ("actor", "beti", 300, 600, 0.5, "shock", (1, 0.2)),
                                   swell=0.85, smoke=0.7, glow=True),
         tint=(5, 8, 30, 0.45), cam=(1.08, 1.25, 0.45, 0.6), chips=[("RAAT 3:40 · JALNE KI BADBOO", RED, "white", 0.5)],
         lines=[("beti", "Gudiya", "पानी पीने उठी थी... ये जलने की बदबू? भैया के तकिये से धुआँ निकल रहा है!", ["PAANI peene uthi thi...", "Ye JALNE ki badboo?", "Bhaiya ke TAKIYE se DHUAAN!"], "little girl, frightened whisper rising to a cry"),
                ("beti", "Gudiya", "भैया! उठो! मम्मी! पापा!", ["BHAIYA! UTHO!", "MUMMY! PAPA!"], "little girl, screaming")]),
    # 3 - flames on the bedsheet; Mummy runs in with a balti
    dict(kind="story", layers=room(("actor", "beta", 1340, 600, 0.58, "shock", (-1, 0.2)),
                                   ("actor", "mummy", 420, 600, 0.6, "shock", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("prop", "balti", 640, 840, 0.9, {"splash": True}),
                                   bg="a-kamra-aag", swell=1.0, smoke=1.0, glow=True, pillow=False, fire=1.0, smoky=0.5),
         tint=SMOKY, red=True, shake=(6, 1.0), cam=(1.0, 1.12, 0.5, 0.55), chips=[("CHAADAR MEIN AAG!", RED, "white", 0)],
         fx=[("alarm_bell", 0.3, -12)],
         lines=[("beta", "Rahul", "आग! मेरा बिस्तर जल रहा है!", ["AAG! Mera BISTAR jal raha hai!"], "teenager, waking in panic, jumping back"),
                ("mummy", "Mummy", "हटो! पानी डालती हूँ, पूरी बाल्टी!", ["HATO! PAANI daalti hoon,", "poori BAALTI!"], "mother, panicking, rushing in")]),
    dict(kind="choice", hold=2.8, a=("PAANI DAALO", "poori baalti, abhi"), b=("PEHLE BIJLI BAND", "plug laga hai!"),
         lines=[("narr", "", "आप क्या करते? जलते बिस्तर पर पूरी बाल्टी पानी... या पहले बिजली बंद?",
                 ["Aap kya karte?", "Jalte bistar par poori BAALTI paani...", "ya pehle BIJLI band?"], ASK)]),
    # 5 - reveal: the cable is live
    dict(kind="story", layers=room(("actor", "beti", 620, 640, 0.5, "angry", (1, 0.2), {"pose": "stop"}),
                                   ("actor", "mummy", 360, 600, 0.6, "shock", (1, 0.2)),
                                   ("glow", 1232, 540, 160, "#9fd0ff", 0.6, 1.0),
                                   bg="a-kamra-aag", swell=1.0, smoke=1.0, glow=True, pillow=False, fire=1.0, smoky=0.5),
         tint=SMOKY, red=True, cam=(1.06, 1.22, 0.72, 0.5), chips=[("PLUG LAGA HAI = TAAR MEIN CURRENT", RED, "white", 0.4)],
         lines=[("beti", "Gudiya", "मम्मी, रुको! चार्जर अभी प्लग में लगा है! पानी डाला, तो करंट आपको लगेगा!", ["Mummy, RUKO! Charger abhi PLUG mein laga hai!", "PAANI daala, to CURRENT aapko lagega!"], "little girl, shouting, grabbing the bucket"),
                ("beti", "Gudiya", "पापा, मेन स्विच! पहले बिजली बंद!", ["PAPA, MAIN SWITCH!", "Pehle BIJLI band!"], "little girl, screaming towards the door")]),
    # 6 - Papa at the MCB board
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "papa", 1500, 580, 0.62, "worried", (-1, -0.6), {"pose": "point", "dir": 1}),
                               ("glow", 1700, 330, 140, "#ffe9a8", 0.6),
                               ("smoke", 60, 300, 0.4)],
         tint=(0, 0, 0, 0.55), cam=(1.1, 1.24, 0.75, 0.4), chips=[("MCB / MAIN SWITCH: BAND", "white", "#111", 0.6)], fx=[("thud", 0.6)],
         lines=[("papa", "Papa", "मेन स्विच बंद! पूरे घर की बिजली गई। अब कोई तार ज़िंदा नहीं।", ["MAIN SWITCH band!", "Poore ghar ki BIJLI gayi.", "Ab koi TAAR zinda nahi."], "father, breathless, slamming the switch down")]),
    # 7 - Rahul goes back for his things
    dict(kind="story", layers=room(("actor", "beta", 1340, 600, 0.58, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("actor", "papa", 420, 600, 0.62, "shock", (1, 0.2), {"pose": "stop"}),
                                   bg="a-kamra-aag", swell=1.0, smoke=1.0, glow=True, pillow=False, fire=1.2, smoky=0.9),
         tint=(20, 10, 0, 0.45), cam=(1.0, 1.1, 0.6, 0.5), chips=[("DHUAAN BADH RAHA HAI", RED, "white", 0)], fx=[("cough", 2.5)],
         lines=[("beta", "Rahul", "मेरा फ़ोन, लैपटॉप, स्कूल बैग! बस दो सेकंड, उठा लूँ!", ["Mera PHONE, LAPTOP, SCHOOL BAG!", "Bas DO second, utha loon!"], "teenager, coughing, reaching back into the smoke")]),
    dict(kind="choice", hold=2.6, a=("SAAMAN UTHAAO", "bas do second"), b=("SAB BAAHAR, DARWAZA BAND", "saaman dobara aa jaayega"),
         lines=[("narr", "", "धुएँ से भरे कमरे में आप क्या करते? दो सेकंड में सामान उठाते... या सब बाहर, और दरवाज़ा बंद?",
                 ["Dhuen se bhare kamre mein aap kya karte?", "Do second mein SAAMAN uthaate...", "ya sab BAAHAR, aur DARWAZA band?"], ASK)]),
    # 9 - reveal: the power bank bursts where he was reaching
    dict(kind="story", layers=room(("actor", "beta", 1500, 600, 0.58, "shock", (-1, 0.2), {"move": (-60, 0, 0, 0.4)}),
                                   ("actor", "papa", 1700, 600, 0.62, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                                   ("glow", 840, 680, 520, "#ffd27a", 0.8, 1.0),
                                   bg="a-kamra-aag", swell=1.0, smoke=1.0, glow=True, pillow=False, fire=1.6, smoky=1.0),
         tint=(40, 10, 0, 0.35), red=True, shake=(16, 1.2), cam=(1.0, 1.2, 0.55, 0.5), chips=[("POWER BANK PHATA!", RED, "white", 0.1)],
         fx=[("glass", 0.1), ("thud", 0.15)],
         lines=[("papa", "Papa", "राहुल, पीछे! सामान दोबारा आ जाएगा, तू नहीं! सब बाहर, अभी!", ["Rahul, PEECHE! SAAMAN dobara aa jaayega,", "TU nahi! Sab BAAHAR, abhi!"], "father, roaring, yanking him back"),
                ("beta", "Rahul", "पापा... वो ठीक वहीं फटा, जहाँ मेरा हाथ था...", ["Papa... wo THEEK wahin phata,", "jahaan mera HAATH tha..."], "teenager, stunned, shaking")]),
    # 10 - corridor: door shut on the smoke, wet towel at the gap, 101
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("smoke", 820, 960, 0.35),
                               ("prop", "towels", 1690, 800, 1.0, {"x1": 1890}),
                               ("actor", "papa", 560, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "mummy", 840, 600, 0.6, "worried", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 1040, 660, 0.48, "sad", (1, 0.2)),
                               ("actor", "beta", 1240, 600, 0.6, "sad", (-1, 0.2), {"pose": "cover"})],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.5), chips=[("DARWAZA BAND · GEELA TAULIYA · 101", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -12)],
         lines=[("papa", "Papa", "फ़ायर ब्रिगेड? एक सौ एक? फ़्लैट पाँच सौ चार, बेडरूम में आग। सब बाहर हैं, बिजली बंद है।", ["Fire brigade? 101? Flat 504,", "BEDROOM mein aag.", "Sab BAAHAR hain, BIJLI band hai."], "father, fast, clear on the phone"),
                ("mummy", "Mummy", "दरवाज़ा बंद रखो, नीचे गीला तौलिया लगा दिया। धुआँ बाहर नहीं आएगा।", ["DARWAZA band rakho,", "neeche GEELA TAULIYA laga diya.", "DHUAAN baahar nahi aayega."], "mother, calmer, practical")]),
    # 11 - the fire officer confirms
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "fireman", 1300, 600, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "papa", 900, 600, 0.62, "relief", (1, 0.2)),
                               ("actor", "beta", 620, 600, 0.6, "sad", (1, 0.2))],
         tint=NIGHT, cam=(1.06, 1.14, 0.7, 0.45), chips=[("FIRE BRIGADE · 9 MINUTE MEIN", "white", "#c0392b", 0)], fx=[("siren", 0.0, -12)],
         lines=[("fireman", "Fire Officer", "आग बुझ गई। आपने तीन काम सही किए: पहले बिजली बंद, सब बाहर, और दरवाज़ा बंद करके धुआँ रोका।", ["Aag BUJH gayi. Teen kaam SAHI kiye:", "pehle BIJLI band, sab BAAHAR,", "aur DARWAZA band karke dhuaan roka."], "fire officer, calm, commanding"),
                ("fireman", "Fire Officer", "प्लग लगी चीज़ पर पानी कभी नहीं। और इस धुएँ में दो मिनट भी, बेहोशी के लिए काफ़ी थे।", ["PLUG lagi cheez par PAANI kabhi nahi.", "Aur is DHUEN mein do minute bhi,", "BEHOSHI ke liye kaafi the."], "fire officer, serious")]),
    # 12 - light beat: the price tag
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "fireman", 1260, 600, 0.62, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("prop", "a-powerbank", 1050, 640, 0.8, {"swell": 1.0, "phone": False}),
                               ("actor", "beta", 780, 600, 0.6, "sad", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beti", 520, 660, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1})],
         tint=NIGHT, cam=(1.12, 1.26, 0.6, 0.45), chips=[("199 KA POWER BANK", "white", "#111", 0)],
         lines=[("fireman", "Fire Officer", "ये पिघला हुआ पावर बैंक किसका है? कितने का था?", ["Ye PIGHLA hua power bank kiska hai?", "KITNE ka tha?"], "fire officer, stern, holding it up"),
                ("beta", "Rahul", "एक सौ निन्यानवे... सेल में।", ["199... SALE mein."], "teenager, tiny voice"),
                ("fireman", "Fire Officer", "एक सौ निन्यानवे बचाए, और बिस्तर, तकिया, पूरा कमरा जलाया।", ["199 BACHAAYE, aur BISTAR, TAKIYA,", "poora KAMRA jalaaya."], "fire officer, dry, deadpan"),
                ("beti", "Gudiya", "और मम्मी की डाँट, वो फ़्री में!", ["Aur Mummy ki DAANT,", "wo FREE mein!"], "little girl, cheeky, everyone laughs")]),
    # 13 - next day, the mobile shop: the cheap charger
    dict(kind="story", layers=[("bg", "a-mobile-dukaan"),
                               ("actor", "papa", 1160, 560, 0.62, "happy", (-1, 0.2), {"pose": "open"}),
                               ("fg", "a-counter"),
                               ("actor", "beta", 560, 600, 0.6, "worried", (1, 0.2))],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("AGLI SHAAM · MOBILE DUKAAN", "white", "#111", 0)],
         lines=[("papa", "Gupta Ji", "नया पावर बैंक? ये लो, निन्यानवे का चार्जर, और एक सौ पचास का पावर बैंक। ब्रांडेड जैसा ही है!", ["Naya POWER BANK? Ye lo,", "99 ka CHARGER, 150 ka power bank.", "BRANDED jaisa hi hai!"], "shopkeeper, chatty, salesy")]),
    dict(kind="choice", hold=2.6, a=("SASTA WALA LE LO", "branded jaisa hi hai"), b=("ORIGINAL YA BIS MARK", "box pe ISI / R-number dekho"),
         lines=[("narr", "", "आप कौन सा लेते? सस्ता, ब्रांडेड जैसा... या ओरिजिनल, बी आई एस मार्क वाला?",
                 ["Aap kaunsa lete?", "SASTA, branded jaisa...", "ya ORIGINAL, BIS MARK wala?"], ASK)]),
    # 15 - Rahul checks the box
    dict(kind="story", layers=[("bg", "a-mobile-dukaan"),
                               ("actor", "papa", 1240, 560, 0.62, "shock", (-1, 0.2)),
                               ("fg", "a-counter"),
                               ("actor", "beta", 640, 600, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "mummy", 360, 600, 0.6, "happy", (1, 0.2))],
         cam=(1.08, 1.0, 0.45, 0.5), chips=[("BOX PE BIS / ISI MARK + R-NUMBER", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "अंकल, इस डिब्बे पे बी आई एस का मार्क नहीं, आर नंबर भी नहीं। ओरिजिनल वाला दिखाइए।", ["Uncle, is dibbe pe BIS ka MARK nahi,", "R-NUMBER bhi nahi.", "ORIGINAL wala dikhaiye."], "teenager, polite but firm"),
                ("papa", "Gupta Ji", "अरे, बेटा तो पूरा इंस्पेक्टर निकला! ठीक है, ठीक है।", ["Arre, beta to poora INSPECTOR nikla!", "Theek hai, theek hai."], "shopkeeper, laughing, caught out")]),
    # 16 - close: charging on the desk, unplugged when full
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "beta", 1140, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 820, 600, 0.6, "relief", (1, 0.2)),
                               ("actor", "beti", 560, 660, 0.48, "happy", (1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.55, 0.5), chips=[("NAYA RULE: MEZ PE CHARGE · 100% PE PLUG BAAHAR", "white", "#2e7d32", 0)],
         lines=[("mummy", "Mummy", "फ़ोन अब बिस्तर पे नहीं, मेज़ पे चार्ज होगा। और फ़ुल होते ही प्लग बाहर।", ["Phone ab BISTAR pe nahi,", "MEZ pe charge hoga.", "Aur FULL hote hi plug BAAHAR."], "mother, warm, firm"),
                ("beta", "Rahul", "पक्का मम्मी। फ़ोन मेज़ पे, और मैं बिस्तर पे, रात एक बजे नहीं, ग्यारह बजे!", ["PAKKA Mummy. Phone MEZ pe,", "aur main BISTAR pe,", "raat ek baje nahi, GYAARAH baje!"], "teenager, sheepish, smiling")]),
    dict(kind="steps", steps_title="CHARGER KI AAG: YAAD RAKHO",
         steps=["BISTAR / TAKIYE PE CHARGE NAHI", "ORIGINAL YA BIS (ISI) MARK", "FULL? PLUG NIKALO", "PHOOLI BATTERY? ISTEMAAL BAND",
                "AAG? PEHLE SWITCH / MAIN BAND", "PLUG LAGI CHEEZ PE PAANI NAHI", "SAB BAAHAR · DARWAZA BAND", "FIRE: 101 · MADAD: 112"],
         lines=[("narr", "", "फ़ोन या पावर बैंक को कभी बिस्तर, तकिये या रजाई पर चार्ज मत करो। ओरिजिनल या बी आई एस मार्क वाला चार्जर ही लो। फ़ुल होते ही प्लग निकालो। फूली हुई बैटरी का इस्तेमाल बंद करो। आग लगे तो पहले स्विच या मेन बंद करो। प्लग लगी चीज़ पर पानी कभी मत डालो। सब बाहर निकलो, दरवाज़ा बंद करो, और फ़ायर ब्रिगेड को एक सौ एक, या एक सौ बारह पर कॉल करो।",
                 ["BISTAR, TAKIYE pe charge NAHI.", "ORIGINAL ya BIS mark.", "FULL? Plug NIKALO.", "PHOOLI battery? Band karo.",
                  "Aag? Pehle SWITCH, MAIN band.", "PLUG lagi cheez pe PAANI nahi.", "Sab BAAHAR, DARWAZA band.", "FIRE 101, madad 112."], None)]),
    dict(kind="outro", layers=[("bg", "flat-midnight"),
                               ("actor", "fireman", 420, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "papa", 660, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 890, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1120, 600, 0.6, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1340, 660, 0.48, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAPKA PHONE KAHAAN CHARGE HOTA HAI?", "white", 84), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपका फ़ोन रात को कहाँ चार्ज होता है? सच-सच कमेंट में बताओ, और ये वीडियो हर टीनएजर को दिखाओ।",
                 ["Aapka phone raat ko KAHAAN charge hota hai?", "SACH-SACH comment mein batao,", "aur ye video har TEENAGER ko dikhao."], None)]),
], seo=dict(
    title="Takiye Ke Neeche Power Bank, Raat 3:40 Aag! Paani Daaloge? 🔥🔋 | Raat Ki Kahaani",
    description=("रात 1:20, राहुल ने 199 वाला फूला हुआ पावर बैंक चार्ज पर लगाकर तकिये के नीचे रख दिया। रात 3:40, जलने की बदबू, "
                 "धुआँ, और चादर में आग! मम्मी बाल्टी लेकर दौड़ीं, 'पानी डालती हूँ!' आप क्या करते?\n\n"
                 "✅ चार्जर और पावर बैंक से आग से बचो:\n"
                 "1. बिस्तर, तकिये, रजाई पर कभी चार्ज मत करो\n"
                 "2. ओरिजिनल या बी आई एस (ISI) मार्क वाला चार्जर और पावर बैंक\n"
                 "3. फ़ुल होते ही प्लग निकालो\n"
                 "4. फूली हुई बैटरी का इस्तेमाल तुरंत बंद\n"
                 "5. आग लगे तो पहले स्विच या मेन बंद\n"
                 "6. प्लग लगी चीज़ पर पानी कभी नहीं\n"
                 "7. सब बाहर निकलो, दरवाज़ा बंद करके धुआँ रोको\n"
                 "8. फ़ायर ब्रिगेड: 101 · मदद: 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #powerbank #firesafety #2danimation"),
    tags=["power bank fire", "raat ki kahani", "hindi animated story", "phone charging safety", "swollen battery",
          "bis mark charger", "101 fire brigade", "teenager story hindi", "suspense story hindi", "moral story hindi"]))

STORY = POWERBANK
