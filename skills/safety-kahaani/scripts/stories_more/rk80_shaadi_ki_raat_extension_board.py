"""RK-80  wedding-prep night: heater, iron and every charger on one cheap extension board (storyboard: storyboards/rk80_shaadi_ki_raat_extension_board.md)

Advice (fire services / BIS): don't overload or daisy-chain boards; use ISI-marked boards and a proper 16 A socket for heaters
and irons; unplug when not in use. Burning smell or sparks: switch off at the main, never water on an electrical fire, use a
dry-powder (ABC) or CO2 extinguisher only if it is small and you have a way out; otherwise get out and call 101 / 112;
have the wiring checked before switching back on."""
import stories as S
from stories import YEL, RED, NIGHT, ASK, SMOKY

DARKROOM = (0, 0, 10, 0.55)


def shaadi(*actors, board=None, heater=True, mcb=None, tint_glow=True):
    """The wedding-prep room: fairy-light glow, the room heater, the extension board on the floor, the MCB box."""
    lay = [("bg", "i-wedding-room")]
    if tint_glow:
        lay.append(("glow", 960, 330, 700, "#ffcf7a", 0.18))
    if mcb is not None:
        lay.append(("prop", "i-mcb", 1640, 330, 0.75, {"off": mcb}))
    lay += list(actors)
    if heater:
        lay.append(("prop", "heater", 300, 945, 0.6, {"on": True}))
    if board is not None:
        lay.append(("prop", "i-board", 960, 930, 0.8, board))
    return lay


CHEAP = {"plugs": 4, "daisy": True}

