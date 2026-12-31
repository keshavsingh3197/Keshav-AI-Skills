"""
Dialogue-first episodes (from EP-11): characters speak the whole story with a Gemini delivery style per line;
the narrator only appears at the very end (facts + CTA).  Each episode picks its own genre and structure.
Line: (voice key, caption speaker, Devanagari text, Hinglish caption chunks, delivery style for Gemini).
"""
from episodes_week2 import seo

DARK = (8, 12, 35, 0.48)
RED = "#ff3b30"
Y = "#ffd23f"

# --------------------------------------------------------------------------- EP-11  horror / suspense: break-in at night
EP11 = dict(slug="ep11_ghar_mein_koi", genre="horror", scenes=[
    dict(kind="story", bg="room", tint=DARK, cam=(1.0, 1.08, 0.5, 0.58), sfx=["steps"],
         actors=[("mummy", 260, 820, 0.95, "worried", (1, 0.3)), ("beti", 720, 930, 0.75, "sad", (-1, 0.5))],
         chips=[("RAAT 2:47", "white", "#111", 0)],
         title=[("GHAR MEIN", "white", 120), ("KOI HAI...", RED, 170)],
         lines=[("beti", "Gudiya", "मम्मी... उठो। नीचे से आवाज़ आई... कोई सीढ़ियाँ चढ़ रहा है।",
                 ["Mummy... utho. Neeche se AAWAAZ aayi...", "...koi SEEDHIYAAN chadh raha hai."],
                 "terrified little girl whispering in the dark, shaking"),
                ("mummy", "Mummy", "सो जा बेटा... बिल्ली होगी।", ["So ja beta... BILLI hogi."],
                 "sleepy mother, half asleep, soft whisper")]),
    dict(kind="story", bg="room:blur", tint=DARK, cam=(1.05, 1.14, 0.5, 0.62), sfx=["steps", "creak"],
         props=[("door", 540, 1760, 1.15, {"feet": True})],
         chips=[("DARWAZE KE NEECHE...", "white", "#111", 0.6)],
         lines=[("beti", "Gudiya", "बिल्ली के पैर... इतने बड़े नहीं होते।", ["Billi ke PAIR... itne BADE nahi hote."],
                 "frozen with fear, barely audible whisper, slow")]),
    dict(kind="story", bg="room:blur", tint=DARK, cam=(1.0, 1.06, 0.5, 0.5), sfx=["heartbeat"],
         actors=[("papa", 540, 860, 1.85, "worried", (1, 0.3), {"sweat": True})],
         chips=[("PAPA:", "white", "#111", 0), ("\"AAJ ISE CHHODUNGA NAHI\"", Y, "#111", 0)],
         lines=[("papa", "Papa", "मैं देखता हूँ। डंडा कहाँ है? आज इसे छोड़ूँगा नहीं!",
                 ["Main dekhta hoon. DANDA kahaan hai?", "Aaj ise CHHODUNGA nahi!"],
                 "angry father whispering through clenched teeth"),
                ("mummy", "Mummy", "पागल हो? उसके पास चाकू हुआ तो?", ["Pagal ho? Uske paas CHAAKU hua to?"],
                 "panicked wife grabbing his arm, urgent whisper")]),
    dict(kind="choice", hold=2.6, a=("BAAHAR JAAKE LADO", "danda uthao"), b=("DARWAZA BAND + 112", "chup raho"),
         lines=[("beti", "Gudiya", "पापा... प्लीज़ मत जाओ।", ["Papa... please MAT jao."], "crying little girl, pleading softly")]),
    dict(kind="story", bg="room:blur", red=True, cam=(1.08, 1.14, 0.5, 0.62), shake=(10, None), sfx=["knock"],
         props=[("door", 540, 1760, 1.15, {"feet": True, "rattle": 1.0})],
         chips=[("HANDLE GHOOM RAHA HAI!", RED, "white", 0.5)],
         lines=[("mummy", "Mummy", "रुको! वो हैंडल घुमा रहा है!", ["Ruko! Wo HANDLE ghuma raha hai!"],
                 "terrified, a scream held in to a whisper"),
                ("papa", "Papa", "...सही कह रही हो। लड़ने का नहीं, बचने का वक़्त है।",
                 ["...sahi keh rahi ho.", "LADNE ka nahi, BACHNE ka waqt hai."],
                 "father realising, steady low whisper, calming himself")]),
    dict(kind="story", bg="room", tint=DARK, cam=(1.0, 1.05, 0.5, 0.56), sfx=["heartbeat"],
         actors=[("mummy", 210, 830, 0.88, "worried", (1, 0.3)), ("papa", 560, 820, 0.92, "worried", (-1, 0.3)),
                 ("beti", 890, 960, 0.68, "sad", (-1, 0.4), {"tear": True})],
         chips=[("KUNDI LAGI · LIGHT BAND", "white", "#111", 0), ("112 PE CALL", Y, "#111", 1.0)],
         lines=[("papa", "Papa", "कुंडी लगा दी। लाइट बंद। कोई आवाज़ नहीं करेगा।",
                 ["KUNDI laga di. Light BAND.", "Koi aawaaz NAHI karega."], "protective father, firm quiet whisper"),
                ("mummy", "Mummy", "हैलो, एक सौ बारह? हमारे घर में कोई घुसा है... हम ऊपर वाले कमरे में बंद हैं।",
                 ["Hello, 112? Hamare ghar mein KOI GHUSA hai...", "...hum upar wale kamre mein BAND hain."],
                 "terrified mother whispering into a phone, trying to stay calm")]),
    dict(kind="story", bg="room", police=True, cam=(1.04, 1.0, 0.5, 0.56), sfx=["siren"],
         actors=[("mummy", 210, 830, 0.88, "happy", (1, 0.3)), ("papa", 560, 820, 0.92, "happy", (0, 0.3)),
                 ("beti", 890, 960, 0.68, "happy", (-1, 0.4))],
         chips=[("POLICE PAHUNCH GAYI", Y, "#111", 0.4)],
         lines=[("beti", "Gudiya", "पुलिस! पापा... पुलिस आ गई!", ["POLICE! Papa... police aa gayi!"],
                 "relieved little girl, crying and laughing at once"),
                ("papa", "Papa", "सामान फिर आ जाएगा... तुम दोनों नहीं।", ["SAAMAN phir aa jayega...", "...tum dono NAHI."],
                 "emotional father hugging his family, voice breaking")]),
    dict(kind="steps", steps=["SAAMNA MAT KARO", "KAMRA LOCK, LIGHT BAND", "CHUP RAHO, 112 PE CALL", "SAAMAN SE ZYADA JAAN"],
         lines=[("narr", "", "घर में चोर घुस आए तो सामना मत करो। कमरा अंदर से बंद करो, लाइट बंद रखो। चुप रहो और एक सौ बारह पर कॉल करो। सामान दोबारा आ जाता है, जान नहीं।",
                 ["Ghar mein chor ghus aaye to SAAMNA mat karo.", "Kamra andar se BAND karo, light band rakho.",
                  "CHUP raho aur 112 pe call karo.", "Saamaan dobara aa jaata hai, JAAN nahi."], None)]),
    dict(kind="outro", bg="room", cam=(1.04, 1.0, 0.5, 0.56), arrow=False,
         actors=[("mummy", 210, 830, 0.88, "happy", (1, 0.3)), ("papa", 560, 820, 0.92, "happy", (0, 0.3)),
                 ("beti", 890, 960, 0.68, "happy", (-1, 0.4))],
         chips=[("LADNA NAHI, BACHNA", Y, "#111", 0)],
         lines=[("narr", "", "आप क्या करते? कमेंट में बताओ।", ["Aap kya karte? COMMENT mein batao."], None)]),
], seo=seo("Raat 2:47, Ghar Mein Koi Hai… Papa Ladne Jaayein? 😱🚪 | POV Safety EP-11 #shorts",
           "रात 2:47 बजे सीढ़ियों पर किसी के भारी कदम… दरवाज़े के नीचे किसी के पैरों की परछाईं। पापा डंडा उठाकर बाहर जाना चाहते हैं — आप क्या करोगे?",
           ["सामना मत करो — सामान से ज़्यादा ज़रूरी जान है", "किसी कमरे में जाकर अंदर से कुंडी लगाओ, लाइट बंद रखो",
            "चुप रहो और 112 पर कॉल करो, धीरे से अपना पता बताओ", "पुलिस आने तक दरवाज़ा मत खोलो"],
           ["ghar mein chor aaye to kya kare", "chor se kaise bache", "112 emergency", "home intruder safety hindi", "horror story hindi shorts"],
           "\n\n🎭 कहानी और किरदार काल्पनिक हैं; सुरक्षा सलाह असली है।"))

DIALOGUE = [EP11]
