"""Write youtube_pack/schedule_meta.json for each finished Bhakti Katha film (title, Hindi description, tags).

    python -I -X utf8 make_meta.py            # every film in series.json whose final mp4 exists
Format, size and duration are read from the final file with ffprobe.
"""
import glob
import json
import os
import subprocess

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS
CREDIT = '🎵 Music: "Indian Meditations" by Ahjay Stelino (Mixkit)'

M = {
    "narasimha_prahlad": dict(
        t="नरसिंह अवतार 🙏 खंभे से प्रकट हुए भगवान, भक्त प्रह्लाद की रक्षा",
        hook="असुरराज हिरण्यकशिपु का नन्हा बेटा प्रह्लाद हर पल भगवान विष्णु का नाम जपता था। हाथी, सर्प, विष, अग्नि — कुछ भी उसे छू न सका। "
             "और जब राजा ने खंभे पर प्रहार किया, तो उसी खंभे से भगवान नरसिंह प्रकट हुए। 🙏",
        teach="सत्यं विधातुं निजभृत्यभाषितम् — भक्त का वचन सच करने, भगवान खंभे से भी प्रकट होते हैं। (श्रीमद्भागवत 7.8.17)",
        src="श्रीमद्भागवत महापुराण, सप्तम स्कंध, अध्याय 3-9", jai="ॐ नमो नारायणाय 🙏",
        hash="#Narasimha #BhaktPrahlad #BhagavatKatha #BhaktiKatha #Vishnu #Narayan #Bhakti #HindiKatha",
        tags=["narasimha avatar", "bhakt prahlad katha", "narasimha prahlad story hindi", "hiranyakashipu vadh", "bhagavat katha hindi",
              "vishnu avatar katha", "bhakti katha", "om namo narayanaya"]),
    "gajendra_moksha": dict(
        t="गजेन्द्र मोक्ष 🙏 जब हाथी की पुकार पर नंगे पाँव दौड़े नारायण",
        hook="सरोवर में ग्राह ने गजराज गजेन्द्र का पैर पकड़ लिया। हज़ार बरस संघर्ष चला, सब साथ छोड़ गए। "
             "जब अपना कोई बल काम न आया, तो गजेन्द्र ने कमल उठाकर प्रभु को पुकारा — और नारायण गरुड़ पर दौड़े आए। 🙏",
        teach="मामेकं शरणं व्रज — सब छोड़कर मेरी शरण में आओ। (श्रीमद्भगवद्गीता 18.66)",
        src="श्रीमद्भागवत महापुराण, अष्टम स्कंध, अध्याय 2-4", jai="ॐ नमो भगवते वासुदेवाय 🙏",
        hash="#GajendraMoksha #Narayan #BhagavatKatha #BhaktiKatha #Vishnu #Sharanagati #Bhakti #HindiKatha",
        tags=["gajendra moksha", "gajendra moksha katha hindi", "gajendra moksh story", "vishnu bhakt katha", "bhagavat katha hindi",
              "sharanagati", "bhakti katha", "narayan katha"]),
    "sanjeevani": dict(
        t="संजीवनी 🙏 जब हनुमान जी पूरा पर्वत ही उठा लाए | रामचरितमानस",
        hook="मेघनाद की शक्ति से लक्ष्मण जी मूर्छित हो गए। सुषेण वैद्य ने औषधि बताई, और हनुमान जी प्रभु का स्मरण कर उड़ चले। "
             "औषधि पहचान में न आई, तो पूरा पर्वत ही उठा लाए। 🙏",
        teach="राम काजु कीन्हें बिनु मोहि कहाँ बिश्राम — प्रभु का काम पूरा किए बिना सच्चा सेवक विश्राम नहीं करता। (रामचरितमानस, सुंदरकांड, दोहा 1)",
        src="श्री रामचरितमानस, लंकाकांड, दोहा 54-61", jai="जय श्री राम 🙏",
        hash="#Hanuman #Sanjeevani #Ramcharitmanas #BhaktiKatha #JaiShriRam #HanumanJi #Bhakti #HindiKatha",
        tags=["sanjeevani booti", "hanuman sanjeevani katha", "hanuman parvat uthaya", "lakshman murchha", "ramcharitmanas katha",
              "hanuman ji katha hindi", "bhakti katha", "jai shri ram"]),
    "durga_mahishasur": dict(
        t="महिषासुर मर्दिनी 🙏 देवताओं के तेज से कैसे प्रकट हुईं माँ दुर्गा",
        hook="महिषासुर ने देवताओं को हराकर इंद्र का आसन ले लिया। तब भगवान विष्णु, महादेव और सब देवताओं के तेज से एक दिव्य शक्ति प्रकट हुई — माँ दुर्गा। "
             "त्रिशूल, चक्र, शंख, वज्र और सिंह लेकर माँ ने महिषासुर का अंत किया। 🙏",
        teach="या देवी सर्वभूतेषु शक्तिरूपेण संस्थिता — जो देवी हर प्राणी में शक्ति बनकर बसी हैं, उन्हें बार-बार नमन। (देवी माहात्म्य 5)",
        src="श्री दुर्गा सप्तशती (देवी माहात्म्य, मार्कण्डेय पुराण), अध्याय 2-3", jai="जय माता दी 🙏",
        hash="#MaaDurga #Mahishasur #DurgaSaptashati #BhaktiKatha #JaiMataDi #Durga #Bhakti #HindiKatha",
        tags=["mahishasur mardini", "maa durga katha", "durga mahishasur story hindi", "durga saptashati katha", "devi mahatmya",
              "jai mata di", "bhakti katha", "navdurga"]),
    "sudama": dict(
        t="सुदामा चरित 🙏 मुट्ठी भर चिवड़ा, और कुटिया बनी महल",
        hook="निर्धन ब्राह्मण सखा सुदामा चार मुट्ठी चिवड़ा लेकर द्वारका पहुँचे। श्री कृष्ण ने उठकर गले लगाया, अपने हाथों से चरण धोए, "
             "और बिना माँगे सब दे दिया। 🙏",
        teach="पत्रं पुष्पं फलं तोयं — प्रेम से दिया पत्ता, फूल या जल, मैं स्वीकारता हूँ। (श्रीमद्भागवत 10.81.4, श्रीमद्भगवद्गीता 9.26)",
        src="श्रीमद्भागवत महापुराण, दशम स्कंध, अध्याय 80-81", jai="जय श्री कृष्ण 🙏",
        hash="#Sudama #KrishnaSudama #BhagavatKatha #BhaktiKatha #JaiShriKrishna #Friendship #Bhakti #HindiKatha",
        tags=["krishna sudama", "sudama charit", "krishna sudama katha hindi", "sudama ki kahani", "bhagavat katha hindi",
              "shri krishna katha", "bhakti katha", "jai shri krishna"]),
    "dhruv": dict(
        t="भक्त ध्रुव 🙏 पाँच बरस के बालक की भक्ति, जो ध्रुव तारा बनी",
        hook="पिता की गोद से उतारे गए नन्हे ध्रुव, माँ सुनीति की सीख पर वन को चल पड़े। नारद जी से मंत्र पाया, मधुवन में ऐसा तप किया कि "
             "भगवान विष्णु स्वयं गरुड़ पर आए। 🙏",
        teach="आराधयाधोक्षजपादपद्मम् — प्रभु के चरण कमल पूजो, वही ऊँचा आसन देते हैं। (श्रीमद्भागवत 4.8.19)",
        src="श्रीमद्भागवत महापुराण, चतुर्थ स्कंध, अध्याय 8-9", jai="ॐ नमो भगवते वासुदेवाय 🙏",
        hash="#BhaktDhruv #DhruvTara #BhagavatKatha #BhaktiKatha #Vishnu #OmNamoBhagavateVasudevaya #Bhakti #HindiKatha",
        tags=["bhakt dhruv", "dhruv tara katha", "dhruv ki kahani hindi", "dhruv narad katha", "bhagavat katha hindi",
              "om namo bhagavate vasudevaya", "bhakti katha", "vishnu bhakt"]),
    "shabari": dict(
        t="शबरी के राम 🙏 बरसों की प्रतीक्षा, और प्रभु स्वयं द्वार आए",
        hook="मतंग ऋषि के आश्रम में शबरी बरसों श्री राम की राह देखती रही। एक दिन प्रभु सचमुच आ पहुँचे। "
             "शबरी ने प्रेम से फल अर्पित किए, और प्रभु ने उसे नवधा भक्ति सुनाई। 🙏",
        teach="मानउँ एक भगति कर नाता — प्रभु जाति नहीं, सच्चा प्रेम देखते हैं। (रामचरितमानस, अरण्यकांड)",
        src="श्री रामचरितमानस, अरण्यकांड, दोहा 34-36 (मतंग ऋषि का नाम: वाल्मीकि रामायण 3.74)", jai="जय श्री राम 🙏",
        hash="#Shabari #ShabariKeRam #Ramcharitmanas #NavdhaBhakti #BhaktiKatha #JaiShriRam #Bhakti #HindiKatha",
        tags=["shabari ke ram", "shabari katha", "shabari ram milan", "navdha bhakti", "ramcharitmanas katha",
              "ram katha hindi", "bhakti katha", "jai shri ram"]),
    "kevat": dict(
        t="केवट प्रसंग 🙏 जिसने श्री राम को रोक लिया, पहले चरण धोने दो",
        hook="गंगा तट पर केवट ने नाव नहीं लाई — बोला, जिन चरणों की धूल से शिला नारी बन गई, कहीं मेरी नाव भी न बदल जाए! "
             "प्रेम भरे भोले वचन सुनकर श्री राम मुस्कुराए। 🙏",
        teach="जासु नाम सुमरत एक बारा, उतरहिं नर भवसिंधु अपारा — एक बार नाम सुमिरने से जीव भवसागर पार करता है। (रामचरितमानस, अयोध्याकांड)",
        src="श्री रामचरितमानस, अयोध्याकांड, सोरठा 100 से दोहा 102", jai="जय श्री राम 🙏",
        hash="#Kevat #KevatPrasang #Ramcharitmanas #BhaktiKatha #JaiShriRam #RamKatha #Bhakti #HindiKatha",
        tags=["kevat prasang", "kevat ram katha", "kevat ki kahani", "ram kevat samvad", "ramcharitmanas katha",
              "ram katha hindi", "bhakti katha", "jai shri ram"]),
    "samudra_manthan": dict(
        t="समुद्र मंथन 🙏 जब महादेव ने हलाहल पीकर संसार को बचाया",
        hook="देव और असुरों ने मंदराचल को मथानी और वासुकि नाग को रस्सी बनाकर क्षीरसागर मथा। सबसे पहले निकला हलाहल विष, "
             "तब महादेव ने विष पीकर कंठ में रोक लिया और नीलकंठ कहलाए। फिर लक्ष्मी जी, धन्वंतरि और अमृत प्रकट हुए। 🙏",
        teach="तप्यन्ते लोकतापेन साधवः — संत जगत के दुख से तपते हैं, यही प्रभु की परम आराधना। (श्रीमद्भागवत 8.7.44)",
        src="श्रीमद्भागवत महापुराण, अष्टम स्कंध, अध्याय 5-9", jai="हर हर महादेव 🙏",
        hash="#SamudraManthan #Neelkanth #Mahadev #BhagavatKatha #BhaktiKatha #HarHarMahadev #Bhakti #HindiKatha",
        tags=["samudra manthan", "samudra manthan katha hindi", "neelkanth mahadev", "halahal vish shiv", "bhagavat katha hindi",
              "mohini avatar", "bhakti katha", "har har mahadev"]),
    "gita_kurukshetra": dict(
        t="श्री गीता 🙏 कुरुक्षेत्र में अर्जुन का मोह, और विश्वरूप दर्शन",
        hook="कुरुक्षेत्र में अपनों को सामने देख अर्जुन का गांडीव छूट गया। तब श्री कृष्ण ने आत्मा का ज्ञान दिया, विश्वरूप दिखाया, "
             "और कहा — सब छोड़कर मेरी शरण में आओ। 🙏",
        teach="कर्मण्येवाधिकारस्ते मा फलेषु कदाचन — कर्म तुम्हारा अधिकार है, फल की चिंता छोड़ दो। (श्रीमद्भगवद्गीता 2.47)",
        src="श्रीमद्भगवद्गीता, अध्याय 1, 2, 11 और 18", jai="जय श्री कृष्ण 🙏",
        hash="#BhagavadGita #Gita #Kurukshetra #Vishwaroop #BhaktiKatha #JaiShriKrishna #Arjun #HindiKatha",
        tags=["bhagavad gita", "gita saar hindi", "krishna arjun samvad", "vishwaroop darshan", "karmanye vadhikaraste",
              "gita updesh", "bhakti katha", "jai shri krishna"]),
    "vaman_bali": dict(
        t="वामन अवतार 🙏 तीन पग में तीनों लोक, और राजा बलि का समर्पण",
        hook="एक छोटे से ब्राह्मण बालक ने राजा बलि से बस तीन पग भूमि माँगी। फिर वह बालक इतना बड़ा हुआ कि दो पग में धरती और स्वर्ग नाप लिए। "
             "तीसरा पग कहाँ रखें? बलि ने अपना सिर आगे कर दिया। 🙏",
        teach="जो अपना सब कुछ प्रभु को सौंप देता है, प्रभु स्वयं उसके द्वारपाल बन जाते हैं।",
        src="श्रीमद्भागवत महापुराण, स्कंध 8, अध्याय 15-23", jai="जय श्री हरि 🙏",
        hash="#VamanAvatar #RajaBali #Vishnu #BhaktiKatha #Bhagavat #JaiShriHari #HindiKatha",
        tags=["vaman avatar", "raja bali katha", "teen pag bhumi", "vishnu avatar", "bhagavat katha hindi",
              "bhakti katha", "jai shri hari"]),
    "kaliya_daman": dict(
        t="कालिय दमन 🙏 यमुना में नाग के फन पर नाचे कन्हैया",
        hook="यमुना का जल कालिय नाग के विष से काला हो गया था। गेंद के बहाने कन्हैया जल में कूदे, "
             "और नाग के फनों पर ऐसा नृत्य किया कि उसका अभिमान टूट गया। 🙏",
        teach="प्रभु दंड भी देते हैं तो कृपा से — कालिय का विष उतरा, और उसे नया घर मिला।",
        src="श्रीमद्भागवत महापुराण, स्कंध 10, अध्याय 15-17", jai="जय श्री कृष्ण 🙏",
        hash="#KaliyaDaman #Krishna #Kanhaiya #Yamuna #BhaktiKatha #JaiShriKrishna #HindiKatha",
        tags=["kaliya daman", "kaliya naag katha", "krishna leela", "yamuna katha", "bal krishna",
              "bhakti katha", "jai shri krishna"]),
    "ajamil": dict(
        t="अजामिल की कथा 🙏 एक नाम ने यमदूतों को लौटा दिया",
        hook="अजामिल ने जीवन भर पाप किए। अंत समय यमदूत आए, तो उसने डर से अपने बेटे को पुकारा — नारायण! "
             "और उसी क्षण विष्णु के पार्षद आ गए। 🙏",
        teach="प्रभु का नाम किसी भी भाव से लिया जाए, वह अपना काम करता है।",
        src="श्रीमद्भागवत महापुराण, स्कंध 6, अध्याय 1-2", jai="जय श्री नारायण 🙏",
        hash="#Ajamil #NaamMahima #Narayan #Vishnu #BhaktiKatha #Bhagavat #HindiKatha",
        tags=["ajamil katha", "naam mahima", "narayan naam", "yamdoot vishnudoot", "bhagavat katha hindi",
              "bhakti katha", "jai shri hari"]),
    "ganga_avataran": dict(
        t="गंगा अवतरण 🙏 भगीरथ का तप, और शिव की जटाओं में गंगा",
        hook="सगर के साठ सहस्र पुत्रों की मुक्ति के लिए भगीरथ ने गंगा को धरती पर लाने का तप किया। "
             "पर गंगा का वेग धरती सह न पाती — तब महादेव ने उन्हें अपनी जटाओं में बाँध लिया। 🙏",
        teach="सच्चा प्रयत्न पीढ़ियों का काम पूरा कर देता है — इसीलिए कठिन परिश्रम को भगीरथ प्रयत्न कहते हैं।",
        src="वाल्मीकि रामायण, बालकाण्ड सर्ग 38-44; श्रीमद्भागवत, स्कंध 9", jai="हर हर गंगे 🙏",
        hash="#GangaAvataran #Bhagirath #Mahadev #GangaMaa #BhaktiKatha #HarHarGange #HindiKatha",
        tags=["ganga avataran", "bhagirath katha", "ganga maa", "shiv jata ganga", "bhagirathi",
              "bhakti katha", "har har gange"]),
    "ram_setu": dict(
        t="राम सेतु 🙏 जब राम नाम से पत्थर तैरने लगे",
        hook="सागर ने तीन दिन तक रास्ता नहीं दिया। फिर नल नील ने राम नाम लिखकर पत्थर डाले, और वे तैरने लगे। "
             "सेतु पर चढ़ने से पहले प्रभु ने रामेश्वरम में महादेव की स्थापना की। 🙏",
        teach="राम नाम का सहारा हो, तो पत्थर भी पार हो जाते हैं।",
        src="श्री रामचरितमानस, सुंदरकाण्ड और लंकाकाण्ड; वाल्मीकि रामायण, युद्धकाण्ड 21-22", jai="जय श्री राम 🙏",
        hash="#RamSetu #JaiShriRam #Rameshwaram #NalNeel #BhaktiKatha #Ramayan #HindiKatha",
        tags=["ram setu katha", "ram naam patthar", "rameshwaram", "nal neel", "ramayan katha hindi",
              "bhakti katha", "jai shri ram"]),
    "hanuman_ram_milan": dict(
        t="हनुमान राम मिलन 🙏 ऋष्यमूक पर्वत पर पहली भेंट",
        hook="सुग्रीव ने डरकर हनुमान जी को भेजा — देखो ये दो वीर कौन हैं। ब्राह्मण बनकर हनुमान जी आए, "
             "और जैसे ही प्रभु को पहचाना, चरणों में गिर पड़े। 🙏",
        teach="प्रभु को सबसे प्यारा वह है, जो अनन्य भाव से उनकी सेवा करे।",
        src="श्री रामचरितमानस, किष्किंधाकाण्ड; वाल्मीकि रामायण, किष्किंधाकाण्ड 2-5", jai="जय श्री राम, जय हनुमान 🙏",
        hash="#Hanuman #JaiShriRam #RamHanumanMilan #Kishkindha #BhaktiKatha #JaiHanuman #HindiKatha",
        tags=["hanuman ram milan", "hanuman katha", "rishyamook parvat", "sugriv mitrata", "ramayan katha hindi",
              "bhakti katha", "jai hanuman"]),
    "bharat_paduka": dict(
        t="भरत और प्रभु की खड़ाऊँ 🙏 चौदह वर्ष का त्याग",
        hook="राज्य भरत के चरणों में था, पर वे उसे लेने के बजाय प्रभु को लौटाने चित्रकूट गए। "
             "राम नहीं लौटे — तो भरत उनकी खड़ाऊँ सिर पर रखकर लाए, और कुटिया में रहकर राज्य चलाया। 🙏",
        teach="सच्चा प्रेम पाने में नहीं, सौंपने में है।",
        src="श्री रामचरितमानस, अयोध्याकाण्ड; वाल्मीकि रामायण, अयोध्याकाण्ड", jai="जय श्री राम 🙏",
        hash="#Bharat #RamPaduka #JaiShriRam #Chitrakoot #BhaktiKatha #Ramayan #HindiKatha",
        tags=["bharat paduka", "bharat milap", "ram khadaun", "chitrakoot katha", "ramayan katha hindi",
              "bhakti katha", "jai shri ram"]),
    "shiv_parvati": dict(
        t="शिव पार्वती 🙏 अपर्णा का तप, और महादेव का विवाह",
        hook="नारद जी ने कहा — तुम्हारे पति महादेव होंगे। पार्वती जी ने ऐसा तप किया कि पत्ते खाना भी छोड़ दिया। "
             "सप्तऋषियों ने परीक्षा ली, पर उनका प्रण नहीं डिगा। 🙏",
        teach="श्रद्धा और विश्वास साथ हों, तो प्रभु स्वयं मिलने आते हैं।",
        src="श्री रामचरितमानस, बालकाण्ड (शिव पार्वती विवाह प्रसंग)", jai="हर हर महादेव 🙏",
        hash="#ShivParvati #Mahadev #Aparna #ShivVivah #BhaktiKatha #HarHarMahadev #HindiKatha",
        tags=["shiv parvati vivah", "parvati tap", "aparna katha", "saptarishi pariksha", "mahadev katha hindi",
              "bhakti katha", "har har mahadev"]),
    "ganesh_parikrama": dict(
        t="गणेश परिक्रमा 🙏 माता पिता में पूरा संसार",
        hook="शर्त थी — जो पहले पृथ्वी की परिक्रमा करेगा, उसका विवाह पहले होगा। कार्तिकेय मोर पर उड़ चले। "
             "गणेश जी ने माता पिता की सात परिक्रमा की, और कहा — मेरी पृथ्वी तो यही हैं। 🙏",
        teach="माता पिता के चरण ही पुत्र का सबसे बड़ा तीर्थ हैं।",
        src="शिव पुराण, रुद्र संहिता, कुमार खण्ड", jai="जय श्री गणेश 🙏",
        hash="#Ganesh #GaneshParikrama #ShivParvati #Kartikeya #BhaktiKatha #JaiShriGanesh #HindiKatha",
        tags=["ganesh parikrama katha", "ganesh kartikeya", "mata pita parikrama", "ganesh ji ki katha",
              "shiv puran katha", "bhakti katha", "jai shri ganesh"]),
    "damodar_leela": dict(
        t="दामोदर लीला 🙏 जब माँ यशोदा ने कन्हैया को ऊखल से बाँधा",
        hook="माखन चोरी पर माँ ने कन्हैया को बाँधना चाहा, पर हर रस्सी दो अंगुल छोटी पड़ गई। "
             "माँ थक गईं, तब प्रभु स्वयं बँध गए — और ऊखल खींचते हुए दो वृक्षों का उद्धार कर दिया। 🙏",
        teach="जिसे कोई बाँध नहीं सकता, वह माँ के प्रेम से बँध जाता है।",
        src="श्रीमद्भागवत महापुराण, स्कंध 10, अध्याय 9-10", jai="जय श्री कृष्ण 🙏",
        hash="#DamodarLeela #Krishna #Yashoda #Kanhaiya #BhaktiKatha #JaiShriKrishna #HindiKatha",
        tags=["damodar leela", "yashoda krishna", "ukhal bandhan", "yamalarjun", "bal krishna leela",
              "bhakti katha", "jai shri krishna"]),
    "krishna_janm": dict(
        t='कृष्ण जन्म 🙏 आधी रात कारागार में प्रकट हुए प्रभु',
        hook='कंस के कारागार में आधी रात को चतुर्भुज प्रभु प्रकट हुए। बेड़ियाँ खुलीं, पहरेदार सो गए, शेषनाग ने छाया की, और यमुना ने रास्ता दे दिया। 🙏',
        teach='परित्राणाय साधूनां — सज्जनों की रक्षा के लिए प्रभु हर युग में आते हैं। (श्रीमद्भगवद्गीता 4.8)',
        src='श्रीमद्भागवत महापुराण, स्कंध 10, अध्याय 1-4', jai='जय श्री कृष्ण 🙏',
        hash='#KrishnaJanm #Janmashtami #Krishna #Vasudev #BhaktiKatha #JaiShriKrishna #HindiKatha',
        tags=['krishna janm katha', 'janmashtami katha', 'vasudev yamuna', 'kansa karagar', 'bhagavat katha hindi', 'bhakti katha', 'jai shri krishna']),
    "bal_hanuman": dict(
        t='बाल हनुमान 🙏 जब सूर्य को फल समझकर उड़ चले नन्हे हनुमान',
        hook='नन्हे हनुमान ने उगते सूर्य को पका फल समझा और आकाश में उछल पड़े। इंद्र का वज्र लगा, पवन देव रूठे, और फिर सब देवताओं ने वर दिए। 🙏',
        teach='जिस पर प्रभु की कृपा हो, उसकी चोट भी वरदान बन जाती है।',
        src='वाल्मीकि रामायण, उत्तरकाण्ड सर्ग 35-36', jai='जय बजरंगबली 🙏',
        hash='#BalHanuman #Hanuman #Surya #Bajrangbali #BhaktiKatha #JaiHanuman #HindiKatha',
        tags=['bal hanuman katha', 'hanuman surya fal', 'hanuman naam kaise pada', 'bajrangbali katha', 'ramayan katha hindi', 'bhakti katha', 'jai hanuman']),
    "ahalya_uddhar": dict(
        t='अहल्या उद्धार 🙏 प्रभु के चरण स्पर्श से शिला बनी नारी',
        hook='मिथिला के मार्ग में एक सूना आश्रम, और वहाँ पड़ी एक शिला। प्रभु के चरणों का स्पर्श होते ही, तप की मूर्ति अहल्या प्रकट हो गईं। 🙏',
        teach='परसत पद पावन सोक नसावन, प्रगट भई तपपुंज सही। (श्री रामचरितमानस, बालकाण्ड)',
        src='श्री रामचरितमानस, बालकाण्ड दोहा 209-211', jai='जय श्री राम 🙏',
        hash='#AhalyaUddhar #JaiShriRam #Ramcharitmanas #Ahalya #BhaktiKatha #Ramayan #HindiKatha',
        tags=['ahalya uddhar', 'ahalya katha', 'ram charan sparsh', 'ramcharitmanas bal kand', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "dhanush_bhang": dict(
        t='धनुष भंग 🙏 सीता स्वयंवर में प्रभु ने तोड़ा शिव धनुष',
        hook='दस सहस्र राजा मिलकर भी जिस शिव धनुष को हिला न सके, प्रभु ने उसे कब उठाया, कब चढ़ाया, कब तोड़ा, किसी ने देखा ही नहीं। 🙏',
        teach='लेत चढ़ावत खैंचत गाढ़ें, काहुँ न लखा देख सबु ठाढ़ें। (श्री रामचरितमानस, बालकाण्ड)',
        src='श्री रामचरितमानस, बालकाण्ड दोहा 240-265', jai='जय सिया राम 🙏',
        hash='#DhanushBhang #SitaSwayamvar #JaiSiyaRam #Ramcharitmanas #BhaktiKatha #Ramayan #HindiKatha',
        tags=['dhanush bhang', 'sita swayamvar', 'shiv dhanush', 'ram sita vivah', 'ramayan katha hindi', 'bhakti katha', 'jai siya ram']),
    "nachiketa": dict(
        t='नचिकेता 🙏 वह बालक जो यमराज से आत्मा का ज्ञान लाया',
        hook='पिता ने क्रोध में कहा, तुझे मृत्यु को देता हूँ। नचिकेता यमराज के द्वार पहुँचा, तीन रात भूखा बैठा रहा, और धन ठुकराकर आत्मा का ज्ञान माँगा। 🙏',
        teach='न जायते म्रियते वा विपश्चिन् — आत्मा न जन्म लेती है, न मरती है। (कठोपनिषद् 1.2.18)',
        src='कठोपनिषद्, अध्याय 1, वल्ली 1-2', jai='हरि ॐ तत् सत् 🙏',
        hash='#Nachiketa #KathaUpanishad #Yamraj #Atma #BhaktiKatha #Upanishad #HindiKatha',
        tags=['nachiketa katha', 'nachiketa yamraj', 'katha upanishad hindi', 'atma gyan', 'upanishad katha', 'bhakti katha', 'hari om']),
    "jatayu": dict(
        t='जटायु 🙏 जब प्रभु ने एक गिद्ध को तात कहकर अपने हाथों से विदा किया',
        hook='सीता जी को बचाने वृद्ध जटायु रावण से भिड़ गए। पंख कटे, पर प्रभु का नाम नहीं छूटा। प्रभु ने उनके सिर पर हाथ फेरा, और अपने हाथों से अंतिम क्रिया की। 🙏',
        teach='जा कर नाम मरत मुख आवा, अधमउ मुकुत होइ श्रुति गावा। (श्री रामचरितमानस, अरण्यकाण्ड)',
        src='श्री रामचरितमानस, अरण्यकाण्ड दोहा 28-32', jai='जय श्री राम 🙏',
        hash='#Jatayu #JaiShriRam #Ramcharitmanas #SitaHaran #BhaktiKatha #Ramayan #HindiKatha',
        tags=['jatayu katha', 'jatayu ravan yudh', 'ram jatayu', 'aranya kand', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "ashok_vatika": dict(
        t='अशोक वाटिका 🙏 हनुमान जी को मिलीं माता सीता',
        hook='लंका में खोजते खोजते, हनुमान जी अशोक वाटिका पहुँचे। प्रभु की मुद्रिका गिराई, राम गुण गाए, और माता से बोले — मैं राम दूत हूँ। 🙏',
        teach='अजर अमर गुननिधि सुत होहू, करहुँ बहुत रघुनायक छोहू। (श्री रामचरितमानस, सुंदरकाण्ड)',
        src='श्री रामचरितमानस, सुंदरकाण्ड दोहा 1-17', jai='जय सिया राम, जय हनुमान 🙏',
        hash='#AshokVatika #Hanuman #SitaMata #SundarKand #BhaktiKatha #JaiHanuman #HindiKatha',
        tags=['ashok vatika', 'hanuman sita milan', 'ram mudrika', 'sundar kand katha', 'ramayan katha hindi', 'bhakti katha', 'jai hanuman']),
    "draupadi_akshay_patra": dict(
        t='अक्षय पात्र 🙏 अन्न के एक कण से तृप्त हुए संसार के स्वामी',
        hook='दुर्वासा ऋषि शिष्यों सहित भोजन माँगने आए, और पात्र खाली था। द्रौपदी ने पुकारा, कृष्ण आए, पात्र में लगा साग और अन्न का एक कण खाया — और ऋषियों के पेट भर गए। 🙏',
        teach='पत्रं पुष्पं फलं तोयं — प्रेम से दिया थोड़ा सा भी प्रभु स्वीकार करते हैं। (श्रीमद्भगवद्गीता 9.26)',
        src='महाभारत, वन पर्व (दुर्वासा प्रसंग, गांगुली अनुवाद खंड 261-263)', jai='जय श्री कृष्ण 🙏',
        hash='#Draupadi #AkshayPatra #Krishna #Durvasa #BhaktiKatha #JaiShriKrishna #HindiKatha',
        tags=['akshay patra katha', 'draupadi krishna', 'durvasa rishi', 'mahabharat katha hindi', 'krishna bhakt', 'bhakti katha', 'jai shri krishna']),
    "vibhishan_sharan": dict(
        t='विभीषण शरणागति 🙏 जब प्रभु ने शत्रु के भाई को गले लगाया',
        hook='रावण ने विभीषण को लात मारकर निकाल दिया। वे प्रभु की शरण आए, सुग्रीव को संदेह हुआ, पर प्रभु बोले — शरण में आए को मैं कभी नहीं त्यागता। 🙏',
        teach='कोटि बिप्र बध लागहिं जाहू, आएँ सरन तजउँ नहिं ताहू। (श्री रामचरितमानस, सुंदरकाण्ड)',
        src='श्री रामचरितमानस, सुंदरकाण्ड दोहा 38-49', jai='जय श्री राम 🙏',
        hash='#Vibhishan #Sharanagati #JaiShriRam #SundarKand #BhaktiKatha #Ramayan #HindiKatha',
        tags=['vibhishan sharanagati', 'vibhishan ram milan', 'sharan aaye ko', 'sundar kand katha', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "savitri_satyavan": dict(
        t='सावित्री सत्यवान 🙏 जब यमराज से पति के प्राण लौटा लाई सावित्री',
        hook='नारद जी ने कहा था, सत्यवान एक वर्ष में नहीं रहेगा। उस दिन यमराज आए, और सावित्री उनके पीछे चल पड़ीं — अपने धर्म और प्रेम के बल पर। 🙏',
        teach='धर्म और सच्चे प्रेम के आगे, मृत्यु भी झुक जाती है।',
        src='महाभारत, वन पर्व, पतिव्रता माहात्म्य', jai='जय सती सावित्री 🙏',
        hash='#SavitriSatyavan #VatSavitri #Yamraj #Mahabharat #BhaktiKatha #HindiKatha',
        tags=['savitri satyavan katha', 'vat savitri katha', 'savitri yamraj', 'mahabharat katha hindi', 'pativrata katha', 'bhakti katha']),
    "ganesh_lekhan": dict(
        t='गणेश जी ने लिखा महाभारत 🙏 व्यास जी बोलते गए, लेखनी नहीं रुकी',
        hook='महर्षि व्यास के मन में पूरी महाभारत थी, पर लिखे कौन? गणेश जी बोले — मेरी लेखनी एक क्षण नहीं रुकेगी। 🙏',
        teach='यदिहास्ति तदन्यत्र, यन्नेहास्ति न तत्क्वचित्। धैर्य और लगन से हर बड़ा काम पूरा होता है।',
        src='महाभारत, आदि पर्व, अध्याय 1', jai='जय श्री गणेश 🙏',
        hash='#Ganesh #Mahabharat #VedVyas #BhaktiKatha #HindiKatha',
        tags=['ganesh mahabharat katha', 'ganesh ji ne likha mahabharat', 'ved vyas ganesh', 'mahabharat katha hindi', 'bhakti katha']),
    "ram_rajyabhishek": dict(
        t='श्री राम राज्याभिषेक 🙏 चौदह वर्ष बाद अयोध्या लौटे प्रभु',
        hook='लंका विजय के बाद पुष्पक विमान उतरा, भरत जी प्रभु के चरणों में झुके, और अयोध्या जय जयकार से गूँज उठी। 🙏',
        teach='रामो विग्रहवान् धर्मः — जहाँ धर्म है, वहीं सच्चा राम राज्य है।',
        src='वाल्मीकि रामायण, युद्ध काण्ड, सर्ग 125-128', jai='जय श्री राम 🙏',
        hash='#RamRajyabhishek #JaiShriRam #Ayodhya #Ramayan #BhaktiKatha #HindiKatha',
        tags=['ram rajyabhishek katha', 'ram ayodhya wapsi', 'bharat milap', 'ram rajya', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "ambarish": dict(
        t='भक्त अम्बरीष 🙏 जब सुदर्शन चक्र दुर्वासा ऋषि के पीछे दौड़ा',
        hook='एकादशी का व्रत, दुर्वासा ऋषि का क्रोध, और भगवान का सुदर्शन चक्र — भक्त अम्बरीष की अद्भुत कथा। 🙏',
        teach='अहं भक्तपराधीनः — भगवान अपने भक्तों के अधीन हैं। भक्त की विनम्रता ही उसकी रक्षा है।',
        src='श्रीमद्भागवत महापुराण, स्कन्ध 9, अध्याय 4-5', jai='ॐ नमो नारायणाय 🙏',
        hash='#Ambarish #SudarshanChakra #Durvasa #Ekadashi #Bhagavat #BhaktiKatha #HindiKatha',
        tags=['ambarish katha', 'raja ambarish durvasa', 'sudarshan chakra katha', 'ekadashi katha', 'bhagwat katha hindi', 'bhakti katha']),
    "garud_amrit": dict(
        t='गरुड़ और अमृत कलश 🙏 माँ को मुक्त कराने स्वर्ग तक उड़े गरुड़',
        hook='माँ विनता दासी बनीं, तो पुत्र गरुड़ अमृत लेने स्वर्ग तक उड़ चले — और एक बूँद भी नहीं पी। 🙏',
        teach='माँ की सेवा और प्रभु की भक्ति, दोनों से गरुड़ महान बने।',
        src='महाभारत, आदि पर्व, आस्तीक पर्व, अध्याय 16-34', jai='ॐ नमो नारायणाय 🙏',
        hash='#Garuda #Amrit #Vishnu #Mahabharat #BhaktiKatha #HindiKatha',
        tags=['garud amrit katha', 'garuda vinata katha', 'garud vishnu vahan', 'mahabharat katha hindi', 'bhakti katha']),
    "shravan_kumar": dict(
        t='श्रवण कुमार 🙏 माता पिता की सेवा की अमर कथा',
        hook='सरयू किनारे एक रात, राजा दशरथ का एक बाण, और माता पिता के लिए जल भरने आया एक सेवक पुत्र। 🙏',
        teach='मातृदेवो भव, पितृदेवो भव — माता पिता की सेवा ही सबसे बड़ी पूजा है।',
        src='वाल्मीकि रामायण, अयोध्या काण्ड, सर्ग 63-64; श्रवण नाम और काँवर कथा परंपरा से', jai='जय श्री राम 🙏',
        hash='#ShravanKumar #Dashrath #MataPita #Ramayan #BhaktiKatha #HindiKatha',
        tags=['shravan kumar katha', 'shravan kumar dashrath', 'mata pita seva', 'ramayan katha hindi', 'bhakti katha']),
    "nandi": dict(
        t='नन्दी जी की भक्ति 🙏 कैसे बने महादेव के गणों के स्वामी',
        hook='मित्र और वरुण मुनि ने कहा, यह बालक अल्पायु है। नन्दी मुस्कुराए — जिसके रक्षक महादेव हों, उसे किसका डर? 🙏',
        teach='सच्ची भक्ति मृत्यु के डर को भी मिटा देती है।',
        src='शिव महापुराण, शतरुद्र संहिता', jai='हर हर महादेव 🙏',
        hash='#Nandi #Mahadev #HarHarMahadev #ShivPuran #BhaktiKatha #HindiKatha',
        tags=['nandi katha', 'nandi ganadhyaksha', 'shiv puran katha hindi', 'har har mahadev', 'bhakti katha']),
    "karn_kavach": dict(
        t='दानवीर कर्ण 🙏 जब कर्ण ने इंद्र को कवच कुंडल दान कर दिए',
        hook='सूर्य देव ने स्वप्न में चेताया, फिर भी कर्ण ने अपना व्रत नहीं तोड़ा — कवच और कुंडल भी दान कर दिए। 🙏',
        teach='सच्चा दान बिना शर्त और बिना पछतावे के होता है।',
        src='महाभारत, वन पर्व, कुण्डलाहरण पर्व, अध्याय 300-310', jai='जय श्री कृष्ण 🙏',
        hash='#Karna #DanveerKarna #Mahabharat #BhaktiKatha #HindiKatha',
        tags=['danveer karna katha', 'karna kavach kundal', 'karna indra', 'mahabharat katha hindi', 'bhakti katha']),
    "valmiki_shloka": dict(
        t='आदिकवि वाल्मीकि 🙏 जब करुणा से जन्मा संसार का पहला श्लोक',
        hook='तमसा नदी के किनारे क्रौंच पक्षी का रोना सुनकर, ऋषि के मुख से अपने आप एक श्लोक निकला — और रामायण का जन्म हुआ। 🙏',
        teach='जहाँ करुणा जागती है, वहीं से कविता जन्म लेती है।',
        src='वाल्मीकि रामायण, बाल काण्ड, सर्ग 1-2', jai='जय श्री राम 🙏',
        hash='#Valmiki #Ramayan #AdiKavi #JaiShriRam #BhaktiKatha #HindiKatha',
        tags=['valmiki katha', 'ma nishada shloka', 'adikavi valmiki', 'ramayan ki rachna', 'ramayan katha hindi', 'bhakti katha']),
    "harishchandra": dict(
        t='सत्यवादी राजा हरिश्चंद्र 🙏 सत्य के लिए सब कुछ दे दिया',
        hook='राज्य दान, काशी में बिकना, श्मशान पर पहरा — फिर भी राजा हरिश्चंद्र ने सत्य नहीं छोड़ा। 🙏',
        teach='सत्यमेव जयते — सत्य की ही सदा विजय होती है।',
        src='मार्कण्डेय पुराण, अध्याय 7-8', jai='ॐ नमो नारायणाय 🙏',
        hash='#Harishchandra #SatyamevJayate #MarkandeyaPuran #BhaktiKatha #HindiKatha',
        tags=['raja harishchandra katha', 'satyavadi harishchandra', 'harishchandra taramati', 'satya ki katha', 'bhakti katha']),
    "lav_kush": dict(
        t='लव कुश का रामायण गान 🙏 जब श्री राम की सभा में गूँजी उनकी अपनी कथा',
        hook='दो ऋषि कुमार वीणा लेकर रामायण गाने आए, और स्वर्ण लेने से मना कर दिया। तब प्रभु ने जाना — ये माता सीता के पुत्र हैं। 🙏',
        teach='जो कथा प्रेम से गाई जाए, वह स्वयं भगवान तक पहुँचती है।',
        src='वाल्मीकि रामायण, उत्तर काण्ड, सर्ग 93-95', jai='जय सियाराम 🙏',
        hash='#LavKush #Ramayan #Valmiki #JaiSiyaRam #BhaktiKatha #HindiKatha',
        tags=['lav kush katha', 'lav kush ramayan gaan', 'lav kush ram', 'valmiki ramayan katha', 'bhakti katha', 'jai siyaram']),
    "ram_vanvas": dict(
        t='श्री राम का वनवास 🙏 पिता के वचन के लिए छोड़ा राजपाट',
        hook='जिस दिन राज्याभिषेक होना था, उसी दिन श्री राम मुस्कुराते हुए वन की ओर चल पड़े — पिता के वचन के लिए। 🙏',
        teach='रघुकुल रीति सदा चलि आई, प्रान जाहुँ बरु बचनु न जाई।',
        src='वाल्मीकि रामायण, अयोध्या काण्ड, सर्ग 3-41; श्री रामचरितमानस', jai='जय श्री राम 🙏',
        hash='#RamVanvas #JaiShriRam #Ramayan #Ayodhya #BhaktiKatha #HindiKatha',
        tags=['ram vanvas katha', 'ram ban gaman', 'kaikeyi vardan', 'raghukul reet', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "vrikasur": dict(
        t='वृकासुर (भस्मासुर) और महादेव 🙏 जब वरदान ही बना असुर का अंत',
        hook='भोलेनाथ ने वर दिया, और असुर उसी वर को परखने महादेव के पीछे दौड़ पड़ा। तब भगवान विष्णु एक बालक बनकर आए। 🙏',
        teach='जो वरदान को दूसरों के अहित में लगाए, उसका नाश उसी से होता है।',
        src='श्रीमद्भागवत महापुराण, स्कन्ध 10, अध्याय 88 (वृकासुर; कथा परंपरा में भस्मासुर)', jai='हर हर महादेव 🙏',
        hash='#Bhasmasur #Vrikasur #Mahadev #Vishnu #Bhagavat #BhaktiKatha #HindiKatha',
        tags=['bhasmasur katha', 'vrikasur katha', 'bholenath vardan', 'shiv vishnu katha', 'bhagwat katha hindi', 'bhakti katha']),
    "akrur_darshan": dict(
        t='अक्रूर जी का दर्शन 🙏 यमुना के जल में दिखे भगवान विष्णु',
        hook='कंस के दूत बनकर आए अक्रूर जी, पर मन से प्रभु के भक्त थे। यमुना में डुबकी लगाई, तो जल में स्वयं भगवान दिखे। 🙏',
        teach='भक्त जहाँ भी देखे, उसे प्रभु ही दिखते हैं।',
        src='श्रीमद्भागवत महापुराण, स्कन्ध 10, अध्याय 38-41', jai='जय श्री कृष्ण 🙏',
        hash='#Akrur #Krishna #Yamuna #Bhagavat #BhaktiKatha #HindiKatha',
        tags=['akrur katha', 'akrur darshan yamuna', 'krishna mathura gaman', 'bhagwat katha hindi', 'bhakti katha', 'jai shri krishna']),
    "hanuman_samudra_langhan": dict(
        t='हनुमान जी की छलांग 🙏 सौ योजन का सागर एक छलांग में पार',
        hook='जामवंत जी ने बल याद दिलाया, और पवन पुत्र जय श्री राम कहकर आकाश में उड़ चले — मैनाक, सुरसा, सिंहिका, कोई नहीं रोक सका। 🙏',
        teach='राम काजु कीन्हें बिनु, मोहि कहाँ बिश्राम।',
        src='वाल्मीकि रामायण, किष्किन्धा काण्ड 64-67, सुन्दर काण्ड सर्ग 1; श्री रामचरितमानस, सुन्दरकाण्ड', jai='जय बजरंगबली 🙏',
        hash='#Hanuman #SundarKand #Surasa #JaiBajrangbali #Ramayan #BhaktiKatha #HindiKatha',
        tags=['hanuman samudra langhan', 'hanuman surasa katha', 'sundar kand katha', 'hanuman ji ki chhalang', 'ramayan katha hindi', 'bhakti katha']),
    "rantidev": dict(
        t='राजा रन्तिदेव 🙏 अड़तालीस दिन भूखे रहकर भी सब दान कर दिया',
        hook='उनचासवें दिन थोड़ा भोजन और जल मिला, और राजा रन्तिदेव ने वह भी अतिथियों को दे दिया। 🙏',
        teach='न कामयेऽहं गतिमीश्वरात्पराम् — सबके दुख को अपना समझना ही सच्ची भक्ति है।',
        src='श्रीमद्भागवत महापुराण, स्कन्ध 9, अध्याय 21', jai='ॐ नमो नारायणाय 🙏',
        hash='#Rantidev #Daan #Bhagavat #BhaktiKatha #HindiKatha',
        tags=['rantidev katha', 'raja rantidev', 'daan ki katha', 'bhagwat katha hindi', 'bhakti katha']),
    "ravan_kailash": dict(
        t='रावण और कैलाश 🙏 जब महादेव के अँगूठे से झुका अहंकार',
        hook='अहंकारी रावण ने कैलाश उठाना चाहा, महादेव ने खेल ही खेल में अँगूठा दबाया — और फिर रावण ने रोते हुए साम गान से स्तुति की। 🙏',
        teach='अहंकार झुकता है, तो भक्ति से ही कृपा मिलती है।',
        src='वाल्मीकि रामायण, उत्तर काण्ड, सर्ग 16', jai='हर हर महादेव 🙏',
        hash='#Ravan #Kailash #Mahadev #HarHarMahadev #BhaktiKatha #HindiKatha',
        tags=['ravan kailash katha', 'ravan shiv bhakti', 'mahadev katha', 'bhakti katha']),
    "vidur_bhoj": dict(
        t='विदुर जी का भोजन 🙏 जब प्रभु ने महल का भोज छोड़ प्रेम का भोजन किया',
        hook='दुर्योधन का राजसी भोज छोड़कर श्री कृष्ण विदुर जी के सादे घर पहुँचे — भगवान भोग नहीं, भाव के भूखे हैं। 🙏',
        teach='पत्रं पुष्पं फलं तोयं, यो मे भक्त्या प्रयच्छति।',
        src='महाभारत, उद्योग पर्व (आलोचनात्मक संस्करण 5.89; गांगुली खंड 91)', jai='जय श्री कृष्ण 🙏',
        hash='#Vidur #Krishna #Bhav #Mahabharat #BhaktiKatha #HindiKatha',
        tags=['vidur krishna katha', 'vidur bhoj', 'krishna bhav ke bhukhe', 'mahabharat katha hindi', 'bhakti katha']),
    "lanka_dahan": dict(
        t='लंका दहन 🙏 जब हनुमान जी की पूँछ से जल उठी सोने की लंका',
        hook='रावण ने हनुमान जी की पूँछ में आग लगवाई, माता सीता ने अग्नि देव से प्रार्थना की — और जल उठी लंका। 🙏',
        teach='जिसके साथ प्रभु हों, उसे आग भी नहीं जला सकती।',
        src='वाल्मीकि रामायण, सुन्दर काण्ड, सर्ग 41-56', jai='जय बजरंगबली 🙏',
        hash='#LankaDahan #Hanuman #SundarKand #JaiBajrangbali #Ramayan #BhaktiKatha #HindiKatha',
        tags=['lanka dahan katha', 'hanuman lanka dahan', 'sundar kand katha', 'ramayan katha hindi', 'bhakti katha', 'jai bajrangbali']),
    "uddhav_gopi": dict(
        t='उद्धव और गोपियाँ 🙏 जब ज्ञान प्रेम के आगे झुक गया',
        hook='श्री कृष्ण ने ज्ञानी उद्धव को ब्रज भेजा, और गोपियों का प्रेम देखकर उद्धव जी का ज्ञान का अभिमान पिघल गया। 🙏',
        teach='ज्ञान से भगवान जाने जाते हैं, पर प्रेम से पाए जाते हैं।',
        src='श्रीमद्भागवत महापुराण, स्कन्ध 10, अध्याय 46-47', jai='जय श्री राधे कृष्ण 🙏',
        hash='#Uddhav #Gopi #Krishna #Braj #Bhagavat #BhaktiKatha #HindiKatha',
        tags=['uddhav gopi samvad', 'uddhav gopi katha', 'bhramar geet', 'braj prem katha', 'bhagwat katha hindi', 'bhakti katha']),
    "angad_paon": dict(
        t='अंगद का पाँव 🙏 रावण की सभा में कोई हिला न सका',
        hook='श्री राम के दूत अंगद जी ने रावण की सभा में पैर जमा दिया — बड़े बड़े योद्धा हार गए, और रावण झुका तो अंगद जी बोले: राम के चरण पकड़ो। 🙏',
        teach='जिसके मन में प्रभु का बल हो, उसे कोई हिला नहीं सकता।',
        src='श्री रामचरितमानस, लंकाकाण्ड', jai='जय श्री राम 🙏',
        hash='#Angad #JaiShriRam #LankaKand #Ramayan #BhaktiKatha #HindiKatha',
        tags=['angad ka paon', 'angad ravan samvad', 'lanka kand katha', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "ram_janm": dict(
        t='श्री राम जन्म 🙏 भए प्रगट कृपाला दीनदयाला',
        hook='राजा दशरथ के पुत्रेष्टि यज्ञ से अयोध्या में स्वयं प्रभु बालक बनकर प्रकट हुए — माता कौशल्या ने कहा, प्रभु, बालक बन जाइए। 🙏',
        teach='दीनों पर दया करने वाले प्रभु, भक्त के प्रेम से बालक बन जाते हैं।',
        src='वाल्मीकि रामायण, बालकाण्ड; श्री रामचरितमानस, बालकाण्ड', jai='जय श्री राम 🙏',
        hash='#RamJanm #RamNavami #JaiShriRam #Ramayan #BhaktiKatha #HindiKatha',
        tags=['ram janm katha', 'bhaye pragat kripala', 'ram navami katha', 'ramayan katha hindi', 'bhakti katha', 'jai shri ram']),
    "putana_moksha": dict(
        t='पूतना मोक्ष 🙏 विष देने आई, माता की गति पाई',
        hook='कंस ने पूतना को गोकुल भेजा — बाल कृष्ण ने दूध के साथ उसके प्राण खींच लिए, फिर भी प्रभु ने उसे माता की गति दी। 🙏',
        teach='प्रभु दोष नहीं देखते, केवल संबंध देखते हैं।',
        src='श्रीमद्भागवत महापुराण, दशम स्कंध, अध्याय 6', jai='जय श्री कृष्ण 🙏',
        hash='#Putana #BalKrishna #JaiShriKrishna #Bhagavatam #BhaktiKatha #HindiKatha',
        tags=['putana vadh katha', 'bal krishna leela', 'gokul katha', 'bhagwat katha hindi', 'bhakti katha', 'jai shri krishna']),
    "rukmini_vivah": dict(
        t='रुक्मिणी का संदेश 🙏 जब प्रभु स्वयं लेने आए',
        hook='रुक्मिणी जी ने मन से श्री कृष्ण को पति चुना और चिट्ठी भेजी — प्रभु रथ लेकर आए और अंबिका मंदिर से उन्हें ले गए। 🙏',
        teach='जो सच्चे मन से प्रभु को पुकारे, प्रभु स्वयं उसे लेने आते हैं।',
        src='श्रीमद्भागवत महापुराण, दशम स्कंध, अध्याय 52-54', jai='जय श्री कृष्ण, जय रुक्मिणी माता 🙏',
        hash='#Rukmini #JaiShriKrishna #Dwarka #Bhagavatam #BhaktiKatha #HindiKatha',
        tags=['rukmini vivah katha', 'rukmini krishna', 'rukmini patra', 'bhagwat katha hindi', 'bhakti katha', 'jai shri krishna']),
    "brahma_moh": dict(
        t='ब्रह्मा जी का मोह 🙏 कन्हैया बने सारे बछड़े और ग्वाल',
        hook='ब्रह्मा जी ने बछड़े और ग्वाल बाल छिपा दिए — तो कन्हैया स्वयं उतने ही बछड़े और बालक बन गए, और ब्रह्मा जी चरणों में गिर पड़े। 🙏',
        teach='बड़ा ज्ञान भी प्रेम के आगे छोटा पड़ जाता है।',
        src='श्रीमद्भागवत महापुराण, दशम स्कंध, अध्याय 13-14', jai='जय श्री कृष्ण 🙏',
        hash='#BrahmaMoh #Kanhaiya #JaiShriKrishna #Bhagavatam #BhaktiKatha #HindiKatha',
        tags=['brahma moh katha', 'brahma vimohan leela', 'krishna leela', 'bhagwat katha hindi', 'bhakti katha', 'jai shri krishna']),
    "kirat_arjun": dict(
        t='किरात और अर्जुन 🙏 जब महादेव शिकारी बनकर आए',
        hook='अर्जुन के तप की परीक्षा लेने महादेव किरात बनकर आए — युद्ध में अर्जुन हारे, पर माला किरात के सिर पर देखकर पहचान गए, और पाशुपत अस्त्र पाया। 🙏',
        teach='जो हार कर भी प्रभु की शरण न छोड़े, प्रभु उसी को सबसे बड़ा वर देते हैं।',
        src='महाभारत, वन पर्व (कैरात पर्व)', jai='हर हर महादेव 🙏',
        hash='#KiratArjun #Mahadev #HarHarMahadev #Mahabharat #BhaktiKatha #HindiKatha',
        tags=['kirat arjun katha', 'pashupatastra katha', 'mahabharat katha hindi', 'shiv katha hindi', 'bhakti katha', 'har har mahadev']),
    "kamdev_dahan": dict(
        t='कामदेव दहन 🙏 महादेव का तीसरा नेत्र',
        hook='देवताओं के लिए कामदेव ने महादेव की समाधि तोड़ी — तीसरा नेत्र खुला, और वे भस्म होकर अनंग कहलाए। 🙏',
        teach='जिसने काम को जीत लिया, वही सच्चा योगी है।',
        src='श्री रामचरितमानस, बालकाण्ड; शिव महापुराण, रुद्र संहिता', jai='हर हर महादेव 🙏',
        hash='#KamdevDahan #Mahadev #HarHarMahadev #ShivKatha #BhaktiKatha #HindiKatha',
        tags=['kamdev dahan katha', 'shiv tisra netra', 'shiv parvati katha', 'shiv katha hindi', 'bhakti katha', 'har har mahadev']),
    "ganesh_janm": dict(
        t='श्री गणेश जन्म 🙏 माता का पुत्र, गणों का स्वामी',
        hook='माता पार्वती ने अपने शरीर के मैल से बालक रचा, जिसने महादेव को भी द्वार पर रोक दिया — फिर वही बने प्रथम पूज्य गणपति। 🙏',
        teach='हर शुभ काम में सबसे पहले गणेश पूजे जाते हैं।',
        src='शिव महापुराण, रुद्र संहिता, कुमार खण्ड', jai='गणपति बप्पा मोरया 🙏',
        hash='#GaneshJanm #Ganpati #GanpatiBappaMorya #ShivPurana #BhaktiKatha #HindiKatha',
        tags=['ganesh janm katha', 'ganesh ji ki katha', 'ganpati bappa', 'shiv puran katha', 'bhakti katha', 'ganpati bappa morya']),
    "narad_moh": dict(
        t='नारद मोह 🙏 जब प्रभु ने भक्त का अभिमान हरा',
        hook='काम को जीतकर नारद जी को अभिमान हुआ — प्रभु की माया से स्वयंवर में वानर मुख मिला, और नारद जी चरणों में गिर पड़े। 🙏',
        teach='प्रभु भक्त का अहंकार नहीं रहने देते, यही उनकी सबसे बड़ी कृपा है।',
        src='श्री रामचरितमानस, बालकाण्ड', jai='नारायण नारायण 🙏',
        hash='#NaradMoh #Narayan #Ramcharitmanas #BhaktiKatha #HindiKatha #Katha',
        tags=['narad moh katha', 'narad muni katha', 'ramcharitmanas katha', 'vishnu katha hindi', 'bhakti katha', 'narayan narayan']),
    "dadhichi": dict(
        t='महर्षि दधीचि का दान 🙏 हड्डियों से बना वज्र',
        hook='वृत्रासुर से देवताओं को बचाने के लिए महर्षि दधीचि ने अपनी देह दे दी — उनकी हड्डियों से बना इंद्र का वज्र। 🙏',
        teach='दूसरों के लिए जो सब कुछ दे दे, वही सच्चा दानी है।',
        src='श्रीमद्भागवत महापुराण, षष्ठ स्कंध, अध्याय 9-10', jai='जय महर्षि दधीचि 🙏',
        hash='#Dadhichi #Vajra #Bhagavatam #DaanKatha #BhaktiKatha #HindiKatha',
        tags=['dadhichi katha', 'maharshi dadhichi daan', 'vritrasur katha', 'bhagwat katha hindi', 'bhakti katha', 'jai shri hari']),
    "prithu": dict(
        t='राजा पृथु और धरती माता 🙏 पृथ्वी नाम कैसे पड़ा',
        hook='अकाल में राजा पृथु ने धनुष उठाया, धरती गाय बनकर भागी — फिर माता की बात मानकर राजा ने उन्हें दुहा, और अन्न लौट आया। 🙏',
        teach='धरती माता माँ हैं, उनसे उतना ही लो जितना आवश्यक हो।',
        src='श्रीमद्भागवत महापुराण, चतुर्थ स्कंध, अध्याय 15-20', jai='जय धरती माता 🙏',
        hash='#Prithu #DhartiMata #Bhagavatam #BhaktiKatha #HindiKatha #Katha',
        tags=['raja prithu katha', 'prithvi naam katha', 'dharti mata katha', 'bhagwat katha hindi', 'bhakti katha', 'jai shri hari']),
}


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                          "-of", "json", path], capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    return j["streams"][0]["width"], j["streams"][0]["height"], round(float(j["format"]["duration"]), 1)


def main():
    series = json.load(open(f"{FILMS}/series.json", encoding="utf-8"))
    for film in series["films"]:
        slug, tag = film["slug"], film["tag"]
        if slug not in M:
            continue
        mp4 = [p for p in glob.glob(f"{FILMS}/{slug}/{slug}_*.mp4")]
        if not mp4:
            print(f"skip {slug}: no final film yet")
            continue
        w, h, dur = probe(mp4[0])
        m = M[slug]
        short = h > w
        num = tag.split()[-1]
        desc = (f"{m['hook']}\n\n{m['teach']}\n\n📖 कथा का आधार: {m['src']}\n🎭 रंगमंच — हाथ से बने कागज़ के मंच पर भक्ति कथा\n{CREDIT}\n\n"
                f"{m['jai']}\n\n{m['hash']}" + (" #shorts" if short else ""))
        title = f"{m['t']} | {tag}"
        assert len(title) <= 100, (slug, len(title))
        meta = {"title": title, "description": desc, "tags": m["tags"] + ["omkar shiv bhakti"], "categoryId": "24",
                "projectId": f"omkar-bhakti-katha-{num}-{slug}", "madeForKids": False, "notifySubscribers": True, "language": "hi",
                "durationSeconds": dur, "width": w, "height": h}
        os.makedirs(f"{FILMS}/{slug}/youtube_pack", exist_ok=True)
        with open(f"{FILMS}/{slug}/youtube_pack/schedule_meta.json", "w", encoding="utf-8", newline="\n") as fh:
            json.dump(meta, fh, ensure_ascii=False, indent=2)
        print(f"meta {slug}: {w}x{h} {dur}s, title {len(title)} chars")


if __name__ == "__main__":
    main()
