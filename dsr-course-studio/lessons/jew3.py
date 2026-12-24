#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 3: "Silver, Diamonds and Stones"
# Raghav reads a certificate aloud to his mother and stops at the third line. With his first salary he had bought her a pendant: "Real diamond!" Tara heard it, saw the small letters on the tag, and kept silent so as not to spoil his joy;
# she told him everything about the silver chain and nothing about the stone. "Maa, maine aapse jhooth bola. Aur mujhe pata bhi nahi tha." His mother keeps the pendant, and tells every neighbour its full, true name.
# python3 lessons/jew3.py [order]
from lessonkit import *
SLUG = 'silver-diamonds-stones'
narrator_1 = V('narrator', None, 'narrator')
raghav_1 = V('raghav', 'Raghav', 'raghav')
tara_1 = V('tara', 'Tara', 'tara')
narrator_2 = V('narrator', None, 'narrator2')
ragmaa_1 = V('ragmaa', "Raghav's Maa", 'ragmaa')
raghav_2 = V('raghav', 'Raghav', 'raghav2')
tara_2 = V('tara', 'Tara', 'tara2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
ragmaa_2 = V('ragmaa', "Raghav's Maa", 'ragmaa2')
ragmaa_3 = V('ragmaa', "Raghav's Maa", 'ragmaa3')
lines = [
 narrator_1('a1', 'राघव, Maa को, एक certificate पढ़कर सुना रहा था।', 'Raghav, Maa ko, ek certificate padhkar suna raha tha.', 0.9),
 narrator_1('a2', 'और third line पर, वह रुक गया।', 'Aur third line par, woh ruk gaya.', 0.7),
 narrator_1('b1', 'Two दिन पहले, उसकी पहली salary आई थी। और वह, Maa के लिए, एक pendant लेने आया था।', '2 din pehle, uski pehli salary aayi thi. Aur woh, Maa ke liye, ek pendant lene aaya tha.', 1.5),
 raghav_1('r1', 'Maa! आपके लिए, diamond ले रहा हूँ! Real diamond!', 'Maa! Aapke liye, diamond le raha hoon! Real diamond!', 0.8),
 narrator_1('b2', 'तारा ने, यह सुना। फिर उसने, pendant का tag देखा। छोटे letters में, वहाँ, कुछ और लिखा था।', 'Tara ne, yeh suna. Phir usne, pendant ka tag dekha. Chhote letters mein, wahan, kuch aur likha tha.', 1.0),
 tara_1('t1', 'Sir, chain, hallmarked silver की है। यह देखिए, nine twenty-five, और HUID।', 'Sir, chain, hallmarked silver ki hai. Yeh dekhiye, 925, aur HUID.', 1.0),
 narrator_1('b3', 'Silver के बारे में, तारा ने, सब कुछ बताया। Diamond के बारे में, कुछ नहीं।', 'Silver ke baare mein, Tara ne, sab kuch bataya. Diamond ke baare mein, kuch nahi.', 0.9),
 narrator_2('b4', 'राघव, इतना ख़ुश था। तारा, उस ख़ुशी को, कम नहीं करना चाहती थी।', 'Raghav, itna khush tha. Tara, us khushi ko, kam nahi karna chahti thi.', 0.8),
 narrator_2('c1', 'और अब, राघव, Maa के सामने, चुप था।', 'Aur ab, Raghav, Maa ke saamne, chup tha.', 1.5),
 ragmaa_1('p1', 'क्या लिखा है, बेटा?', 'Kya likha hai, beta?', 0.8),
 raghav_2('r2', 'Laboratory-grown diamond।', 'Laboratory-grown diamond.', 1.0),
 raghav_2('r3', 'Maa, मैंने आपसे, झूठ बोला। और मुझे, पता भी नहीं था।', 'Maa, maine aapse, jhooth bola. Aur mujhe, pata bhi nahi tha.', 1.5),
 narrator_2('d1', 'उसी शाम, उसने, store में phone किया।', 'Usi shaam, usne, store mein phone kiya.', 2.2),
 raghav_2('r4', "Ma'am, यह laboratory-grown diamond, क्या होता है?", "Ma'am, yeh laboratory-grown diamond, kya hota hai?", 0.8),
 tara_2('t2', 'Sir, natural diamond, ज़मीन से आता है। यह, laboratory में बना है। चमक, वैसी ही है। पर price, अलग है।', 'Sir, natural diamond, zameen se aata hai. Yeh, laboratory mein bana hai. Chamak, waisi hi hai. Par price, alag hai.', 0.9),
 tara_2('t3', 'यह बात, मुझे, bill बनने से पहले, बतानी चाहिए थी। Sorry, sir।', 'Yeh baat, mujhe, bill banne se pehle, bataani chahiye thi. Sorry, sir.', 0.9),
 narrator_3('e1', 'Stone, laboratory-grown है, तो price से पहले बताइए। और पूरा नाम बोलिए, laboratory-grown diamond। Short form नहीं।', 'Stone, laboratory-grown hai, toh price se pehle bataiye. Aur poora naam boliye, laboratory-grown diamond. Short form nahi.', 1.4),
 narrator_3('e2', 'फिर certificate, easy words में पढ़िए। Carat, मतलब diamond का weight। Gold वाला karat, अलग है। वह, purity है।', 'Phir certificate, easy words mein padhiye. Carat, matlab diamond ka weight. Gold waala karat, alag hai. Woh, purity hai.', 0.9),
 narrator_3('e3', 'Cut, मतलब चमक कितनी अच्छी है। Colour, मतलब diamond, कितना colourless है। Clarity, मतलब, अंदर के marks, कितने कम हैं।', 'Cut, matlab chamak kitni achhi hai. Colour, matlab diamond, kitna colourless hai. Clarity, matlab, andar ke marks, kitne kam hain.', 0.8),
 narrator_3('e4', 'और silver में, hallmarking, voluntary है। पर hallmark है, तो September twenty twenty-five से, उस पर, HUID भी होता है।', 'Aur silver mein, hallmarking, voluntary hai. Par hallmark hai, toh September 2025 se, us par, HUID bhi hota hai.', 1.0),
 narrator_3('g1', 'आज, एक diamond certificate, बोलकर पढ़िए। और हर line का मतलब, easy words में बताइए।', 'Aaj, ek diamond certificate, bolkar padhiye. Aur har line ka matlab, easy words mein bataiye.', 1.2),
 narrator_4('h1', 'राघव ने, Maa से कहा, यह pendant, change कर लेते हैं।', 'Raghav ne, Maa se kaha, yeh pendant, change kar lete hain.', 1.7),
 ragmaa_2('p2', 'Diamond, laboratory का हो, या ज़मीन का, बेटा। पहली salary तो, आपकी ही है।', 'Diamond, laboratory ka ho, ya zameen ka, beta. Pehli salary toh, aapki hi hai.', 1.0),
 narrator_4('h2', 'और अब, पड़ोस में जो भी पूछता है, Maa, पूरा नाम बताती हैं।', 'Aur ab, pados mein jo bhi poochta hai, Maa, poora naam bataati hain.', 1.6),
 ragmaa_3('p3', 'Laboratory-grown diamond है। मेरे बेटे ने, अपनी पहली salary से लिया है।', 'Laboratory-grown diamond hai. Mere bete ne, apni pehli salary se liya hai.', 1.1),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'raghav': 'X0Kc6dUd5Kws5uwEyOnL', 'tara': 'KYiVPerWcenyBTIvWbfY', 'ragmaa': 'cfZFkF7j9iAqT22UYROG'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'r1': '[warmly] ', 'b2': '[calm] ', 't1': '[confident] ', 'b3': '[calm] ', 'b4': '[calm] ', 'c1': '[calm] ', 'p1': '[warmly] ', 'r2': '[calm] ', 'r3': '[calm] ', 'd1': '[calm] ', 'r4': '[calm] ', 't2': '[calm] ', 't3': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'p2': '[warmly] ', 'h2': '[warmly] ', 'p3': '[confident] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Silver, Diamonds and Stones", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Raghav": "Laksh", "Tara": "Sia", "Raghav's Maa": "Aparna", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
