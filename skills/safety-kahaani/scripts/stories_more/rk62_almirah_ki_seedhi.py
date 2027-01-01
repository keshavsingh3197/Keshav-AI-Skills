"""RK-62  the remote on the TV, the laddoos on the almirah: furniture tip-over (storyboard: storyboards/rk62_almirah_ki_seedhi.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Advice: anchor tall furniture and TVs (NDMA home-safety / child-injury prevention guidance), keep tempting things low,
# heavy things in the bottom drawers; after a crush injury lift the weight off carefully, do not drag the child, keep them
# still if neck/back pain, drowsiness or vomiting -> 108 / hospital.
AL = dict(view="side", dir=1, top="dabba")   # almirah seen from the side, front to the right
BEDROOM = ("bg", "f-bedroom")
SUN = (255, 220, 160, 0.06)

STORY = dict(slug="rk62_almirah_ki_seedhi",
             thumb=dict(scene=7, face=("beti", "shock", 1600, 560, 1.0),
                        text=[("ALMIRAH GIR GAYI!", "white", 120), ("BACHCHI NEECHE?", RED, 140)]),
             scenes=[
    # 1 - hook: the remote is on top of the TV, and Gudiya is pulling herself up on the stand
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "f-tvstand", 1050, 905, 0.8, {"tip": (0.0, 0.12, 2.0, 4.5), "dir": 1}),
                               ("actor", "beti", 1330, 905 - 905 * 0.44, 0.44, "happy", (-1, -0.3), {"pose": "open"})],
         cam=(1.0, 1.1, 0.6, 0.55), chips=[("RAVIVAAR · SHAAM 6:10", "white", "#111", 0)],
         title=[("REMOTE UPAR HAI...", "white", 110), ("CHADH JAAOON?", YEL, 110)],
         lines=[("beti", "Gudiya", "पापा ने रिमोट फिर टीवी के ऊपर छुपा दिया! कोई बात नहीं... मैं चढ़ जाती हूँ।",
                 ["Papa ne REMOTE phir TV ke upar chhupa diya!", "Koi baat nahi... main CHADH jaati hoon."], "little girl, mischievous, whispering to herself"),
                ("beti", "Gudiya", "बस थोड़ा सा... ये हिल क्यों रहा है?", ["Bas thoda sa...", "ye HIL kyun raha hai?"], "little girl straining, then puzzled")]),
    # 2 - the TV tips; Rahul catches it
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "f-tvstand", 1050, 905, 0.8, {"tip": (0.12, 0.3, 0.0, 0.5), "tvtip": (0.0, 0.25, 0.0, 0.5), "dir": 1}),
                               ("actor", "beti", 1500, 905 - 905 * 0.44, 0.44, "shock", (-1, -0.2), {"move": (120, 0, 0, 0.5), "walk": True}),
                               ("actor", "beta", 1260, 905 - 905 * 0.6, 0.6, "shock", (-1, -0.1), {"pose": "stop"})],
         shake=(10, 1.2), red=True, cam=(1.05, 1.18, 0.62, 0.45), chips=[("TV GIR RAHA THA!", RED, "white", 0.2)],
         fx=[("thud", 0.4)],
         lines=[("beta", "Rahul", "गुड़िया, छोड़ो! पूरा टीवी तेरे ऊपर आ जाता!", ["Gudiya, CHHODO!", "Poora TV tere UPAR aa jaata!"], "college boy shouting, catching the TV"),
                ("beti", "Gudiya", "मैं तो बस रिमोट... भैया, सॉरी!", ["Main to bas REMOTE...", "Bhaiya, SORRY!"], "little girl, frightened, close to tears")]),
    # 3 - light beat: who hid the remote up there?
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "f-tvstand", 1150, 905, 0.8, {}),
                               ("actor", "papa", 520, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "mummy", 780, 905 - 905 * 0.6, 0.6, "angry", (-1, 0.1), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1500, 905 - 905 * 0.6, 0.6, "happy", (-1, 0.1)),
                               ("actor", "beti", 1680, 905 - 905 * 0.44, 0.44, "sad", (-1, 0.1))],
         cam=(1.0, 1.06, 0.35, 0.5), chips=[("REMOTE KAHAN RAKHA THA?", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "रिमोट टीवी के ऊपर किसने रखा था?", ["REMOTE TV ke upar", "kisne rakha tha?"], "mother, stern, looking around"),
                ("papa", "Papa", "मैंने... ताकि बच्चे कम टीवी देखें।", ["MAINE...", "taaki bachche KAM TV dekhein."], "father, sheepish, mumbling"),
                ("mummy", "Mummy", "बच्चे कम देखें, और टीवी बच्चों पे गिर जाए? वाह जी!", ["Bachche kam dekhein,", "aur TV bachchon pe GIR jaaye? WAAH ji!"], "mother, sarcastic, half laughing")]),
    # 4 - the warning, and the shrug
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("prop", "f-tvstand", 1150, 905, 0.8, {}),
                               ("actor", "beta", 900, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "papa", 1500, 905 - 905 * 0.6, 0.6, "happy", (-1, 0.1), {"pose": "open"})],
         cam=(1.08, 1.0, 0.6, 0.45), chips=[("TV + ALMIRAH: DEEWAR SE BAANDHO?", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "पापा, टीवी और बेडरूम की अलमारी, दोनों को दीवार से बाँधना चाहिए। स्कूल में बताया था।",
                 ["Papa, TV aur bedroom ki ALMIRAH,", "dono ko DEEWAR se baandhna chahiye.", "SCHOOL mein bataya tha."], "college boy, serious"),
                ("papa", "Papa", "हाँ हाँ, अगले संडे करेंगे। अलमारी तो पचास किलो की है, वो कहाँ गिरेगी!",
                 ["Haan haan, agle SUNDAY karenge.", "Almirah to PACHAAS kilo ki hai,", "wo kahaan GIREGI!"], "father, relaxed, waving it off")]),
    dict(kind="choice", hold=2.8, a=("AGLE SUNDAY", "abhi to sab theek hai"), b=("AAJ HI BAANDHO", "TV aur almirah, deewar se"),
         lines=[("narr", "", "आप क्या करते? अगले संडे तक टालते... या आज ही टीवी और अलमारी को दीवार से बाँधते?",
                 ["Aap kya karte?", "Agle SUNDAY tak taalte...", "ya AAJ hi TV aur almirah ko deewar se baandhte?"], ASK)]),
    # 6 - reveal of "next Sunday": the very next afternoon, laddoos go on top of the almirah
    dict(kind="story", layers=[BEDROOM,
                               ("prop", "f-almirah", 300, 870, 0.75, {"top": "dabba"}),
                               ("actor", "mummy", 620, 900 - 905 * 0.6, 0.6, "happy", (-1, -0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beti", 1180, 920 - 905 * 0.44, 0.44, "happy", (-1, -0.1), {"pose": "cheeks"})],
         tint=SUN, cam=(1.0, 1.08, 0.4, 0.4), chips=[("AGLE DIN · DOPAHAR 3:10", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "दिवाली के लड्डू अलमारी के ऊपर। यहाँ तक गुड़िया का हाथ नहीं पहुँचेगा।",
                 ["Diwali ke LADDOO almirah ke upar.", "Yahan tak Gudiya ka HAATH nahi pahunchega."], "mother, pleased with herself"),
                ("beti", "Gudiya", "हाथ नहीं... पर दराज़ तो सीढ़ी जैसी हैं!", ["Haath nahi...", "par DARAAZ to SEEDHI jaisi hain!"], "little girl whispering, giggling, plotting")]),
    # 7 - the climb: drawers pulled out as steps, the almirah leans
    dict(kind="story", layers=[BEDROOM,
                               ("prop", "f-almirah", 640, 870, 0.75, dict(AL, drawers=1.0, tip=(0.0, 0.05, 2.5, 4.0))),
                               ("actor", "beti", 800, 870 - 115 - 905 * 0.42, 0.42, "happy", (-1, -0.4), {"pose": "open"})],
         tint=SUN, cam=(1.0, 1.15, 0.4, 0.4), angle="low", chips=[("DARAAZ = SEEDHI?", RED, "white", 0.5)],
         lines=[("beti", "Gudiya", "एक दराज़... दो... बस एक और, फिर लड्डू मेरे!", ["Ek daraaz... DO...", "bas ek aur, phir LADDOO mere!"], "little girl, excited, climbing"),
                ("beti", "Gudiya", "अरे... अलमारी आगे क्यों झुक रही है?", ["Arre...", "almirah AAGE kyun jhuk rahi hai?"], "little girl, sudden fear")]),
    # 8 - it comes down
    dict(kind="story", layers=[BEDROOM,
                               ("actor", "beti", 1600, 770, 0.42, "shock", (-1, 0.2), {"rot": -90}),
                               ("prop", "f-almirah", 520, 870, 0.75, dict(AL, tip=(0.15, 1.0, 0.0, 0.7)))],
         tint=SUN, shake=(16, 1.4), red=True, cut=True, cam=(1.12, 1.0, 0.5, 0.6), chips=[("DHADAAM!", RED, "white", 0.6)],
         fx=[("crash", 0.6), ("thud", 0.7)],
         lines=[("beti", "Gudiya", "मम्मीईई!", ["MUMMYYY!"], "little girl screaming"),
                ("beta", "Rahul", "गुड़िया!", ["GUDIYA!"], "college boy shouting from the next room")]),
    # 9 - pinned: Rahul wants to pull her out
    dict(kind="story", layers=[BEDROOM,
                               ("actor", "beti", 1600, 770, 0.42, "pain", (-1, 0.2), {"rot": -90, "tear": True}),
                               ("prop", "f-almirah", 520, 870, 0.75, dict(AL, tip=1.0)),
                               ("actor", "beta", 1790, 900 - 905 * 0.6, 0.6, "shock", (-1, 0.3), {"pose": "point", "dir": -1})],
         tint=SUN, red=True, cam=(1.0, 1.1, 0.62, 0.6), chips=[("PAIR ALMIRAH KE NEECHE", RED, "white", 0)],
         lines=[("beti", "Gudiya", "भैया... मेरा पैर! बहुत दर्द हो रहा है!", ["Bhaiya... mera PAIR!", "Bahut DARD ho raha hai!"], "little girl crying in pain"),
                ("beta", "Rahul", "रुक, मैं तुझे खींच के निकालता हूँ!", ["Ruk, main tujhe KHEENCH ke nikaalta hoon!"], "college boy, panicking, grabbing her arms")]),
    dict(kind="choice", hold=2.6, a=("KHEENCH KE NIKAALO", "haath pakdo, jaldi baahar"), b=("ALMIRAH DHYAN SE UTHAO", "do log, bachchi ko hilao mat"),
         lines=[("narr", "", "आप क्या करते? बच्ची को खींचकर निकालते... या पहले अलमारी को ध्यान से उठाते?",
                 ["Aap kya karte?", "Bachchi ko KHEENCH kar nikaalte...", "ya pehle ALMIRAH dhyan se uthaate?"], ASK)]),
    # 11 - reveal: Papa stops the pull; two lift together, Mummy keeps her still
    dict(kind="story", layers=[BEDROOM,
                               ("actor", "beti", 1600, 770, 0.42, "pain", (-1, 0.2), {"rot": -90}),
                               ("prop", "f-almirah", 520, 870, 0.75, dict(AL, tip=(1.0, 0.86, 1.5, 4.0))),
                               ("actor", "papa", 1000, 900 - 905 * 0.6, 0.6, "worried", (1, 0.3), {"pose": "stop"}),
                               ("actor", "beta", 1250, 900 - 905 * 0.6, 0.6, "worried", (1, 0.3), {"pose": "stop"}),
                               ("actor", "mummy", 1850, 940 - 905 * 0.5, 0.5, "worried", (-1, 0.4), {"pose": "clasp"})],
         tint=SUN, cam=(1.0, 1.08, 0.55, 0.6), chips=[("KHEENCHO MAT · DHYAN SE UTHAO", YEL, "#111", 0)],
         lines=[("papa", "Papa", "रुको! खींचोगे तो पैर मुड़ जाएगा, चोट और बढ़ेगी। पहले अलमारी उठाओ, हम दोनों मिलके।",
                 ["RUKO! Kheenchoge to pair MUD jaayega,", "chot aur BADHEGI.", "Pehle ALMIRAH uthao, hum DONO milke."], "father, urgent but steady"),
                ("mummy", "Mummy", "गुड़िया, हिलना मत बेटा, मैं यहीं हूँ।", ["Gudiya, HILNA mat beta,", "main YAHIN hoon."], "mother, trembling, soothing")]),
    # 12 - the quiet danger: neck pain, sleepy, sick; Mummy's home remedy
    dict(kind="story", layers=[BEDROOM,
                               ("prop", "f-almirah", 250, 870, 0.75, dict(AL, tip=1.0)),
                               ("actor", "beti", 1600, 770, 0.42, "sad", (-1, 0.4), {"rot": -90}),
                               ("actor", "mummy", 1850, 940 - 905 * 0.5, 0.5, "worried", (-1, 0.4), {"pose": "clasp"}),
                               ("actor", "beta", 930, 900 - 905 * 0.6, 0.6, "worried", (1, 0.3))],
         tint=SUN, cam=(1.08, 1.16, 0.72, 0.6), chips=[("GARDAN DARD · NEEND · ULTI JAISA", RED, "white", 0)],
         lines=[("beti", "Gudiya", "मम्मी... गर्दन में दर्द है... और बहुत नींद आ रही है... उल्टी जैसा लग रहा है।",
                 ["Mummy... GARDAN mein dard hai...", "aur bahut NEEND aa rahi hai...", "ULTI jaisa lag raha hai."], "little girl, weak, drowsy voice"),
                ("mummy", "Mummy", "सिर फ़र्श पे लगा था। हल्दी वाला दूध पिलाके सुला देती हूँ, आराम से ठीक हो जाएगी।",
                 ["SIR farsh pe laga tha.", "HALDI wala doodh pilaake SULA deti hoon,", "aaraam se theek ho jaayegi."], "mother, worried, trying to stay calm")]),
    dict(kind="choice", hold=2.6, a=("DOODH PILA KE SULA DO", "aaraam se theek ho jaayegi"), b=("MAT HILAO · 108", "gardan dard, neend, ulti"),
         lines=[("narr", "", "आप क्या करते? हल्दी दूध पिलाकर सुलाते... या उसे बिना हिलाए एक सौ आठ बुलाते?",
                 ["Aap kya karte?", "HALDI doodh pilaakar sulaate...", "ya bina HILAAYE, 108 bulaate?"], ASK)]),
    # 14 - reveal: Rahul stops the sleep, Papa calls 108
    dict(kind="story", layers=[BEDROOM,
                               ("prop", "f-almirah", 250, 870, 0.75, dict(AL, tip=1.0)),
                               ("actor", "beti", 1600, 770, 0.42, "sad", (-1, 0.4), {"rot": -90}),
                               ("actor", "beta", 930, 900 - 905 * 0.6, 0.6, "worried", (1, 0.3), {"pose": "stop"}),
                               ("actor", "papa", 1850, 900 - 905 * 0.6, 0.6, "worried", (-1, 0.1), {"pose": "phone"})],
         tint=SUN, cam=(1.0, 1.08, 0.62, 0.55), chips=[("108 · BACHCHI KO MAT HILAO", YEL, "#111", 0)], fx=[("phone_ring", 0.0, -10)],
         lines=[("beta", "Rahul", "नहीं मम्मी! सिर की चोट के बाद नींद और उल्टी, ये ख़तरे का निशान है। और गर्दन दुखे तो बिल्कुल मत हिलाओ।",
                 ["Nahi Mummy! SIR ki chot ke baad", "NEEND aur ULTI, ye khatre ka nishaan hai.", "Gardan dukhe to bilkul mat HILAO."], "college boy, firm, scared"),
                ("papa", "Papa", "हैलो, एक सौ आठ? मेरी बेटी पे अलमारी गिरी है। गर्दन में दर्द है, उल्टी जैसा... जल्दी आइए!",
                 ["Hello, 108? Meri beti pe ALMIRAH giri hai.", "GARDAN mein dard, ulti jaisa...", "JALDI aaiye!"], "father on the phone, voice breaking")]),
    # 15 - hospital: the doctor confirms
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 390, 0.44, "sad", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1180, 905 - 905 * 0.6, 0.6, "relief", (1, 0.1), {"pose": "open"}),
                               ("actor", "papa", 700, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "mummy", 460, 905 - 905 * 0.6, 0.6, "worried", (1, 0.1))],
         cam=(1.0, 1.06, 0.55, 0.45), chips=[("ZILA ASPATAAL · RAAT 8:00", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "अच्छा किया जो खींचा नहीं, सुलाया नहीं, और सीधे लाए। स्कैन ठीक है, पैर में मोच है, पर आज रात यहीं निगरानी में रहेगी।",
                 ["Achha kiya jo KHEENCHA nahi, SULAAYA nahi,", "aur seedhe laaye. SCAN theek hai,", "par aaj raat yahin NIGRAANI mein rahegi."], "woman doctor, calm and kind"),
                ("doctor", "Doctor", "और घर जाके हर लंबी अलमारी, टीवी, किताबों की रैक दीवार से बाँधिए। बच्चे दराज़ को सीढ़ी समझते हैं।",
                 ["Aur ghar jaake har lambi ALMIRAH, TV,", "kitaabon ki rack DEEWAR se baandhiye.", "Bachche DARAAZ ko seedhi samajhte hain."], "woman doctor, serious, clear")]),
    # 16 - warm close with a laugh
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "beti", 1500, 390, 0.44, "happy", (-1, 0.1), {"sit": True}),
                               ("actor", "papa", 1220, 905 - 905 * 0.6, 0.6, "sad", (1, 0.1), {"pose": "clasp"})],
         cam=(1.1, 1.22, 0.7, 0.4), chips=[("SAB THEEK HAI", "white", "#111", 0)],
         lines=[("papa", "Papa", "गलती मेरी थी, बेटा। 'अगले संडे, अगले संडे' करता रहा।", ["Galti MERI thi, beta.", "'Agle SUNDAY, agle Sunday' karta raha."], "father, guilty, soft"),
                ("beti", "Gudiya", "पापा, अब लड्डू नीचे रखना... और मुझे देना भी!", ["Papa, ab LADDOO neeche rakhna...", "aur mujhe DENA bhi!"], "little girl, cheeky, weak smile"),
                ("papa", "Papa", "हा हा, पक्का! डिब्बा भर के!", ["Ha ha, PAKKA!", "DIBBA bhar ke!"], "father laughing through tears")]),
    # 17 - home: anchored for real
    dict(kind="story", layers=[BEDROOM,
                               ("prop", "f-almirah", 300, 870, 0.75, {"strap": True}),
                               ("prop", "f-tvstand", 1150, 905, 0.6, {"strap": True, "remote": False}),
                               ("actor", "papa", 680, 900 - 905 * 0.6, 0.6, "happy", (-1, 0.1), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1520, 900 - 905 * 0.6, 0.6, "happy", (-1, 0.1), {"pose": "gesture"}),
                               ("actor", "beti", 900, 920 - 905 * 0.42, 0.42, "happy", (-1, 0.1))],
         tint=SUN, cam=(1.06, 1.0, 0.45, 0.45), chips=[("L-BRACKET + STRAP · DEEWAR SE BANDHI", YEL, "#111", 0)],
         lines=[("papa", "Papa", "इसी संडे नहीं, आज ही। अलमारी के ऊपर एल-ब्रैकेट, टीवी के पीछे पट्टा।",
                 ["Is Sunday NAHI, AAJ hi.", "Almirah ke upar L-BRACKET,", "TV ke peeche PATTA."], "father, determined"),
                ("beta", "Rahul", "और भारी बर्तन नीचे वाली दराज़ में, ऊपर कोई लालच वाली चीज़ नहीं।",
                 ["Aur BHAARI bartan neeche wali daraaz mein,", "upar koi LAALACH wali cheez nahi."], "college boy, pleased")]),
    dict(kind="steps", steps_title="ALMIRAH / TV: YAAD RAKHO",
         steps=["ALMIRAH, TV DEEWAR SE BAANDHO", "UPAR REMOTE, MITHAI, KHILONA NAHI", "BHAARI SAAMAN NEECHE KE DRAWER MEIN",
                "DARAAZ SEEDHI NAHI · SAMJHAO", "GIRE TO: DHYAN SE UTHAO, KHEENCHO MAT", "GARDAN / PEETH DARD? MAT HILAO",
                "NEEND, ULTI, BEHOSHI? 108 · ASPATAAL"],
         lines=[("narr", "", "लंबी अलमारी, टीवी और रैक को दीवार से बाँधो। ऊपर रिमोट, मिठाई या खिलौने मत रखो। भारी सामान नीचे वाली दराज़ में। बच्चों को बताओ, दराज़ सीढ़ी नहीं है। कुछ गिर जाए तो बच्चे को खींचो मत, पहले चीज़ को ध्यान से उठाओ। गर्दन या पीठ में दर्द हो तो बिल्कुल मत हिलाओ। नींद, उल्टी या बेहोशी हो तो तुरंत एक सौ आठ और अस्पताल।",
                 ["ALMIRAH, TV deewar se BAANDHO.", "UPAR remote, mithai NAHI.", "BHAARI saaman NEECHE.", "DARAAZ seedhi nahi.",
                  "Gire to KHEENCHO mat, dhyan se UTHAO.", "Gardan dard? Mat HILAO.", "Neend, ulti? 108, ASPATAAL."], None)]),
    dict(kind="outro", layers=[BEDROOM,
                               ("prop", "f-almirah", 300, 870, 0.75, {"strap": True}),
                               ("actor", "papa", 700, 905 - 905 * 0.5, 0.5, "happy", (1, 0.1), {"pose": "open"}),
                               ("actor", "mummy", 920, 905 - 905 * 0.5, 0.5, "happy", (1, 0.1)),
                               ("actor", "beti", 1120, 915 - 905 * 0.38, 0.38, "happy", (1, 0.1)),
                               ("actor", "beta", 1320, 905 - 905 * 0.5, 0.5, "happy", (-1, 0.1), {"pose": "stop"})],
         tint=SUN, cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("AAPKI ALMIRAH BANDHI HAI?", "white", 96), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर की अलमारी और टीवी दीवार से बँधे हैं? कमेंट में बताओ, और ये वीडियो हर उस घर को भेजो जहाँ छोटे बच्चे हैं।",
                 ["Aapke ghar ki ALMIRAH aur TV deewar se bandhe hain?", "COMMENT mein batao, aur ye video har us ghar ko bhejo", "jahaan CHHOTE bachche hain."], None)]),
], seo=dict(
    title="Laddoo Almirah Ke Upar, Gudiya Daraaz Pe! Almirah Gir Gayi 😱🗄️ Kheench Ke Nikaloge? | Raat Ki Kahaani",
    description=("रविवार की शाम गुड़िया टीवी के ऊपर रखे रिमोट के लिए स्टैंड पर लटकी, और टीवी हिल गया। पापा बोले 'अगले संडे बाँधेंगे'... "
                 "अगले ही दिन लड्डू अलमारी के ऊपर थे, और गुड़िया ने दराज़ों को सीढ़ी बना लिया। अलमारी गिर गई! आप क्या करते?\n\n"
                 "✅ अलमारी / टीवी से बचाव:\n"
                 "1. लंबी अलमारी, टीवी, किताबों की रैक दीवार से बाँधो (एल-ब्रैकेट, पट्टा)\n"
                 "2. ऊपर रिमोट, मिठाई, खिलौने मत रखो; बच्चे चढ़कर लेने जाते हैं\n"
                 "3. भारी सामान नीचे वाली दराज़ में\n"
                 "4. बच्चों को समझाओ: दराज़ सीढ़ी नहीं है\n"
                 "5. कुछ गिर जाए: बच्चे को खींचो मत, चीज़ को ध्यान से (दो लोग) उठाओ\n"
                 "6. गर्दन या पीठ में दर्द: बच्चे को बिल्कुल मत हिलाओ\n"
                 "7. नींद, उल्टी, बेहोशी, सिर की चोट: तुरंत 108 और अस्पताल\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childsafety #furnituretipover #2danimation"),
    tags=["furniture tip over", "almirah gir gayi", "tv tip over child", "anchor furniture to wall", "raat ki kahani",
          "hindi animated story", "child safety at home", "head injury signs", "suspense story hindi", "moral story hindi"]))
