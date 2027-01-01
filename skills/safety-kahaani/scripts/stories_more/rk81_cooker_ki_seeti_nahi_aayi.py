"""RK-81  the pressure cooker that never whistles: vent blocked with dal, and a friend who wants to force the lid (storyboard: storyboards/rk81_cooker_ki_seeti_nahi_aayi.md)

Advice (BIS / manufacturers' manuals, first aid): clean the vent pipe and check the safety valve every time; replace a worn
gasket or valve with genuine ISI-marked parts; never overfill (about half for dal, two-thirds for others); never force the
lid: turn off the gas and let the pressure drop fully (or as the manual says); use ISI-marked cookers; a steam burn:
cool running water for about 20 minutes, no ice, ghee or toothpaste."""
import stories as S
from stories import YEL, RED, ASK

NOON = (255, 230, 180, 0.05)


def rasoi(*actors, cooker=None, night=False):
    """The kitchen with the cooker on the right-hand burner."""
    lay = [("bg", "kitchen-night" if night else "kitchen")] + list(actors)
    if cooker is not None:
        lay.append(("prop", "i-cooker", 1520, 522, 0.72, cooker))
    return lay


def close_cooker(**opts):
    return [("bg", "kitchen:blur"), ("prop", "i-cooker", 1060, 900, 2.0, opts)]


