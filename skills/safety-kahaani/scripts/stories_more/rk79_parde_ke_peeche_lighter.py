"""RK-79  a child, Papa's lighter and the curtain: the first 60 seconds (storyboard: storyboards/rk79_parde_ke_peeche_lighter.md)

Advice (NDMA / fire services): keep lighters and matches locked away and teach children to tell an adult when they find
one; a curtain fire climbs to the ceiling in seconds, so don't fight it or hide it: shout, get everyone out, crawl low
under smoke, close the door behind you, never go back for things, call 101 / 112; clothes on fire: STOP, DROP, ROLL;
a small burn: cool running water for about 20 minutes."""
import stories as S
from stories import YEL, RED, ASK, SMOKY

EVE = (40, 20, 0, 0.12)


def room(*actors, fire=0.0, burnt=0.0, smoke=0.0, lighter=True, bg="i-drawing-room"):
    """The drawing room with both curtains; the left one (by the sofa) is the one that catches."""
    lay = [("bg", bg)]
    lay += list(actors)
    lay += [("prop", "i-curtain", 1150, 762, 1.0, {"w": 260, "h": 640, "colour": "#d8a23a", "fire": fire, "burnt": burnt}),
            ("prop", "i-curtain", 1720, 762, 1.0, {"w": 260, "h": 640, "colour": "#d8a23a", "side": -1})]
    if lighter:
        lay.append(("prop", "i-lighter", 960, 800, 0.5, {}))
    if fire:
        lay.append(("glow", 1150, 520, 520, "#ff8a3a", 0.25 + 0.35 * fire))
    if smoke:
        lay.append(("smoke", 0, int(420 * smoke), smoke))
    return lay


