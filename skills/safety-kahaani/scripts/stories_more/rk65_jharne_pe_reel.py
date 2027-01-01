"""RK-65  a reel past the barricade at a monsoon waterfall; the water rises (storyboard: storyboards/rk65_jharne_pe_reel.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice (NDMA flood / monsoon tourism advisories, state police and forest department warnings): respect barricades and
# warning boards; wet rocks are slippery; water at waterfalls and streams can rise within minutes after rain upstream
# (flash flood), muddy or fast-rising water = leave at once for high ground; no selfies or reels at edges; never enter
# unknown water; to help someone in water, reach or throw (rope, stick, dupatta) from the bank, do not jump in; call 112.
WF = ("bg", "f-waterfall")
WFM = ("bg", "f-waterfall-muddy")
FALLS = ("prop", "f-falls", 1535, 140, 1.0, {})
FALLS_M = ("prop", "f-falls", 1535, 140, 1.0, {"muddy": True})
RAIL = ("prop", "f-railing", 810, 878, 1.0, {"w": 240})
SAFE, EDGE = 885, 840        # feet lines: viewing ledge (left of the railing) / rocks at the pool edge
GREY = (60, 70, 80, 0.12)


def a(style, x, feet, mood, look, opts=None, s=0.38):
    return ("actor", style, x, feet - 905 * s, s, mood, look, opts or {})


STORY = dict(slug="rk65_jharne_pe_reel",
             thumb=dict(scene=7, face=("sunny", "shock", 1620, 560, 1.0),
                        text=[("PAANI ACHAANAK BADHA!", "white", 120), ("KOODOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: the board says no, Vicky says yes
    dict(kind="story", layers=[WF, FALLS, RAIL,
                               a("dost", 740, SAFE, "happy", (1, 0.0), {"pose": "point", "dir": 1}),
                               a("sunny", 610, SAFE + 10, "happy", (1, 0.0), {"pose": "phone"}),
                               a("beta", 490, SAFE + 10, "worried", (1, 0.0))],
         cam=(1.0, 1.08, 0.45, 0.5), chips=[("MONSOON PICNIC · DOPAHAR 1:20", "white", "#111", 0)],
         title=[("BAS EK REEL...", "white", 110), ("JHARNE KE PAAS", YEL, 110)],
         lines=[("dost", "Vicky", "भाई, यही स्पॉट! बैरिकेड के उस पार, झरने के बिल्कुल पास... रील वायरल पक्की!",
                 ["Bhai, YAHI spot! BARRICADE ke us paar,", "jharne ke bilkul PAAS...", "REEL viral pakki!"], "loud careless college boy, excited"),
                ("beta", "Rahul", "बोर्ड पढ़ा? 'आगे जाना मना, फिसलन, तेज़ बहाव'।", ["BOARD padha?", "'Aage jaana MANA, FISALAN, tez BAHAAV'."], "college boy, uneasy")]),
    # 2 - light beat: Sunny meets the moss
    dict(kind="story", layers=[WF, FALLS,
                               a("sunny", 640, SAFE + 20, "shock", (1, 0.3), {"rot": 18, "pose": "open"}),
                               a("beta", 500, SAFE + 10, "happy", (1, 0.1), {"pose": "point", "dir": 1}),
                               a("dost", 770, SAFE, "happy", (-1, 0.1), {"pose": "cheeks"})],
         cam=(1.08, 1.18, 0.3, 0.6), chips=[("KAAI JAMI HAI", YEL, "#111", 0.4)], fx=[("thud", 0.5, -6)],
         lines=[("sunny", "Sunny", "अरे अरे अरे... धड़ाम! ये पत्थर है या साबुन?", ["Arre arre arre... DHADAAM!", "Ye PATTHAR hai ya SAABUN?"], "teen boy, comic yelp, then laughing"),
                ("beta", "Rahul", "काई जमी है। गीला पत्थर मतलब फिसलन। यहाँ तो फिर भी समतल है, किनारे पे क्या होगा?",
                 ["KAAI jami hai. GEELA patthar matlab FISALAN.", "Yahan to phir bhi samtal hai,", "KINAARE pe kya hoga?"], "college boy, laughing, then serious")]),
    # 3 - Vicky and Sunny climb over
    dict(kind="story", layers=[WF, FALLS,
                               a("dost", 1000, EDGE, "happy", (1, 0.1), {"move": (120, 0, 0, 0.6), "walk": True}),
                               a("sunny", 880, EDGE + 10, "happy", (1, 0.1), {"pose": "phone", "move": (80, 0, 0, 0.6), "walk": True}),
                               RAIL,
                               a("beta", 640, SAFE, "worried", (1, 0.1), {"pose": "stop"})],
         cam=(1.0, 1.1, 0.55, 0.55), chips=[("BARRICADE KE US PAAR", RED, "white", 0)],
         lines=[("dost", "Vicky", "तुम डरपोक यहीं रहो। चल सनी, कैमरा ऑन!", ["Tum DARPOK yahin raho.", "Chal Sunny, CAMERA on!"], "loud college boy, mocking"),
                ("sunny", "Sunny", "रुक, मैं भी आता हूँ! राहुल, बस दो मिनट!", ["Ruk, main bhi aata hoon!", "Rahul, bas DO minute!"], "teen boy, hesitant, following")]),
    dict(kind="choice", hold=2.8, a=("BARRICADE PAAR", "bas ek reel, do minute"), b=("PEECHHE RAHO", "board ka matlab hai"),
         lines=[("narr", "", "आप क्या करते? बैरिकेड के पार जाकर रील बनाते... या बोर्ड की बात मानकर पीछे रहते?",
                 ["Aap kya karte?", "BARRICADE ke paar jaakar REEL banaate...", "ya board ki baat maankar PEECHHE rehte?"], ASK)]),
    # 5 - reveal: one step from the pool
    dict(kind="story", layers=[WF, FALLS,
                               a("dost", 1230, EDGE, "shock", (1, 0.3), {"rot": -14, "pose": "open", "sweat": True}),
                               a("sunny", 1020, EDGE + 10, "shock", (1, 0.2), {"pose": "cheeks"}),
                               RAIL],
         red=True, shake=(10, 1.0), cam=(1.1, 1.25, 0.68, 0.62), chips=[("EK KADAM AUR... SEEDHA KUND MEIN", RED, "white", 0.2)],
         fx=[("splash", 0.4, -6)],
         lines=[("dost", "Vicky", "आआह! पैर फिसला! ...बच गया, बाल-बाल बच गया।", ["AAAH! Pair FISLA!", "...bach gaya, BAAL-BAAL bach gaya."], "loud college boy, terrified, breathless"),
                ("sunny", "Sunny", "भाई, नीचे देख! कुंड कितना गहरा है!", ["Bhai, NEECHE dekh!", "KUND kitna gehra hai!"], "teen boy, scared")]),
    # 6 - the chai-wala's warning about the clouds upstream
    dict(kind="story", layers=[WF, FALLS,
                               a("kaka", 520, SAFE + 10, "worried", (1, -0.3), {"pose": "point", "dir": 1}),
                               a("beta", 680, SAFE, "worried", (-1, 0.0)),
                               RAIL],
         tint=GREY, cam=(1.06, 1.14, 0.3, 0.45), chips=[("UPAR PAHAAD PE BAARISH", YEL, "#111", 0)], fx=[("thunder", 1.0, -8)],
         lines=[("kaka", "Chai-wale Kaka", "बेटा, ऊपर पहाड़ पे काले बादल देखो। वहाँ बारिश हुई तो यहाँ पानी कुछ मिनटों में बढ़ जाता है।",
                 ["Beta, upar PAHAAD pe kaale baadal dekho.", "Wahan BAARISH hui to yahan paani", "kuch MINUTON mein badh jaata hai."], "old villager, worried, rustic"),
                ("kaka", "Chai-wale Kaka", "पानी मैला दिखे, तो समझो आ रहा है।", ["Paani MAILA dikhe,", "to samjho AA raha hai."], "old villager, grave")]),
    # 7 - the water turns brown; Vicky wants two more minutes
    dict(kind="story", layers=[WFM, FALLS_M,
                               a("dost", 1180, EDGE, "happy", (-1, 0.1), {"pose": "phone"}),
                               a("sunny", 980, EDGE + 10, "worried", (1, 0.3)),
                               RAIL,
                               a("beta", 650, SAFE, "shock", (1, 0.1), {"pose": "point", "dir": 1})],
         rain="all", amb="rain", tint=GREY, cam=(1.0, 1.1, 0.6, 0.5), chips=[("PAANI MAILA · BADH RAHA HAI", RED, "white", 0)],
         lines=[("beta", "Rahul", "विक्की! सनी! पानी मटमैला हो गया है! ऊपर आओ, अभी!", ["Vicky! Sunny! Paani MATMAILA ho gaya hai!", "UPAR aao, ABHI!"], "college boy shouting over rain"),
                ("dost", "Vicky", "अरे, बारिश में लाइट और बढ़िया है! बस दो मिनट, आख़िरी शॉट!", ["Arre, baarish mein LIGHT aur badhiya hai!", "Bas DO minute, aakhri SHOT!"], "loud college boy, shouting back, carefree")]),
    dict(kind="choice", hold=2.6, a=("REEL POORI KARO", "bas do minute"), b=("TURANT UPAR NIKLO", "maila paani = aa raha hai"),
         lines=[("narr", "", "आप क्या करते? दो मिनट और रुककर शॉट पूरा करते... या मटमैला पानी देखते ही ऊपर भागते?",
                 ["Aap kya karte?", "Do minute ruk kar SHOT poora karte...", "ya MATMAILA paani dekhte hi UPAR bhaagte?"], ASK)]),
    # 9 - reveal: the surge
    dict(kind="story", layers=[WFM, FALLS_M,
                               a("sunny", 1150, EDGE - 10, "shock", (-1, 0.1), {"pose": "clutch"}),
                               ("prop", "f-flood", 900, 900, 1.0, {"x1": 1920, "rise": (930, 770, 0.2, 2.2)}),
                               a("dost", 960, SAFE, "shock", (-1, 0.1), {"move": (-200, 0, 0, 0.6), "walk": True}),
                               RAIL,
                               a("beta", 560, SAFE, "shock", (1, 0.1), {"pose": "point", "dir": 1})],
         rain="all", amb="rain", red=True, shake=(12, None), cam=(1.0, 1.12, 0.62, 0.55), chips=[("PAANI MINUTON MEIN CHADHA!", RED, "white", 0.3)],
         fx=[("splash", 0.3), ("thunder", 0.8)],
         lines=[("dost", "Vicky", "भागो! पानी चढ़ रहा है!", ["BHAAGO! Paani CHADH raha hai!"], "loud college boy screaming, scrambling over the railing"),
                ("sunny", "Sunny", "मेरे पैर... पानी खींच रहा है! बचाओ!", ["Mere PAIR... paani KHEENCH raha hai!", "BACHAO!"], "teen boy screaming, clinging to a rock")]),
    # 10 - Vicky wants to jump in
    dict(kind="story", layers=[WFM, FALLS_M,
                               a("sunny", 1150, EDGE - 10, "pain", (-1, 0.1), {"pose": "clutch"}),
                               ("prop", "f-flood", 900, 780, 1.0, {"x1": 1920}),
                               RAIL,
                               a("dost", 700, SAFE, "angry", (1, 0.1), {"pose": "open"}),
                               a("beta", 560, SAFE, "worried", (1, 0.1), {"pose": "stop"})],
         rain="all", amb="rain", tint=GREY, cam=(1.06, 1.16, 0.5, 0.55), chips=[("SUNNY PATTHAR PE ATKA", RED, "white", 0)],
         lines=[("dost", "Vicky", "मेरी वजह से गया वो! मैं कूद के लाता हूँ!", ["MERI wajah se gaya wo!", "Main KOOD ke laata hoon!"], "loud college boy, sobbing, pulling off his shoes")]),
    dict(kind="choice", hold=2.6, a=("KOOD KE BACHAO", "dost hai, der mat karo"), b=("RASSI / DANDA FENKO", "kinaare se, koodo mat"),
         lines=[("narr", "", "आप क्या करते? तेज़ पानी में कूदकर दोस्त को लाते... या किनारे से रस्सी या डंडा फेंकते?",
                 ["Aap kya karte?", "Tez paani mein KOODKAR dost ko laate...", "ya kinaare se RASSI ya DANDA fenkte?"], ASK)]),
    # 12 - reveal: Rahul stops him, Kaka brings rope from his stall, they throw it
    dict(kind="story", layers=[WFM, FALLS_M,
                               a("sunny", 1150, EDGE - 10, "worried", (-1, 0.1), {"pose": "clutch"}),
                               ("prop", "f-flood", 900, 780, 1.0, {"x1": 1920}),
                               ("prop", "rope", 740, 672, 1.6, {"x1": 1130, "y1": 628}),
                               RAIL,
                               a("beta", 720, SAFE, "worried", (1, 0.1), {"pose": "point", "dir": 1}),
                               a("kaka", 590, SAFE + 10, "worried", (1, 0.1), {"pose": "clasp"}),
                               a("dost", 470, SAFE + 10, "sad", (1, 0.1))],
         rain="all", amb="rain", tint=GREY, cam=(1.0, 1.1, 0.55, 0.55), chips=[("KINAARE SE RASSI · KOODO MAT", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "नहीं विक्की! ये बहाव तुझे भी ले जाएगा। किनारे से रस्सी! काका, रस्सी!",
                 ["NAHI Vicky! Ye BAHAAV tujhe bhi le jaayega.", "Kinaare se RASSI! Kaka, rassi!"], "college boy, shouting, grabbing Vicky's arm"),
                ("beta", "Rahul", "सनी, रस्सी पकड़! लपेट ले, छोड़ना मत!", ["Sunny, RASSI pakad!", "LAPET le, CHHODNA mat!"], "college boy, throwing the rope, loud")]),
    # 13 - pulled to safety
    dict(kind="story", layers=[WFM, FALLS_M,
                               ("prop", "f-flood", 900, 780, 1.0, {"x1": 1920}),
                               RAIL,
                               a("sunny", 590, SAFE + 10, "relief", (1, 0.1), {"pose": "clutch", "sweat": True}),
                               a("beta", 460, SAFE, "relief", (1, 0.1), {"pose": "open"}),
                               a("dost", 330, SAFE + 10, "sad", (1, 0.1), {"tear": True}),
                               a("kaka", 720, SAFE - 10, "relief", (-1, 0.1))],
         rain="all", amb="rain", tint=GREY, cam=(1.08, 1.0, 0.3, 0.55), chips=[("SUNNY BAAHAR!", "white", "#111", 0)], fx=[("cough", 0.3)],
         lines=[("sunny", "Sunny", "मैं... मैं ठीक हूँ। एक सेकंड और होता तो...", ["Main... main THEEK hoon.", "Ek SECOND aur hota to..."], "teen boy coughing, shivering"),
                ("kaka", "Chai-wale Kaka", "भगवान का शुक्र है। अब सब ऊपर सड़क तक चलो, पानी अभी और बढ़ेगा।",
                 ["Bhagwan ka SHUKAR hai.", "Ab sab UPAR sadak tak chalo,", "paani abhi aur BADHEGA."], "old villager, relieved, urgent")]),
    # 14 - the police on the road above
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               a("police", 1250, 990, "worried", (-1, 0.1), {"pose": "open"}, s=0.5),
                               a("beta", 960, 995, "sad", (1, 0.1), {}, s=0.48),
                               a("sunny", 770, 995, "sad", (1, 0.1), {"pose": "clasp"}, s=0.46),
                               a("dost", 580, 995, "sad", (1, 0.1), {}, s=0.48)],
         tint=GREY, rain="all", amb="rain", cam=(1.0, 1.08, 0.55, 0.55), chips=[("POLICE CHOWKI · JHARNA BAND", "white", "#111", 0)],
         fx=[("siren", 0.0, -12)],
         lines=[("police", "Inspector", "बैरिकेड इसीलिए लगता है। हर मानसून यहाँ रील के चक्कर में हादसे होते हैं।",
                 ["BARRICADE isiliye lagta hai.", "Har MONSOON yahan REEL ke chakkar mein", "HAADSE hote hain."], "police inspector, firm and calm"),
                ("police", "Inspector", "और तुमने कूदा नहीं, रस्सी फेंकी, ये सबसे सही किया। मदद चाहिए तो एक सौ बारह।",
                 ["Aur tumne KOODA nahi, RASSI fenki,", "ye sabse SAHI kiya.", "Madad chahiye to 112."], "police inspector, approving")]),
    # 15 - warm close with a laugh
    dict(kind="story", layers=[("bg", "chowki-dawn"),
                               a("dost", 760, 995, "sad", (1, 0.1), {"pose": "phone"}, s=0.5),
                               a("sunny", 1040, 995, "happy", (-1, 0.1), {"pose": "open"}, s=0.48)],
         tint=GREY, cam=(1.04, 1.12, 0.47, 0.42), chips=[("REEL DELETE", "white", "#111", 0)],
         lines=[("dost", "Vicky", "ये रील डिलीट। व्यूज़ से ज़्यादा ज़रूरी तू है, भाई। सॉरी।", ["Ye REEL delete.", "VIEWS se zyada zaroori TU hai, bhai.", "SORRY."], "loud college boy, quiet for once, ashamed"),
                ("sunny", "Sunny", "ठीक है... पर मेरा फ़ोन? वो तो झरने को दान हो गया!", ["Theek hai... par mera PHONE?", "Wo to JHARNE ko daan ho gaya!"], "teen boy, laughing weakly"),
                ("dost", "Vicky", "नया मैं दिलाऊँगा। पर उसमें रील नहीं, सिर्फ़ यादें!", ["Naya MAIN dilaaunga.", "Par usmein REEL nahi, sirf YAADEIN!"], "loud college boy, laughing, hugging him")]),
    dict(kind="steps", steps_title="JHARNA / NADI: YAAD RAKHO",
         steps=["BARRICADE, BOARD KA MATLAB HAI", "GEELA PATTHAR = FISALAN", "KINAARE PE SELFIE / REEL NAHI", "PAANI MAILA YA BADHE? TURANT UPAR",
                "ANJAAN PAANI MEIN MAT UTRO", "BACHANA HAI? RASSI / DANDA FENKO", "KOODO MAT · MADAD: 112"],
         lines=[("narr", "", "बैरिकेड और चेतावनी बोर्ड यूँ ही नहीं लगते। गीले पत्थर पर काई होती है, फिसलन होती है। किनारे पर सेल्फ़ी या रील मत बनाओ। ऊपर बारिश हो तो पानी कुछ ही मिनटों में बढ़ जाता है; पानी मैला हो या चढ़ने लगे, तुरंत ऊँची जगह पर जाओ। अनजान पानी में मत उतरो। कोई बह रहा हो तो कूदो मत, किनारे से रस्सी, डंडा या दुपट्टा फेंको, और एक सौ बारह पर कॉल करो।",
                 ["BARRICADE ka matlab hai.", "GEELA patthar, FISALAN.", "Kinaare pe REEL nahi.", "Paani MAILA ya BADHE? Turant UPAR.",
                  "ANJAAN paani mein mat utro.", "Bachana hai? RASSI fenko.", "KOODO mat. Madad: 112."], None)]),
    dict(kind="outro", layers=[WF, FALLS, RAIL,
                               a("kaka", 480, SAFE + 10, "happy", (1, 0.1), {}, s=0.36),
                               a("beta", 590, SAFE, "happy", (1, 0.1), {"pose": "stop"}, s=0.36),
                               a("sunny", 690, SAFE + 10, "happy", (1, 0.1), {}, s=0.36),
                               a("dost", 770, SAFE, "happy", (1, 0.1), {"pose": "open"}, s=0.36)],
         cam=(1.04, 1.0, 0.4, 0.5), outro_title=[("AAP BARRICADE PAAR KARTE?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आप कभी रील के लिए बैरिकेड पार गए हो? कमेंट में बताओ, और ये वीडियो उस दोस्त को भेजो जो हर जगह रील बनाता है।",
                 ["Aap kabhi REEL ke liye BARRICADE paar gaye ho?", "COMMENT mein batao, aur ye video us dost ko bhejo", "jo har jagah REEL banaata hai."], None)]),
], seo=dict(
    title="Jharne Pe Reel, Barricade Ke Us Paar! Paani Achaanak Badha 😱🌊 Koodoge Ya Rassi? | Raat Ki Kahaani",
    description=("मानसून पिकनिक, झरना, और विक्की की ज़िद: 'बैरिकेड के उस पार रील वायरल पक्की!' "
                 "ऊपर पहाड़ पर काले बादल थे, और पानी मटमैला होने लगा... फिर कुछ ही मिनटों में चढ़ गया। सनी पत्थर पर अटक गया। आप क्या करते?\n\n"
                 "✅ झरने / नदी पर (मानसून सुरक्षा):\n"
                 "1. बैरिकेड और चेतावनी बोर्ड का पालन करो\n"
                 "2. गीले, काई वाले पत्थर बहुत फिसलते हैं\n"
                 "3. किनारे पर सेल्फ़ी या रील नहीं\n"
                 "4. पानी मैला हो या चढ़ने लगे: तुरंत ऊँची जगह (ऊपर बारिश से मिनटों में बाढ़ आती है)\n"
                 "5. अनजान पानी में मत उतरो\n"
                 "6. कोई बह रहा हो: कूदो मत, किनारे से रस्सी, डंडा या दुपट्टा फेंको\n"
                 "7. मदद के लिए 112\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #monsoonsafety #flashflood #2danimation"),
    tags=["waterfall flash flood", "jharne pe reel", "monsoon picnic safety", "selfie at waterfall danger", "raat ki kahani",
          "hindi animated story", "throw rope dont jump", "flash flood warning signs", "suspense story hindi", "moral story hindi"]))
