"""RK-49  Mummy's loose dupatta flutters into the scooter's rear wheel (storyboard: storyboards/rk49_dupatta_pahiye_mein.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# street-day: pavement y 800-840, road below. 'c-scooter' at scale SC is in proportion with actors at scale A
# (seat top = by - 330*SC; a seated rider's face y = by - 330*SC - 700*A). Rider sits at cx + 50*SC, pillion at cx - 170*SC.
SC, A, BY = 0.95, 0.42, 990
FACE_Y = BY - 330 * SC - 700 * A


def ride(cx, papa_mood="happy", mummy_mood="happy", moving=True, guard=False, helmets=(True, False), extra=(), mummy_opts=None):
    """Papa riding, Mummy pillion, on the scooter centred at cx. `extra` layers go between the riders and the front."""
    mo = {"sit": True, "helmet": helmets[1]}
    mo.update(mummy_opts or {})
    return [("prop", "c-scooter", cx, BY, SC, {"part": "back", "moving": moving, "guard": guard}),
            ("actor", "mummy", cx - 170 * SC, FACE_Y, A, mummy_mood, (1, 0.0), mo),
            ("actor", "papa", cx + 50 * SC, FACE_Y, A, papa_mood, (1, 0.0), {"sit": True, "pose": "wheel", "helmet": helmets[0]}),
            *extra,
            ("prop", "c-scooter", cx, BY, SC, {"part": "front", "moving": moving, "guard": guard})]


def flutter(cx, ext, caught=False):
    """Mummy's dupatta from her shoulder back toward the rear wheel of the scooter at cx."""
    sx, sy = cx - 170 * SC - 60, FACE_Y + 95
    hub = (cx - 215 * SC, BY - 82 * SC)
    tx, ty = (hub if caught else (hub[0] - 150, hub[1] - 60))  # streams back in the wind, drooping toward the spokes
    return ("prop", "c-dupatta-flow", sx, sy, 1.0, {"tx": tx, "ty": ty, "ext": ext, "caught": caught})


