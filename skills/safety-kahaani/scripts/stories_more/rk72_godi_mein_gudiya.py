"""RK-72  child on Mummy's lap in the front seat, no belt, "bas 5 minute ka raasta" (storyboard: storyboards/rk72_godi_mein_gudiya.md)"""
import stories as S
from stories import YEL, RED, ASK

# Car seat safety: MoRTH / Motor Vehicles Act s.194B (children under 14 secured by a belt or child restraint),
# WHO road-safety and IAP guidance: children ride in the back, in a child seat / booster sized to them, every
# passenger belted, never on a lap, never in front of a front airbag.


def cab(papa="happy", mummy="happy", beta="happy", beti="happy", lap=True, rahul_belt=False, mummy_belt=False,
        booster=False, popts=None, mopts=None, bopts=None, gopts=None, day=True, extra=()):
    """Inside the car (camera on the dash). lap=True: Gudiya on Mummy's lap in front; else Gudiya in the back
    (in a booster when booster=True). Only Papa is belted unless asked."""
    lay = [("bg", "cabin-day" if day else "cabin"),
           ("actor", "beta", 800, 440, 0.5, beta, (1, 0.2), bopts or {})]
    if rahul_belt:
        lay.append(("prop", "h-belt", 700, 520, 0.6, {"x1": 880, "y1": 690, "buckle": True}))
    if not lap:
        if booster:
            lay.append(("prop", "h-booster", 1110, 690, 0.62, {}))
        lay.append(("actor", "beti", 1110, 470 if booster else 480, 0.44, beti, (-1, 0.2), gopts or {}))
        if booster:
            lay.append(("prop", "h-belt", 1030, 540, 0.5, {"x1": 1180, "y1": 680, "buckle": True}))
    lay += [("fg", "front-seats"),
            ("actor", "papa", 620, 560, 0.7, papa, (1, 0.3), {"pose": "wheel", **(popts or {})}),
            ("actor", "mummy", 1300, 560, 0.7, mummy, (-1, 0.3), mopts or {})]
    if lap:
        lay.append(("actor", "beti", 1300, 680, 0.5, beti, (-1, 0.2), gopts or {}))
    lay.append(("prop", "h-belt", 420, 650, 1.0, {"x1": 760, "y1": 960, "buckle": False}))  # Papa always belted
    if mummy_belt:
        lay.append(("prop", "h-belt", 1500, 650, 1.0, {"x1": 1160, "y1": 960, "buckle": False}))
    lay += list(extra)
    lay.append(("fg", "dash"))
    return lay


KIDS = ("beti",)


def st(style, x, mood, look, opts=None, ground=1050):
    """A standing person on the street, feet on the road foreground (feet = y + 905 * scale)."""
    sc = 0.4 if style in KIDS else 0.5
    return ("actor", style, x, ground - 905 * sc, sc, mood, look, opts or {})