STORY = dict(slug="rk80_shaadi_ki_raat_extension_board", thumb=dict(scene=5, face=("sunny", "shock", 1660, 600, 1.0),
                                                                    text=[("EK BOARD, 9 PLUG!", "white", 120), ("PAANI DAALOGE?", RED, 140)]),
             scenes=[
    # 1 - hook: Sunny chains a second board into the first
    dict(kind="story", layers=shaadi(("actor", "sunny", 600, 470, 0.5, "happy", (1, 0.3), {"pose": "point", "dir": 1}),
                                     ("actor", "aurat", 1360, 470, 0.5, "happy", (-1, 0.2), {"pose": "open"}),
                                     board=CHEAP),
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.65), chips=[("RAAT 11:50 · KAL DIDI KI SHAADI", "white", "#111", 0)],
         title=[("RAAT 11:50", "white", 110), ("SHAADI SE PEHLE KI RAAT...", YEL, 90)],
         lines=[("sunny", "Sunny", "हीटर, प्रेस, चार चार्जर... जगह ख़त्म! एक बोर्ड में दूसरा बोर्ड जोड़ देता हूँ!", ["HEATER, PRESS, chaar CHARGER... jagah khatam!", "Ek board mein DOOSRA board jod deta hoon!"], "teenage boy, proud of his 'jugaad', cheerful"),
                ("aurat", "Bua", "शाबाश सनी! मेरा हेयर ड्रायर भी लगा देना।", ["SHAABAASH Sunny!", "Mera HAIR DRYER bhi laga dena."], "aunt, cheerful, busy")]),
    # 2 - the warning nobody wants at midnight
    dict(kind="story", layers=shaadi(("actor", "mummy", 560, 465, 0.5, "worried", (1, 0.2), {"pose": "gesture"}),
                                     ("actor", "beta", 1260, 475, 0.49, "worried", (-1, 0.3), {"pose": "point", "dir": -1}),
                                     board=dict(CHEAP, scorch=0.15)),
         tint=NIGHT, cam=(1.0, 1.12, 0.55, 0.75), angle="high", chips=[("BOARD GARAM HO RAHA HAI", YEL, "#111", 0.3)],
         lines=[("beta", "Rahul", "मम्मी, ये बोर्ड गरम हो रहा है। और सस्ता वाला है, इस पर कोई आईएसआई निशान भी नहीं।", ["Mummy, ye board GARAM ho raha hai.", "Aur SASTA wala hai, is pe koi ISI nishaan bhi nahi."], "teenage boy, touching the board, uneasy"),
                ("mummy", "Mummy", "अरे चलता है बेटा, एक रात की बात है। सुबह छह बजे हल्दी है, सारे कपड़े प्रेस होने हैं।", ["Arre CHALTA hai beta, ek RAAT ki baat hai.", "Subah CHHAH baje haldi hai,", "saare kapde PRESS hone hain."], "mother, rushed, waving it off")]),
    dict(kind="choice", hold=2.8, a=("CHALNE DO", "ek raat ki baat hai"), b=("LOAD HATAO", "heater, press alag karo"),
         lines=[("narr", "", "आप क्या करते? एक रात के लिए चलने देते... या भारी चीज़ें हटाकर लोड कम करते?",
                 ["Aap kya karte? Ek raat ke liye CHALNE dete...", "ya bhaari cheezein hatakar LOAD kam karte?"], ASK)]),
    # 4 - reveal: twenty minutes later, the smell
    dict(kind="story", layers=[("bg", "i-wedding-room:blur"),
                               ("prop", "i-board", 960, 760, 1.9, dict(CHEAP, smoke=0.9, sparks=True, scorch=0.9, cords=True)),
                               ("glow", 820, 700, 260, "#ffd890", 0.35),
                               ("smoke", 0, 560, 0.7, True)],
         tint=SMOKY, red=True, cam=(1.0, 1.15, 0.42, 0.6), chips=[("RAAT 12:15 · PLASTIC JALNE KI BADBOO", RED, "white", 0.2)],
         lines=[("dadi", "Dadi", "ये जलने की बदबू कहाँ से आ रही है? प्लास्टिक जैसी...", ["Ye JALNE ki badboo kahaan se aa rahi hai?", "PLASTIC jaisi..."], "grandmother, sniffing, alarmed"),
                ("beta", "Rahul", "बोर्ड! बोर्ड पिघल रहा है, चिंगारी निकल रही है!", ["BOARD! Board PIGHAL raha hai,", "CHINGAARI nikal rahi hai!"], "teenage boy shouting")]),
    # 5 - Sunny's instinct: water
    dict(kind="story", layers=shaadi(("actor", "sunny", 720, 470, 0.5, "shock", (1, 0.2), {"pose": "clutch", "move": (80, 0, 0, 0.5)}),
                                     ("actor", "dadi", 1340, 480, 0.48, "shock", (-1, 0.2), {"pose": "cheeks"}),
                                     ("prop", "balti", 520, 945, 0.5, {"colour": "#2f7fd1"}),
                                     board=dict(CHEAP, smoke=0.8, sparks=True, scorch=1.0)),
         tint=SMOKY, red=True, cam=(1.0, 1.1, 0.5, 0.6), shake=(4, 1.5), fx=[("glass", 0.3, -16)],
         lines=[("sunny", "Sunny", "पानी! बाल्टी भर के डाल देता हूँ, अभी बुझ जाएगा!", ["PAANI! Baalti bhar ke daal deta hoon,", "ABHI bujh jaayega!"], "teenage boy, panicking, grabbing a bucket")]),
    dict(kind="choice", hold=2.6, a=("PAANI DAALO", "baalti bhar ke, jaldi"), b=("MAIN SWITCH BAND", "pehle bijli kaato"),
         lines=[("narr", "", "चिंगारी निकलते बोर्ड पर आप क्या करते? पानी डालते... या पहले मेन स्विच बंद करते?",
                 ["Chingaari nikalte board pe aap kya karte?", "PAANI daalte...", "ya pehle MAIN SWITCH band karte?"], ASK)]),
    # 7 - reveal + action: water carries current; Papa kills the main
    dict(kind="story", layers=shaadi(("actor", "beta", 1120, 475, 0.49, "worried", (-1, 0.2), {"pose": "stop"}),
                                     ("actor", "sunny", 620, 470, 0.5, "shock", (1, 0.2), {"pose": "clutch"}),
                                     ("actor", "papa", 1500, 465, 0.5, "worried", (1, -0.3), {"pose": "point", "dir": 1}),
                                     board=dict(CHEAP, smoke=0.8, sparks=True, scorch=1.0), mcb=False),
         tint=SMOKY, cam=(1.0, 1.08, 0.6, 0.45), chips=[("PAANI + BIJLI = KARANT", RED, "white", 0.2)],
         lines=[("beta", "Rahul", "रुको! पानी में करंट दौड़ता है, सीधा तुम्हारे हाथ तक! पापा, मेन स्विच!", ["RUKO! Paani mein KARANT daudta hai,", "seedha tumhare HAATH tak!", "Papa, MAIN SWITCH!"], "teenage boy, grabbing his cousin's arm, shouting"),
                ("papa", "Papa", "मेन बंद!", ["MAIN band!"], "father, slamming the switch down")]),
    # 8 - darkness; the plastic still smoulders; the society extinguisher
    dict(kind="story", layers=shaadi(("actor", "papa", 1380, 465, 0.5, "worried", (-1, 0.2), {"pose": "point", "dir": -1}),
                                     ("actor", "beta", 620, 475, 0.49, "worried", (1, 0.2)),
                                     ("glow", 900, 870, 200, "#ff8a3a", 0.4),
                                     ("glow", 1100, 880, 260, "#fff4c4", 0.25),
                                     board=dict(CHEAP, smoke=0.6, scorch=1.0, flame=True), heater=False, mcb=True, tint_glow=False),
         tint=DARKROOM, cam=(1.06, 1.0, 0.55, 0.6), chips=[("BIJLI BAND · PLASTIC ABHI SULAG RAHA", YEL, "#111", 0)],
         lines=[("papa", "Papa", "बिजली गई, पर प्लास्टिक अभी भी सुलग रहा है। राहुल, सीढ़ी के पास सोसाइटी का सिलेंडर!", ["Bijli gayi, par PLASTIC abhi bhi sulag raha hai.", "Rahul, SEEDHI ke paas society ka SILENDAR!"], "father, calm now, fast"),
                ("papa", "Papa", "आग छोटी है, इसलिए। बढ़ी, तो सब बाहर और एक सौ एक, कोई हीरोगिरी नहीं।", ["Aag CHHOTI hai, isliye.", "Badhi, to sab BAAHAR aur 101,", "koi HEROGIRI nahi."], "father, firm")]),
    # 9 - P.A.S.S.
    dict(kind="story", layers=[("bg", "i-wedding-room:blur"),
                               ("actor", "beta", 1240, 560, 1.0, "worried", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("prop", "i-extinguisher", 880, 1075, 1.25, {"kind": "ABC DRY POWDER"}),
                               ("smoke", 520, 1080, 0.5)],
         tint=DARKROOM, cam=(1.0, 1.1, 0.55, 0.6), chips=[("PIN · NOZZLE JAD PE · DABAO · GHUMAO", YEL, "#111", 0)], fx=[("thud", 0.2, -8)],
         lines=[("beta", "Rahul", "पिन खींचो, नोज़ल आग की जड़ पर, दबाओ, और दाएँ-बाएँ घुमाओ!", ["PIN kheencho, NOZZLE aag ki jad pe,", "DABAO, aur daayein-baayein GHUMAO!"], "teenage boy, coughing, following the label"),
                ("papa", "Papa", "बस, बुझ गई। अब कोई बोर्ड को हाथ नहीं लगाएगा।", ["Bas, BUJH gayi.", "Ab koi board ko HAATH nahi lagayega."], "father, breathing out, relieved")]),
    # 10 - light beat
    dict(kind="story", layers=shaadi(("actor", "dadi", 520, 620, 0.58, "worried", (1, 0.2), {"pose": "clasp"}),
                                     ("actor", "sunny", 1180, 610, 0.6, "relief", (-1, 0.2), {"pose": "open"}),
                                     ("actor", "aurat", 1440, 610, 0.6, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                                     heater=False, mcb=True, tint_glow=False),
         tint=DARKROOM, cam=(1.0, 1.08, 0.6, 0.45), chips=[("TORCH KI ROSHNI MEIN", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "लहंगा? लहंगा बचा?", ["LEHENGA? Lehenga bacha?"], "grandmother, frantic"),
                ("sunny", "Sunny", "लहंगा बच गया, दादी। बस मेरा चार्जर शहीद हो गया।", ["Lehenga BACH gaya, Dadi.", "Bas mera CHARGER shaheed ho gaya."], "teenage boy, sheepish, comic"),
                ("aurat", "Bua", "और मेरा ड्रायर?", ["Aur mera DRYER?"], "aunt, suspicious"),
                ("sunny", "Sunny", "वो तो लगा ही नहीं, बुआ! बोर्ड में जगह थी कहाँ!", ["Woh to LAGA hi nahi, Bua!", "Board mein JAGAH thi kahaan!"], "teenage boy grinning; everyone laughs")]),
    # 11 - Mummy wants the main back on
    dict(kind="story", layers=shaadi(("actor", "mummy", 1300, 610, 0.62, "worried", (-1, 0.2), {"pose": "point", "dir": 1}),
                                     ("actor", "papa", 1040, 600, 0.62, "worried", (1, 0.2)),
                                     heater=False, mcb=True, tint_glow=False),
         tint=DARKROOM, cam=(1.06, 1.0, 0.7, 0.45), angle="low",
         lines=[("mummy", "Mummy", "अब मेन वापस चालू करो जी! आधे कपड़े बाकी हैं, और सुबह छह बजे हल्दी!", ["Ab MAIN waapas chalu karo ji!", "AADHE kapde baaki hain,", "aur subah CHHAH baje haldi!"], "mother, stressed, insistent")]),
    dict(kind="choice", hold=2.6, a=("WAAPAS ON KARO", "kal shaadi hai, kaam baaki"), b=("PEHLE JAANCH", "socket, taar dikha lo"),
         lines=[("narr", "", "आप क्या करते? शादी का काम है, मेन वापस चालू करते... या पहले सॉकेट और तार जँचवाते?",
                 ["Aap kya karte? Main waapas CHALU karte...", "ya pehle SOCKET aur TAAR jaanchwaate?"], ASK)]),
    # 13 - reveal: the wall socket is black inside
    dict(kind="story", layers=[("bg", "i-wedding-room"),
                               ("actor", "beta", 1120, 620, 0.6, "shock", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("prop", "torch", 1240, 600, 0.6, {"aim": 1}),
                               ("glow", 1370, 650, 140, "#fff4c4", 0.6),
                               ("prop", "i-soot", 1370, 655, 1.0, {}),
                               ("smoke", 560, 700, 0.3)],
         tint=DARKROOM, cam=(1.0, 1.3, 0.7, 0.6), chips=[("SOCKET ANDAR SE KAALA", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "देखो मम्मी, दीवार का सॉकेट अंदर से काला है, तार पिघला है। चालू करते ही फिर चिंगारी।", ["Dekho Mummy, deewar ka SOCKET andar se kaala hai,", "TAAR pighla hai.", "Chalu karte hi phir CHINGAARI."], "teenage boy, shining a torch at the wall"),
                ("papa", "Papa", "इस कमरे का एमसीबी बंद रहेगा, बाकी घर चालू। कपड़े ऊपर शर्मा जी के यहाँ प्रेस होंगे।", ["Is kamre ka MCB band rahega, baaki ghar chalu.", "Kapde upar SHARMA JI ke yahaan press honge."], "father, decisive, calm")]),
    # 14 - morning: the electrician
    dict(kind="story", layers=[("bg", "i-wedding-room"),
                               ("actor", "driver", 1250, 470, 0.5, "worried", (-1, 0.2), {"pose": "gesture"}),
                               ("actor", "papa", 650, 465, 0.5, "worried", (1, 0.2)),
                               ("prop", "i-board", 960, 930, 0.8, {"plugs": 2, "isi": True}),
                               ("prop", "i-board", 400, 950, 0.5, {"plugs": 0, "scorch": 1.0, "cords": False})],
         cam=(1.0, 1.08, 0.5, 0.6), chips=[("SUBAH 7 BAJE · ELECTRICIAN", "white", "#111", 0)],
         lines=[("driver", "Electrician", "ये सस्ता बोर्ड, बिना आईएसआई, पतला तार। ऊपर से बोर्ड में बोर्ड! हीटर, प्रेस इसकी औक़ात से बाहर हैं।", ["Ye SASTA board, bina ISI, patla taar.", "Upar se board mein BOARD!", "Heater, press iski AUKAAT se baahar hain."], "electrician, gruff, practical, shaking his head"),
                ("driver", "Electrician", "भारी चीज़ें सोलह एम्पियर वाले अपने सॉकेट में, एक बार में एक। और काम ख़त्म, तो प्लग निकालो।", ["BHAARI cheezein solah ampere wale apne SOCKET mein,", "ek baar mein EK.", "Aur kaam khatam, to PLUG nikalo."], "electrician, clear, matter-of-fact")]),
    # 15 - emotional close: haldi morning
    dict(kind="story", layers=[("bg", "i-wedding-room"),
                               ("glow", 960, 330, 700, "#ffe0a0", 0.25),
                               ("actor", "mummy", 780, 610, 0.62, "relief", (1, 0.2), {"pose": "clasp"}),
                               ("actor", "beta", 1040, 620, 0.6, "happy", (-1, 0.2)),
                               ("actor", "sunny", 1300, 610, 0.6, "happy", (-1, 0.2), {"pose": "open"})],
         tint=(255, 220, 120, 0.08), cam=(1.08, 1.0, 0.5, 0.5), chips=[("SUBAH 6 BAJE · HALDI", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "राहुल, तू कल रात न टोकता, तो आज हल्दी की जगह... सोचकर ही डर लगता है।", ["Rahul, tu kal raat na TOKTA,", "to aaj HALDI ki jagah...", "sochkar hi DAR lagta hai."], "mother, emotional, holding his face"),
                ("sunny", "Sunny", "और मैं वादा करता हूँ, आज से कोई जुगाड़ नहीं। सिर्फ़ आईएसआई!", ["Aur main WAADA karta hoon, aaj se koi JUGAAD nahi.", "Sirf ISI!"], "teenage boy, hand on heart, half joking"),
                ("beta", "Rahul", "चलो चलो, हल्दी का टाइम हो गया!", ["Chalo chalo, HALDI ka time ho gaya!"], "teenage boy, laughing, pulling everyone along")]),
    dict(kind="steps", steps_title="EXTENSION BOARD: YAAD RAKHO",
         steps=["EK BOARD PE ZYADA LOAD NAHI", "BOARD MEIN BOARD KABHI NAHI", "SIRF ISI MARK WALA BOARD", "HEATER, PRESS: 16A KA ALAG SOCKET",
                "KAAM KHATAM? PLUG NIKAALO", "BADBOO/CHINGAARI? MAIN SWITCH BAND", "BIJLI KI AAG PE PAANI NAHI", "ABC/CO2 · BADHE TO BAAHAR · 101/112"],
         lines=[("narr", "", "एक एक्सटेंशन बोर्ड पर ज़्यादा लोड मत डालिए, और बोर्ड में बोर्ड कभी मत जोड़िए। सिर्फ़ आईएसआई निशान वाला बोर्ड लीजिए। हीटर और प्रेस जैसी भारी चीज़ें सोलह एम्पियर के अपने सॉकेट में लगाइए, और काम ख़त्म होते ही प्लग निकालिए। जलने की बदबू या चिंगारी हो, तो पहले मेन स्विच बंद कीजिए; बिजली की आग पर पानी कभी नहीं। आग छोटी हो, तो ड्राई पाउडर या कार्बन डाइऑक्साइड वाला सिलेंडर; बढ़े, तो सब बाहर और एक सौ एक या एक सौ बारह। और दोबारा चालू करने से पहले इलेक्ट्रीशियन से जँचवाइए।",
                 ["Ek board pe ZYADA load nahi.", "Board mein BOARD kabhi nahi.", "Sirf ISI mark wala board.", "Heater, press: 16A ka ALAG socket.",
                  "Kaam khatam? PLUG nikaalo.", "Badboo, chingaari? MAIN SWITCH band.", "Bijli ki aag pe PAANI nahi.", "ABC ya CO2. Badhe to BAAHAR: 101, 112."], None)]),
    dict(kind="outro", layers=[("bg", "i-wedding-room"),
                               ("glow", 960, 330, 700, "#ffe0a0", 0.25),
                               ("actor", "dadi", 520, 620, 0.56, "happy", (1, 0.2)),
                               ("actor", "papa", 740, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 960, 610, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 1180, 620, 0.58, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "sunny", 1400, 610, 0.58, "happy", (-1, 0.2))],
         tint=(255, 220, 120, 0.06), cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("AAPKE BOARD PE KITNE PLUG?", "white", 92), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर का एक्सटेंशन बोर्ड आईएसआई वाला है? अभी जाकर देखिए, और कमेंट में बताइए। शादी वाले घरों को ये वीडियो ज़रूर भेजिए।",
                 ["Aapka extension board ISI wala hai? Abhi DEKHIYE.", "SHAADI wale gharon ko ye video zaroor BHEJIYE."], None)]),
], seo=dict(
    title="Shaadi Se Pehle Ki Raat: Ek Board, 9 Plug Aur Jalne Ki Badboo! Paani Daaloge? ⚡🔥 | Raat Ki Kahaani",
    description=("कल दीदी की शादी है। रात 11:50, एक सस्ते एक्सटेंशन बोर्ड पर हीटर, प्रेस, चार चार्जर, और सनी ने उसमें एक और बोर्ड जोड़ दिया। "
                 "बीस मिनट बाद प्लास्टिक जलने की बदबू, चिंगारियाँ... सनी बाल्टी भरकर पानी डालने दौड़ा। आप क्या करते?\n\n"
                 "✅ एक्सटेंशन बोर्ड और बिजली की आग (फ़ायर सर्विस / BIS की सलाह):\n"
                 "1. एक बोर्ड पर ज़्यादा लोड नहीं; बोर्ड में बोर्ड (डेज़ी-चेन) कभी नहीं\n"
                 "2. सिर्फ़ ISI मार्क वाले बोर्ड, प्लग और तार\n"
                 "3. हीटर, प्रेस, गीज़र जैसी भारी चीज़ें 16A के अपने सॉकेट में, एक बार में एक\n"
                 "4. काम ख़त्म होते ही प्लग निकालें; गरम बोर्ड = ख़तरे की घंटी\n"
                 "5. जलने की बदबू या चिंगारी: पहले मेन स्विच / MCB बंद\n"
                 "6. बिजली की आग पर पानी कभी नहीं\n"
                 "7. छोटी आग: ड्राई पाउडर (ABC) या CO2 एक्सटिंग्विशर; बढ़े तो सब बाहर, 101 / 112\n"
                 "8. दोबारा चालू करने से पहले इलेक्ट्रीशियन से सॉकेट-तार जँचवाएँ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #electricalsafety #extensionboard #2danimation"),
    tags=["extension board overload", "raat ki kahani", "hindi animated story", "electrical fire safety", "isi mark extension board",
          "daisy chain danger", "wedding night fire", "suspense story hindi", "moral story hindi", "fire extinguisher use"]))
