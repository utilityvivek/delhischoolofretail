#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 7: "Samples, Records and Problems"
# Every house has a number. This one is B 4471, it belongs to Pihu's doll, and today a whole store is looking for that number. Two days ago Kavita came back with a rash. Dev was frightened: he gave her another cream, threw the jar away and told nobody. Today a second customer has the same rash, and nobody knows the batch.
# "Ek rash, skin ki baat ho sakti hai. Two rash, batch ki baat ho sakti hai." One thing Dev had done right: he had asked before he saved her number, and one follow-up call was still open.
# python3 lessons/bea7.py [order]
from lessonkit import *
SLUG = 'samples-records-problems'
narrator_1 = V('narrator', None, 'narrator')
kavita_1 = V('kavita', 'Kavita', 'kavita')
dev_1 = V('dev', 'Dev', 'dev')
dev_2 = V('dev', 'Dev', 'dev2')
vikram_1 = V('vikram', 'Vikram', 'vikram')
narrator_2 = V('narrator', None, 'narrator2')
dev_3 = V('dev', 'Dev', 'dev3')
dev_4 = V('dev', 'Dev', 'dev4')
pihu_1 = V('pihu', 'Pihu', 'pihu')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
pihu_2 = V('pihu', 'Pihu', 'pihu2')
lines = [
 narrator_1('a1', 'हर घर का, एक number होता है। इस घर का number है, B, four, four, seven, one।', 'Har ghar ka, ek number hota hai. Is ghar ka number hai, B 4471.', 0.9),
 narrator_1('a2', 'यह, पीहू की doll का घर है। और आज, पूरा store, यही number ढूँढ रहा है।', 'Yeh, Pihu ki doll ka ghar hai. Aur aaj, poora store, yahi number dhoondh raha hai.', 0.9),
 narrator_1('b1', 'Two दिन पहले, कविता जी, एक cream लेकर वापस आईं।', '2 din pehle, Kavita ji, ek cream lekar wapas aayin.', 1.5),
 kavita_1('k1', 'देव, इस cream से, मेरे face पर, rash हो गया है।', 'Dev, is cream se, mere face par, rash ho gaya hai.', 0.8),
 dev_1('d1', "Sorry, Ma'am! मैं अभी, दूसरी cream दे देता हूँ।", "Sorry, ma'am! Main abhi, doosri cream de deta hoon.", 0.7),
 narrator_1('b2', 'देव, डर गया था। उसने, cream बदल दी, jar dustbin में रख दिया, और किसी को, कुछ नहीं बताया।', 'Dev, dar gaya tha. Usne, cream badal di, jar dustbin mein rakh diya, aur kisi ko, kuch nahi bataya.', 0.9),
 narrator_1('b3', 'आज, मीरा जी आईं। वही cream। वही rash।', 'Aaj, Meera ji aayin. Wahi cream. Wahi rash.', 1.4),
 dev_2('d2', 'Sir, two दिन पहले भी, एक customer आई थीं। मैंने, आपको बताया नहीं।', 'Sir, 2 din pehle bhi, ek customer aayi thin. Maine, aapko bataya nahi.', 1.1),
 vikram_1('v1', 'उनके jar का, batch number क्या था?', 'Unke jar ka, batch number kya tha?', 0.9),
 vikram_1('v2', 'देव, एक rash, skin की बात हो सकती है। Two rash, batch की बात हो सकती है।', 'Dev, ek rash, skin ki baat ho sakti hai. 2 rash, batch ki baat ho sakti hai.', 2.4),
 narrator_2('b4', 'पर देव ने, एक काम, सही किया था। Sample देते time, उसने, कविता जी से, permission ली थी।', 'Par Dev ne, ek kaam, sahi kiya tha. Sample dete time, usne, Kavita ji se, permission li thi.', 1.4),
 dev_3('d3', "Ma'am, क्या मैं, आपका number save कर सकता हूँ? Follow-up call, सिर्फ़ एक बार करूँगा।", "Ma'am, kya main, aapka number save kar sakta hoon? Follow-up call, sirf ek baar karunga.", 0.8),
 narrator_2('b5', 'वह एक call, अभी बाक़ी थी।', 'Woh ek call, abhi baaki thi.', 0.9),
 dev_4('d4', "Kavita Ma'am, क्या उस cream का box, आपके पास है?", "Kavita ma'am, kya us cream ka box, aapke paas hai?", 1.2),
 pihu_1('p1', 'Box नहीं है, भैया। वह, मेरी doll का घर है!', 'Box nahi hai, bhaiya. Woh, meri doll ka ghar hai!', 1.0),
 pihu_1('p2', 'Number? हाँ, wall पर लिखा है! B, four, four, seven, one।', 'Number? Haan, wall par likha hai! B 4471.', 1.1),
 narrator_2('b6', 'दोनों customers का batch, same था। विक्रम ने, उस batch का हर jar, shelf से हटाया, और company को, report भेजी।', 'Dono customers ka batch, same tha. Vikram ne, us batch ka har jar, shelf se hataya, aur company ko, report bheji.', 1.3),
 narrator_3('e1', 'Customer को reaction हो, तो four steps याद रखिए। First, product का use, तुरंत बंद।', 'Customer ko reaction ho, toh 4 steps yaad rakhiye. First, product ka use, turant band.', 1.5),
 narrator_3('e2', 'Second, product और batch number, सँभालकर रखिए।', 'Second, product aur batch number, sambhaalkar rakhiye.', 0.7),
 narrator_3('e3', 'Third, supervisor को, उसी time बताइए।', 'Third, supervisor ko, usi time bataiye.', 0.7),
 narrator_3('e4', 'Fourth, customer से कहिए, कि वह, doctor से मिलें।', 'Fourth, customer se kahiye, ki woh, doctor se milein.', 0.7),
 narrator_3('e5', 'और number, हमेशा पूछकर save कीजिए। Follow-up, सिर्फ़ एक बार।', 'Aur number, hamesha poochhkar save kijiye. Follow-up, sirf ek baar.', 0.9),
 narrator_3('g1', 'आज, एक colleague के साथ, role play कीजिए। Colleague, customer बनेंगे, जिन्हें rash हुआ है। आप, four steps follow कीजिए।', 'Aaj, ek colleague ke saath, role play kijiye. Colleague, customer banenge, jinhe rash hua hai. Aap, 4 steps follow kijiye.', 1.3),
 narrator_4('j1', 'Doctor से मिलने के बाद, कविता जी की skin, ठीक हो गई। और देव ने, पीहू को, एक नया box दिया।', 'Doctor se milne ke baad, Kavita ji ki skin, theek ho gayi. Aur Dev ne, Pihu ko, ek naya box diya.', 1.8),
 pihu_2('p3', 'भैया, इस घर का number, कहाँ लिखा है?', 'Bhaiya, is ghar ka number, kahan likha hai?', 1.3),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kavita': 'EPxOXSi3HI8SSCmHimu3', 'dev': 'ejEbxInt9RlLEamjv6DW', 'vikram': 'qDuRKMlYmrm8trt5QyBn', 'pihu': 'nUX4UWK0Tf1qh5zvFZWR'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[calm] ', 'k1': '[calm] ', 'd1': '[serious] ', 'b2': '[calm] ', 'b3': '[calm] ', 'd2': '[serious] ', 'v1': '[calm] ', 'v2': '[calm] ', 'b4': '[warmly] ', 'd3': '[warmly] ', 'b5': '[warmly] ', 'd4': '[calm] ', 'p1': '[warmly] ', 'p2': '[warmly] ', 'b6': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'p3': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Samples, Records and Problems", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Dev": "Dev", "Vikram": "Vikram", "Pihu": "Mini", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