STORY = dict(slug="rk81_cooker_ki_seeti_nahi_aayi", thumb=dict(scene=2, face=("aurat", "shock", 1660, 600, 1.0),
                                                               text=[("SEETI NAHI AAYI!", "white", 120), ("DHAKKAN KHOLOGE?", RED, 130)]),
             scenes=[
    # 1 - hook: twenty minutes and not one whistle
    dict(kind="story", layers=rasoi(("actor", "aurat", 1180, 600, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "mummy", 880, 610, 0.62, "worried", (1, 0.2), {"pose": "clasp"}),
                                    cooker={"blocked": True, "hiss": 0.25}),
         tint=NOON, cam=(1.0, 1.1, 0.6, 0.45), chips=[("DOPAHAR 1:20 · MEHMAAN AANE WALE HAIN", "white", "#111", 0)],
         title=[("DOPAHAR 1:20", "white", 110), ("SEETI KYUN NAHI AAYI?", YEL, 100)],
         lines=[("aurat", "Neelam Aunty", "बीस मिनट हो गए, तेरे कूकर ने एक भी सीटी नहीं दी! ख़राब है क्या?", ["BEES minute ho gaye,", "tere cooker ne ek bhi SEETI nahi di!", "KHARAAB hai kya?"], "mother's friend, chatty, impatient"),
                ("mummy", "Mummy", "आज मेहमानों के लिए दाल ज़्यादा डाल दी थी, ऊपर तक भर गया था...", ["Aaj mehmaanon ke liye DAAL zyada daal di thi,", "UPAR tak bhar gaya tha..."], "mother, worried, guilty")]),
    # 2 - close-up: the clue Rahul sees
    dict(kind="story", layers=close_cooker(blocked=True, hiss=0.6, isi=True),
         tint=NOON, cam=(1.0, 1.12, 0.5, 0.4), chips=[("SEETI KI NALI DAAL SE BAND", RED, "white", 0.3)],
         lines=[("beta", "Rahul", "मम्मी, सीटी के पास दाल सूखकर जमी है, और किनारे से भाप सिसक रही है।", ["Mummy, SEETI ke paas daal sookhkar jami hai,", "aur KINAARE se bhaap sisak rahi hai."], "college boy, leaning in, noticing, uneasy"),
                ("beta", "Rahul", "भाप बाहर निकलने का रास्ता ही बंद है। अंदर पूरा दबाव भरा है।", ["Bhaap nikalne ka RAASTA hi band hai.", "ANDAR poora dabaav bhara hai."], "college boy, serious")]),
    # 3 - Neelam's plan
    dict(kind="story", layers=rasoi(("actor", "aurat", 1100, 600, 0.6, "happy", (1, 0.2), {"pose": "gesture", "move": (120, 0, 0.2, 0.8), "walk": True}),
                                    ("actor", "beta", 640, 620, 0.6, "worried", (1, 0.2), {"pose": "stop"}),
                                    cooker={"blocked": True, "hiss": 0.4}),
         tint=NOON, cam=(1.08, 1.0, 0.6, 0.5), angle="low",
         lines=[("aurat", "Neelam Aunty", "अरे, इसमें क्या है! मैं वज़न उठाकर ढक्कन घुमा देती हूँ, रोज़ करती हूँ।", ["Arre, ismein KYA hai!", "Main WAZAN uthakar dhakkan GHUMA deti hoon,", "ROZ karti hoon."], "mother's friend, confident, already reaching"),
                ("mummy", "Mummy", "पक्का? मेहमान आने वाले हैं...", ["PAKKA? Mehmaan aane wale hain..."], "mother, tempted, hesitant")]),
    dict(kind="choice", hold=2.8, a=("DHAKKAN KHOL DO", "weight utha ke, ghuma do"), b=("GAS BAND, RUKO", "pressure khud utarne do"),
         lines=[("narr", "", "आप क्या करते? जल्दी में ढक्कन खोल देते... या गैस बंद करके दबाव ख़ुद उतरने देते?",
                 ["Aap kya karte? Jaldi mein DHAKKAN khol dete...", "ya GAS band karke dabaav KHUD utarne dete?"], ASK)]),
    # 5 - reveal: what forcing it would have done
    dict(kind="story", layers=close_cooker(open_lid=True, whistle=True, hiss=1.0, isi=True),
         tint=(90, 0, 0, 0.25), red=True, shake=(10, 1.2), cam=(1.0, 1.15, 0.5, 0.35), chips=[("ZABARDASTI = UBALTI DAAL CHEHRE PE", RED, "white", 0.2)],
         fx=[("thud", 0.2)],
         lines=[("beta", "Rahul", "रुको आंटी! दबाव में ढक्कन ज़बरदस्ती खुला, तो उबलती दाल और भाप सीधे चेहरे पर!", ["RUKO Aunty! Dabaav mein dhakkan ZABARDASTI khula,", "to UBALTI daal aur bhaap", "seedhe CHEHRE pe!"], "college boy shouting, grabbing her wrist")]),
    # 6 - gas off; light beat with Gudiya
    dict(kind="story", layers=rasoi(("actor", "mummy", 1180, 610, 0.62, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "beti", 860, 700, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "aurat", 600, 600, 0.6, "sad", (1, 0.2), {"pose": "clasp"}),
                                    cooker={"blocked": True, "hiss": 0.3}),
         tint=NOON, cam=(1.0, 1.08, 0.5, 0.5), chips=[("GAS BAND · AB CHHOONA NAHI", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "गैस बंद। अब इसे कोई हाथ नहीं लगाएगा, जब तक भाप की आवाज़ पूरी बंद न हो।", ["GAS band. Ab ise koi HAATH nahi lagayega,", "jab tak bhaap ki AWAAZ poori band na ho."], "mother, firm now"),
                ("aurat", "Neelam Aunty", "उफ़, कितना टाइम लगेगा?", ["Uff, kitna TIME lagega?"], "mother's friend, sulking"),
                ("beti", "Gudiya", "आंटी, कूकर को भी ग़ुस्सा आया है। उसे शांत होने दो!", ["Aunty, COOKER ko bhi GUSSA aaya hai.", "Use SHAANT hone do!"], "little girl, wise and cheeky; the women laugh")]),
    # 7 - escalation: the safety valve blows
    dict(kind="story", layers=rasoi(("actor", "aurat", 1260, 600, 0.6, "pain", (-1, 0.2), {"pose": "clutch", "move": (-80, 0, 0, 0.3)}),
                                    ("actor", "beta", 760, 620, 0.6, "shock", (1, 0.2), {"pose": "stop"}),
                                    cooker={"blocked": True, "hiss": 0.6, "valve_blow": True}),
         tint=NOON, red=True, shake=(8, 1.0), cam=(1.0, 1.12, 0.7, 0.45), chips=[("SAFETY VALVE NE DABAAV NIKAALA", RED, "white", 0.2)], fx=[("thud", 0.1)],
         lines=[("aurat", "Neelam Aunty", "उई माँ! भाप! मेरा हाथ!", ["UI MAA! BHAAP!", "Mera HAATH!"], "mother's friend, crying out, pulling her hand back"),
                ("beta", "Rahul", "सीटी जाम थी, तो ये लाल सेफ़्टी वाल्व खुल गया। इसी ने कूकर फटने से बचाया। चलिए, हाथ पानी के नीचे!", ["Seeti JAAM thi, to ye laal SAFETY VALVE khul gaya.", "Isi ne cooker PHATNE se bachaya.", "Chaliye, haath PAANI ke neeche!"], "college boy, fast, steering her to the sink")]),
    # 8 - the sink: twenty minutes (light beat)
    dict(kind="story", layers=[("bg", "kitchen:blur"),
                               ("actor", "aurat", 960, 560, 0.9, "pain", (1, 0.4), {"pose": "point", "dir": 1}),
                               ("prop", "i-sink", 1200, 860, 1.3, {"on": True, "counter": True})],
         tint=NOON, cam=(1.0, 1.08, 0.5, 0.5), chips=[("20 MINUTE · BEHTA THANDA PAANI", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "बीस मिनट बहता ठंडा पानी। बर्फ़ नहीं, घी नहीं, टूथपेस्ट नहीं। छाले बनें, तो डॉक्टर।", ["BEES minute behta THANDA paani.", "BARF nahi, GHEE nahi, toothpaste nahi.", "CHHAALE banein, to DOCTOR."], "college boy, calm, clear"),
                ("aurat", "Neelam Aunty", "बीस मिनट? मेरा सीरियल निकल जाएगा!", ["BEES minute?", "Mera SERIAL nikal jaayega!"], "mother's friend, dramatic, comic"),
                ("beti", "Gudiya", "सीरियल का भी रिपीट आता है, आंटी। हाथ का नहीं!", ["Serial ka bhi REPEAT aata hai, Aunty.", "HAATH ka nahi!"], "little girl, cheeky")]),
    # 9 - later: the lid turns easily; the worn gasket
    dict(kind="story", layers=rasoi(("actor", "mummy", 1180, 610, 0.62, "relief", (1, 0.2), {"pose": "open"}),
                                    ("actor", "beta", 900, 620, 0.6, "worried", (1, 0.2), {"pose": "point", "dir": 1}),
                                    cooker={"open_lid": True, "blocked": True}),
         tint=NOON, cam=(1.06, 1.0, 0.65, 0.45), chips=[("40 MINUTE BAAD · BHAAP POORI GAYI", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "देखो, भाप पूरी गई तो ढक्कन ख़ुद आराम से घूम गया।", ["Dekho, bhaap POORI gayi", "to dhakkan khud AARAAM se ghoom gaya."], "mother, relieved, surprised"),
                ("beta", "Rahul", "पर ये रबर देखो, फटा हुआ, ढीला। और सीटी की नली अंदर तक जाम।", ["Par ye RUBBER dekho, phata hua, dheela.", "Aur seeti ki NALI andar tak jaam."], "college boy, holding up the gasket")]),
    # 10 - the second temptation
    dict(kind="story", layers=rasoi(("actor", "mummy", 700, 610, 0.62, "worried", (1, 0.2), {"pose": "gesture"}),
                                    ("actor", "beta", 1000, 620, 0.6, "worried", (-1, 0.2)),
                                    cooker={"open_lid": True}),
         tint=NOON, cam=(1.0, 1.08, 0.4, 0.5),
         lines=[("mummy", "Mummy", "धोकर फिर लगा देती हूँ। शाम को फिर बनाना है, नया रबर कहाँ से लाऊँ अभी?", ["DHOKAR phir laga deti hoon.", "Shaam ko phir banana hai,", "NAYA rubber kahaan se laaun abhi?"], "mother, practical, tired")]),
    dict(kind="choice", hold=2.6, a=("PURANA RUBBER CHALAO", "dho ke phir laga do"), b=("NAYA ISI PART LAO", "rubber, valve badlo"),
         lines=[("narr", "", "आप क्या करते? फटा रबर धोकर फिर चलाते... या नया, असली आईएसआई वाला पार्ट लाते?",
                 ["Aap kya karte? Phata RUBBER dhokar phir chalaate...", "ya NAYA, asli ISI wala part laate?"], ASK)]),
    # 12 - reveal: a worn gasket leaks all round the rim
    dict(kind="story", layers=close_cooker(hiss=1.0, isi=True),
         tint=(90, 0, 0, 0.22), red=True, cam=(1.12, 1.0, 0.5, 0.4), chips=[("DHEELA RUBBER = KINAARE SE BHAAP", RED, "white", 0.2)],
         lines=[("beta", "Rahul", "ढीले रबर से भाप किनारे से फूटती है: दाल कच्ची, ढक्कन के पास हाथ गया तो जलेगा।", ["DHEELE rubber se bhaap KINAARE se phootti hai:", "daal KACHCHI,", "dhakkan ke paas haath gaya to JALEGA."], "college boy, explaining, firm"),
                ("beta", "Rahul", "रबर और वाल्व सस्ते हैं, जलना महँगा।", ["Rubber aur valve SASTE hain,", "JALNA mehenga."], "college boy, a small smile")]),
    # 13 - evening: Papa brings genuine parts; the routine
    dict(kind="story", layers=rasoi(("actor", "papa", 640, 610, 0.62, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 900, 610, 0.62, "happy", (1, 0.2)),
                                    ("actor", "beta", 1160, 620, 0.6, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                    cooker={"open_lid": True, "isi": True}, night=True),
         tint=(10, 20, 60, 0.15), cam=(1.0, 1.08, 0.55, 0.5), chips=[("SHAAM 7 BAJE · NAYA RUBBER, NAYA VALVE", "white", "#111", 0)],
         lines=[("papa", "Papa", "कंपनी का असली रबर और सेफ़्टी वाल्व, आईएसआई वाला। अब कोई जुगाड़ नहीं।", ["Company ka ASLI rubber aur safety valve,", "ISI wala. Ab koi JUGAAD nahi."], "father, pleased with himself"),
                ("beta", "Rahul", "और हर बार पकाने से पहले सीटी की नली साफ़, आर-पार रोशनी दिखनी चाहिए।", ["Aur har baar pakaane se pehle SEETI ki nali saaf,", "AAR-PAAR roshni dikhni chahiye."], "college boy, holding the weight up to the light"),
                ("mummy", "Mummy", "और दाल आधे से ज़्यादा नहीं, बाकी चीज़ें दो-तिहाई तक। आज सबक मिल गया।", ["Aur DAAL aadhe se zyada nahi,", "baaki cheezein DO-TIHAAI tak.", "Aaj SABAK mil gaya."], "mother, smiling, wiser")]),
    # 14 - payoff: the first whistle
    dict(kind="story", layers=rasoi(("actor", "beti", 860, 700, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                                    ("actor", "aurat", 600, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 1150, 610, 0.62, "relief", (1, 0.2), {"pose": "clasp"}),
                                    cooker={"whistle": True, "isi": True}, night=True),
         tint=(10, 20, 60, 0.12), cam=(1.0, 1.1, 0.6, 0.45), chips=[("PEHLI SEETI!", YEL, "#111", 0.2)],
         lines=[("beti", "Gudiya", "सीटी आई! सीटी आई! कूकर का ग़ुस्सा ख़त्म!", ["SEETI aayi! Seeti aayi!", "Cooker ka GUSSA khatam!"], "little girl jumping, delighted"),
                ("aurat", "Neelam Aunty", "राहुल, कल मेरे कूकर की भी जाँच कर देना। और मेरे सीरियल का रिपीट भी!", ["Rahul, kal mere cooker ki bhi JAANCH kar dena.", "Aur mere SERIAL ka repeat bhi!"], "mother's friend, laughing, hand bandaged"),
                ("mummy", "Mummy", "आज तूने दो लोगों को जलने से बचाया, बेटा।", ["Aaj tune DO logon ko jalne se bachaya, beta."], "mother, proud, warm")]),
    dict(kind="steps", steps_title="PRESSURE COOKER: YAAD RAKHO",
         steps=["HAR BAAR SEETI KI NALI SAAF", "SAFETY VALVE, RUBBER JAANCHO", "DAAL AADHE TAK · BAAKI 2/3", "SEETI NA AAYE? GAS BAND",
                "DHAKKAN ZABARDASTI KABHI NAHI", "BHAAP POORI UTARNE DO", "SIRF ISI COOKER, ASLI PARTS", "JALAN: 20 MIN BEHTA PAANI"],
         lines=[("narr", "", "हर बार पकाने से पहले सीटी की नली साफ़ कीजिए और सेफ़्टी वाल्व व रबर जाँचिए; घिसा या फटा हो, तो असली आईएसआई वाला बदलिए। दाल आधे से ज़्यादा नहीं, बाकी चीज़ें दो-तिहाई तक। सीटी न आए या भाप किनारे से निकले, तो गैस बंद कीजिए। ढक्कन ज़बरदस्ती कभी मत खोलिए; दबाव पूरा उतरने दीजिए, या जैसा आपके कूकर के मैनुअल में लिखा है। सिर्फ़ आईएसआई निशान वाला कूकर लीजिए। और भाप से जलें, तो बीस मिनट बहता ठंडा पानी; बर्फ़, घी या टूथपेस्ट नहीं।",
                 ["Har baar SEETI ki nali saaf.", "Safety VALVE, RUBBER jaancho.", "Daal AADHE tak, baaki DO-TIHAAI.", "Seeti na aaye? GAS band.",
                  "Dhakkan ZABARDASTI kabhi nahi.", "Bhaap POORI utarne do.", "Sirf ISI cooker, ASLI parts.", "Jalan: 20 min behta PAANI."], None)]),
    dict(kind="outro", layers=rasoi(("actor", "papa", 560, 610, 0.58, "happy", (1, 0.2)),
                                    ("actor", "aurat", 760, 600, 0.58, "happy", (1, 0.2), {"pose": "open"}),
                                    ("actor", "mummy", 960, 610, 0.58, "happy", (1, 0.2)),
                                    ("actor", "beta", 1160, 620, 0.56, "happy", (1, 0.2), {"pose": "stop"}),
                                    ("actor", "beti", 1340, 700, 0.46, "happy", (-1, 0.2)),
                                    cooker={"whistle": True, "isi": True}, night=True),
         tint=(10, 20, 60, 0.12), cam=(1.04, 1.0, 0.5, 0.5), outro_title=[("AAPNE RUBBER KAB BADLA?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके कूकर का रबर आख़िरी बार कब बदला था? कमेंट में बताइए, और ये वीडियो घर की रसोई सँभालने वालों को दिखाइए।",
                 ["Aapke cooker ka RUBBER aakhiri baar kab badla?", "COMMENT mein batao, aur ye video ghar walon ko DIKHAO."], None)]),
], seo=dict(
    title="Cooker Ki Seeti Nahi Aayi! Dhakkan Zabardasti Khologe? 😱🍲 | Raat Ki Kahaani",
    description=("दोपहर 1:20, मेहमान आने वाले हैं, और बीस मिनट से कूकर ने एक भी सीटी नहीं दी। सीटी की नली दाल से जाम है। "
                 "नीलम आंटी कहती हैं, 'मैं वज़न उठाकर ढक्कन घुमा देती हूँ, रोज़ करती हूँ!' आप क्या करते? "
                 "और बाद में, फटा रबर धोकर फिर चलाते?\n\n"
                 "✅ प्रेशर कूकर सुरक्षा (BIS / कंपनी मैनुअल की सलाह):\n"
                 "1. हर बार पकाने से पहले सीटी (वेंट) की नली साफ़ करें\n"
                 "2. सेफ़्टी वाल्व और रबर (गैसकेट) जाँचें; घिसा, फटा या ढीला हो तो असली ISI पार्ट से बदलें\n"
                 "3. ज़्यादा न भरें: दाल जैसी झाग वाली चीज़ें आधे तक, बाकी दो-तिहाई तक\n"
                 "4. सीटी न आए या भाप किनारे से निकले: गैस बंद करें\n"
                 "5. ढक्कन ज़बरदस्ती कभी न खोलें, वज़न न उठाएँ; दबाव पूरा उतरने दें (या मैनुअल के मुताबिक़)\n"
                 "6. सिर्फ़ ISI मार्क वाला कूकर और कंपनी के असली पार्ट्स\n"
                 "7. भाप/गरम दाल से जलें: 20 मिनट बहता ठंडा पानी; बर्फ़, घी, टूथपेस्ट नहीं; छाले हों तो डॉक्टर\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #pressurecooker #kitchensafety #2danimation"),
    tags=["pressure cooker safety", "raat ki kahani", "hindi animated story", "cooker whistle blocked", "cooker gasket safety valve",
          "isi mark cooker", "steam burn", "suspense story hindi", "moral story hindi", "kitchen safety hindi"]))
