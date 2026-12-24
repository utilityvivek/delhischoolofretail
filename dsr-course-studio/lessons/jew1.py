#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 1: "Gold in Plain Words"
# At a family function Bua ji reads the new bride's ring through her glasses: "750? Gold toh 916 hota hai. Yeh kam waala hai." The ring was a gift of the bride's father. In the store she had asked what 750 means,
# and Dev was ashamed to say that he did not know. Next day Bua ji comes herself, with a box of 24 laddoos, and Dev explains karat with it. On Sunday she puts the ring back on Nandini's finger and explains the laddoos to everybody.
# python3 lessons/jew1.py [order]
from lessonkit import *
SLUG = 'gold-in-plain-words'
narrator_1 = V('narrator', None, 'narrator')
bua_1 = V('bua', 'Bua ji', 'bua')
nandini_1 = V('nandini', 'Nandini', 'nandini')
dev_1 = V('dev', 'Dev', 'dev')
narrator_2 = V('narrator', None, 'narrator2')
bua_2 = V('bua', 'Bua ji', 'bua2')
dev_2 = V('dev', 'Dev', 'dev2')
narrator_3 = V('narrator', None, 'narrator3')
dev_3 = V('dev', 'Dev', 'dev3')
bua_3 = V('bua', 'Bua ji', 'bua3')
narrator_4 = V('narrator', None, 'narrator4')
bua_4 = V('bua', 'Bua ji', 'bua4')
lines = [
 narrator_1('a1', 'नई bride की ring को, बुआ जी ने, चश्मा लगाकर पढ़ा।', 'Nayi bride ki ring ko, Bua ji ne, chashma lagakar padha.', 0.9),
 narrator_1('a2', 'और जो number उन्होंने पढ़ा, उससे, पूरा घर चुप हो गया।', 'Aur jo number unhone padha, usse, poora ghar chup ho gaya.', 0.7),
 bua_1('k1', 'Seven fifty? बेटा, gold तो, nine one six होता है। यह तो, कम वाला है।', '750? Beta, gold toh, 916 hota hai. Yeh toh, kam waala hai.', 0.8),
 narrator_1('b1', 'यह ring, नंदिनी को, उसके papa ने दी थी।', 'Yeh ring, Nandini ko, uske papa ne di thi.', 1.2),
 narrator_1('b2', 'और यही question, उसने, store में भी पूछा था।', 'Aur yahi question, usne, store mein bhi poocha tha.', 0.8),
 nandini_1('n1', 'यह seven fifty, क्या होता है?', 'Yeh 750, kya hota hai?', 0.8),
 dev_1('d1', "कुछ नहीं, ma'am। सिर्फ़, एक number है।", "Kuch nahi, ma'am. Sirf, ek number hai.", 0.8),
 narrator_1('b3', 'Dev को, सच में पता नहीं था। और customer के सामने, यह कहने में, उसे शर्म आई।', 'Dev ko, sach mein pata nahi tha. Aur customer ke saamne, yeh kehne mein, use sharm aayi.', 1.0),
 narrator_2('b4', 'उस शाम, papa ने phone पर पूछा, ring कैसी लगी? नंदिनी ने कहा, बहुत अच्छी।', 'Us shaam, papa ne phone par poocha, ring kaisi lagi? Nandini ne kaha, bahut achhi.', 1.3),
 narrator_2('b5', 'और ring का box, बंद कर दिया।', 'Aur ring ka box, band kar diya.', 0.8),
 narrator_2('c1', 'अगले दिन, store में, नंदिनी नहीं आई। बुआ जी आईं। लड्डू के box के साथ।', 'Agle din, store mein, Nandini nahi aayi. Bua ji aayin. Laddoo ke box ke saath.', 2.0),
 bua_2('k2', 'बेटा, हमारी बहू को, कम वाला gold, किसने दिया?', 'Beta, hamari bahu ko, kam waala gold, kisne diya?', 0.8),
 dev_2('d2', 'मैंने, बुआ जी। उस दिन, मुझे इस number का मतलब, नहीं पता था। और यह बात, मैंने बताई नहीं।', 'Maine, Bua ji. Us din, mujhe is number ka matlab, nahi pata tha. Aur yeh baat, maine batayi nahi.', 1.1),
 dev_2('d3', 'आज, मुझे पता है। क्या मैं, आपका लड्डू का box, use कर सकता हूँ?', 'Aaj, mujhe pata hai. Kya main, aapka laddoo ka box, use kar sakta hoon?', 0.8),
 dev_2('d4', 'इसमें, twenty-four लड्डू हैं। मान लीजिए, सब pure gold हैं। तो यह, twenty-four karat है।', 'Ismein, 24 laddoo hain. Maan lijiye, sab pure gold hain. Toh yeh, 24 karat hai.', 1.2),
 dev_2('d5', 'अब, twenty-two gold के, और two, दूसरे metal के। यह, twenty-two karat है।', 'Ab, 22 gold ke, aur 2, doosre metal ke. Yeh, 22 karat hai.', 0.8),
 narrator_3('e1', 'इसीलिए, twenty-two karat पर, nine one six लिखा होता है। मतलब, हर one thousand parts में, nine hundred sixteen parts, gold।', 'Isiliye, 22 karat par, 916 likha hota hai. Matlab, har 1000 parts mein, 916 parts, gold.', 0.8),
 dev_3('d6', 'और eighteen gold के, six दूसरे metal के। यह, eighteen karat है। Number, seven fifty।', 'Aur 18 gold ke, 6 doosre metal ke. Yeh, 18 karat hai. Number, 750.', 0.8),
 bua_2('k3', 'तो six लड्डू, कम क्यों कर दिए?', 'Toh 6 laddoo, kam kyun kar diye?', 0.9),
 dev_3('d7', 'क्योंकि gold, जितना pure, उतना soft। इस ring में, diamond है। और diamond के लिए, strong gold चाहिए।', 'Kyunki gold, jitna pure, utna soft. Is ring mein, diamond hai. Aur diamond ke liye, strong gold chahiye.', 0.8),
 bua_3('k4', 'मतलब, यह कम वाली, नहीं है?', 'Matlab, yeh kam waali, nahi hai?', 1.0),
 dev_3('d8', 'नहीं, बुआ जी। यह, सही वाली है।', 'Nahi, Bua ji. Yeh, sahi waali hai.', 0.9),
 narrator_3('e2', 'Twenty-four karat, nine ninety-five। सबसे pure, और सबसे soft। Coins और bars के लिए।', '24 karat, 995. Sabse pure, aur sabse soft. Coins aur bars ke liye.', 1.4),
 narrator_3('e3', 'Twenty-three, nine fifty-eight। और twenty-two, nine one six। Plain bangles और necklace के लिए।', '23, 958. Aur 22, 916. Plain bangles aur necklace ke liye.', 0.7),
 narrator_3('e4', 'Twenty, eight thirty-three। और eighteen, seven fifty। Diamond वाली jewellery के लिए।', '20, 833. Aur 18, 750. Diamond waali jewellery ke liye.', 0.7),
 narrator_3('e5', 'और fourteen, five eighty-five। Light weight, और रोज़ पहनने के लिए।', 'Aur 14, 585. Light weight, aur roz pehanne ke liye.', 0.7),
 narrator_3('e6', "और अगर answer नहीं पता, तो कहिए। Ma'am, मैं अभी पूछकर, आपको बताता हूँ।", "Aur agar answer nahi pata, toh kahiye. Ma'am, main abhi poochkar, aapko batata hoon.", 1.0),
 narrator_3('g1', 'आज, एक colleague को, twenty-two karat और eighteen karat समझाइए। हर एक, twenty seconds में।', 'Aaj, ek colleague ko, 22 karat aur 18 karat samjhaiye. Har ek, 20 seconds mein.', 1.3),
 narrator_4('h1', 'Sunday को, बुआ जी ने, वही ring, पूरे घर के सामने, नंदिनी को पहनाई।', 'Sunday ko, Bua ji ne, wahi ring, poore ghar ke saamne, Nandini ko pehnaayi.', 1.7),
 bua_4('k5', 'Ring में, कुछ कम नहीं था, बेटा। मुझे ही, कम पता था।', 'Ring mein, kuch kam nahi tha, beta. Mujhe hi, kam pata tha.', 1.0),
 bua_4('k6', 'और अब, सब लोग, यहाँ देखिए! इस box में, twenty-four लड्डू हैं।', 'Aur ab, sab log, yahan dekhiye! Is box mein, 24 laddoo hain.', 1.3),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'bua': 'wSMP2ehaozb5I36yi8vg', 'nandini': 'mg9npuuaf8WJphS6E0Rt', 'dev': 'ejEbxInt9RlLEamjv6DW'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'k1': '[confident] ', 'b1': '[calm] ', 'b2': '[calm] ', 'n1': '[warmly] ', 'd1': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'c1': '[calm] ', 'k2': '[confident] ', 'd2': '[calm] ', 'd3': '[warmly] ', 'd4': '[confident] ', 'd5': '[confident] ', 'e1': '[confident] ', 'd6': '[confident] ', 'k3': '[calm] ', 'd7': '[warmly] ', 'k4': '[calm] ', 'd8': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'e6': '[calm] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k5': '[warmly] ', 'k6': '[confident] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Gold in Plain Words", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Bua ji": "Dulari Didi", "Nandini": "Aisha", "Dev": "Dev", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
