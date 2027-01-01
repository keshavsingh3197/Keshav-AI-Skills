"""RK-40  Fake courier call: "your parcel is stuck, tell me the OTP to reschedule" (storyboard: storyboards/rk40_courier_wala_otp.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK

# Safety lines follow RBI / NPCI / I4C (cybercrime.gov.in) guidance: never share an OTP, read the whole SMS, couriers do
# not need your OTP on a phone call, hang up and check on the official app or website you open yourself, never pay
# "reschedule fees" on a link, and report fraud at once on 1930 / cybercrime.gov.in and to the bank.

SMS_OTP = ["Rs 24,999 ke transaction", "ke liye aapka OTP:", "#482913", "KISI KO NA BATAYEIN", "- Bank"]


def phone(mode="call", **kw):
    return ("prop", "a-phone", 1460, 520, 0.8, dict(mode=mode, **kw))


PARCEL = dict(slug="rk40_courier_wala_otp",
              thumb=dict(scene=4, face=("mummy", "shock", 1640, 600, 1.0),
                         text=[("PARCEL ATKA HAI, OTP BATAO!", "white", 104), ("BATAOGE?", RED, 150)]),
              scenes=[
    # 1 - hook: a polite voice, an urgent parcel
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 620, 580, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               phone(name="TEZ COURIER?")],
         cam=(1.0, 1.08, 0.5, 0.45), chips=[("DOPAHAR 2:15 · ANJAAN NUMBER", "white", "#111", 0)], fx=[("phone_ring", 0.0, -6)],
         title=[("DOPAHAR 2:15", "white", 110), ("EK CALL...", YEL, 110)],
         lines=[("nakli", "Courier Wala", "नमस्ते मैडम, तेज़ कूरियर से बोल रहा हूँ। आपका पार्सल पता अधूरा होने से गोदाम में अटका है।", ["Namaste madam, TEZ COURIER se bol raha hoon.", "Aapka PARCEL pata adhoora hone se", "GODAAM mein atka hai."], "smooth, overly polite man on the phone"),
                ("nakli", "Courier Wala", "आज रीशेड्यूल नहीं हुआ, तो पार्सल वापस चला जाएगा।", ["Aaj RESCHEDULE nahi hua,", "to parcel WAAPAS chala jaayega."], "smooth man, a touch of urgency")]),
    # 2 - Mummy really is expecting a parcel
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 760, 580, 0.62, "shock", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 440, 660, 0.48, "worried", (1, 0.2)),
                               phone(name="TEZ COURIER?")],
         cam=(1.06, 1.18, 0.45, 0.45), chips=[("RAHUL KA BIRTHDAY GIFT", YEL, "#111", 0)],
         lines=[("mummy", "Mummy", "अरे हाँ! राहुल का बर्थडे गिफ़्ट मँगाया था, परसों उसका जन्मदिन है! वापस मत भेजिए!", ["Arre haan! Rahul ka BIRTHDAY GIFT mangaya tha,", "PARSON uska janamdin hai!", "WAAPAS mat bhejiye!"], "mother, alarmed, eager"),
                ("nakli", "Courier Wala", "बिल्कुल नहीं मैडम। बस आपके नंबर पे एक ओ टी पी आएगा, वो बता दीजिए, कल सुबह डिलीवरी पक्की।", ["Bilkul nahi madam. Bas ek OTP aayega,", "wo BATA dijiye,", "kal subah DELIVERY pakki."], "smooth man, reassuring, friendly")]),
    # 3 - the SMS arrives; she starts reading the digits out
    dict(kind="story", layers=[("bg", "flat-day:blur"),
                               ("actor", "mummy", 620, 560, 0.66, "worried", (1, 0.3), {"pose": "phone"}),
                               phone("sms", name="SMS · BANK", lines=SMS_OTP)],
         cam=(1.0, 1.1, 0.7, 0.45), chips=[("OTP AAYA", "white", "#2f6fd1", 0)], fx=[("phone_ring", 0.0, -14)],
         lines=[("mummy", "Mummy", "हाँ, आ गया... लिखिए, चार... आठ...", ["Haan, aa gaya... LIKHIYE,", "CHAAR... AATH..."], "mother, reading slowly off the screen"),
                ("nakli", "Courier Wala", "जी जी, जल्दी बोलिए मैडम, सिस्टम बंद होने वाला है।", ["Ji ji, JALDI boliye madam,", "SYSTEM band hone wala hai."], "smooth man, pushing, faster")]),
    dict(kind="choice", hold=2.8, a=("OTP BATA DO", "gift waapas na jaaye"), b=("RUKO, POORA SMS PADHO", "OTP kis cheez ka hai?"),
         lines=[("narr", "", "आप क्या करते? गिफ़्ट बचाने के लिए ओ टी पी बता देते... या रुककर पूरा मैसेज पढ़ते?",
                 ["Aap kya karte?", "Gift bachaane ke liye OTP BATA dete...", "ya RUKKAR poora message PADHTE?"], ASK)]),
    # 5 - Gudiya reads the whole message
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 520, 580, 0.62, "shock", (1, 0.2)),
                               ("actor", "beti", 820, 650, 0.5, "angry", (1, 0.2), {"pose": "point", "dir": 1}),
                               phone("sms", name="SMS · BANK", lines=SMS_OTP, warn="YE COURIER KA NAHI")],
         cam=(1.04, 1.16, 0.6, 0.45), chips=[("₹24,999 KA TRANSACTION!", RED, "white", 1.0)],
         lines=[("beti", "Gudiya", "मम्मी, रुको! पूरा पढ़ो! लिखा है चौबीस हज़ार नौ सौ निन्यानवे के ट्रांज़ैक्शन का ओ टी पी!", ["Mummy, RUKO! Poora PADHO!", "Likha hai 24,999 ke", "TRANSACTION ka OTP!"], "little girl, sharp, grabbing mummy's arm"),
                ("beti", "Gudiya", "और नीचे, किसी को न बताएँ। ये कूरियर का नहीं, बैंक का है!", ["Aur neeche: KISI ko na bataayein.", "Ye COURIER ka nahi, BANK ka hai!"], "little girl, firm")]),
    # 6 - reveal: what the six digits would have done
    dict(kind="story", layers=[("bg", "flat-day:blur"),
                               ("actor", "mummy", 600, 560, 0.66, "shock", (1, 0.3), {"pose": "cheeks"}),
                               phone("sms", name="SMS · BANK", lines=["Aapke khaate se", "#-Rs 24,999", "kat gaye.", "Bacha balance: Rs 312"], warn="AGAR OTP BATA DETI...")],
         tint=(120, 0, 0, 0.28), red=True, cam=(1.0, 1.12, 0.65, 0.45), chips=[("AGAR OTP BATA DETI...", RED, "white", 0)],
         lines=[("mummy", "Mummy", "मतलब... छह नंबर बोलते ही, पच्चीस हज़ार सीधे उसके खाते में?", ["Matlab... CHHAH number bolte hi,", "PACHCHEES HAZAAR seedhe uske khaate mein?"], "mother, horrified whisper"),
                ("beti", "Gudiya", "हाँ मम्मी। ओ टी पी मतलब पैसे या अकाउंट की चाबी। ये किसी को नहीं देते।", ["Haan Mummy. OTP matlab PAISE", "ya ACCOUNT ki CHAABI.", "Ye KISI ko nahi dete."], "little girl, serious")]),
    # 7 - the caller turns pushy, then offers a "link"
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 640, 580, 0.62, "angry", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 380, 660, 0.48, "worried", (1, 0.2)),
                               phone(name="TEZ COURIER?", warn="DABAAV = DHOKHA")],
         cam=(1.08, 1.22, 0.5, 0.42), chips=[("ACHANAK JALDI · DHAMKI", RED, "white", 0)],
         lines=[("mummy", "Mummy", "भैया, कूरियर को मेरे बैंक का ओ टी पी क्यों चाहिए?", ["Bhaiya, COURIER ko mere", "BANK ka OTP kyun chahiye?"], "mother, suspicious, firm"),
                ("nakli", "Courier Wala", "नया रूल है मैडम! अच्छा, ओ टी पी छोड़िए। लिंक भेजता हूँ, बस पाँच रुपये रीशेड्यूल फ़ीस भर दीजिए।", ["NAYA RULE hai madam! Achha, OTP chhodiye.", "LINK bhejta hoon, bas PAANCH rupaye", "reschedule fees bhar dijiye."], "smooth man, irritated, then sweet again")]),
    dict(kind="choice", hold=2.6, a=("LINK KHOLO, RS 5 BHARO", "sirf paanch rupaye hi to"), b=("PHONE KAATO, APP KHUD KHOLO", "official app ya website"),
         lines=[("narr", "", "सिर्फ़ पाँच रुपये। आप लिंक खोलकर भर देते... या फ़ोन काटकर, ख़ुद कूरियर की असली ऐप खोलते?",
                 ["Sirf PAANCH rupaye.", "Aap LINK kholkar bhar dete...", "ya phone KAATKAR, khud ASLI app kholte?"], ASK)]),
    # 9 - hang up; the official app says all is well
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "mummy", 560, 580, 0.62, "relief", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 860, 650, 0.48, "happy", (1, 0.2), {"pose": "point", "dir": 1}),
                               phone("app", name="TEZ COURIER APP", lines=["Parcel #TC-7781", "Kal subah 10-1 baje", "#THEEK HAI", "Koi fees baaki nahi"])],
         cam=(1.0, 1.08, 0.6, 0.45), chips=[("ASLI APP: PARCEL EKDUM THEEK", "white", "#2e7d32", 0.5)],
         lines=[("mummy", "Mummy", "काट दिया। ऐप मैंने ख़ुद खोली, उसके लिंक से नहीं। देखो, पार्सल कल सुबह आ रहा है, कोई फ़ीस नहीं!", ["KAAT diya. App maine KHUD kholi,", "uske LINK se nahi.", "Parcel kal subah aa raha hai, koi FEES nahi!"], "mother, relieved, a little shaky"),
                ("beti", "Gudiya", "और वो पाँच रुपये वाला लिंक कार्ड या यू पी आई पिन माँगता, फिर पूरा खाता खाली।", ["Aur wo PAANCH rupaye wala link", "CARD ya UPI PIN maangta,", "phir poora khaata KHAALI."], "little girl, knowing")]),
    # 10 - light beat: Dadi's courier philosophy
    dict(kind="story", layers=[("bg", "flat-day"),
                               ("actor", "dadi", 1300, 600, 0.6, "happy", (-1, 0.2), {"pose": "gesture", "sit": True}),
                               ("actor", "beti", 960, 650, 0.48, "happy", (-1, 0.2)),
                               ("actor", "mummy", 660, 580, 0.62, "happy", (1, 0.2))],
         cam=(1.06, 1.0, 0.65, 0.5), chips=[("DADI KA FUNDA", "white", "#111", 0)],
         lines=[("dadi", "Dadi", "हमारे ज़माने में डाकिया दरवाज़े पे आकर चिट्ठी देता था, और बदले में चाय लेता था, ओ टी पी नहीं!", ["Hamare zamaane mein DAAKIYA darwaze pe", "chitthi deta tha, aur badle mein", "CHAI leta tha, OTP nahi!"], "grandmother, amused, teasing"),
                ("beti", "Gudiya", "दादी, तो आज से कोई ओ टी पी माँगे, तो उसे चाय का ऑफ़र!", ["Dadi, to aaj se koi OTP maange,", "to use CHAI ka offer!"], "little girl, giggling")]),
    # 11 - the neighbour who did tell
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "aurat", 1100, 600, 0.62, "sad", (-1, 0.2), {"pose": "cheeks", "tear": True}),
                               ("actor", "mummy", 760, 600, 0.62, "worried", (1, 0.2))],
         cam=(1.0, 1.1, 0.6, 0.45), chips=[("SHAAM 4:30 · PADOS WALI SHARMA AUNTY", "white", "#111", 0)],
         lines=[("aurat", "Sharma Aunty", "मुझे भी आज यही कूरियर वाला फ़ोन आया था... मैंने ओ टी पी बता दिया! अठारह हज़ार कट गए!", ["Mujhe bhi aaj yahi COURIER wala phone aaya...", "Maine OTP BATA diya!", "ATHAARAH HAZAAR kat gaye!"], "neighbour woman, crying, panicked"),
                ("aurat", "Sharma Aunty", "शर्म आ रही है, किसी को मत बताना। कल बैंक जाकर देखूँगी।", ["SHARAM aa rahi hai, kisi ko mat batana.", "KAL bank jaakar dekhoongi."], "neighbour woman, ashamed, quiet")]),
    dict(kind="choice", hold=2.6, a=("CHUP RAHO, KAL BANK", "sharam ki baat hai"), b=("ABHI 1930 PE CALL", "har minute keemti"),
         lines=[("narr", "", "आप शर्मा आंटी को क्या कहते? चुप रहो, कल बैंक चलेंगे... या अभी, इसी वक़्त, उन्नीस सौ तीस?",
                 ["Aap Sharma Aunty ko kya kehte?", "CHUP raho, KAL bank chalenge...", "ya ABHI, isi waqt, 1930?"], ASK)]),
    # 13 - reveal: 1930 right away; the money can still be stopped
    dict(kind="story", layers=[("bg", "corridor5"),
                               ("actor", "aurat", 1180, 600, 0.62, "worried", (-1, 0.2), {"pose": "clasp"}),
                               ("actor", "mummy", 820, 600, 0.62, "worried", (1, 0.2), {"pose": "phone"}),
                               ("actor", "beti", 560, 670, 0.48, "worried", (1, 0.2))],
         cam=(1.1, 1.22, 0.55, 0.42), chips=[("1930 · CYBERCRIME.GOV.IN", "white", "#1f4e8c", 0)], fx=[("phone_ring", 0.0, -12)],
         lines=[("mummy", "Mummy", "शर्म उसको आनी चाहिए जिसने ठगा। गुड़िया, उन्नीस सौ तीस लगाओ, अभी!", ["SHARAM usko aani chahiye jisne THAGA.", "Gudiya, 1930 lagao, ABHI!"], "mother, firm, kind"),
                ("police", "Cyber Helpline", "तुरंत कॉल करके अच्छा किया। जितनी जल्दी रिपोर्ट, उतना बैंक पैसा रोक सकता है। बैंक को भी कार्ड, यू पी आई बंद करने बोलिए।", ["Turant call karke ACCHA kiya.", "Jitni JALDI report, utna bank paisa ROK sakta hai.", "Bank ko CARD, UPI band karne boliye."], "police helpline officer, calm, firm, on the phone"),
                ("police", "Cyber Helpline", "और साइबरक्राइम डॉट जी ओ वी डॉट इन पे शिकायत भी लिखिए, वो एस एम एस और नंबर संभालकर रखिए।", ["Aur CYBERCRIME.GOV.IN pe shikaayat likhiye,", "wo SMS aur NUMBER sambhaalkar rakhiye."], "police helpline officer, clear")]),
    # 14 - evening: the real courier at the door
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "driver", 1300, 600, 0.62, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 900, 600, 0.62, "worried", (1, 0.2)),
                               ("actor", "beti", 640, 670, 0.48, "happy", (1, 0.2))],
         tint=NIGHT, cam=(1.0, 1.08, 0.65, 0.45), chips=[("AGLE DIN · ASLI COURIER", "white", "#111", 0)], fx=[("knock", 0.0)],
         lines=[("driver", "Courier Bhaiya", "तेज़ कूरियर, मैडम। आपका पार्सल।", ["TEZ COURIER, madam.", "Aapka PARCEL."], "courier man, friendly, gruff"),
                ("mummy", "Mummy", "ओ टी पी तो नहीं चाहिए ना?", ["OTP to nahi chahiye na?"], "mother, half joking, cautious"),
                ("driver", "Courier Bhaiya", "फ़ोन पे हम कभी ओ टी पी नहीं माँगते। कुछ पार्सल में डिलीवरी कोड होता है, वो भी तब, जब पार्सल आपके हाथ में हो।", ["PHONE pe hum kabhi OTP nahi maangte.", "Kuch parcel mein DELIVERY CODE hota hai,", "wo bhi tab, jab parcel aapke HAATH mein ho."], "courier man, matter-of-fact")]),
    # 15 - close: the gift, and a new nickname
    dict(kind="story", layers=[("bg", "flat-midnight"),
                               ("actor", "beta", 1240, 600, 0.62, "happy", (-1, 0.2), {"pose": "open"}),
                               ("actor", "mummy", 900, 600, 0.62, "relief", (1, 0.2)),
                               ("actor", "beti", 620, 670, 0.48, "happy", (1, 0.2), {"pose": "stop"})],
         tint=NIGHT, cam=(1.06, 1.0, 0.55, 0.45), chips=[("GIFT BHI BACHA · PAISE BHI", "white", "#2e7d32", 0)],
         lines=[("mummy", "Mummy", "राहुल, तेरा गिफ़्ट भी बचा, और पच्चीस हज़ार भी। सब गुड़िया की वजह से।", ["Rahul, tera GIFT bhi bacha,", "aur PACHCHEES HAZAAR bhi.", "Sab GUDIYA ki wajah se."], "mother, warm, proud"),
                ("beta", "Rahul", "वाह! अब से गुड़िया नहीं, साइबर इंस्पेक्टर गुड़िया!", ["Waah! Ab se Gudiya nahi,", "CYBER INSPECTOR Gudiya!"], "young man, laughing, saluting"),
                ("beti", "Gudiya", "और इंस्पेक्टर की फ़ीस, केक का सबसे बड़ा टुकड़ा!", ["Aur inspector ki FEES:", "CAKE ka sabse BADA tukda!"], "little girl, cheeky, everyone laughs")]),
    dict(kind="steps", steps_title="COURIER OTP SCAM: YAAD RAKHO",
         steps=["OTP = PAISE / ACCOUNT KI CHAABI", "COURIER PHONE PE OTP NAHI MAANGTA", "SMS POORA PADHO", "JALDI, DHAMKI? PHONE KAATO",
                "APP / WEBSITE KHUD KHOLO", "'RS 5 FEES' WALA LINK NAHI", "THAGI? TURANT 1930", "CYBERCRIME.GOV.IN · BANK KO KHABAR"],
         lines=[("narr", "", "ओ टी पी मतलब आपके पैसे और अकाउंट की चाबी। कोई कूरियर फ़ोन पर ओ टी पी नहीं माँगता। कोई भी ओ टी पी आए, पूरा मैसेज पढ़ो। जल्दी या धमकी हो, तो फ़ोन काट दो। पार्सल देखना है, तो कूरियर की असली ऐप या वेबसाइट ख़ुद खोलो। पाँच रुपये फ़ीस वाले लिंक मत खोलो। ठगी हो जाए, तो शर्माओ मत, तुरंत उन्नीस सौ तीस पर कॉल करो, साइबरक्राइम डॉट जी ओ वी डॉट इन पर शिकायत करो, और बैंक को बताओ।",
                 ["OTP = PAISE ki CHAABI.", "COURIER phone pe OTP nahi maangta.", "SMS POORA padho.", "Jaldi, DHAMKI? Phone KAATO.",
                  "App, website KHUD kholo.", "Rs 5 FEES wala LINK nahi.", "Thagi? Turant 1930.", "CYBERCRIME.GOV.IN, BANK ko khabar."], None)]),
    dict(kind="outro", layers=[("bg", "flat-midnight"),
                               ("actor", "dadi", 420, 610, 0.58, "happy", (1, 0.2)),
                               ("actor", "mummy", 660, 600, 0.6, "happy", (1, 0.2), {"pose": "open"}),
                               ("actor", "beti", 890, 670, 0.48, "happy", (1, 0.2), {"pose": "stop"}),
                               ("actor", "beta", 1120, 600, 0.6, "happy", (1, 0.2)),
                               ("actor", "aurat", 1360, 600, 0.6, "happy", (-1, 0.2))],
         tint=NIGHT, cam=(1.04, 1.0, 0.45, 0.5), outro_title=[("AAPKO AISA CALL AAYA?", "white", 100), ("COMMENT KARO", YEL, 130)],
         lines=[("narr", "", "आपको कभी पार्सल वाला ऐसा कॉल आया है? कमेंट में बताओ, और ये वीडियो घर के हर फ़ोन वाले को भेजो।",
                 ["Aapko kabhi PARCEL wala aisa call aaya?", "COMMENT mein batao, aur ye video", "ghar ke har PHONE wale ko bhejo."], None)]),
], seo=dict(
    title="'Parcel Atka Hai, OTP Bata Do' Courier Ka Call! Bataoge? 😨📦 | Raat Ki Kahaani",
    description=("दोपहर 2:15, एक विनम्र आवाज़: 'मैडम, आपका पार्सल अटका है, बस एक ओ टी पी बता दीजिए, कल डिलीवरी पक्की।' "
                 "मम्मी सच में राहुल का बर्थडे गिफ़्ट मँगवा रही थीं। मैसेज आया... आप क्या करते?\n\n"
                 "✅ कूरियर ओ टी पी स्कैम से बचो (RBI / साइबर क्राइम सेल की सलाह):\n"
                 "1. ओ टी पी मतलब पैसे या अकाउंट की चाबी, किसी को नहीं\n"
                 "2. कोई कूरियर फ़ोन पर ओ टी पी नहीं माँगता\n"
                 "3. कोई भी ओ टी पी आए, पूरा मैसेज पढ़ो\n"
                 "4. जल्दी या धमकी? फ़ोन काट दो\n"
                 "5. पार्सल देखना है तो असली ऐप या वेबसाइट ख़ुद खोलो\n"
                 "6. 'पाँच रुपये फ़ीस' वाले लिंक मत खोलो\n"
                 "7. ठगी हो जाए तो तुरंत 1930 पर कॉल करो\n"
                 "8. cybercrime.gov.in पर शिकायत, बैंक को तुरंत बताओ\n\n"
                 "🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।\n"
                 "🌙 Raat Ki Kahaani — har kahaani mein ek sabak. Subscribe karein!\n\n"
                 "#hindistory #animatedstory #raatkikahaani #otpscam #cyberfraud #2danimation"),
    tags=["courier otp scam", "raat ki kahani", "hindi animated story", "parcel delivery fraud", "otp fraud hindi",
          "1930 helpline", "cybercrime.gov.in", "family story hindi", "suspense story hindi", "moral story hindi"]))

STORY = PARCEL
