"""RK-78  fake 'pension office' call: "your pension stops tomorrow, tell me the OTP for your Jeevan Pramaan" (storyboard: storyboards/rk78_pension_band_hogi_call.md)

About an elder's trust and a family that listens patiently. Advice: pension offices and banks never ask for OTP / Aadhaar /
bank details on a call; Jeevan Pramaan is done at the bank, a CSC, the official face-authentication app, or a doorstep service
you book yourself; hang up, involve family, report at 1930 / cybercrime.gov.in."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

DAY = (255, 236, 200, 0.06)


def ghar(*actors):
    return [("bg", "flat-day")] + list(actors)


STORY = dict(slug="rk78_pension_band_hogi_call", thumb=dict(scene=2, face=("kaka", "shock", 1660, 600, 1.0),
                                                            text=[("'PENSION KAL SE BAND!'", "white", 110), ("OTP DOGE?", RED, 150)]),
             scenes=[
    # 1 - hook: the call has already started
    dict(kind="story", layers=ghar(("actor", "kaka", 700, 600, 0.62, "shock", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "dadi", 1000, 610, 0.6, "worried", (-1, 0.2), {"pose": "clasp"})),
         tint=DAY, cam=(1.0, 1.08, 0.45, 0.5), chips=[("SUBAH 10:15 · DADAJI KA FONE", "white", "#111", 0)], fx=[("phone_ring", 0.0, -10)],
         title=[("SUBAH 10:15", "white", 110), ("PENSION KAL SE BAND?", YEL, 100)],
         lines=[("kaka", "Dadaji", "हाँ, मैं ही रामेश्वर दयाल बोल रहा हूँ... क्या? मेरी पेंशन कल से बंद?", ["Haan, main hi RAMESHWAR DAYAL bol raha hoon...", "Kya? Meri PENSION kal se band?"], "old man on the phone, polite, then alarmed"),
                ("dadi", "Dadi", "किसका फ़ोन है जी? इतना घबरा क्यों गए?", ["KISKA phone hai ji?", "Itna GHABRA kyun gaye?"], "grandmother, worried, soft")]),
    # 2 - the caller, big on screen
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("prop", "i-call", 960, 470, 0.86, {"name": "PENSION OFFICE", "number": "+91 7xxxx xx419", "note": "Unknown number"})],
         cam=(1.0, 1.1, 0.5, 0.45), chips=[("PENSION OFFICE... YA KOI AUR?", RED, "white", 0.3)],
         lines=[("nakli", "Caller", "सर, आपका जीवन प्रमाण एक्सपायर हो गया है। आज अपडेट नहीं हुआ, तो कल से पेंशन बंद।", ["Sir, aapka JEEVAN PRAMAAN expire ho gaya hai.", "Aaj update nahi hua, to KAL se pension band."], "smooth overly polite caller, fake official tone, hurried"),
                ("nakli", "Caller", "मैं एक ओटीपी भेज रहा हूँ, बस वो बता दीजिए, दो मिनट का काम है।", ["Main ek OTP bhej raha hoon,", "bas woh BATA dijiye, do minute ka kaam hai."], "caller, sweet and pushy")]),
    # 3 - Dadaji won't call his son: "he'll scold me"
    dict(kind="story", layers=ghar(("actor", "kaka", 860, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "dadi", 1140, 610, 0.6, "worried", (-1, 0.2), {"pose": "point", "dir": -1})),
         tint=DAY, cam=(1.08, 1.0, 0.55, 0.5), chips=[("SMS: OTP 481902 · DO NOT SHARE", "white", "#111", 0.4)],
         lines=[("dadi", "Dadi", "पहले राजू को फ़ोन कर लो।", ["Pehle RAJU ko phone kar lo."], "grandmother, firm, gentle"),
                ("kaka", "Dadaji", "अरे नहीं, वो फिर डाँटेगा, 'पापा, आपको कुछ नहीं आता'। मैं ख़ुद कर लूँगा।", ["Arre nahi, woh phir DAANTEGA,", "'Papa, aapko kuch NAHI aata.'", "Main KHUD kar loonga."], "old man, hurt pride, stubborn"),
                ("nakli", "Caller", "सर, जल्दी! दस मिनट में लिंक बंद हो जाएगा!", ["Sir, JALDI!", "DUS minute mein link band ho jaayega!"], "caller on speaker, pressuring, impatient")]),
    dict(kind="choice", hold=2.8, a=("OTP BATA DO", "pension ka sawaal hai"), b=("GHAR MEIN POOCHHO", "ruko, fone hold pe"),
         lines=[("narr", "", "आप दादाजी होते तो क्या करते? पेंशन बचाने के लिए ओटीपी बता देते... या रुककर घर वालों से पूछते?",
                 ["Aap Dadaji hote to kya karte?", "Pension bachaane ko OTP bata dete...", "ya RUKKAR ghar walon se POOCHHTE?"], ASK)]),
    # 5 - light beat: Gudiya's school rule
    dict(kind="story", layers=ghar(("actor", "beti", 1100, 700, 0.48, "happy", (-1, 0.2), {"pose": "point", "dir": -1, "move": (-140, 0, 0, 0.4), "walk": True}),
                                   ("actor", "kaka", 640, 600, 0.62, "happy", (1, 0.2), {"pose": "phone"})),
         tint=DAY, cam=(1.0, 1.1, 0.4, 0.55),
         lines=[("beti", "Gudiya", "दादाजी! ओटीपी मतलब 'ओनली टू पॉकेट', अपनी जेब में रखो! मैडम ने सिखाया!", ["Dadaji! OTP matlab 'ONLY TO POCKET',", "apni JEB mein rakho!", "Madam ne SIKHAYA!"], "little girl running in, bossy and sweet"),
                ("kaka", "Dadaji", "हा हा, अच्छा? होल्ड कीजिए जी... गुड़िया, भैया को बुला।", ["Ha ha, ACHCHHA? HOLD kijiye ji...", "Gudiya, BHAIYA ko bula."], "old man chuckling, a little unsure now")]),
    # 6 - reveal: Rahul reads the SMS
    dict(kind="story", layers=ghar(("actor", "beta", 820, 610, 0.6, "shock", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "kaka", 1100, 600, 0.62, "shock", (-1, 0.2), {"pose": "cheeks"})),
         tint=(80, 0, 0, 0.2), red=True, cam=(1.0, 1.14, 0.5, 0.45), chips=[("OTP = ₹1,84,000 TRANSFER!", RED, "white", 0.2)],
         lines=[("beta", "Rahul", "दादाजी, ये ओटीपी पेंशन का नहीं है! लिखा है: एक लाख चौरासी हज़ार ट्रांसफ़र के लिए।", ["Dadaji, ye OTP pension ka NAHI hai!", "Likha hai: ek lakh CHAURAASI hazaar TRANSFER ke liye."], "college boy, shocked, reading the SMS aloud"),
                ("kaka", "Dadaji", "हे भगवान... मेरी सारी जमा पूँजी उसी खाते में है।", ["Hey BHAGWAN...", "meri SAARI jama poonji usi khaate mein hai."], "old man, shaken, whispering")]),
    # 7 - escalation: the caller switches tactics
    dict(kind="story", layers=[("bg", "flat-day:blur"), ("prop", "i-call", 960, 470, 0.86, {"name": "PENSION OFFICE", "number": "+91 7xxxx xx419", "note": "On speaker"})],
         cam=(1.1, 1.0, 0.5, 0.45), chips=[("AB NAYA JAAL", RED, "white", 0.2)],
         lines=[("nakli", "Caller", "ठीक है सर, ओटीपी मत दीजिए। मैं अपना एजेंट घर भेज देता हूँ।", ["Theek hai sir, OTP mat dijiye.", "Main apna AGENT ghar bhej deta hoon."], "caller, switching to extra sweet"),
                ("nakli", "Caller", "बस उसकी मशीन पर अँगूठा लगा दीजिए। घर बैठे जीवन प्रमाण!", ["Bas uski MACHINE pe angootha laga dijiye.", "GHAR baithe Jeevan Pramaan!"], "caller, salesman-like, too friendly")]),
    dict(kind="story", layers=ghar(("actor", "kaka", 600, 600, 0.62, "relief", (1, 0.2), {"pose": "open"}),
                                   ("actor", "beta", 880, 610, 0.6, "worried", (-1, 0.2), {"pose": "phone"}),
                                   ("actor", "dadi", 1160, 610, 0.6, "worried", (-1, 0.2))),
         tint=DAY, cam=(1.0, 1.06, 0.35, 0.5), angle="low",
         lines=[("kaka", "Dadaji", "ये तो अच्छा है बेटा। घर आकर कर देगा, बैंक नहीं जाना पड़ेगा।", ["Ye to ACHCHHA hai beta.", "GHAR aakar kar dega, bank nahi jaana padega."], "old man, relieved, trusting")]),
    dict(kind="choice", hold=2.8, a=("AGENT KO BULAO", "angootha hi to lagana hai"), b=("KHUD BOOK KARO", "bank ya daakghar se"),
         lines=[("narr", "", "आप क्या करते? फ़ोन वाले का एजेंट घर बुलाते... या डोरस्टेप सेवा ख़ुद, बैंक से बुक करते?",
                 ["Aap kya karte?", "Phone wale ka AGENT ghar bulaate...", "ya doorstep seva KHUD, bank se book karte?"], ASK)]),
    # 10 - Rahul hangs up and explains, patiently
    dict(kind="story", layers=ghar(("actor", "beta", 900, 610, 0.6, "worried", (-1, 0.2), {"pose": "stop"}),
                                   ("actor", "kaka", 640, 600, 0.62, "worried", (1, 0.2))),
         tint=DAY, cam=(1.06, 1.0, 0.55, 0.5), chips=[("FONE KATA", "white", "#111", 0.0)],
         lines=[("beta", "Rahul", "डोरस्टेप सेवा असली होती है, दादाजी, पर वो हम ख़ुद बुक करते हैं: बैंक, डाकघर या सरकारी ऐप से।", ["Doorstep seva ASLI hoti hai, Dadaji,", "par woh hum KHUD book karte hain:", "BANK, daakghar ya sarkari app se."], "college boy, patient, kind, explaining slowly"),
                ("beta", "Rahul", "अनजान कॉल करके कोई एजेंट नहीं भेजता। वो मशीन आपके अँगूठे से खाता खाली कर सकती है।", ["ANJAAN call karke koi agent nahi bhejta.", "Woh machine aapke ANGOOTHE se khaata khaali kar sakti hai."], "college boy, serious, gentle")]),
    # 11 - reveal 2: the "agent" shows up anyway
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "ajnabi", 900, 600, 0.62, "happy", (1, 0.2), {"pose": "gesture"})],
         iris=(960, 520, 430), tint=(0, 0, 0, 0.15), cam=(1.0, 1.06, 0.5, 0.45), chips=[("DARWAZE PE 'AGENT'", RED, "white", 0.2)], fx=[("knock", 0.1)],
         lines=[("ajnabi", "'Agent'", "जीवन प्रमाण वाला एजेंट हूँ। दादाजी का अँगूठा लगवाना है, बस एक मिनट।", ["JEEVAN PRAMAAN wala agent hoon.", "Dadaji ka ANGOOTHA lagwana hai, bas ek minute."], "man outside the door, fake friendly, soft"),
                ("beta", "Rahul", "हमने किसी को नहीं बुलाया। जाइए, वरना पुलिस को बुलाता हूँ।", ["Humne KISI ko nahi bulaya.", "Jaaiye, warna POLICE ko bulaata hoon."], "college boy through the closed door, firm")]),
    # 12 - he hurries off; Rahul reports at 1930
    dict(kind="story", layers=ghar(("actor", "beta", 760, 610, 0.6, "worried", (1, 0.2), {"pose": "phone"}),
                                   ("actor", "kaka", 1040, 600, 0.62, "worried", (-1, 0.2), {"pose": "clasp"}),
                                   ("actor", "beti", 1260, 700, 0.48, "worried", (-1, 0.2))),
         tint=DAY, cam=(1.0, 1.08, 0.5, 0.5), chips=[("1930 · CYBER HELPLINE", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "एक नौ तीन शून्य? हमें एक फ़्रॉड कॉल आया था, और एक नकली एजेंट घर भी आया। नंबर नोट कर लीजिए।", ["1930? Humein ek FRAUD call aaya tha,", "aur ek NAKLI agent ghar bhi aaya.", "NUMBER note kar lijiye."], "college boy on the phone, clear, calm"),
                ("kaka", "Dadaji", "और अगर कभी पैसे कट जाएँ तो?", ["Aur agar kabhi PAISE kat jaayein to?"], "old man, anxious"),
                ("beta", "Rahul", "तो फ़ौरन एक नौ तीन शून्य और बैंक, जितनी जल्दी, उतना अच्छा।", ["To FAURAN 1930 aur BANK,", "jitni jaldi, utna achchha."], "college boy, reassuring")]),
    # 13 - evening: Papa comes home; Dadaji's hurt comes out
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "papa", 1100, 610, 0.62, "worried", (-1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 760, 600, 0.62, "sad", (1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.1, 0.5, 0.5), chips=[("SHAAM 7:30 · PAPA GHAR AAYE", "white", "#111", 0)],
         lines=[("papa", "Papa", "पापा, आपने मुझे फ़ोन क्यों नहीं किया?", ["Papa, aapne mujhe PHONE kyun nahi kiya?"], "son in his fifties, worried, a little sharp"),
                ("kaka", "Dadaji", "तुम डाँटते हो, राजू। लगता है बूढ़ा बेवकूफ़ हो गया है।", ["Tum DAANTTE ho, Raju.", "Lagta hai BOODHA bewakoof ho gaya hai."], "old man, quiet, hurt, eyes down")]),
    # 14 - emotional close: the son listens
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "papa", 960, 610, 0.62, "sad", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "kaka", 720, 600, 0.62, "relief", (1, 0.2)),
                               ("actor", "beta", 1220, 620, 0.58, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.1, 1.0, 0.5, 0.5),
         lines=[("papa", "Papa", "सॉरी पापा, ग़लती मेरी है। आज से आप कुछ भी पूछो, मैं पहले पूरा सुनूँगा।", ["SORRY Papa, galti MERI hai.", "Aaj se aap kuch bhi poochho,", "main pehle POORA sunoonga."], "son, softening, emotional, sincere"),
                ("beta", "Rahul", "और दादाजी बेवकूफ़ नहीं हैं। उन्होंने रुककर पूछा, यही सबसे बड़ी समझदारी है।", ["Aur Dadaji BEWAKOOF nahi hain.", "Unhone RUKKAR poochha,", "yahi sabse badi SAMAJHDAARI hai."], "college boy, warm, proud of his grandfather")]),
    # 15 - next day at the bank: the real way
    dict(kind="story", layers=[("bg", "i-bank"),
                               ("actor", "aurat", 1640, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "kaka", 1100, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "beta", 860, 610, 0.58, "happy", (1, 0.2))],
         cam=(1.0, 1.08, 0.65, 0.5), chips=[("AGLE DIN · BANK · PENSION SECTION", "white", "#111", 0)],
         lines=[("aurat", "Bank Manager", "दादाजी, जीवन प्रमाण साल में एक बार, नवंबर में होता है: यहाँ बैंक में, कॉमन सर्विस सेंटर पर, या सरकारी ऐप पर चेहरा दिखाकर।", ["Dadaji, Jeevan Pramaan saal mein EK baar, NOVEMBER mein:", "yahaan BANK mein, CSC pe,", "ya sarkari APP pe chehra dikhakar."], "friendly bank manager, clear, patient"),
                ("aurat", "Bank Manager", "और हम कभी फ़ोन पर ओटीपी, आधार या खाता नंबर नहीं माँगते। 'कल पेंशन बंद' वाली धमकी झूठी है।", ["Aur hum kabhi PHONE pe OTP, Aadhaar ya khaata number NAHI maangte.", "'Kal pension band' wali dhamki JHOOTHI hai."], "bank manager, firm and kind")]),
    # 16 - light end
    dict(kind="story", layers=[("bg", "i-bank"),
                               ("actor", "beti", 760, 700, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               ("actor", "kaka", 1000, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 1260, 610, 0.58, "happy", (-1, 0.2))],
         cam=(1.08, 1.0, 0.4, 0.5), chips=[("JEEVAN PRAMAAN JAMA HO GAYA", "#2fb35a", "white", 0)],
         lines=[("beti", "Gudiya", "दादाजी, ओटीपी का मतलब?", ["Dadaji, OTP ka MATLAB?"], "little girl, quizzing, cheeky"),
                ("kaka", "Dadaji", "ओनली टू पॉकेट! और अनजान एजेंट?", ["ONLY TO POCKET!", "Aur ANJAAN agent?"], "old man, proud, playing along"),
                ("beti", "Gudiya", "नो एंट्री!", ["NO ENTRY!"], "little girl shouting happily; everyone laughs")]),
    dict(kind="steps", steps_title="PENSION FRAUD SE BACHO",
         steps=["PENSION OFFICE OTP NAHI MAANGTA", "OTP, AADHAAR, PIN: KISI KO NAHI", "'KAL BAND' KI DHAMKI = FRAUD", "FONE KAATO · GHAR MEIN BATAO",
                "JEEVAN PRAMAAN: BANK / CSC / APP", "DOORSTEP SEVA KHUD BOOK KARO", "FRAUD? TURANT 1930", "BUZURGON KI BAAT DHYAAN SE SUNO"],
         lines=[("narr", "", "पेंशन दफ़्तर या बैंक कभी फ़ोन पर ओटीपी, आधार, पिन या खाता नंबर नहीं माँगते। 'कल से पेंशन बंद' जैसी जल्दबाज़ी वाली धमकी धोखे की पहचान है। फ़ोन काटिए और घर वालों को बताइए। जीवन प्रमाण बैंक में, कॉमन सर्विस सेंटर पर या सरकारी जीवन प्रमाण ऐप से होता है; डोरस्टेप सेवा हो, तो ख़ुद बैंक या डाकघर से बुक कीजिए, फ़ोन करने वाले के एजेंट को नहीं। धोखा हो तो तुरंत एक नौ तीन शून्य या साइबर क्राइम पोर्टल। और बच्चों, बुज़ुर्गों की बात धैर्य से सुनो, ताकि वो डरें नहीं, पूछें।",
                 ["Pension office OTP NAHI maangta.", "OTP, AADHAAR, PIN: kisi ko NAHI.", "'Kal BAND' ki dhamki = FRAUD.", "Fone KAATO, ghar mein BATAO.",
                  "Jeevan Pramaan: BANK, CSC ya APP.", "DOORSTEP seva KHUD book karo.", "Fraud? Turant 1930.", "BUZURGON ki baat dhyaan se SUNO."], None)]),
    dict(kind="outro", layers=[("bg", "i-bank"),
                               ("actor", "papa", 600, 610, 0.58, "happy", (1, 0.2)),
                               ("actor", "kaka", 840, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 1060, 610, 0.58, "happy", (1, 0.2)),
                               ("actor", "beta", 1280, 610, 0.58, "happy", (-1, 0.2), {"pose": "stop"}),
                               ("actor", "beti", 1460, 700, 0.46, "happy", (-1, 0.2))],
         cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKE DADA-DADI KO", "white", 100), ("YE VIDEO DIKHAO", YEL, 130)],
         lines=[("narr", "", "क्या आपके घर के बुज़ुर्गों को कभी ऐसा कॉल आया है? कमेंट में बताइए, और ये वीडियो उन्हें ज़रूर दिखाइए।",
                 ["Kya aapke ghar ke BUZURGON ko aisa call aaya hai?", "COMMENT mein batao, aur ye video unhe DIKHAO."], None)]),
], seo=dict(
    title="'Kal Se Pension Band!' Dadaji Ko Call, OTP Doge? 📞👴 Jeevan Pramaan Fraud | Raat Ki Kahaani",
    description=("सुबह 10:15, दादाजी को 'पेंशन ऑफ़िस' से फ़ोन: 'आपका जीवन प्रमाण एक्सपायर हो गया, कल से पेंशन बंद, बस ओटीपी बता दीजिए।' "
                 "दादाजी बेटे को नहीं बताना चाहते, 'वो डाँटेगा'। फिर कॉल करने वाला कहता है, 'एजेंट घर भेजता हूँ, बस अँगूठा लगा दीजिए।' आप क्या करते?\n\n"
                 "✅ पेंशन / जीवन प्रमाण फ़्रॉड से बचें:\n"
                 "1. पेंशन दफ़्तर या बैंक कभी फ़ोन पर ओटीपी, आधार, पिन या खाता नंबर नहीं माँगते\n"
                 "2. 'कल से पेंशन बंद' जैसी जल्दबाज़ी वाली धमकी = धोखे की पहचान\n"
                 "3. फ़ोन काटिए, घर वालों को बताइए; ओटीपी किसी को नहीं\n"
                 "4. जीवन प्रमाण (लाइफ़ सर्टिफ़िकेट): बैंक शाखा, कॉमन सर्विस सेंटर, या सरकारी Jeevan Pramaan ऐप (फ़ेस ऑथेंटिकेशन)\n"
                 "5. डोरस्टेप सेवा ख़ुद बुक करें (बैंक / डाकघर / आधिकारिक ऐप); अनजान कॉलर का भेजा 'एजेंट' नहीं\n"
                 "6. धोखा हो तो तुरंत 1930 या cybercrime.gov.in, और अपने बैंक को\n"
                 "7. जीवन प्रमाण देर से जमा हो, तो जमा करते ही रुकी पेंशन फिर चालू होती है\n"
                 "8. परिवार: बुज़ुर्गों की बात धैर्य से सुनें, ताकि वो डरें नहीं, पूछें\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #pensionfraud #jeevanpramaan #2danimation"),
    tags=["pension fraud call", "raat ki kahani", "hindi animated story", "jeevan pramaan scam", "life certificate pensioner",
          "fake doorstep agent", "senior citizen safety", "suspense story hindi", "moral story hindi", "1930 helpline"]))
