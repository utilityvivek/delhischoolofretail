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
 narrator_1('b2', 'और मीरा ने सोचा, यह। असली हैं, या नहीं? पूछूँगी, तो इन्हें बुरा लगेगा।', 'Aur Meera ne socha, yeh. Asli hain, ya nahi? Poochungi, toh inhe bura lagega.', 1.2),
 narrator_1('b3', 'ऋतु भी, कुछ सोच रही थी। Hallmark दिखाऊँगी, तो इन्हें doubt होगा।', 'Ritu bhi, kuch soch rahi thi. Hallmark dikhaungi, toh inhe doubt hoga.', 1.3),
 narrator_2('b4', 'दोनों, एक दूसरे का ख़याल रख रही थीं। इसलिए, किसी ने, कुछ नहीं कहा।', 'Dono, ek doosre ka khayal rakh rahi thin. Isliye, kisi ne, kuch nahi kaha.', 1.5),
 narrator_2('b5', 'और मीरा, door की तरफ़ चली गईं।', 'Aur Meera, door ki taraf chali gayin.', 1.1),
 harpreet_1('h1', 'ऋतु, उन्होंने, क्या कहा?', 'Ritu, unhone, kya kaha?', 1.2),
 ritu_1('i2', 'सर, उन्होंने कहा, सोचकर बताएँगी।', 'Sir, unhone kaha, sochkar bataengi.', 0.7),
 harpreet_1('h2', 'और उन्होंने, सोचा क्या?', 'Aur unhone, socha kya?', 1.2),
 ritu_2('i3', "Ma'am, जाने से पहले, क्या मैं, आपको एक चीज़ दिखा सकती हूँ?", "Ma'am, jaane se pehle, kya main, aapko ek cheez dikha sakti hoon?", 2.3),
 narrator_3('e1', 'पहले, ten x glass, customer को दीजिए। और साथ में देखिए। सबसे पहले, BIS का mark।', 'Pehle, 10x glass, customer ko dijiye. Aur saath mein dekhiye. Sabse pehle, BIS ka mark.', 1.5),
 narrator_3('e2', 'फिर, purity। Twenty-two K, nine one six।', 'Phir, purity. 22K, 916.', 0.7),
 narrator_3('e3', 'और फिर, HUID। Six letters और numbers का code। हर piece का, अपना अलग code।', 'Aur phir, HUID. 6 letters aur numbers ka code. Har piece ka, apna alag code.', 0.7),
 narrator_3('e4', 'अब, BIS Care app में, Verify HUID चुनिए। और code, customer के साथ enter कीजिए।', 'Ab, BIS Care app mein, Verify HUID chuniye. Aur code, customer ke saath enter kijiye.', 1.2),
 narrator_3('e5', 'App में, purity और item देखिए। Bangle है, तो app में भी, bangle होना चाहिए। Details match न हों, तो supervisor को बताइए।', 'App mein, purity aur item dekhiye. Bangle hai, toh app mein bhi, bangle hona chahiye. Details match na hon, toh supervisor ko bataiye.', 0.8),
 meera_2('m2', 'मेरी Maa के पास भी, gold के bangles थे। Twenty years बाद, पता चला, वह gold के नहीं थे।', 'Meri Maa ke paas bhi, gold ke bangles the. 20 years baad, pata chala, woh gold ke nahi the.', 2.0),
 meera_2('m3', 'मैं, पूछना चाहती थी। पर लगा, आपको बुरा लगेगा।', 'Main, poochna chahti thi. Par laga, aapko bura lagega.', 1.1),
 ritu_2('i4', 'और मुझे लगा, आपको doubt होगा।', 'Aur mujhe laga, aapko doubt hoga.', 0.8),
 narrator_3('e6', 'Customer पूछे, और हम दिखाएँ, तो वह, जवाब है। Customer के पूछने से पहले दिखाएँ, तो वह, trust है।', 'Customer pooche, aur hum dikhayein, toh woh, jawaab hai. Customer ke poochne se pehle dikhayein, toh woh, trust hai.', 2.9),
 narrator_3('g1', 'आज, three pieces का HUID, app पर verify कीजिए। एक colleague के साथ।', 'Aaj, 3 pieces ka HUID, app par verify kijiye. Ek colleague ke saath.', 1.4),
 narrator_4('j1', 'Harpreet सर ने, सब कुछ देखा। पर उन्होंने, सिर्फ़ इतना कहा।', 'Harpreet sir ne, sab kuch dekha. Par unhone, sirf itna kaha.', 1.9),
 harpreet_2('h3', 'ऋतु, bill तैयार है?', 'Ritu, bill taiyaar hai?', 0.8),
 narrator_4('j2', 'पर इस store में, सोच, दिखाई देती है।', 'Par is store mein, soch, dikhai deti hai.', 1.7),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'meera': 'eBGZ6ogyEfEpTLS0qE9E', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'harpreet': 'jY0hmAM0C7rB85PzKWFO'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'm1': '[warmly] ', 'i1': '[warmly] ', 'b2': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'h1': '[calm] ', 'i2': '[calm] ', 'h2': '[calm] ', 'i3': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'm2': '[calm] ', 'm3': '[warmly] ', 'i4': '[warmly] ', 'e6': '[calm] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'h3': '[calm] ', 'j2': '[warmly] '}