STORY = dict(slug="rk79_parde_ke_peeche_lighter", thumb=dict(scene=4, face=("beti", "shock", 1660, 620, 1.0),
                                                             text=[("PARDE MEIN AAG!", "white", 130), ("CHHUPAOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: the lighter left on the table, and Gudiya has seen it
    dict(kind="story", layers=room(("actor", "beti", 640, 700, 0.48, "happy", (1, 0.3), {"pose": "point", "dir": 1}),
                                   ("actor", "papa", 300, 610, 0.62, "happy", (1, 0.2), {"move": (-120, 0, 0.4, 1.0), "walk": True})),
         tint=EVE, cam=(1.0, 1.1, 0.5, 0.65), chips=[("SHAAM 7:10 · AARTI KE BAAD", "white", "#111", 0)],
         title=[("SHAAM 7:10", "white", 110), ("PAPA KA LIGHTER...", YEL, 100)],
         lines=[("beti", "Gudiya", "पापा का लाइटर टेबल पे... रील वाला जादू तो मैं भी कर सकती हूँ!", ["Papa ka LIGHTER table pe...", "REEL wala jaadoo to main bhi kar sakti hoon!"], "little girl whispering to herself, excited, mischievous"),
                ("papa", "Papa", "गुड़िया, होमवर्क करो! मैं नीचे से दूध लेकर आता हूँ, बस दस मिनट।", ["Gudiya, HOMEWORK karo!", "Main neeche se DOODH lekar aata hoon, bas dus minute."], "father leaving through the door, cheerful, distracted")]),
    # 2 - behind the curtain: the "magic trick"
    dict(kind="story", layers=[("bg", "i-drawing-room:blur"),
                               ("actor", "beti", 1060, 560, 1.0, "happy", (-1, 0.4), {"pose": "gesture"}),
                               ("prop", "i-curtain", 640, 1300, 1.9, {"w": 300, "h": 680, "colour": "#d8a23a"}),
                               ("prop", "i-lighter", 900, 900, 1.6, {"flame": True}),
                               ("glow", 910, 700, 260, "#ffb050", 0.4)],
         tint=EVE, cam=(1.0, 1.08, 0.5, 0.5), chips=[("PARDE KE PEECHE", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "पर्दे के पीछे कोई नहीं देखेगा... एक, दो, तीन... जादू!", ["PARDE ke peeche koi nahi dekhega...", "Ek, do, TEEN... JAADOO!"], "little girl, giggling, clicking a lighter")]),
    # 3 - it catches; her instinct is to hide it
    dict(kind="story", layers=room(("actor", "beti", 1380, 700, 0.48, "shock", (-1, 0.2), {"pose": "cheeks"}), fire=0.25, lighter=False),
         tint=EVE, red=True, cam=(1.0, 1.12, 0.65, 0.5), chips=[("PARDA JALA!", RED, "white", 0)], fx=[("glass", 0.2, -14)],
         lines=[("beti", "Gudiya", "पर्दा... पर्दा जल गया! पापा को पता चला तो बहुत डाँटेंगे!", ["Parda... parda JAL gaya!", "Papa ko pata chala to bahut DAANTENGE!"], "little girl, panicking, scared of being scolded"),
                ("beti", "Gudiya", "मैं चुन्नी से मार-मार के बुझा देती हूँ, किसी को पता नहीं चलेगा...", ["Main CHUNNI se maar-maar ke bujha deti hoon,", "kisi ko PATA nahi chalega..."], "little girl, frantic whisper")]),
    dict(kind="choice", hold=2.8, a=("KHUD BUJHAO, CHHUPAO", "chunni se maaro"), b=("CHILLAO, SABKO BATAO", "'AAG!' bolo, door hato"),
         lines=[("narr", "", "गुड़िया की जगह आप होते तो? चुपचाप ख़ुद बुझाते... या चिल्लाकर सबको बताते?",
                 ["Gudiya ki jagah aap hote to?", "Chupchaap KHUD bujhaate...", "ya CHILLAAKAR sabko batate?"], ASK)]),
    # 5 - reveal: seconds later the flames reach the rod; Rahul pulls her back
    dict(kind="story", layers=room(("actor", "beti", 900, 700, 0.48, "shock", (-1, 0.2), {"move": (-200, 0, 0, 0.4)}),
                                   ("actor", "beta", 640, 610, 0.6, "shock", (1, 0.2), {"pose": "stop", "move": (-60, 0, 0, 0.4)}),
                                   fire=1.0, smoke=0.4, lighter=False),
         tint=EVE, red=True, shake=(6, 1.5), cam=(1.0, 1.1, 0.6, 0.4), chips=[("10 SECOND MEIN CHHAT TAK!", RED, "white", 0.2)],
         lines=[("beti", "Gudiya", "भैया! आग! आग!", ["BHAIYA! AAG! AAG!"], "little girl screaming"),
                ("beta", "Rahul", "पीछे हट! पर्दे की आग सेकंडों में छत तक जाती है। चुन्नी लेकर जाती, तो तू ख़ुद जल जाती!", ["PEECHHE hat! Parde ki aag SECONDON mein chhat tak jaati hai.", "Chunni lekar jaati, to tu KHUD jal jaati!"], "teenage boy, shouting, pulling his sister away")]),
    # 6 - a spark on her frock: run?
    dict(kind="story", layers=[("bg", "i-drawing-room:blur"),
                               ("actor", "beti", 960, 560, 1.0, "pain", (1, 0.3), {"pose": "cheeks"}),
                               ("prop", "flames", 1000, 1070, 1.8, {"w": 150}),
                               ("glow", 1000, 1000, 260, "#ff8a3a", 0.45),
                               ("smoke", 0, 300, 0.5)],
         tint=SMOKY, red=True, cam=(1.0, 1.1, 0.5, 0.6), angle="high", chips=[("FROCK MEIN CHINGAARI!", RED, "white", 0.1)],
         lines=[("beti", "Gudiya", "भैया, मेरी फ़्रॉक! मैं बाथरूम भागती हूँ, पानी!", ["Bhaiya, meri FROCK!", "Main BATHROOM bhaagti hoon, PAANI!"], "little girl screaming, about to run")]),
    dict(kind="choice", hold=2.6, a=("BHAAGO, PAANI TAK", "bathroom tak daudo"), b=("RUKO, LETO, LOTO", "chehra dhako, loto"),
         lines=[("narr", "", "कपड़ों में आग लगे तो? पानी तक भागते... या वहीं रुककर, लेटकर, लोटते?",
                 ["Kapdon mein aag lage to?", "PAANI tak bhaagte...", "ya wahin RUKKAR, LETKAR, LOT-te?"], ASK)]),
    # 8 - stop, drop, roll
    dict(kind="story", layers=[("bg", "i-drawing-room"),
                               ("actor", "beti", 900, 880, 0.42, "pain", (1, 0.2), {"rot": 90, "pose": "cover"}),
                               ("actor", "beta", 1420, 610, 0.6, "worried", (-1, 0.3), {"pose": "point", "dir": -1}),
                               ("smoke", 0, 380, 0.6)],
         tint=SMOKY, cam=(1.0, 1.1, 0.5, 0.7), chips=[("RUKO · LETO · LOTO", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "भागना मत, हवा से आग भड़केगी! रुको, लेटो, चेहरा ढको... लोटो! लोटो!", ["BHAAGNA mat, hawa se aag BHADKEGI!", "RUKO, LETO, chehra DHAKO...", "LOTO! LOTO!"], "teenage boy, commanding, fast"),
                ("beti", "Gudiya", "बुझ गई... बुझ गई भैया!", ["BUJH gayi... bujh gayi Bhaiya!"], "little girl, crying, relieved")]),
    # 9 - Mummy runs in; she wants her things
    dict(kind="story", layers=room(("actor", "mummy", 500, 610, 0.62, "shock", (1, 0.2), {"pose": "point", "dir": 1}),
                                   ("actor", "beta", 760, 620, 0.6, "worried", (-1, 0.2), {"pose": "stop"}),
                                   ("actor", "beti", 960, 700, 0.46, "sad", (-1, 0.2), {"tear": True}),
                                   fire=1.0, burnt=0.3, smoke=0.75, lighter=False),
         tint=SMOKY, cam=(1.06, 1.0, 0.4, 0.5), chips=[("DHUAAN BHAR RAHA HAI", RED, "white", 0)], fx=[("cough", 1.2)],
         lines=[("mummy", "Mummy", "हाय राम! मेरा फ़ोन, पर्स, सारे काग़ज़ उस अलमारी में हैं, बस एक मिनट!", ["Haaye RAAM! Mera PHONE, purse,", "saare KAAGAZ us almari mein hain,", "bas EK minute!"], "mother, panicking, turning back toward the room"),
                ("beta", "Rahul", "मम्मी, नहीं!", ["Mummy, NAHI!"], "teenage boy shouting, coughing")]),
    dict(kind="choice", hold=2.6, a=("SAAMAN UTHAO", "phone, purse, kaagaz"), b=("SAB CHHODO, NIKLO", "jhuk ke, darwaza band"),
         lines=[("narr", "", "आप क्या करते? एक मिनट में सामान उठाते... या सब छोड़कर, झुककर, दरवाज़ा बंद करके निकलते?",
                 ["Aap kya karte? Ek minute mein SAAMAN uthaate...", "ya sab CHHODKAR, jhukkar,", "DARWAZA band karke nikalte?"], ASK)]),
    # 11 - out, crawling low; the door closed behind them
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "mummy", 760, 700, 0.5, "worried", (1, 0.2), {"rot": 25}),
                               ("actor", "beti", 980, 760, 0.4, "sad", (1, 0.2), {"rot": 20}),
                               ("actor", "beta", 1300, 640, 0.58, "worried", (-1, 0.2), {"pose": "stop"}),
                               ("smoke", 0, 330, 0.7)],
         tint=SMOKY, cam=(1.0, 1.08, 0.55, 0.55), chips=[("DARWAZA BAND = AAG KAMRE MEIN BAND", YEL, "#111", 0.3)], fx=[("thud", 0.3, -6)],
         lines=[("beta", "Rahul", "झुककर चलो, धुआँ ऊपर है, नीचे साफ़ हवा। और दरवाज़ा बंद, आग अंदर ही रुकेगी।", ["JHUKKAR chalo, DHUAAN upar hai, neeche saaf hawa.", "Aur DARWAZA band, aag andar hi rukegi."], "teenage boy, coughing, steady"),
                ("mummy", "Mummy", "अगर मैं अलमारी तक जाती, तो इस धुएँ में रास्ता ही नहीं दिखता...", ["Agar main ALMARI tak jaati,", "to is DHUEN mein raasta hi nahi dikhta..."], "mother, shaken, realising")]),
    # 12 - 101 and the alarm
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "beta", 640, 640, 0.58, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "aurat", 1000, 640, 0.58, "shock", (-1, 0.2), {"pose": "point", "dir": 1}),
                               ("smoke", 0, 200, 0.4)],
         tint=SMOKY, cam=(1.06, 1.0, 0.4, 0.5), chips=[("101 · FIRE BRIGADE", YEL, "#111", 0)], fx=[("alarm_bell", 1.2, -8)],
         lines=[("beta", "Rahul", "एक सौ एक? सनराइज़ सोसाइटी, फ़्लैट पाँच सौ चार, ड्राइंग रूम में आग। हम सब बाहर हैं।", ["101? SUNRISE society, flat 504,", "DRAWING ROOM mein aag.", "Hum sab BAAHAR hain."], "teenage boy on the phone, fast but clear"),
                ("aurat", "Padosan", "मैं अलार्म बजाती हूँ! सब सीढ़ी से नीचे, लिफ़्ट नहीं!", ["Main ALARM bajaati hoon!", "Sab SEEDHI se neeche, LIFT nahi!"], "neighbour woman, alert, shouting down the corridor")]),
    # 13 - light beat: Papa and the milk
    dict(kind="story", layers=[("bg", "stairwell4"),
                               ("actor", "papa", 1200, 320, 0.56, "shock", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 900, 218, 0.56, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "beti", 700, 277, 0.42, "sad", (1, 0.2))],
         tint=SMOKY, cam=(1.0, 1.08, 0.6, 0.5), chips=[("SEEDHI PE · PAPA WAAPAS", "white", "#111", 0)], fx=[("siren", 1.5, -14)],
         lines=[("papa", "Papa", "क्या हुआ? सब सीढ़ी पे क्यों हो? मैं... मैं तो दूध ले आया!", ["Kya hua? Sab SEEDHI pe kyun ho?", "Main... main to DOODH le aaya!"], "father, bewildered, holding a milk packet, comic"),
                ("mummy", "Mummy", "दूध नहीं, लाइटर संभालकर रखा होता!", ["Doodh NAHI,", "LIGHTER sambhaal ke rakha hota!"], "mother, furious and relieved at once")]),
    # 14 - the fire officer
    dict(kind="story", layers=[("bg", "building-ext"),
                               ("prop", "truck", 1500, 960, 0.8, {}),
                               ("actor", "fireman", 960, 700, 0.56, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "beta", 700, 710, 0.54, "worried", (1, 0.2)),
                               ("actor", "beti", 520, 780, 0.44, "sad", (1, 0.2))],
         tint=(10, 20, 60, 0.25), cam=(1.0, 1.06, 0.45, 0.6), chips=[("AAG BUJHI · SAB SALAAMAT", "white", "#111", 0)], fx=[("siren", 0.0, -12)],
         lines=[("fireman", "Fire Officer", "दरवाज़ा किसने बंद किया? शाबाश! इसी से आग एक कमरे में रुकी, पूरा फ़्लैट नहीं जला।", ["DARWAZA kisne band kiya? SHAABAASH!", "Isi se aag EK kamre mein ruki."], "fire officer, loud, calm, approving"),
                ("fireman", "Fire Officer", "और बिटिया, पैर पर ये लाली? बीस मिनट बहता ठंडा पानी, बर्फ़ या टूथपेस्ट नहीं, फिर डॉक्टर।", ["Aur bitiya, pair pe ye LAALI?", "BEES minute behta THANDA paani,", "BARF ya toothpaste NAHI, phir DOCTOR."], "fire officer, gentle with the child")]),
    # 15 - emotional close: the burnt curtain, and two apologies
    dict(kind="story", layers=room(("actor", "beti", 760, 700, 0.48, "sad", (1, 0.2), {"tear": True}),
                                   ("actor", "papa", 500, 610, 0.62, "sad", (1, 0.2), {"pose": "clasp"}),
                                   burnt=1.0, smoke=0.15, lighter=False),
         tint=(30, 30, 35, 0.3), cam=(1.08, 1.0, 0.4, 0.55), chips=[("AGLI SUBAH", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "सॉरी पापा... मेरी ग़लती है।", ["SORRY Papa... meri GALTI hai."], "little girl, crying softly"),
                ("papa", "Papa", "ग़लती मेरी भी है, बेटा। लाइटर खुला छोड़ा। आज से लाइटर-माचिस ताले वाली अलमारी में।", ["Galti MERI bhi hai, beta. Lighter KHULA chhoda.", "Aaj se lighter-maachis TAALE wali almari mein."], "father, gentle, guilty, hugging her"),
                ("beti", "Gudiya", "और मुझे कहीं दिखे, तो हाथ नहीं लगाऊँगी, सीधे आपको बताऊँगी। प्रॉमिस।", ["Aur mujhe kahin DIKHE, to haath NAHI lagaungi,", "SEEDHE aapko bataungi. PROMISE."], "little girl, earnest, wiping tears")]),
    dict(kind="steps", steps_title="AAG KE PEHLE 60 SECOND",
         steps=["LIGHTER, MAACHIS: TAALE MEIN", "BACHCHE: DIKHE TO BADON KO BATAO", "PARDE KI AAG? LADO MAT, CHILLAO", "SABKO LEKAR TURANT BAAHAR",
                "JHUK KE CHALO · DARWAZA BAND", "SAAMAN KE LIYE WAAPAS NAHI", "KAPDON MEIN AAG: RUKO, LETO, LOTO", "101 / 112 · JALAN: 20 MIN PAANI"],
         lines=[("narr", "", "लाइटर और माचिस बच्चों की पहुँच से दूर, ताले में रखिए, और बच्चों को सिखाइए: दिखें तो हाथ मत लगाओ, बड़ों को बताओ। पर्दे की आग सेकंडों में छत तक जाती है, उससे लड़ो मत, छुपाओ मत, चिल्लाकर सबको बताओ और सबको लेकर तुरंत बाहर निकलो। धुएँ में झुककर चलो, और निकलते हुए दरवाज़ा बंद करो। सामान के लिए वापस मत जाओ। कपड़ों में आग लगे तो रुको, लेटो, चेहरा ढको और लोटो। फ़ायर ब्रिगेड एक सौ एक या एक सौ बारह, और जलन पर बीस मिनट बहता ठंडा पानी।",
                 ["Lighter, maachis: TAALE mein.", "Bachche: dikhe to BADON ko batao.", "Parde ki aag? LADO mat, CHILLAO.", "Sabko lekar turant BAAHAR.",
                  "JHUK ke chalo, DARWAZA band.", "SAAMAN ke liye waapas NAHI.", "Kapdon mein aag: RUKO, LETO, LOTO.", "101 / 112. Jalan: 20 min PAANI."], None)]),
    dict(kind="outro", layers=[("bg", "building-ext"),
                               ("actor", "papa", 620, 700, 0.55, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 840, 700, 0.55, "happy", (1, 0.2)),
                               ("actor", "beta", 1060, 710, 0.54, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1260, 780, 0.44, "happy", (-1, 0.2))],
         tint=(10, 20, 60, 0.2), cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKA LIGHTER KAHAAN HAI?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में लाइटर और माचिस कहाँ रखे हैं? कमेंट में बताइए, और 'रुको, लेटो, लोटो' अपने बच्चों के साथ आज ही प्रैक्टिस कीजिए।",
                 ["Aapke ghar mein LIGHTER kahaan rakha hai?", "Aaj hi bachchon ke saath 'RUKO, LETO, LOTO' practice karo."], None)]),
], seo=dict(
    title="Parde Ke Peeche Papa Ka Lighter! Aag Chhupaoge Ya Chillaoge? 🔥👧 | Raat Ki Kahaani",
    description=("शाम 7:10, पापा आरती के बाद लाइटर टेबल पर छोड़कर दूध लेने नीचे गए। गुड़िया ने पर्दे के पीछे 'रील वाला जादू' किया... "
                 "और पर्दा जल उठा। डाँट के डर से वो ख़ुद चुपचाप बुझाना चाहती है। फिर फ़्रॉक में चिंगारी, और मम्मी अलमारी से सामान लेने मुड़ीं। आप क्या करते?\n\n"
                 "✅ घर में आग के पहले 60 सेकंड (फ़ायर सर्विस / NDMA की सलाह):\n"
                 "1. लाइटर, माचिस बच्चों की पहुँच से दूर, ताले में\n"
                 "2. बच्चों को सिखाएँ: लाइटर-माचिस दिखे तो हाथ न लगाएँ, बड़ों को बताएँ\n"
                 "3. पर्दे की आग सेकंडों में छत तक जाती है: लड़ो मत, छुपाओ मत, चिल्लाओ\n"
                 "4. सबको लेकर तुरंत बाहर; धुएँ में झुककर चलें\n"
                 "5. निकलते हुए दरवाज़ा बंद करें: आग और धुआँ कमरे में रुकते हैं\n"
                 "6. सामान के लिए कभी वापस न जाएँ\n"
                 "7. कपड़ों में आग: रुको, लेटो (चेहरा ढको), लोटो; भागो मत\n"
                 "8. फ़ायर ब्रिगेड 101 / आपात 112; जलन पर 20 मिनट बहता ठंडा पानी, बर्फ़-टूथपेस्ट नहीं\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #firesafety #stopdroproll #2danimation"),
    tags=["child playing with lighter", "raat ki kahani", "hindi animated story", "curtain fire", "stop drop roll",
          "fire safety for kids", "close the door fire", "suspense story hindi", "moral story hindi", "101 fire brigade"]))
