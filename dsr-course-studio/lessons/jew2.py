#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 2: "Show the Hallmark"
# A store in which one can see what people think: over every customer hangs a sign, "Asli hai?". Meera says "sochkar bataungi" and thinks: if I ask, they will be hurt. Ritu smiles and thinks: if I show the hallmark, she will doubt.
# Both are considerate, so nobody says anything. "Unhone kya kaha?" "Aur unhone, socha kya?" Ritu shows the BIS mark, the purity and the HUID before anybody asks. Harpreet only asks for the bill; his sign says what he thinks.
# python3 lessons/jew2.py [order]
from lessonkit import *
SLUG = 'show-the-hallmark'
narrator_1 = V('narrator', None, 'narrator')
meera_1 = V('meera', 'Meera', 'meera')
ritu_1 = V('ritu', 'Ritu', 'ritu')
narrator_2 = V('narrator', None, 'narrator2')
harpreet_1 = V('harpreet', 'Harpreet', 'harpreet')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_3 = V('narrator', None, 'narrator3')
meera_2 = V('meera', 'Meera', 'meera2')
narrator_4 = V('narrator', None, 'narrator4')
harpreet_2 = V('harpreet', 'Harpreet', 'harpreet2')
lines = [
 narrator_1('a1', 'इस store में, customers की सोच, दिखाई देती है।', 'Is store mein, customers ki soch, dikhai deti hai.', 0.9),
 narrator_1('a2', 'और सब लोग, एक ही बात सोच रहे हैं।', 'Aur sab log, ek hi baat soch rahe hain.', 0.7),
 narrator_1('b1', 'मीरा को, यह bangles, बहुत पसंद आए। पर उन्होंने, सिर्फ़ इतना कहा।', 'Meera ko, yeh bangles, bahut pasand aaye. Par unhone, sirf itna kaha.', 1.5),
 meera_1('m1', 'बहुत सुंदर हैं। मैं, सोचकर बताऊँगी।', 'Bahut sundar hain. Main, sochkar bataungi.', 0.7),
 ritu_1('i1', "जी, ma'am। ज़रूर।", "Ji, ma'am. Zaroor.", 0.7),
 narrator_1('b2', 'और मीरा ने सोचा, यह। असली हैं, या नहीं? पूछूँगी, तो इन्हें बुरा लगेगा।', 'Aur Meera ne socha, yeh. Asli hain, ya nahi? Poochungi, toh inhe bura lagega.', 1.0),
 narrator_1('b3', 'ऋतु भी, कुछ सोच रही थी। Hallmark दिखाऊँगी, तो इन्हें doubt होगा।', 'Ritu bhi, kuch soch rahi thi. Hallmark dikhaungi, toh inhe doubt hoga.', 1.3),
 narrator_2('b4', 'दोनों, एक दूसरे का ख़याल रख रही थीं। इसलिए, किसी ने, कुछ नहीं कहा।', 'Dono, ek doosre ka khayal rakh rahi thin. Isliye, kisi ne, kuch nahi kaha.', 1.2),
 narrator_2('b5', 'और मीरा, door की तरफ़ चली गईं।', 'Aur Meera, door ki taraf chali gayin.', 0.9),
 harpreet_1('h1', 'ऋतु, उन्होंने, क्या कहा?', 'Ritu, unhone, kya kaha?', 1.0),
 ritu_1('i2', 'सर, उन्होंने कहा, सोचकर बताएँगी।', 'Sir, unhone kaha, sochkar bataengi.', 0.7),
 harpreet_1('h2', 'और उन्होंने, सोचा क्या?', 'Aur unhone, socha kya?', 0.9),
 ritu_2('i3', "Ma'am, जाने से पहले, क्या मैं, आपको एक चीज़ दिखा सकती हूँ?", "Ma'am, jaane se pehle, kya main, aapko ek cheez dikha sakti hoon?", 2.0),
 narrator_3('e1', 'पहले, ten x glass, customer को दीजिए। और साथ में देखिए। सबसे पहले, BIS का mark।', 'Pehle, 10x glass, customer ko dijiye. Aur saath mein dekhiye. Sabse pehle, BIS ka mark.', 1.3),
 narrator_3('e2', 'फिर, purity। Twenty-two K, nine one six।', 'Phir, purity. 22K, 916.', 0.7),
 narrator_3('e3', 'और फिर, HUID। Six letters और numbers का code। हर piece का, अपना अलग code।', 'Aur phir, HUID. 6 letters aur numbers ka code. Har piece ka, apna alag code.', 0.7),
 narrator_3('e4', 'अब, BIS Care app में, Verify HUID चुनिए। और code, customer के साथ enter कीजिए।', 'Ab, BIS Care app mein, Verify HUID chuniye. Aur code, customer ke saath enter kijiye.', 1.0),
 narrator_3('e5', 'App में, purity और item देखिए। Bangle है, तो app में भी, bangle होना चाहिए। Details match न हों, तो supervisor को बताइए।', 'App mein, purity aur item dekhiye. Bangle hai, toh app mein bhi, bangle hona chahiye. Details match na hon, toh supervisor ko bataiye.', 0.8),
 meera_2('m2', 'मेरी Maa के पास भी, gold के bangles थे। Twenty years बाद, पता चला, वह gold के नहीं थे।', 'Meri Maa ke paas bhi, gold ke bangles the. 20 years baad, pata chala, woh gold ke nahi the.', 1.8),
 meera_2('m3', 'मैं, पूछना चाहती थी। पर लगा, आपको बुरा लगेगा।', 'Main, poochna chahti thi. Par laga, aapko bura lagega.', 1.1),
 ritu_2('i4', 'और मुझे लगा, आपको doubt होगा।', 'Aur mujhe laga, aapko doubt hoga.', 0.8),
 narrator_3('e6', 'Customer पूछे, और हम दिखाएँ, तो वह, जवाब है। Customer के पूछने से पहले दिखाएँ, तो वह, trust है।', 'Customer pooche, aur hum dikhayein, toh woh, jawaab hai. Customer ke poochne se pehle dikhayein, toh woh, trust hai.', 1.5),
 narrator_3('g1', 'आज, three pieces का HUID, app पर verify कीजिए। एक colleague के साथ।', 'Aaj, 3 pieces ka HUID, app par verify kijiye. Ek colleague ke saath.', 1.2),
 narrator_4('j1', 'Harpreet सर ने, सब कुछ देखा। पर उन्होंने, सिर्फ़ इतना कहा।', 'Harpreet sir ne, sab kuch dekha. Par unhone, sirf itna kaha.', 1.7),
 harpreet_2('h3', 'ऋतु, bill तैयार है?', 'Ritu, bill taiyaar hai?', 0.8),
 narrator_4('j2', 'पर इस store में, सोच, दिखाई देती है।', 'Par is store mein, soch, dikhai deti hai.', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'meera': 'eBGZ6ogyEfEpTLS0qE9E', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'harpreet': 'jY0hmAM0C7rB85PzKWFO'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'm1': '[warmly] ', 'i1': '[warmly] ', 'b2': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'h1': '[calm] ', 'i2': '[calm] ', 'h2': '[calm] ', 'i3': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'm2': '[calm] ', 'm3': '[warmly] ', 'i4': '[warmly] ', 'e6': '[calm] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'h3': '[calm] ', 'j2': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Show the Hallmark", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Meera": "Gauri", "Ritu": "Shivani", "Harpreet": "Harpreet", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