record(SLUG, lines, VO, TAG)
RI, ME, HA, SH, KA, AN = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('ritu', 'meera', 'harpreet', 'sharmaji', 'kavita', 'anjali')]
SHOTS = [
 # in this store you can read what customers think
 shot({'at': 'a1'}, 'floor3', (1, 1.05), '50% 0%', [SH((far('a1'), 'calm'), (A('a2', pad=-.2), 'ask')), KA((far('a1'), 'calm'), (A('a2', pad=-.1), 'ask')), AN((far('a1'), 'calm'), (A('a2', pad=.0), 'ask')), st('s1', A('a1', 'सोच', -.10)), st('s2', A('a1', 'दिखाई', -.10)), st('s3', A('a1', 'देती', .05))]),
 shot(A('a2', 'एक', -.35), 'floor3', (1.16, 1.23), '50% 0%', [SH((far('a2'), 'ask')), KA((far('a2'), 'ask')), AN((far('a2'), 'ask')), st('s1', far('a2')), st('s2', far('a2')), st('s3', far('a2'))]),
 # Meera likes the bangles, and says only this
 shot(A('b1', pad=-.90), 'saleM', (1.02, 1.06), '50% 70%', [RI((far('b1'), 'smile')), ME((far('b1'), 'smile'))], fade=True),
 shot(A('b1', 'bangles', -.30), 'banm', (1, 1.06), '50% 50%'),
 shot(A('b1', 'पर', -.25), 'merc', (1, 1.03), '50% 40%', [ME((far('b1'), 'smile'), (A('b1', 'सिर्फ़', -.1), 'calm'))]),
 shot(A('m1', pad=-.30), 'merc', (1.03, 1.07), '50% 40%', [ME((far('m1'), 'smile'), (A('m1', 'सोचकर', -.1), 'calm'))]),
 shot(A('i1', pad=-.40), 'ritc', (1, 1.04), '50% 40%', [RI((far('i1'), 'smile'), (A('i1', E, .1), 'calm'))]),
 # what each of them was thinking
 shot(A('b2', pad=-.60), 'saleM', (1, 1.04), '60% 40%', [RI((far('b2'), 'smile')), ME((far('b2'), 'calm'), (A('b2', 'पूछूँगी', -.1), 'worry')), st('m', A('b2', 'असली', -.12), A('b2', 'पूछूँगी', -.10)), st('m2', A('b2', 'पूछूँगी', -.10))]),
 shot(A('b3', pad=-.55), 'saleM', (1.03, 1.07), '40% 35%', [RI((far('b3'), 'calm'), (A('b3', 'Hallmark', -.1), 'worry')), ME((far('b3'), 'worry')), st('m2', far('b3')), st('r', A('b3', 'Hallmark', -.12))]),
 shot(A('b4', pad=-.45), 'saleM', (1.07, 1.0), '50% 40%', [RI((far('b4'), 'worry'), (A('b4', 'ख़याल', .0), 'warm'), (A('b4', 'किसी', .0), 'calm')), ME((far('b4'), 'worry'), (A('b4', 'ख़याल', .0), 'warm'), (A('b4', 'किसी', .0), 'calm')), st('m2', far('b4')), st('r', far('b4'))]),
 shot(A('b5', pad=-.50), 'leav', (1, 1.06), '50% 45%'),
 # Harpreet asks only one thing more
 shot(A('h1', pad=-.55), 'harc', (1, 1.04), '50% 40%', [HA((far('h1'), 'calm'), (A('h1', 'क्या', -.1), 'ask'))]),
 shot(A('i2', pad=-.40), 'ritc', (1.02, 1.06), '50% 40%', [RI((far('i2'), 'calm'), (A('i2', 'सोचकर', -.1), 'worry'))]),
 shot(A('h2', pad=-.50), 'harc', (1.05, 1.09), '50% 40%', [HA((far('h2'), 'ask'))]),
 shot(A('h2', E, .35), 'ritc', (1.05, 1.10), '50% 40%', [RI((far('h2'), 'worry'), (A('h2', E, 1.25), 'calm'), (A('i3', 'क्या', -.1), 'warm'))]),
 # the 10x glass, the BIS mark, the purity, the code
 shot(A('e1', pad=-.85), 'lens', (1, 1.05), '35% 50%', [st('a', A('e1', 'BIS', -.12))], [chip(A('e1', 'ten', -.05), '10x glass', A('e1', 'सबसे', -.10))], fade=True),
 shot(A('e2', pad=-.35), 'lens', (1.05, 1.08), '35% 50%', [st('a', far('e2'), A('e2', 'Twenty', -.12)), st('b', A('e2', 'Twenty', -.12))]),
 shot(A('e3', pad=-.35), 'lens', (1.08, 1.12), '35% 50%', [st('b', far('e3'), A('e3', 'HUID', -.12)), st('c', A('e3', 'HUID', -.12))]),
 # the same code in the app, together with the customer
 shot(A('e4', pad=-.55), 'appa', (1, 1.04), '45% 45%', [st('a', A('e4', 'Verify', -.12), A('e4', 'enter', -.12)), st('b', A('e4', 'enter', -.12))]),
 shot(A('e5', pad=-.45), 'appa', (1.04, 1.08), '45% 45%', [st('c', far('e5'), A('e5', 'purity', -.12)), st('d', A('e5', 'purity', -.12), A('e5', 'item', -.12)), st('e', A('e5', 'item', -.12), A('e5', 'Details', -.12)), st('x', A('e5', 'Details', -.12))]),
 # why she wanted to know
 shot(A('m2', pad=-1.10), 'merc', (1.02, 1.07), '50% 40%', [ME((far('m2'), 'calm'), (A('m2', 'gold', -.1), 'warm'))], fade=True),
 shot(A('m2', 'Twenty', -.35), 'oldb', (1, 1.07), '50% 50%', [st('d', A('m2', 'नहीं', -.35))]),
 shot(A('m3', pad=-.65), 'merc', (1.06, 1.10), '50% 40%', [ME((far('m3'), 'sad'), (A('m3', 'पर', -.1), 'warm'))]),
 shot(A('i4', pad=-.45), 'ritc', (1.04, 1.08), '50% 40%', [RI((far('i4'), 'sad'), (A('i4', 'आपको', -.1), 'warm'))]),
 shot(A('i4', E, .12), 'saleM', (1, 1.03), '55% 40%', [RI((far('i4'), 'warm'), (A('i4', E, .5), 'smile')), ME((far('i4'), 'warm'), (A('i4', E, .45), 'smile')), st('ok', A('i4', E, .45))]),
 # answer and trust
 shot(A('e6', pad=-.45), 'cds', (1, 1.05), '50% 50%', [st('a', far('e6')), st('b', A('e6', 'Customer', -.12, n=2))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('a', A('g1', 'three', .10)), st('b', A('g1', 'HUID', -.05)), st('c', A('g1', 'app', .10))], fade=True),
 # Harpreet says only this
 shot(A('j1', pad=-1.00), 'saleH', (1, 1.05), '50% 60%', [HA((far('j1'), 'calm')), RI((far('j1'), 'calm'), (A('j1', 'पर', -.1), 'smile'))], fade=True),
 shot(A('h3', pad=-.45), 'harc', (1, 1.04), '50% 40%', [HA((far('h3'), 'calm'))]),
 shot(A('h3', E, .15), 'saleH', (1.04, 1.0), '50% 60%', [HA((far('h3'), 'calm'), (A('j2', E, .5), 'warm')), RI((far('h3'), 'calm'), (A('j2', 'दिखाई', .55), 'smile')), st('h', A('j2', 'दिखाई', -.12))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Show the Hallmark", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Meera": "Gauri", "Ritu": "Shivani", "Harpreet": "Harpreet", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