DUPATTA = dict(slug="rk49_dupatta_pahiye_mein", thumb=dict(scene=4, face=("mummy", "shock", 1660, 600, 1.0),
                                                          text=[("DUPATTA PAHIYE MEIN!", "white", 110), ("KHEENCHOGE?", RED, 150)]),
               scenes=[
    # 1 - hook: a long new dupatta, a scooter whose saree guard never came back from the service
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "back", "guard": False}),
                               ("actor", "papa", 760 + 50 * SC, FACE_Y, A, "happy", (1, 0.0), {"sit": True, "pose": "wheel", "helmet": True}),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "front", "guard": False}),
                               ("actor", "mummy", 1320, 610, A, "happy", (-1, 0.0), {"pose": "open"}),
                               ("prop", "c-dupatta-flow", 1262, 700, 1.0, {"tx": 1180, "ty": 980, "ext": 0.7}),
                               ("actor", "beti", 1600, 654, 0.36, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.0, 1.08, 0.55, 0.55), chips=[("SHAAM 6:00 · SHAADI MEIN JAANA HAI", "white", "#111", 0)],
         title=[("NAYA DUPATTA...", "white", 110), ("SCOOTER KA PAHIYA", YEL, 100)],
         lines=[("beti", "Gudiya", "मम्मी, आपका नया दुपट्टा तो ज़मीन तक लटक रहा है! और पापा, साड़ी गार्ड भी नहीं है!", ["Mummy, aapka naya DUPATTA", "to zameen tak LATAK raha hai!", "Aur Papa, SAREE GUARD bhi nahi hai!"], "little girl, worried, pointing at the wheel"),
                ("papa", "Papa", "अरे, सर्विस में निकला था, लगवाना भूल गया। एक दिन में क्या होगा? बैठो, देर हो रही है!", ["Arre, SERVICE mein nikla tha, lagwana bhool gaya.", "EK din mein kya hoga?", "Baitho, DER ho rahi hai!"], "father, impatient, revving the scooter"),
                ("mummy", "Mummy", "शादी है, थोड़ा स्टाइल तो बनता है!", ["SHAADI hai,", "thoda STYLE to banta hai!"], "mother, cheerful, twirling the dupatta")]),
    dict(kind="choice", hold=2.6, a=("CHALO, KUCH NAHI HOTA", "late ho rahe hain"), b=("PEHLE DUPATTA BAANDHO", "tuck karo, phir chalo"),
         lines=[("narr", "", "आप क्या करते? ऐसे ही निकल जाते... या पहले दुपट्टा बाँधकर, समेटकर बैठते?",
                 ["Aap kya karte?", "AISE hi nikal jaate...", "ya pehle DUPATTA baandhkar, samet kar baithte?"], ASK)]),
    # 3 - reveal begins: on the road, the loose end drifts toward the spokes
    dict(kind="story", layers=[("bg", "street-day"), *ride(900, extra=[flutter(900, (0.0, 1.0))])],
         cam=(1.0, 1.18, 0.4, 0.75), chips=[("DUPATTA PAHIYE KI TARAF...", RED, "white", 1.0)], fx=[("horn", 0.3, -14)],
         lines=[("mummy", "Mummy", "वाह, कितनी अच्छी हवा है! आज तो मज़ा आ गया।", ["Waah, kitni ACHHI hawa hai!", "Aaj to MAZAA aa gaya."], "mother, enjoying the ride, unaware"),
                ("papa", "Papa", "बस दस मिनट, फिर गरमा-गरम जलेबी!", ["Bas DAS minute,", "phir garma-garam JALEBI!"], "father, humming happily")]),
    # 4 - it catches: the cloth winds into the wheel and yanks at her neck
    dict(kind="story", layers=[("bg", "street-day"), *ride(900, papa_mood="shock", mummy_mood="pain", extra=[flutter(900, 1.0, caught=True)],
                                                           mummy_opts={"pose": "clutch"})],
         shake=(10, 1.2), red=True, tilt=(0, -6), cam=(1.05, 1.25, 0.38, 0.7), chips=[("PAHIYE MEIN PHANSA!", RED, "white", 0)],
         fx=[("brakes", 0.2, -6)],
         lines=[("mummy", "Mummy", "आह! गला! दुपट्टा खिंच रहा है!", ["AAH! GALA!", "DUPATTA khinch raha hai!"], "mother choking, pulled backward"),
                ("papa", "Papa", "क्या हुआ? ममता! पीछे से झटका लगा!", ["Kya hua? MAMTA!", "Peeche se JHATKA laga!"], "father, panicking, wobbling the handle")]),
    dict(kind="choice", hold=2.6, a=("ZOR SE BRAKE, KHEENCHO", "dupatta chhudao"), b=("DHEERE ROKO, GALA DHEELA", "kheencho mat"),
         lines=[("narr", "", "पापा क्या करें? ज़ोर से ब्रेक मारकर दुपट्टा खींचें... या धीरे रोककर गले से ढीला करें?",
                 ["Papa kya karein?", "ZOR se brake, aur dupatta KHEENCHEIN...", "ya DHEERE rok kar, gale se DHEELA karein?"], ASK)]),
    # 6 - the right move: slow stop at the kerb, loosen it at the neck, cut it free
    dict(kind="story", layers=[("bg", "street-day"),
                               *ride(760, papa_mood="worried", mummy_mood="pain", moving=False, extra=[flutter(760, 1.0, caught=True)],
                                     mummy_opts={"pose": "clutch"}),
                               ("actor", "kaka", 1380, 545, 0.48, "worried", (-1, 0.1), {"pose": "point", "dir": -1})],
         cam=(1.12, 1.0, 0.55, 0.6), chips=[("KHEENCHA TO PHANDA AUR KASTA", YEL, "#111", 0.3)],
         lines=[("papa", "Papa", "ब्रेक धीरे... रुक गए। खींचूँगा नहीं, फंदा और कसेगा। पहले गले से ढीला।", ["BRAKE dheere... ruk gaye.", "KHEENCHUNGA nahi, phanda aur KASEGA.", "Pehle GALE se dheela."], "father, forcing himself calm, loosening the cloth at her neck"),
                ("kaka", "Dukaandaar", "ये लो कैंची! पहिये के पास से कपड़ा काट दो।", ["Ye lo KAINCHI!", "PAHIYE ke paas se kapda kaat do."], "old shopkeeper, hurrying over with scissors")]),
    # 7 - she slid down, neck hurting; a helpful stranger wants to lift her
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "back", "guard": False}),
                               ("actor", "mummy", 760 - 170 * SC, FACE_Y, A, "pain", (1, 0.1), {"sit": True, "pose": "clutch"}),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "front", "guard": False}),
                               ("actor", "papa", 300, 610, A, "worried", (1, 0.2), {"pose": "clasp", "helmet": True}),
                               ("actor", "dost", 1260, 592, 0.44, "worried", (-1, 0.1), {"pose": "open", "move": (-60, 0, 0, 0.4), "walk": True})],
         cam=(1.0, 1.12, 0.62, 0.62), chips=[("GARDAN MEIN DARD", RED, "white", 0)],
         lines=[("mummy", "Mummy", "गर्दन... बहुत दर्द हो रहा है। सिर घुमाया नहीं जा रहा।", ["GARDAN... bahut dard ho raha hai.", "SIR ghumaaya nahi ja raha."], "mother, in pain, frozen on the pillion seat"),
                ("dost", "Raahgeer", "अरे, आंटी को उतारो! पानी पिलाओ, ऑटो में बिठाकर घर ले चलो!", ["Arre, aunty ko UTAARO!", "PAANI pilao,", "AUTO mein bithaakar ghar le chalo!"], "young passer-by, loud, eager to help")]),
    dict(kind="choice", hold=2.6, a=("UTAARKE AUTO MEIN", "ghar pe aaraam"), b=("HILAO MAT · 108", "sir seedha thaamo"),
         lines=[("narr", "", "गर्दन में दर्द हो, तो क्या करते? उतारकर ऑटो से घर ले जाते... या हिलाए बिना एक सौ आठ बुलाते?",
                 ["Gardan mein dard ho, to kya karte?", "UTAARKAR auto se ghar le jaate...", "ya HILAAYE bina 108 bulaate?"], ASK)]),
    # 9 - right: keep her still, hold the head in line, call 108
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "back", "guard": False}),
                               ("actor", "mummy", 760 - 170 * SC, FACE_Y, A, "sad", (1, 0.1), {"sit": True, "pose": "rest", "still": True}),
                               ("prop", "c-scooter", 760, BY, SC, {"part": "front", "guard": False}),
                               ("actor", "papa", 1160, 610, A, "worried", (-1, 0.2), {"pose": "phone", "helmet": True}),
                               ("actor", "dost", 1440, 592, 0.44, "worried", (-1, 0.1), {"pose": "stop"})],
         cam=(1.15, 1.02, 0.7, 0.62), chips=[("108 · HILAANA NAHI", YEL, "#111", 0)], fx=[("siren", 2.0, -12)],
         lines=[("papa", "Papa", "नहीं भाई, गर्दन में दर्द है तो हिलाना नहीं। ग़लत उठाया तो चोट बढ़ सकती है।", ["Nahi bhai, GARDAN mein dard hai", "to HILAANA nahi.", "Galat uthaaya to CHOT badh sakti hai."], "father, firm, holding up a hand"),
                ("papa", "Papa", "ममता, सिर सीधा रखो, हिलना मत। हेलो, एक सौ आठ? स्कूटर पर झटका लगा, गर्दन में दर्द है।", ["Mamta, SIR seedha rakho, hilna mat.", "Hello, 108? Scooter pe JHATKA laga,", "GARDAN mein dard hai."], "father, calm on the phone"),
                ("dost", "Raahgeer", "सही कहा अंकल, मैं ट्रैफ़िक रोकता हूँ।", ["SAHI kaha uncle,", "main TRAFFIC rokta hoon."], "passer-by, steadier now")]),
    # 10 - hospital: a sprain, no worse; light beat about the wedding feast
    dict(kind="story", layers=[("bg", "hospital"),
                               ("actor", "mummy", 1480, 290, 0.45, "relief", (-1, 0.1), {"sit": True}),
                               ("actor", "doctor", 1080, 520, 0.56, "happy", (1, 0.1), {"pose": "open"}),
                               ("actor", "papa", 720, 520, 0.56, "sad", (1, 0.1), {"pose": "clasp"}),
                               ("actor", "beti", 440, 624, 0.43, "happy", (1, 0.1))],
         cam=(1.0, 1.08, 0.55, 0.5), chips=[("HOSPITAL · X-RAY THEEK", "white", "#111", 0)],
         lines=[("doctor", "Doctor", "एक्स-रे ठीक है, बस मोच है। अच्छा किया जो खींचा नहीं और हिलाया नहीं।", ["X-RAY theek hai, bas MOCH hai.", "Achha kiya jo KHEENCHA nahi", "aur HILAAYA nahi."], "doctor, reassuring"),
                ("papa", "Papa", "शादी का खाना तो गया...", ["SHAADI ka khaana to gaya..."], "father, mournful, half joking"),
                ("mummy", "Mummy", "और मेरा नया दुपट्टा भी!", ["Aur mera NAYA dupatta bhi!"], "mother, pouting"),
                ("beti", "Gudiya", "दुपट्टा नया आ जाएगा, मम्मी। गर्दन नई नहीं आती!", ["Dupatta NAYA aa jaayega, Mummy.", "GARDAN nayi nahi aati!"], "little girl, wise, everyone laughs")]),
    # 11 - the mechanic fits the saree guard; helmets for both
    dict(kind="story", layers=[("bg", "street-day"),
                               ("prop", "c-scooter", 820, BY, SC, {"guard": True}),
                               ("actor", "driver", 1180, 600, 0.43, "happy", (-1, 0.1), {"pose": "point", "dir": -1}),
                               ("actor", "papa", 460, 610, A, "relief", (1, 0.1), {"pose": "open"}),
                               ("actor", "beti", 1500, 654, 0.36, "happy", (-1, 0.1), {"pose": "gesture"})],
         cam=(1.0, 1.15, 0.5, 0.7), chips=[("AGLE HAFTE · SAREE GUARD LAGA", YEL, "#111", 0)],
         lines=[("driver", "Mistri", "ये साड़ी गार्ड है, सिर्फ़ शौक़ नहीं, नियम भी है। कपड़ा पहिये तक जा ही नहीं पाएगा।", ["Ye SAREE GUARD hai,", "sirf shauk nahi, NIYAM bhi hai.", "Kapda PAHIYE tak ja hi nahi paayega."], "mechanic, tightening the last bolt"),
                ("beti", "Gudiya", "और पीछे बैठने वाले को भी हेलमेट!", ["Aur PEECHHE baithne wale", "ko bhi HELMET!"], "little girl, bossy, proud")]),
    # 12 - warm close: riding again, everything tucked
    dict(kind="story", layers=[("bg", "street-day"), *ride(960, papa_mood="happy", mummy_mood="happy", guard=True, helmets=(True, True))],
         cam=(1.04, 1.0, 0.5, 0.65), chips=[("AB SURAKSHIT SAWAARI", "white", "#111", 0)],
         lines=[("papa", "Papa", "राइडर की ड्यूटी: चलने से पहले पीछे देखो, सब समेटा है या नहीं।", ["RIDER ki duty: chalne se pehle", "PEECHHE dekho, sab sameta hai ya nahi."], "father, warm, glancing back"),
                ("mummy", "Mummy", "और पीछे बैठने वाली की ड्यूटी: दुपट्टा बाँधो, हेलमेट पहनो। स्टाइल बाद में!", ["Aur peechhe baithne wali ki duty:", "DUPATTA baandho, HELMET pehno.", "STYLE baad mein!"], "mother, laughing, tapping her helmet")]),
    dict(kind="steps", steps_title="DUPATTA / SAREE: YAAD RAKHO",
         steps=["DUPATTA / PALLU BAANDHO", "SAREE GUARD LAGWAO (NIYAM BHI)", "RIDER: CHALNE SE PEHLE PEECHHE DEKHO", "PHANSE TO: DHEERE BRAKE, ROKO",
                "GALA: KHEENCHO NAHI, DHEELA KARO", "KAPDA KAATKAR ALAG KARO", "GARDAN MEIN DARD? HILAO MAT · 108", "DONO KE LIYE HELMET"],
         lines=[("narr", "", "स्कूटर या बाइक पर दुपट्टा, साड़ी का पल्लू या शॉल हमेशा बाँधकर, समेटकर बैठो। गाड़ी में साड़ी गार्ड लगवाओ, ये नियम भी है। चलाने वाला चलने से पहले पीछे देखे। अगर कपड़ा पहिये में फँसे, तो धीरे ब्रेक लगाकर रुको। गले का कपड़ा खींचो मत, पहले ढीला करो, फिर काटकर अलग करो। गर्दन या कमर में दर्द हो, तो हिलाओ मत, सिर सीधा थामो और एक सौ आठ बुलाओ। और आगे-पीछे दोनों के लिए हेलमेट।",
                 ["Dupatta, PALLU baandho, sameto.", "SAREE GUARD lagwao, niyam bhi hai.", "Rider: chalne se pehle PEECHHE dekho.", "Phanse to DHEERE brake, roko.",
                  "Gale ka kapda KHEENCHO mat, dheela karo.", "Kapda KAATKAR alag karo.", "Gardan mein dard? HILAO mat, 108.", "DONO ke liye HELMET."], None)]),
    dict(kind="outro", layers=[("bg", "street-day"),
                               ("prop", "c-scooter", 640, BY, SC, {"guard": True}),
                               ("actor", "papa", 1060, 610, A, "happy", (-1, 0.1), {"pose": "open", "helmet": True}),
                               ("actor", "mummy", 1300, 610, A, "happy", (-1, 0.1), {"helmet": True}),
                               ("actor", "beti", 1520, 654, 0.36, "happy", (-1, 0.1), {"pose": "stop"})],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKE SCOOTER PE SAREE GUARD HAI?", "white", 84), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके स्कूटर पर साड़ी गार्ड है? कमेंट में बताओ, और ये वीडियो हर स्कूटर वाले परिवार को भेजो।",
                 ["Aapke scooter pe SAREE GUARD hai?", "COMMENT mein batao, aur ye video har SCOOTER wale parivar ko bhejo."], None)]),
], seo=dict(
    title="Mummy Ka Dupatta Scooter Ke Pahiye Mein Phansa! Kheenchoge? 😱🛵 | Raat Ki Kahaani",
    description=("शादी में जाना है, मम्मी का नया लंबा दुपट्टा, और स्कूटर का साड़ी गार्ड सर्विस में निकला था। "
                 "रास्ते में दुपट्टा पहिये में फँसा और गला खिंचने लगा! आप क्या करते?\n\n"
                 "✅ दुपट्टा / साड़ी और दोपहिया:\n"
                 "1. दुपट्टा, साड़ी का पल्लू, शॉल हमेशा बाँधकर, समेटकर बैठो\n"
                 "2. साड़ी गार्ड लगवाओ (मोटर वाहन नियमों में ज़रूरी)\n"
                 "3. चलाने वाला चलने से पहले पीछे बैठे का कपड़ा देखे\n"
                 "4. कपड़ा फँसे तो ज़ोर से नहीं, धीरे ब्रेक लगाकर रुको\n"
                 "5. गले का कपड़ा खींचो मत (फंदा कसता है); पहले ढीला करो, फिर काटकर अलग करो\n"
                 "6. गर्दन/कमर में दर्द हो तो हिलाओ मत, सिर सीधा थामो, 108 बुलाओ\n"
                 "7. आगे और पीछे, दोनों के लिए हेलमेट\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #sareeguard #twowheelersafety #2danimation"),
    tags=["dupatta caught in wheel", "raat ki kahani", "hindi animated story", "saree guard", "pillion rider safety",
          "scooter safety hindi", "neck injury do not move", "dupatta accident", "suspense story hindi", "moral story hindi"]))

STORY = DUPATTA
