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
DE, KR, KV, MR, PI, VI = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('dev', 'kavitar', 'kavita', 'meerar', 'pihu', 'vikram')]
seq = lambda n, *keys: dict(k='seq', n=n, layer=True, keys=list(keys))
SHOTS = [
 # every house has a number
 shot({'at': 'a1'}, 'dh', (1, 1.06), '40% 60%', [st('a', A('a1', 'B', -.15))]),
 shot(A('a2', pad=-.45), 'pihd', (1, 1.05), '55% 50%', [PI((far('a2'), 'smile'))]),
 shot(A('a2', 'और', -.30), 'srch', (1, 1.06), '50% 50%', [VI((far('a2'), 'calm'), (A('a2', 'number', -.1), 'worry')), DE((far('a2'), 'worry'))]),
 # two days ago: a rash, and a frightened salesman
 shot(A('b1', pad=-.75), 'two1', (1, 1.05), '50% 45%', [DE((far('b1'), 'smile'), (A('b1', 'वापस', -.1), 'worry')), KR((far('b1'), 'calm'), (A('b1', 'cream', -.1), 'worry'))], fade=True),
 shot(A('k1', pad=-.45), 'kavr', (1, 1.05), '50% 42%', [KR((far('k1'), 'worry'), (A('k1', 'rash', -.1), 'sad'))]),
 shot(A('d1', pad=-.40), 'devc', (1, 1.06), '50% 40%', [DE((far('d1'), 'worry'), (A('b2', 'डर', -.1), 'sad'))]),
 shot(A('b2', 'jar', -.35), 'bin7', (1, 1.04), '50% 60%', [seq('drop', A('b2', 'dustbin', -.30, to=1, dur=.62))]),
 shot(A('b2', 'और', -.25), 'devc', (1.05, 1.12), '50% 40%', [DE((far('b2'), 'worry'), (A('b2', 'नहीं', -.1), 'sad'))]),
 # today: the same cream, the same rash
 shot(A('b3', pad=-.80), 'two2', (1, 1.05), '50% 45%', [DE((far('b3'), 'calm'), (A('b3', 'वही', -.1), 'worry')), MR((far('b3'), 'worry'))], fade=True),
 shot(A('b3', 'वही', -.25, n=2), 'merr', (1, 1.05), '50% 42%', [MR((far('b3'), 'worry'), (A('b3', 'rash', -.05), 'sad'))]),
 shot(A('d2', pad=-.45), 'devc', (1, 1.05), '50% 40%', [DE((far('d2'), 'worry'), (A('d2', 'मैंने', -.1), 'sad'))]),
 shot(A('v1', pad=-.35), 'vikn', (1, 1.04), '50% 40%', [VI((far('v1'), 'calm'), (A('v1', 'batch', -.1), 'ask'))]),
 shot(A('v1', E, .45), 'devc', (1.05, 1.10), '50% 40%', [DE((far('v1'), 'sad'))]),
 shot(A('v2', pad=-.35), 'vikn', (1.02, 1.04), '50% 40%', [VI((far('v2'), 'calm'))]),
 shot(A('v2', 'एक', -.30), 'jrs', (1.05, 1.10), '50% 30%', [st('a', A('v2', 'skin', -.12), A('v2', 'Two', -.10)), st('b', A('v2', 'Two', -.10), A('v2', 'batch', -.12)), st('c', A('v2', 'batch', -.12))]),
 # one thing he had done right: he had asked
 shot(A('b4', pad=-.70), 'smp', (1, 1.05), '50% 45%', [DE((far('b4'), 'warm')), KV((far('b4'), 'warm'), (A('b4', 'permission', -.1), 'smile'))], fade=True),
 shot(A('d3', pad=-.40), 'smp', (1.05, 1.12), '32% 38%', [DE((far('d3'), 'ask'), (A('d3', 'सिर्फ़', -.1), 'smile')), KV((far('d3'), 'warm'), (A('d3', 'number', .2), 'smile'))]),
 shot(A('b5', pad=-.45), 'rec', (1, 1.05), '50% 60%', [st('a', A('b5', 'एक', -.12))]),
 shot(A('d4', pad=-.60), 'devp', (1, 1.05), '50% 42%', [DE((far('d4'), 'ask'), (A('d4', 'box', -.1), 'worry'))], fade=True),
 shot(A('p1', pad=-.45), 'pihp', (1, 1.05), '55% 50%', [PI((far('p1'), 'calm'), (A('p1', 'मेरी', -.1), 'smile'))]),
 shot(A('p1', E, .30), 'devp', (1.03, 1.06), '50% 42%', [DE((far('p1'), 'worry'), (A('p1', E, .45), 'ask'))]),
 shot(A('p2', pad=-.35), 'pihp', (1.03, 1.08), '55% 50%', [PI((far('p2'), 'ask'), (A('p2', 'हाँ', -.1), 'smile'))]),
 shot(A('p2', 'B', -.30), 'dh', (1.18, 1.30), '30% 84%', [st('a', A('p2', 'B', -.12))]),
 # the whole batch leaves the shelf, and the report goes to the company
 shot(A('b6', pad=-.70), 'jrs', (1.05, 1.09), '60% 30%', [st('b', far('b6'), A('b6', 'same', -.12)), st('c', A('b6', 'same', -.12))], fade=True),
 shot(A('b6', 'विक्रम', -.30), 'shl', (1, 1.05), '50% 50%', [st('a', A('b6', 'हर', -.10), A('b6', 'jar', -.02)), st('b', A('b6', 'jar', -.02), A('b6', 'shelf', -.02)), st('c', A('b6', 'shelf', -.02), A('b6', 'हटाया', -.05)), st('d', A('b6', 'हटाया', -.05))]),
 shot(A('b6', 'और', -.25), 'rep', (1, 1.05), '50% 50%', [st('a', A('b6', 'भेजी', -.10))]),
 # four steps
 shot(A('e1', pad=-.70), 'stp', (1, 1.05), '50% 50%', [st('a', A('e1', 'First', -.10))], fade=True),
 shot(A('e2', pad=-.40), 'stp', (1.04, 1.08), '40% 50%', [st('a', far('e2'), A('e2', 'Second', -.10)), st('b', A('e2', 'Second', -.10))]),
 shot(A('e3', pad=-.40), 'stp', (1.04, 1.08), '60% 50%', [st('b', far('e3'), A('e3', 'Third', -.10)), st('c', A('e3', 'Third', -.10))]),
 shot(A('e4', pad=-.40), 'stp', (1.02, 1.06), '50% 50%', [st('c', far('e4'), A('e4', 'Fourth', -.10)), st('d', A('e4', 'Fourth', -.10))]),
 shot(A('e5', pad=-.45), 'rec', (1, 1.05), '50% 60%', [st('a', far('e5'), A('e5', 'सिर्फ़', -.12)), st('b', A('e5', 'सिर्फ़', -.12))]),
 # today's practice
 shot(A('g1', pad=-.70), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'four', -.10), A('g1', 'steps', -.05)), st('b', A('g1', 'steps', -.05), A('g1', 'follow', -.05)), st('c', A('g1', 'follow', -.05), A('g1', 'कीजिए', -.02, n=2)), st('d', A('g1', 'कीजिए', -.02, n=2))], fade=True),
 # a new house, and it needs a number too
 shot(A('j1', pad=-.85), 'end', (1, 1.06), '50% 45%', [DE((far('j1'), 'warm'), (A('j1', 'नया', -.1), 'smile')), KV((far('j1'), 'warm'), (A('j1', 'ठीक', -.1), 'smile')), PI((far('j1'), 'warm'), (A('j1', 'नया', -.1), 'smile'))], fade=True),
 shot(A('p3', pad=-.60), 'pihe', (1, 1.05), '50% 45%', [PI((far('p3'), 'smile'), (A('p3', 'number', -.1), 'ask'))]),
 shot(A('p3', E, .40), 'devc', (1.02, 1.05), '50% 40%', [DE((far('p3'), 'warm'), (A('p3', E, .8), 'smile'))]),
 shot(A('p3', E, 2.2), 'dhn', (1, 1.07), '40% 60%', [st('a', A('p3', E, 3.1))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Samples, Records and Problems", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Dev": "Dev", "Vikram": "Vikram", "Pihu": "Mini", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
