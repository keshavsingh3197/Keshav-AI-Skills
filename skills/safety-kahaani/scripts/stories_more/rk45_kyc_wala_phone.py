"""RK-45  'Your SIM/bank KYC expires tonight, install this app': Dadi alone at home, a remote-access app and a code
(storyboard: storyboards/rk45_kyc_wala_phone.md)
Safety lines follow RBI / DoT / I4C advice: banks and telecom companies never ask for OTP, PIN or a KYC update on a
call, and never ask you to install a screen-share / remote-access app (AnyDesk, TeamViewer, QuickSupport); hang up and
go to the branch or the official app; money lost: 1930 or cybercrime.gov.in at once; suspected fraud calls/SMS:
report on Sanchar Saathi (Chakshu)."""
import stories as S
from stories import YEL, RED, NIGHT, ASK

DOP = (255, 200, 120, 0.08)  # warm afternoon light


def phone_close(mode, bg="flat-day:blur", **o):
    return [("bg", bg), ("prop", "b-phone", 960, 540, 0.88, dict(mode=mode, **o))]


STORY = dict(slug="rk45_kyc_wala_phone", thumb=dict(scene=3, face=("dadi", "worried", 1660, 600, 1.0),
                                                    text=[("'AAJ RAAT KYC BAND!'", "white", 120), ("CODE BATAOGE?", RED, 140)]),
             scenes=[
    # 1 - hook: Dadi alone, a call that frightens her
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 900, 620, 0.64, "worried", (1, 0.2), {"pose": "phone"})],
         tint=DOP, cam=(1.0, 1.12, 0.47, 0.45), chips=[("DOPAHAR 3:10 · DADI GHAR PE AKELI", "white", "#111", 0)], fx=[("phone_ring", 0.0, -8)],
         title=[("DOPAHAR 3:10", "white", 110), ("'SIM BAND HO JAAYEGA'", YEL, 100)],
         lines=[("dadi", "Dadi", "मेरा सिम आज रात बंद हो जाएगा? पर बेटा, मैंने तो कुछ किया ही नहीं!", ["Mera SIM aaj raat BAND ho jaayega?", "Par beta, maine to KUCH kiya hi nahi!"], "grandmother on the phone, alarmed, confused")]),
    # 2 - the caller
    dict(kind="story", layers=[("bg", "office-night:blur"),
                               ("actor", "nakli", 960, 560, 1.15, "happy", (1, 0.1), {"pose": "phone"})],
         cam=(1.0, 1.08, 0.5, 0.42), chips=[("'ROHIT · KYC DEPARTMENT'", RED, "white", 0)],
         lines=[("nakli", "Rohit (Caller)", "मैडम, आपका केवाईसी एक्सपायर है। आज रात बारह बजे सिम और बैंक खाता, दोनों बंद।", ["Madam, aapka KYC EXPIRE hai.", "Aaj raat BAARAH baje SIM aur BANK khaata, dono band."], "scam caller, smooth, polite, urgent"),
                ("nakli", "Rohit (Caller)", "घबराइए मत, मैं अभी अपडेट कर देता हूँ। बस 'क्विक सपोर्ट' ऐप डाउनलोड कीजिए।", ["Ghabraiye mat, main ABHI update kar deta hoon.", "Bas 'QUICK SUPPORT' app download kijiye."], "scam caller, soothing")]),
    # 3 - the app, then the code
    dict(kind="story", layers=phone_close("code"),
         cam=(1.0, 1.1, 0.5, 0.5), chips=[("APP INSTALL HO GAYA · 9 NUMBER KA CODE", RED, "white", 0)],
         lines=[("dadi", "Dadi", "हाँ बेटा, इंस्टॉल हो गया। अब कोई नौ नंबर आ रहे हैं... चार, आठ, दो...", ["Haan beta, INSTALL ho gaya.", "Ab koi NAU number aa rahe hain...", "chaar, aath, do..."], "grandmother reading slowly, squinting"),
                ("beti", "Gudiya", "दादी! मैं आ गई!", ["DADI! Main aa gayi!"], "girl calling out cheerfully from the door")]),
    # 4 - Gudiya walks in on it
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 760, 620, 0.64, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 1360, 720, 0.46, "worried", (-1, 0.2), {"move": (-200, 0, 0, 0.5), "walk": True})],
         tint=DOP, cam=(1.0, 1.1, 0.6, 0.5), chips=[("SCHOOL SE WAAPAS · GUDIYA", "white", "#111", 0)], fx=[("door_open", 0.0, -8)],
         lines=[("beti", "Gudiya", "दादी, ये कौन सा ऐप है? किससे बात कर रही हो?", ["Dadi, ye KAUN sa app hai?", "KISSE baat kar rahi ho?"], "girl, suspicious, dropping her school bag"),
                ("dadi", "Dadi", "श्श्! केवाईसी वाले भैया हैं, बस ये नंबर माँग रहे हैं, वरना सिम बंद।", ["Shh! KYC wale bhaiya hain,", "bas ye NUMBER maang rahe hain, warna SIM band."], "grandmother whispering, hurried")]),
    dict(kind="choice", hold=2.8, a=("CODE BATA DO", "warna aaj raat SIM band"), b=("CALL KAATO, KHUD CHECK", "phone pe KYC hota hi nahi"),
         lines=[("narr", "", "आप क्या करते? वो नौ नंबर बता देते... या कॉल काटकर ख़ुद जाँच?",
                 ["Aap kya karte?", "Wo NAU number bata dete...", "ya CALL kaat ke KHUD jaanch?"], ASK)]),
    # 6 - Gudiya cuts the call and uninstalls
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "beti", 820, 720, 0.48, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "dadi", 1120, 620, 0.64, "shock", (-1, 0.2), {"pose": "cheeks"})],
         tint=DOP, cam=(1.04, 1.2, 0.5, 0.5), chips=[("CALL KATA · APP UNINSTALL", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "कॉल कट! और ये ऐप डिलीट। दादी, ये रिमोट कंट्रोल ऐप है। वो कोड मिलते ही आपका फ़ोन उनके हाथ में।", ["Call KAT! Aur ye app DELETE.", "Dadi, ye REMOTE CONTROL app hai.", "Wo CODE milte hi aapka phone unke HAATH mein."], "girl, quick, firm"),
                ("dadi", "Dadi", "मेरा फ़ोन... उनके हाथ में? यहाँ बैठे-बैठे?", ["Mera phone... UNKE haath mein?", "YAHAN baithe-baithe?"], "grandmother, stunned")]),
    # 7 - reveal 1: what the code would have done
    dict(kind="story", layers=phone_close("remote", bg="flat-day:blur"),
         tint=(80, 0, 0, 0.12), cam=(1.0, 1.14, 0.5, 0.5), chips=[("AGAR CODE DE DETIN TO...", RED, "white", 0)],
         lines=[("beti", "Gudiya", "ऐसे, दादी। उनकी उँगली, आपकी स्क्रीन। बैंक ऐप खुलता, ओटीपी उनको दिखता, और पैसे भेजो दब जाता।", ["Aise, Dadi. UNKI ungli, AAPKI screen.", "BANK app khulta, OTP unko dikhta,", "aur 'SEND' dab jaata."], "girl, explaining slowly, serious")]),
    # 8 - light beat: the caller rings back, Dadi answers him
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 860, 620, 0.66, "angry", (1, 0.15), {"pose": "phone"}),
                               ("actor", "beti", 1280, 720, 0.48, "happy", (-1, 0.2), {"pose": "cheeks"})],
         tint=DOP, cam=(1.06, 1.26, 0.48, 0.42), chips=[("WAHI NUMBER · PHIR SE CALL", "white", "#111", 0)], fx=[("phone_ring", 0.0, -8)],
         lines=[("nakli", "Rohit (Caller)", "मैडम, कॉल क्यों काटी? अब आपका नंबर पुलिस केस में जाएगा!", ["Madam, call KYUN kaati?", "Ab aapka number POLICE CASE mein jaayega!"], "scam caller, angry, threatening"),
                ("dadi", "Dadi", "बेटा, पहले अपनी दादी से पूछ के आओ, सिम का केवाईसी फ़ोन पे होता है क्या!", ["Beta, pehle apni DADI se poochh ke aao,", "SIM ka KYC PHONE pe hota hai kya!"], "grandmother, fierce, then slamming the call, comic")]),
    # 9 - evening: Papa wants to just block and forget
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "papa", 760, 620, 0.64, "worried", (1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 1080, 620, 0.64, "sad", (-1, 0.2)),
                               ("actor", "beti", 1340, 720, 0.46, "worried", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.1, 0.45, 0.5), chips=[("SHAAM 7 BAJE · PAPA GHAR AAYE", "white", "#111", 0)],
         lines=[("papa", "Papa", "चलो, भगवान का शुक्र है। नंबर ब्लॉक करो और भूल जाओ, कौन शिकायत के चक्कर में पड़े।", ["Chalo, BHAGWAN ka shukr hai.", "Number BLOCK karo aur bhool jaao,", "kaun SHIKAYAT ke chakkar mein pade."], "father, relieved, tired")]),
    dict(kind="choice", hold=2.6, a=("BLOCK KARO, BHOOL JAO", "apna to bach gaya"), b=("REPORT KARO: CHAKSHU", "number band ho, doosre bachein"),
         lines=[("narr", "", "आप क्या करते? बस ब्लॉक करके भूल जाते... या उस नंबर की रिपोर्ट करते?",
                 ["Aap kya karte?", "Bas BLOCK karke bhool jaate...", "ya us number ki REPORT karte?"], ASK)]),
    # 11 - reveal 2: Verma Uncle, same caller, yesterday
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "driver", 1180, 620, 0.64, "sad", (-1, 0.2), {"pose": "clasp", "sweat": True}),
                               ("actor", "papa", 820, 620, 0.64, "shock", (1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.2, 0.62, 0.45), chips=[("VERMA UNCLE · KAL ISI NUMBER SE CALL", RED, "white", 0)], fx=[("knock", 0.0, -8)],
         lines=[("driver", "Verma Uncle", "शर्मा जी, कल मुझे यही केवाईसी वाला फ़ोन आया था। मैंने कोड दे दिया। दो लाख चालीस हज़ार चले गए।", ["Sharma ji, kal mujhe yahi KYC wala phone aaya tha.", "Maine CODE de diya.", "Do lakh CHAALIS hazaar chale gaye."], "neighbour man, broken, ashamed"),
                ("driver", "Verma Uncle", "एक घंटे में उन्नीस-तीस पर फ़ोन किया, तो कुछ पैसे रुक गए। काश किसी ने ये नंबर पहले रिपोर्ट किया होता।", ["Ek ghante mein 1930 pe phone kiya, to KUCH paise ruk gaye.", "Kaash kisi ne ye number PEHLE report kiya hota."], "neighbour man, quiet")]),
    # 12 - Rahul reports it on Chakshu while Papa calls the bank
    dict(kind="story", layers=phone_close("report", bg="flat-night:blur"),
         cam=(1.0, 1.1, 0.5, 0.5), chips=[("SANCHAR SAATHI · CHAKSHU PE REPORT", YEL, "#111", 0)],
         lines=[("beta", "Rahul", "संचार साथी पर चक्षु में नंबर और समय डाल दिया। ऐसी रिपोर्ट से फ़्रॉड नंबर बंद होते हैं।", ["Sanchar Saathi pe CHAKSHU mein number aur samay daal diya.", "Aisi REPORT se fraud number BAND hote hain."], "teen boy, focused, typing"),
                ("beta", "Rahul", "और अंकल, आपकी शिकायत cybercrime.gov.in पर भी लिखवाते हैं, आज ही।", ["Aur Uncle, aapki shikayat CYBERCRIME.GOV.IN pe bhi", "likhwaate hain, AAJ hi."], "teen boy, kind")]),
    # 13 - next morning: a 'KYC link' SMS
    dict(kind="story", layers=phone_close("sms", bg="flat-day:blur",
                                          lines=(("AD-KYCUPD", "Dear customer KYC pending. A/c block TONIGHT. Update: bit.ly/kyc-upd8"),
                                                 ("MOM", "Breakfast table pe hai"))),
         cam=(1.0, 1.08, 0.5, 0.45), chips=[("AGLI SUBAH · NAYA SMS", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "अब ये मैसेज! बैंक वाला केवाईसी। इस लिंक से कर लेती हूँ, ब्रांच कौन जाए धूप में।", ["Ab ye MESSAGE! Bank wala KYC.", "Is LINK se kar leti hoon,", "BRANCH kaun jaaye dhoop mein."], "grandmother, grumbling, finger over the link")]),
    dict(kind="choice", hold=2.6, a=("LINK SE KYC", "ghar baithe, 2 minute"), b=("BRANCH YA OFFICIAL APP", "link nahi kholna"),
         lines=[("narr", "", "आप क्या करते? मैसेज के लिंक से केवाईसी... या बैंक की ब्रांच और असली ऐप?",
                 ["Aap kya karte?", "Message ke LINK se KYC...", "ya bank ki BRANCH aur ASLI app?"], ASK)]),
    # 15 - the bank branch: reveal 3
    dict(kind="story", layers=[("bg", "b-bank"),
                               ("actor", "teacher", 1180, 600, 0.6, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "dadi", 820, 640, 0.62, "worried", (1, 0.2)),
                               ("actor", "beti", 600, 720, 0.46, "happy", (1, 0.2))],
         cam=(1.0, 1.1, 0.55, 0.5), chips=[("SAHYOG BANK · BRANCH MANAGER", "white", "#111", 0)],
         lines=[("teacher", "Bank Manager", "माँजी, आपका केवाईसी बिलकुल ठीक है। वो लिंक नक़ली पेज खोलता, जो पिन और ओटीपी माँगता।", ["Maanji, aapka KYC bilkul THEEK hai.", "Wo LINK nakli page kholta,", "jo PIN aur OTP maangta."], "bank manager, warm, clear"),
                ("teacher", "Bank Manager", "बैंक कभी फ़ोन पर ओटीपी, पिन, या कोई ऐप नहीं माँगता। केवाईसी सिर्फ़ ब्रांच में या हमारे असली ऐप में।", ["Bank KABHI phone pe OTP, PIN, ya koi APP nahi maangta.", "KYC sirf BRANCH mein ya hamare ASLI app mein."], "bank manager, firm")]),
    # 16 - SIM KYC myth + Dadi's 'cyber' upgrade (light)
    dict(kind="story", layers=[("bg", "b-bank"),
                               ("actor", "dadi", 900, 560, 0.85, "happy", (1, 0.1), {"pose": "gesture"}),
                               ("actor", "beti", 1400, 660, 0.62, "happy", (-1, 0.1), {"pose": "cheeks"})],
         cam=(1.04, 1.18, 0.55, 0.42), chips=[("SIM KA KYC: EK BAAR, DUKAAN PE · PHONE PE KABHI NAHI", YEL, "#111", 0)],
         lines=[("beti", "Gudiya", "और सिम का केवाईसी तो सिम लेते वक़्त दुकान पर एक बार होता है। फ़ोन पे कभी नहीं।", ["Aur SIM ka KYC to sim lete waqt", "DUKAAN pe EK baar hota hai. Phone pe KABHI nahi."], "girl, proud, explaining"),
                ("dadi", "Dadi", "आज से मैं साइबर दादी! किटी पार्टी में सबको यही सिखाऊँगी।", ["Aaj se main CYBER DADI!", "KITTY PARTY mein sabko yahi sikhaungi."], "grandmother, delighted, laughing")]),
    # 17 - warm close at home
    dict(kind="story", layers=[("bg", "flat-night"),
                               ("actor", "dadi", 700, 620, 0.62, "relief", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 940, 720, 0.46, "happy", (-1, 0.2)),
                               ("actor", "papa", 1200, 620, 0.62, "happy", (-1, 0.2)),
                               ("actor", "beta", 1440, 630, 0.6, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.08, 0.5, 0.5), chips=[("RAAT KA KHAANA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "मैं डर गई थी, इसलिए सुनती चली गई। ये छोटी सी आई और मेरी जमा-पूँजी बचा ली।", ["Main DAR gayi thi, isliye sunti chali gayi.", "Ye CHHOTI si aayi aur meri JAMA-POONJI bacha li."], "grandmother, emotional, stroking Gudiya's head"),
                ("papa", "Papa", "और कल से पूरे घर का नियम: कोई डराए, जल्दी मचाए, तो कॉल काटो और हमें बताओ।", ["Aur kal se poore ghar ka niyam: koi DARAAYE, JALDI machaaye,", "to CALL kaato aur HUMEIN batao."], "father, warm, firm")]),
    dict(kind="steps", steps_title="KYC CALL: YAAD RAKHO",
         steps=["BANK / SIM: PHONE PE KYC NAHI", "CALL PE KOI APP INSTALL NAHI", "CODE, OTP, PIN KISI KO NAHI", "DARAAYE / JALDI? CALL KAATO",
                "KYC: BRANCH YA ASLI APP", "SMS KA LINK MAT KHOLO", "PAISE KATE? TURANT 1930", "FRAUD CALL: CHAKSHU PE REPORT"],
         lines=[("narr", "", "बैंक या सिम कंपनी फ़ोन पर केवाईसी नहीं करती। कॉल पर कहे जाने पर कोई ऐप इंस्टॉल मत करो, जैसे एनीडेस्क या क्विक सपोर्ट। कोड, ओटीपी, पिन किसी को मत बताओ। कोई डराए या जल्दी मचाए, तो कॉल काटो। केवाईसी सिर्फ़ ब्रांच में या असली ऐप से, मैसेज के लिंक से नहीं। पैसे कटें तो तुरंत उन्नीस-तीस या साइबरक्राइम डॉट जीओवी डॉट इन। और फ़्रॉड कॉल की रिपोर्ट संचार साथी के चक्षु पर।",
                 ["Bank / SIM: phone pe KYC NAHI.", "Call pe koi APP install nahi.", "CODE, OTP, PIN kisi ko nahi.", "Daraaye / jaldi? CALL kaato.",
                  "KYC: BRANCH ya ASLI app.", "SMS ka LINK mat kholo.", "Paise kate? TURANT 1930.", "Fraud call: CHAKSHU pe report."], None)]),
    dict(kind="outro", layers=[("bg", "flat-night"),
                               ("actor", "dadi", 760, 620, 0.62, "happy", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 1000, 720, 0.46, "happy", (-1, 0.2), {"pose": "point", "dir": -1}),
                               ("actor", "beta", 1240, 630, 0.6, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.5, 0.55), outro_title=[("AAPKO KYC CALL AAYI HAI?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपके घर के बड़ों को ऐसा कॉल आया है? कमेंट में बताओ, और ये वीडियो दादा-दादी, नाना-नानी को ज़रूर दिखाओ।",
                 ["Aapke ghar ke BADON ko aisa call aaya hai?", "COMMENT mein batao, aur DADA-DADI, NANA-NANI ko dikhao."], None)]),
], seo=dict(
    title="'Aaj Raat SIM Aur Bank Band!' KYC Wale Bhaiya Ko Code Bataoge? 😨📱 | Raat Ki Kahaani",
    description=("दोपहर तीन बजे, दादी घर पर अकेली। फ़ोन आता है: 'आपका केवाईसी एक्सपायर, आज रात सिम और बैंक बंद! "
                 "बस ये ऐप डाउनलोड कीजिए और नौ नंबर बताइए।' तभी गुड़िया स्कूल से लौटती है... आप क्या करते?\n\n"
                 "✅ केवाईसी कॉल फ़्रॉड से बचाव (RBI / DoT / I4C की सलाह):\n"
                 "1. बैंक या सिम कंपनी फ़ोन पर केवाईसी अपडेट नहीं करती; सिम का केवाईसी दुकान पर एक बार\n"
                 "2. कॉल पर कहे जाने पर कोई ऐप इंस्टॉल मत करो (AnyDesk, TeamViewer, QuickSupport जैसे रिमोट ऐप)\n"
                 "3. कोड, ओटीपी, पिन, पासवर्ड किसी को नहीं\n"
                 "4. कोई डराए ('आज रात बंद', 'पुलिस केस') या जल्दी मचाए: कॉल काटो, घर वालों को बताओ\n"
                 "5. केवाईसी सिर्फ़ ब्रांच में या बैंक के असली ऐप/नेट बैंकिंग से\n"
                 "6. मैसेज में आए लिंक से केवाईसी कभी नहीं\n"
                 "7. पैसे कटे? तुरंत 1930 या cybercrime.gov.in; जितनी जल्दी, उतने पैसे रुक सकते हैं\n"
                 "8. फ़्रॉड कॉल/SMS की रिपोर्ट: संचार साथी पोर्टल पर चक्षु (Chakshu)\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #kycfraud #cybersafety #2danimation"),
    tags=["kyc update fraud", "raat ki kahani", "hindi animated story", "remote access app scam", "sanchar saathi chakshu",
          "sim kyc call", "1930 helpline", "cyber fraud hindi", "elderly safety", "moral story hindi"]))