GODI = dict(slug="rk72_godi_mein_gudiya", thumb=dict(scene=2, face=("beti", "happy", 1660, 600, 1.0),
                                                       text=[("BAS 5 MINUTE...", "white", 120), ("GODI MEIN AAGE?", RED, 140)]),
            scenes=[
    # 1 - hook: Gudiya claims the front seat, on Mummy's lap
    dict(kind="story", layers=[("bg", "h-colony-road"),
                               ("prop", "car", 980, 905, 1.25, {"view": "side", "lights": False, "colour": "#2f6fb3"}),
                               st("beti", 1440, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               st("mummy", 1640, "happy", (-1, 0.2)),
                               st("beta", 560, "worried", (1, 0.2))],
         cam=(1.0, 1.08, 0.6, 0.6), chips=[("SUBAH 10:30 · MARKET JAANA HAI", "white", "#111", 0)],
         title=[("SUBAH 10:30", "white", 110), ("BAS 5 MINUTE KA RAASTA...", YEL, 96)],
         lines=[("beti", "Gudiya", "मैं आगे बैठूँगी! मम्मी की गोदी में! खिड़की से सब दिखता है!", ["Main AAGE baithungi!", "Mummy ki GODI mein!", "Khidki se SAB dikhta hai!"], "little girl, excited, bouncing"),
                ("mummy", "Mummy", "ठीक है, आ जा। बस पाँच मिनट का रास्ता है।", ["Theek hai, aa ja.", "Bas PAANCH minute ka raasta hai."], "mother, indulgent, smiling")]),
    # 2 - in the car: Gudiya on the lap, nobody belted but Papa
    dict(kind="story", layers=cab("happy", "happy", "worried", "happy"),
         cam=(1.0, 1.08, 0.62, 0.55), chips=[("GUDIYA: AAGE, GODI MEIN · BELT NAHI", RED, "white", 0.4)],
         lines=[("beta", "Rahul", "मम्मी, गुड़िया को पीछे बिठाओ ना। और आपने बेल्ट भी नहीं लगाई।", ["Mummy, Gudiya ko PEECHE bithao na.", "Aur aapne BELT bhi nahi lagayi."], "teenager, uneasy, from the back seat"),
                ("mummy", "Mummy", "अरे, माँ की गोदी से सेफ़ कुछ नहीं होता। मैंने कसकर पकड़ा है।", ["Arre, MAA ki godi se safe kuch nahi hota.", "Maine KASKAR pakda hai."], "mother, confident, hugging the child"),
                ("papa", "Papa", "पाँच मिनट की बात है, बेटा। मैं धीरे चलाऊँगा।", ["PAANCH minute ki baat hai, beta.", "Main DHEERE chalaunga."], "father, relaxed, starting the car")]),
    dict(kind="choice", hold=2.8, a=("GODI MEIN AAGE", "Mummy ne kaskar pakda hai"), b=("PEECHE, APNI SEAT", "belt / booster ke saath"),
         lines=[("narr", "", "आप क्या करते? मम्मी की गोदी में आगे... या पीछे अपनी सीट पर, बेल्ट के साथ?",
                 ["Aap kya karte?", "Mummy ki GODI mein aage...", "ya PEECHE apni seat pe, BELT ke saath?"], ASK)]),
    # 4 - the street: an auto cuts across, Papa slams the brakes
    dict(kind="story", layers=[("bg", "h-market"),
                               ("prop", "auto", 1720, 1000, 1.0, {"moving": True, "flip": True, "move": (-520, 0, 0.0, 0.5)}),
                               ("prop", "car", 380, 985, 1.2, {"view": "side", "moving": True, "colour": "#2f6fb3", "move": (300, 0, 0.0, 0.45)})],
         shake=(10, 1.6), red=True, cam=(1.0, 1.12, 0.5, 0.75), chips=[("ACHANAK AUTO SAAMNE!", RED, "white", 0.4)],
         fx=[("horn", 0.2), ("brakes", 0.6)],
         lines=[("papa", "Papa", "अरे! ये ऑटो कहाँ से आ गया! पकड़ो!", ["ARRE! Ye AUTO kahaan se aa gaya!", "PAKDO!"], "father shouting, braking hard"),
                ("mummy", "Mummy", "गुड़िया!", ["GUDIYA!"], "mother screaming")]),
    # 5 - reveal 1: the "tight hold" slips; Gudiya hits the dashboard
    dict(kind="story", layers=cab("shock", "shock", "shock", "pain", mopts={"pose": "stop"},
                                  gopts={"move": (-60, 70, 0.0, 0.25), "rot": -18, "tear": True}),
         shake=(12, 1.0), red=True, cam=(1.04, 1.16, 0.68, 0.6), chips=[("HAATH SE PHISAL GAYI", RED, "white", 0.2)],
         fx=[("thud", 0.3)],
         lines=[("beti", "Gudiya", "आह! मम्मी! सिर लगा!", ["AAH! Mummy!", "SIR laga!"], "little girl crying in pain"),
                ("mummy", "Mummy", "मैंने तो कसकर पकड़ा था... एक झटके में हाथ से निकल गई!", ["Maine to KASKAR pakda tha...", "Ek JHATKE mein haath se nikal gayi!"], "mother, shaking, disbelieving")]),
    # 6 - Rahul explains what a hold can't do (close-up)
    dict(kind="story", layers=S.close("beta", "worried", "cabin-day:blur", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("JHATKE MEIN WAZAN KAI GUNA", YEL, "#111", 0.5)],
         lines=[("beta", "Rahul", "मम्मी, ये तो बस ब्रेक था, तीस की स्पीड पर। झटके में गुड़िया का वज़न कई गुना हो जाता है।", ["Mummy, ye to bas BRAKE tha, tees ki speed pe.", "JHATKE mein Gudiya ka WAZAN", "kai GUNA ho jaata hai."], "teenager, shaken but clear"),
                ("beta", "Rahul", "कोई भी हाथ उसे नहीं रोक सकता। गोदी सीट बेल्ट नहीं होती।", ["KOI bhi haath use nahi rok sakta.", "GODI seat belt nahi hoti."], "teenager, firm, quiet")]),
    # 7 - what-if: a real crash, the airbag
    dict(kind="story", layers=cab("shock", "shock", "shock", "shock", gopts={"move": (-40, 40, 0.0, 0.2)},
                                  extra=[("prop", "h-airbag", 1290, 740, 0.72, {"k": None})]),
         tint=(120, 0, 0, 0.25), cam=(1.0, 1.14, 0.66, 0.55), chips=[("AGAR TAKKAR HOTI...", RED, "white", 0), ("AIRBAG: BACHCHE KE LIYE KHATRA", YEL, "#111", 1.2)],
         fx=[("crash", 0.1, -6)],
         lines=[("beta", "Rahul", "और अगर टक्कर होती, तो सामने से एयरबैग पलक झपकते ही फटकर खुलता।", ["Aur agar TAKKAR hoti, to saamne se AIRBAG", "palak jhapakte hi FATKAR khulta."], "teenager, tense, picturing it"),
                ("beta", "Rahul", "बड़ों के लिए वो गद्दी है। गोदी में बैठे बच्चे के लिए वो बहुत ज़ोर का धक्का है।", ["BADON ke liye wo gaddi hai.", "Godi mein baithe BACHCHE ke liye", "wo bahut ZOR ka dhakka hai."], "teenager, serious")]),
    # 8 - light beat: Gudiya blames the dashboard
    dict(kind="story", layers=[("bg", "h-market"),
                               ("prop", "car", 960, 905, 1.25, {"view": "side", "lights": False, "colour": "#2f6fb3"}),
                               st("beti", 1380, "angry", (-1, 0.2), {"pose": "point", "dir": -1}),
                               st("papa", 560, "relief", (1, 0.2), {"pose": "open"}),
                               st("beta", 1600, "happy", (-1, 0.2))],
         cam=(1.0, 1.08, 0.6, 0.62), chips=[("GAADI SIDE MEIN · GUDIYA THEEK HAI", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "गंदा डैशबोर्ड! इसने मुझे मारा! पापा, इसको डाँटो!", ["GANDA dashboard! Isne mujhe MAARA!", "Papa, isko DAANTO!"], "little girl, sulking, rubbing her forehead"),
                ("papa", "Papa", "हा हा... डैशबोर्ड की गलती नहीं है, गुड़िया रानी। गलती हमारी थी।", ["Ha ha... DASHBOARD ki galti nahi hai, Gudiya rani.", "Galti HAMAARI thi."], "father, laughing softly, then sober"),
                ("beta", "Rahul", "बस छोटा सा गूमड़ है। ठंडा पानी लगा देते हैं।", ["Bas chhota sa GOOMAD hai.", "THANDA paani laga dete hain."], "teenager, relieved, gentle")]),
    # 9 - the next idea: lap, but in the back, with Mummy's belt around both
    dict(kind="story", layers=[("bg", "h-market"),
                               ("prop", "car", 960, 905, 1.25, {"view": "side", "lights": False, "colour": "#2f6fb3"}),
                               st("mummy", 620, "worried", (1, 0.2), {"pose": "gesture"}),
                               st("beti", 800, "sad", (1, 0.2)),
                               st("papa", 1400, "worried", (-1, 0.2))],
         cam=(1.04, 1.12, 0.4, 0.6), chips=[("WAAPSI KA SAFAR", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "ठीक है, मैं पीछे बैठती हूँ। गुड़िया मेरी गोदी में, और मैं बेल्ट दोनों के ऊपर लगा लूँगी।", ["Theek hai, main PEECHE baithti hoon.", "Gudiya meri GODI mein,", "aur BELT dono ke upar laga loongi."], "mother, trying to fix it"),
                ("papa", "Papa", "हाँ, पीछे तो एयरबैग भी नहीं है। ये ठीक रहेगा।", ["Haan, peeche to AIRBAG bhi nahi hai.", "Ye THEEK rahega."], "father, agreeing, unsure")]),
    dict(kind="choice", hold=2.6, a=("PEECHE, GODI + EK BELT", "Mummy ki belt dono pe"), b=("APNI SEAT, APNI BELT", "chhote bachche ko child seat / booster"),
         lines=[("narr", "", "अब आप क्या करते? पीछे गोदी में, एक ही बेल्ट दोनों पर... या गुड़िया की अपनी सीट, अपनी बेल्ट?",
                 ["Ab aap kya karte?", "Peeche GODI mein, ek hi belt dono pe...", "ya Gudiya ki APNI seat, APNI belt?"], ASK)]),
    # 11 - reveal 2: the traffic officer explains why one belt over two crushes the child
    dict(kind="story", layers=[("bg", "h-market"),
                               ("prop", "car", 1240, 905, 1.25, {"view": "side", "lights": False, "colour": "#2f6fb3"}),
                               st("police", 520, "worried", (1, 0.2), {"pose": "stop"}),
                               st("mummy", 840, "shock", (-1, 0.2), {"pose": "cheeks"}),
                               st("beti", 990, "worried", (-1, 0.2))],
         cam=(1.0, 1.1, 0.35, 0.55), chips=[("TRAFFIC POLICE", "white", "#1f4f8a", 0)],
         lines=[("police", "Traffic Officer", "मैडम, एक बेल्ट दो लोगों पर कभी नहीं। टक्कर में आपका पूरा वज़न बच्ची पर आएगा, बेल्ट उसके पेट को दबा देगी।", ["Madam, ek BELT do logon pe kabhi nahi.", "Takkar mein aapka poora WAZAN bachchi pe aayega,", "belt uske PET ko daba degi."], "traffic officer, firm, kind"),
                ("mummy", "Mummy", "हे भगवान... मुझे लगा मैं उसे बचा रही हूँ।", ["Hey Bhagwan...", "Mujhe laga main use BACHA rahi hoon."], "mother, stunned")]),
    # 12 - the officer: back seat, child seat / booster, everyone belted
    dict(kind="story", layers=S.close("police", "happy", "h-market:blur", {"pose": "open"}), cam=(1.0, 1.06, 0.5, 0.45),
         chips=[("BACHCHE: PEECHE · CHILD SEAT / BOOSTER", YEL, "#111", 0.4)],
         lines=[("police", "Traffic Officer", "बच्चे हमेशा पीछे। छोटे हों तो चाइल्ड सीट, थोड़े बड़े हों तो बूस्टर सीट।", ["Bachche HAMESHA peeche.", "Chhote hon to CHILD SEAT,", "thode bade hon to BOOSTER seat."], "traffic officer, clear, friendly"),
                ("police", "Traffic Officer", "जब तक बड़ी बेल्ट कंधे और जाँघ पर ठीक से न बैठे। कानून भी यही कहता है।", ["Jab tak badi belt KANDHE aur JAANGH pe", "theek se na baithe.", "KAANOON bhi yahi kehta hai."], "traffic officer, firm")]),
    # 13 - light beat at the shop: the new seat
    dict(kind="story", layers=[("bg", "h-market"),
                               ("prop", "h-booster", 960, 1000, 0.8, {}),
                               st("papa", 640, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               st("beti", 1220, "happy", (-1, 0.2), {"pose": "cheeks"}),
                               st("beta", 1440, "happy", (-1, 0.2))],
         cam=(1.04, 1.12, 0.5, 0.65), chips=[("AAJ KI PEHLI SHOPPING", "white", "#111", 0)],
         lines=[("papa", "Papa", "सब्ज़ी बाद में। आज की लिस्ट में पहली चीज़: गुड़िया की अपनी सीट!", ["SABZI baad mein.", "Aaj ki list mein pehli cheez:", "Gudiya ki APNI SEAT!"], "father, cheerful, decisive"),
                ("beti", "Gudiya", "लाल वाली! मेरी अपनी गद्दी! अब मैं रानी हूँ!", ["LAAL waali! Meri APNI gaddi!", "Ab main RAANI hoon!"], "little girl, thrilled")]),
    # 14 - going home: Gudiya in the booster, Rahul skips his own belt
    dict(kind="story", layers=cab("happy", "happy", "happy", "happy", lap=False, booster=True, mummy_belt=True,
                                  bopts={"pose": "phone"}),
         cam=(1.0, 1.1, 0.6, 0.4), chips=[("WAAPSI · GUDIYA APNI SEAT MEIN", "white", "#111", 0)],
         lines=[("beti", "Gudiya", "क्लिक! मेरी बेल्ट लग गई! भैया, आपकी?", ["CLICK! Meri belt lag gayi!", "Bhaiya, AAPKI?"], "little girl, proud"),
                ("beta", "Rahul", "मैं तो पीछे हूँ, पीछे बेल्ट कौन लगाता है।", ["Main to PEECHE hoon,", "peeche BELT kaun lagata hai."], "teenager, casual, scrolling his phone")]),
    dict(kind="choice", hold=2.4, a=("PEECHE BELT ZAROORI NAHI", "aage waalon ke liye hai"), b=("SAB BELT LAGAO", "aage bhi, peeche bhi"),
         lines=[("narr", "", "पीछे बैठे हो तो बेल्ट? ज़रूरी नहीं... या सबके लिए ज़रूरी?",
                 ["Peeche baithe ho to BELT?", "ZAROORI nahi... ya SABKE liye zaroori?"], ASK)]),
    # 16 - reveal 3 (overhead): an unbelted back passenger is thrown forward
    dict(kind="story", layers=[("bg", "road-top"),
                               ("prop", "car", 960, 560, 1.0, {"view": "top", "moving": True, "colour": "#2f6fb3"})],
         angle="high", cam=(1.0, 1.1, 0.5, 0.5), chips=[("PEECHE BINA BELT = AAGE WAALE PE", RED, "white", 0)],
         lines=[("papa", "Papa", "राहुल, टक्कर में पीछे बिना बेल्ट वाला आगे वाले के ऊपर आ गिरता है। तुम्हारी बेल्ट मम्मी को भी बचाती है।", ["Rahul, takkar mein PEECHE bina belt waala", "AAGE waale ke upar aa girta hai.", "Tumhari belt MUMMY ko bhi bachati hai."], "father, serious, eyes on the road"),
                ("beta", "Rahul", "ठीक है पापा... क्लिक!", ["Theek hai Papa... CLICK!"], "teenager, sheepish")]),
    # 17 - emotional close, everyone belted
    dict(kind="story", layers=cab("happy", "relief", "happy", "happy", lap=False, booster=True, mummy_belt=True, rahul_belt=True,
                                  mopts={"tear": True}),
         cam=(1.08, 1.0, 0.6, 0.5), chips=[("SAB KI BELT LAGI", "white", "#111", 0)],
         lines=[("mummy", "Mummy", "मुझे लगता था मेरी गोदी सबसे सुरक्षित है...", ["Mujhe lagta tha meri GODI", "sabse surakshit hai..."], "mother, emotional, soft"),
                ("beta", "Rahul", "गोदी प्यार के लिए है, मम्मी। सफ़र के लिए सीट और बेल्ट।", ["GODI pyaar ke liye hai, Mummy.", "SAFAR ke liye seat aur BELT."], "teenager, warm"),
                ("beti", "Gudiya", "और रानी की गद्दी!", ["Aur RAANI ki gaddi!"], "little girl, giggling")]),
    dict(kind="steps", steps_title="GAADI MEIN BACHCHE: YAAD RAKHO",
         steps=["BACHCHE HAMESHA PEECHE", "CHHOTE: CHILD SEAT · BADE: BOOSTER", "GODI SEAT BELT NAHI HAI",
                "EK BELT, EK INSAAN", "AAGE AIRBAG = BACHCHE KO KHATRA", "PEECHE BHI SABKI BELT", "5 MINUTE KA RAASTA BHI"],
         lines=[("narr", "", "बच्चे हमेशा पीछे की सीट पर बैठें। छोटे बच्चे को उसकी उम्र और वज़न की चाइल्ड सीट, थोड़ा बड़ा हो तो बूस्टर सीट, जब तक बड़ी बेल्ट कंधे और जाँघ पर ठीक न बैठे। गोदी सीट बेल्ट नहीं है, झटके में कोई हाथ बच्चे को नहीं रोक सकता। एक बेल्ट में एक ही इंसान। आगे का एयरबैग बच्चे को गंभीर चोट दे सकता है। पीछे बैठे लोग भी बेल्ट लगाएँ। और ये नियम पाँच मिनट के रास्ते पर भी।",
                 ["Bachche HAMESHA peeche.", "Chhote: CHILD SEAT, bade: BOOSTER.", "GODI seat belt nahi hai.", "EK belt, EK insaan.",
                  "Aage AIRBAG bachche ko khatra.", "PEECHE bhi sabki belt.", "5 MINUTE ke raaste pe bhi."], None)]),
    dict(kind="outro", layers=[("bg", "h-colony-road"),
                               ("prop", "car", 980, 905, 1.25, {"view": "side", "lights": False, "colour": "#2f6fb3"}),
                               st("papa", 460, "happy", (1, 0.2), {"pose": "open"}),
                               st("mummy", 1440, "happy", (-1, 0.2)),
                               st("beti", 1620, "happy", (-1, 0.2), {"pose": "stop"}),
                               st("beta", 1800, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.6), outro_title=[("AAPKE BACHCHE KAHAN BAITHTE HAIN?", "white", 84), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर में बच्चे गाड़ी में कहाँ बैठते हैं? कमेंट में बताओ, और ये वीडियो हर माता-पिता को भेजो।",
                 ["Aapke bachche gaadi mein KAHAN baithte hain?", "COMMENT karo, aur ye video har MAATA-PITA ko bhejo."], None)]),
], seo=dict(
    title="Bas 5 Minute Ka Raasta... Gudiya Mummy Ki Godi Mein Aage! 😨🚗 | Raat Ki Kahaani",
    description=("बाज़ार बस पाँच मिनट दूर है। गुड़िया आगे, मम्मी की गोदी में, बिना बेल्ट: 'माँ की गोदी से सेफ़ कुछ नहीं।' "
                 "तभी अचानक एक ऑटो सामने आ गया… आप क्या करते?\n\n"
                 "✅ गाड़ी में बच्चों की सुरक्षा:\n"
                 "1. बच्चे हमेशा पीछे की सीट पर\n"
                 "2. छोटे बच्चे: उम्र और वज़न के हिसाब से चाइल्ड सीट; बड़े: बूस्टर सीट, जब तक बेल्ट कंधे और जाँघ पर ठीक न बैठे\n"
                 "3. गोदी सीट बेल्ट नहीं है; झटके में कोई हाथ बच्चे को नहीं रोक सकता\n"
                 "4. एक बेल्ट में एक ही इंसान, कभी दो नहीं\n"
                 "5. आगे का एयरबैग बच्चे को गंभीर चोट दे सकता है\n"
                 "6. पीछे बैठे लोग भी बेल्ट लगाएँ\n"
                 "7. पाँच मिनट के रास्ते पर भी यही नियम\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #childcarseat #seatbelt #2danimation"),
    tags=["child car seat safety", "raat ki kahani", "hindi animated story", "child on lap in car", "booster seat india",
          "front airbag child", "rear seat belt", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = GODI
