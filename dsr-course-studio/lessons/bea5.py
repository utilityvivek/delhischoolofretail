#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 5: "Read the Pack"
# 31 December, ten at night: the whole mall waits for the new year, and one jar of cream has only two hours left. Rohit had sold it to Shruti ji, who sings on the mall's stage at midnight. The pack says "use before 01/2027", and in a hurry he read only January. "Rohit, before ka matlab?" "Pehle, sir."
# While he runs through the crowd we learn to read a pack. In the green room: "Is cream ka saal, khatam ho gaya hai!" "Aur hamara, abhi shuru hua hai."
# python3 lessons/bea5.py [order]
from lessonkit import *
SLUG = 'read-the-pack'
narrator_1 = V('narrator', None, 'narrator')
rohit_1 = V('rohit', 'Rohit', 'rohit')
vikram_1 = V('vikram', 'Vikram', 'vikram')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
vikram_2 = V('vikram', 'Vikram', 'vikram2')
narrator_2 = V('narrator', None, 'narrator2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
shruti_1 = V('shruti', 'Shruti ji', 'shruti')
lines = [
 narrator_1('a1', 'Thirty-first December। रात के ten बजे। पूरा mall, new year का wait कर रहा है।', '31 December. Raat ke 10 baje. Poora mall, new year ka wait kar raha hai.', 0.9),
 narrator_1('a2', 'पर इस cream के पास, सिर्फ़ two hours बचे हैं।', 'Par is cream ke paas, sirf 2 hours bache hain.', 0.9),
 narrator_1('b1', 'शाम को, रोहित ने, यह cream, श्रुति जी को दी थी। आज रात twelve बजे, mall के stage पर, वह, नए साल का पहला song गाएँगी।', 'Shaam ko, Rohit ne, yeh cream, Shruti ji ko di thi. Aaj raat 12 baje, mall ke stage par, woh, naye saal ka pehla song gaayengi.', 1.4),
 rohit_1('r1', "Ma'am, show के बाद, इससे make-up clean कीजिए। यह, पूरे January, चलेगी।", "Ma'am, show ke baad, isse make-up clean kijiye. Yeh, poore January, chalegi.", 0.8),
 narrator_1('b2', 'Pack पर लिखा था, use before, January twenty twenty-seven। रोहित ने, जल्दी में, सिर्फ़ January पढ़ा।', 'Pack par likha tha, use before, January 2027. Rohit ne, jaldi mein, sirf January padha.', 0.9),
 narrator_1('b3', 'Closing के time, विक्रम ने, shelf से, ten products check किए। और वही cream, उनके हाथ में रुक गई।', 'Closing ke time, Vikram ne, shelf se, 10 products check kiye. Aur wahi cream, unke haath mein ruk gayi.', 1.2),
 vikram_1('v1', 'रोहित, before का मतलब?', 'Rohit, before ka matlab?', 0.8),
 rohit_2('r2', 'पहले, Sir।', 'Pehle, sir.', 0.6),
 vikram_1('v2', 'तो यह cream, January से पहले तक है। January में नहीं।', 'Toh yeh cream, January se pehle tak hai. January mein nahi.', 0.7),
 rohit_2('r3', 'Sir, श्रुति जी, show के बाद, यही cream use करेंगी।', 'Sir, Shruti ji, show ke baad, yahi cream use karengi.', 1.9),
 vikram_2('v3', 'Same cream, new batch, ले जाइए। Exchange का approval, मेरी तरफ़ से है।', 'Same cream, new batch, le jaaiye. Exchange ka approval, meri taraf se hai.', 0.8),
 narrator_2('c1', 'Eleven forty-five। रोहित, crowd के बीच से, भाग रहा था।', '11:45. Rohit, crowd ke beech se, bhaag raha tha.', 1.2),
 narrator_3('e0', 'जब तक रोहित पहुँचे, हम, एक pack पढ़ते हैं।', 'Jab tak Rohit pahunche, hum, ek pack padhte hain.', 0.9),
 narrator_3('e1', 'First, batch number। Pack पर, B. No., या Lot लिखा होता है।', 'First, batch number. Pack par, B. No., ya Lot likha hota hai.', 0.8),
 narrator_3('e2', 'Second, licence। India में बना हो, तो maker का licence number। Import हुआ हो, तो import registration number।', 'Second, licence. India mein bana ho, toh maker ka licence number. Import hua ho, toh import registration number.', 0.8),
 narrator_2('c2', 'Eleven fifty-five। Lift, full थी। रोहित, stairs से भागा।', '11:55. Lift, full thi. Rohit, stairs se bhaaga.', 1.0),
 narrator_3('e3', 'Third, date। Twenty twenty-five के rule के हिसाब से, use before का मतलब है, उस month के first day से पहले। Expiry का मतलब है, उस month के last day तक।', 'Third, date. 2025 ke rule ke hisaab se, use before ka matlab hai, us month ke first day se pehle. Expiry ka matlab hai, us month ke last day tak.', 0.8),
 narrator_3('e4', 'Same month। पर difference, पूरे thirty-one दिन का।', 'Same month. Par difference, poore 31 din ka.', 0.8),
 narrator_3('e5', 'और price का sticker, date के ऊपर, कभी मत लगाइए।', 'Aur price ka sticker, date ke upar, kabhi mat lagaiye.', 0.9),
 narrator_3('g1', 'आज, ten products पर, यह three details check कीजिए। जिसमें कोई detail न मिले, या date निकल गई हो, वह product, supervisor को दीजिए।', 'Aaj, 10 products par, yeh 3 details check kijiye. Jismein koi detail na mile, ya date nikal gayi ho, woh product, supervisor ko dijiye.', 1.2),
 narrator_4('j1', 'Ten। Nine। Eight। सब लोग, count कर रहे थे। सिर्फ़ रोहित, भाग रहा था।', '10. 9. 8. Sab log, count kar rahe the. Sirf Rohit, bhaag raha tha.', 1.7),
 narrator_4('j2', 'Song ख़त्म हुआ। श्रुति जी, green room में आईं। और उन्होंने, jar उठाया।', 'Song khatam hua. Shruti ji, green room mein aayin. Aur unhone, jar uthaya.', 1.9),
 rohit_3('r4', "Ma'am, रुक जाइए! इस cream का साल, ख़त्म हो गया है!", "Ma'am, ruk jaaiye! Is cream ka saal, khatam ho gaya hai!", 0.7),
 shruti_1('s1', 'और हमारा, अभी शुरू हुआ है। Happy New Year, रोहित।', 'Aur hamara, abhi shuru hua hai. Happy New Year, Rohit.', 1.5),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'vikram': 'qDuRKMlYmrm8trt5QyBn', 'shruti': 'ZthnDvLLxYzM9qeFVSJe'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'r1': '[warmly] ', 'b2': '[calm] ', 'b3': '[calm] ', 'v1': '[calm] ', 'r2': '[calm] ', 'v2': '[calm] ', 'r3': '[serious] ', 'v3': '[warmly] ', 'c1': '[calm] ', 'e0': '[confident] ', 'e1': '[confident] ', 'e2': '[confident] ', 'c2': '[calm] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'g1': '[confident] ', 'j1': '[calm] ', 'j2': '[warmly] ', 'r4': '[calm] ', 's1': '[warmly] '}
record(SLUG, lines, VO, TAG)
RO, VI, SH = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'vikram', 'shrutis')]
seq = lambda n, *keys: dict(k='seq', n=n, layer=True, keys=list(keys))
steps = lambda line, word, pad, secs, d=.27: seq('run', *[A(line, word, pad + d * i, to=(i + 1) % 2, dur=d) for i in range(int(secs / d))])   # one step after the other
SHOTS = [
 # ten at night on the last day of the year
 shot({'at': 'a1'}, 'mall', (1, 1.07), '50% 35%'),
 shot(A('a2', pad=-.40), 'jar', (1, 1.05), '40% 55%'),
 # that evening Rohit gave the cream to Shruti ji; at twelve she sings on this stage
 shot(A('b1', pad=-.70), 'two1', (1, 1.05), '50% 45%', [RO((far('b1'), 'warm')), SH((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'आज', -.35), 'mall', (1.10, 1.20), '50% 30%'),
 shot(A('r1', pad=-.45), 'two1', (1.02, 1.05), '50% 45%', [RO((far('r1'), 'warm'), (A('r1', 'clean', -.1), 'smile')), SH((far('r1'), 'calm'), (A('r1', 'clean', -.1), 'warm'))]),
 shot(A('r1', 'यह', -.25), 'rohc', (1, 1.04), '50% 40%', [RO((far('r1'), 'smile'))]),
 # "use before January 2027": in a hurry he read only January
 shot(A('b2', pad=-.45), 'pck', (1, 1.06), '45% 60%', [st('b', A('b2', 'use', -.12), A('b2', 'सिर्फ़', -.12)), st('j', A('b2', 'सिर्फ़', -.12))]),
 # closing time: Vikram checks ten products, and stops at this one
 shot(A('b3', pad=-.70), 'viks', (1, 1.06), '50% 45%', [VI((far('b3'), 'calm'), (A('b3', 'वही', -.1), 'worry'))], fade=True),
 shot(A('v1', pad=-.35), 'vikn', (1, 1.04), '50% 40%', [VI((far('v1'), 'calm'), (A('v1', 'before', -.1), 'ask'))]),
 shot(A('r2', pad=-.35), 'rohc', (1.02, 1.05), '50% 40%', [RO((far('r2'), 'calm'), (A('r2', 'Sir', -.1), 'worry'))]),
 shot(A('v2', pad=-.35), 'vikn', (1.04, 1.07), '50% 40%', [VI((far('v2'), 'calm'), (A('v2', 'January', -.1), 'warm'))]),
 shot(A('v2', 'पहले', -.32), 'cal', (1, 1.05), '50% 50%', [st('a', A('v2', 'पहले', -.12), A('v2', 'January', -.12, n=2)), st('b', A('v2', 'January', -.12, n=2))]),
 shot(A('r3', pad=-1.45), 'rohc', (1.02, 1.09), '50% 40%', [RO((far('r3'), 'worry'), (A('r3', 'show', -.1), 'sad'))]),
 shot(A('v3', pad=-.40), 'vikn', (1.02, 1.07), '50% 40%', [VI((far('v3'), 'calm'), (A('v3', 'ले', -.1), 'warm'))]),
 # quarter to twelve: he runs through the crowd
 shot(A('c1', pad=-.75), 'run1', (1, 1.12), '50% 45%', [steps('c1', None, -.75, 6.0)], fade=True),
 # meanwhile we read a pack
 shot(A('e0', pad=-.45), 'pck2', (1, 1.03), '45% 50%', fade=True),
 shot(A('e1', pad=-.35), 'pck2', (1.06, 1.12), '40% 30%', [st('a', A('e1', 'batch', -.12))], [chip(A('e1', 'First', .05), '1. Batch number')]),
 shot(A('e2', pad=-.35), 'pck2', (1.06, 1.12), '40% 48%', [st('b', A('e2', 'licence', -.12), A('e2', 'Import', -.12)), st('i', A('e2', 'Import', -.12))], [chip(A('e2', 'Second', .05), '2. Licence number')]),
 # five to twelve: the lift is full, he takes the stairs
 shot(A('c2', pad=-.55), 'lift', (1, 1.05), '45% 50%', [RO((far('c2'), 'calm'), (A('c2', 'full', -.1), 'worry'))], fade=True),
 shot(A('c2', 'रोहित', -.30), 'stair', (1.22, 1.32), '50% 0%', [steps('c2', 'रोहित', -.30, 3.4)]),
 # use before: the first day. Expiry: the last day
 shot(A('e3', pad=-.45), 'pck2', (1.06, 1.12), '40% 62%', [st('c', A('e3', 'date', -.12))], [chip(A('e3', 'Third', .05), '3. Date')], fade=True),
 shot(A('e3', 'use', -.40), 'dts', (1, 1.06), '50% 50%', [st('a', A('e3', 'first', -.12), A('e3', 'last', -.12)), st('b', A('e3', 'last', -.12), A('e4', 'difference', -.12)), st('c', A('e4', 'difference', -.12))]),
 shot(A('e5', pad=-.45), 'pck2', (1.06, 1.12), '45% 62%', [st('c', far('e5'), A('e5', 'date', -.55)), st('x', A('e5', 'date', -.55), A('e5', 'कभी', -.12)), st('y', A('e5', 'कभी', -.12))]),
 # today's practice
 shot(A('g1', pad=-.70), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'three', -.10), A('g1', 'details', -.02)), st('b', A('g1', 'details', -.02), A('g1', 'check', -.02)), st('c', A('g1', 'check', -.02), A('g1', 'supervisor', -.12)), st('d', A('g1', 'supervisor', -.12))], fade=True),
 # everybody counts, only Rohit runs
 shot(A('j1', pad=-.80), 'mall', (1.04, 1.14), '50% 32%', [st('a', A('j1', 'Ten', -.05), A('j1', 'Nine', -.05)), st('b', A('j1', 'Nine', -.05), A('j1', 'Eight', -.05)), st('c', A('j1', 'Eight', -.05))], fade=True),
 shot(A('j1', 'सिर्फ़', -.30), 'run2', (1, 1.09), '50% 45%', [steps('j1', 'सिर्फ़', -.30, 3.2)]),
 shot(A('j1', E, .35), 'mall', (1.02, 1.14), '50% 32%', [st('n', far('j1'))]),
 shot(A('j2', 'श्रुति', -.35), 'grn', (1, 1.06), '50% 45%', [SH((far('j2'), 'calm'), (A('j2', 'jar', -.1), 'warm'))], fade=True),
 # out of breath, at the last moment
 shot(A('r4', pad=-.45), 'rohd', (1, 1.05), '50% 42%', [RO((far('r4'), 'worry'), (A('r4', 'साल', -.1), 'ask'), (A('r4', E, .10), 'smile'))]),
 shot(A('s1', pad=-1.05), 'shrg', (1, 1.05), '50% 42%', [SH((far('s1'), 'calm'), (A('s1', pad=-.45), 'warm'), (A('s1', 'Happy', -.1), 'smile'))]),
 shot(A('s1', E, .45), 'end5', (1, 1.05), '50% 45%', [RO((far('s1'), 'warm'), (A('s1', E, .9), 'smile')), SH((far('s1'), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Read the Pack", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Vikram": "Vikram", "Shruti ji": "Kahani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
