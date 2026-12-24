#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 4: "Explain Every Line"
# Lata ma'am, a retired maths teacher, still carries her red pen. Rohit tells her only the total, so that the customer is not confused: the answer is right, and he gets a zero. "Par steps, kahan hain?" The scale said 12 gram, the paper says 10:
# two gram are missing, and the step he left out was in her favour (stones are weighed separately). He solves the whole sum in front of her, line by line. 10 out of 10, for the first time in his life in maths.
# python3 lessons/jew4.py [order]
from lessonkit import *
SLUG = 'explain-every-line'
narrator_1 = V('narrator', None, 'narrator')
rohit_1 = V('rohit', 'Rohit', 'rohit')
lata_1 = V('lata', "Lata ma'am", 'lata')
narrator_2 = V('narrator', None, 'narrator2')
lata_2 = V('lata', "Lata ma'am", 'lata2')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
lata_3 = V('lata', "Lata ma'am", 'lata3')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
lines = [
 narrator_1('a1', 'रोहित का answer, बिल्कुल सही था।', 'Rohit ka answer, bilkul sahi tha.', 0.9),
 narrator_1('a2', 'फिर भी, उसे, zero मिला।', 'Phir bhi, use, zero mila.', 0.8),
 narrator_1('b1', "लता ma'am, maths की teacher थीं। अब वह, retired हैं। पर red pen, आज भी, उनके bag में रहता है।", "Lata ma'am, maths ki teacher thin. Ab woh, retired hain. Par red pen, aaj bhi, unke bag mein rehta hai.", 1.7),
 rohit_1('r1', "Ma'am, total, one lakh, forty-four thousand, two hundred rupees।", "Ma'am, total, 1,44,200 rupees.", 0.9),
 lata_1('l1', 'Answer सही होगा। पर steps, कहाँ हैं?', 'Answer sahi hoga. Par steps, kahan hain?', 0.9),
 narrator_1('b2', 'यह बात, रोहित ने, school में भी, बहुत बार सुनी थी।', 'Yeh baat, Rohit ne, school mein bhi, bahut baar suni thi.', 0.9),
 narrator_1('b3', 'उसे लगता था, इतने सारे numbers से, customer confuse हो जाता है। इसलिए वह, सिर्फ़ total बताता था।', 'Use lagta tha, itne saare numbers se, customer confuse ho jaata hai. Isliye woh, sirf total batata tha.', 0.9),
 lata_1('l2', 'Scale पर, twelve gram था। यहाँ, ten gram लिखा है। Two gram, कहाँ गए?', 'Scale par, 12 gram tha. Yahan, 10 gram likha hai. 2 gram, kahan gaye?', 1.1),
 narrator_2('b4', 'Answer, रोहित के पास था। पर अब वह, answer नहीं, excuse लग रहा था।', 'Answer, Rohit ke paas tha. Par ab woh, answer nahi, excuse lag raha tha.', 1.5),
 lata_2('l3', 'मेरी class में, जो step नहीं लिखा जाता था, ग़लती, वहीं मिलती थी।', 'Meri class mein, jo step nahi likha jaata tha, galti, wahin milti thi.', 1.2),
 rohit_2('r2', "Ma'am, one minute दीजिए। मैं, पूरा solve करके दिखाता हूँ।", "Ma'am, 1 minute dijiye. Main, poora solve karke dikhata hoon.", 2.4),
 rohit_2('r3', 'Step one, आज का rate। Twenty-two karat का one gram, twelve thousand rupees।', 'Step 1, aaj ka rate. 22 karat ka 1 gram, 12,000 rupees.', 1.0, off=True),
 rohit_2('r4', 'Step two, net weight। मतलब, सिर्फ़ gold का weight। Ten gram।', 'Step 2, net weight. Matlab, sirf gold ka weight. 10 gram.', 0.8, off=True),
 rohit_2('r5', "बाकी two gram, stones हैं, ma'am। Stones, अलग weigh होते हैं। उन पर, gold का rate नहीं लगता।", "Baaki 2 gram, stones hain, ma'am. Stones, alag weigh hote hain. Un par, gold ka rate nahi lagta.", 0.8),
 lata_2('l4', 'मतलब, यह step, मेरे फ़ायदे का था। और आपने, यही नहीं बताया?', 'Matlab, yeh step, mere fayde ka tha. Aur aapne, yahi nahi bataya?', 1.5),
 narrator_3('e1', 'Step three, making charge। यहाँ, ten percent। Twelve thousand rupees।', 'Step 3, making charge. Yahan, 10%. 12,000 rupees.', 2.2),
 narrator_3('e2', 'Step four, stones। अपनी अलग line में। Eight thousand rupees।', 'Step 4, stones. Apni alag line mein. 8,000 rupees.', 0.7),
 narrator_3('e3', 'Step five, GST। Three percent। Four thousand, two hundred rupees।', 'Step 5, GST. 3%. 4,200 rupees.', 0.7),
 narrator_3('e4', 'यह पूरा estimate, लिखकर दीजिए। Bill बनने से पहले। और final bill में, hallmarking charge भी, अलग दिखाइए।', 'Yeh poora estimate, likhkar dijiye. Bill banne se pehle. Aur final bill mein, hallmarking charge bhi, alag dikhaiye.', 0.9),
 narrator_3('g1', 'आज, एक sample estimate, अपने colleague को, line by line समझाइए।', 'Aaj, ek sample estimate, apne colleague ko, line by line samjhaiye.', 1.4),
 narrator_4('h1', "लता ma'am ने, फिर red pen उठाया। और रोहित, school के दिनों की तरह, चुप हो गया।", "Lata ma'am ne, phir red pen uthaya. Aur Rohit, school ke dinon ki tarah, chup ho gaya.", 2.1),
 lata_3('l5', 'Ten out of ten। अब, bill बनाइए।', '10 out of 10. Ab, bill banaiye.', 2.3),
 narrator_4('h2', 'रोहित ने, उस page की photo ली। और तुरंत, घर phone किया।', 'Rohit ne, us page ki photo li. Aur turant, ghar phone kiya.', 1.2),
 rohit_3('r6', 'Maa! Maths में, ten out of ten!', 'Maa! Maths mein, 10 out of 10!', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'lata': 'BXUKIxoBpejOSibmBoGx'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'r1': '[confident] ', 'l1': '[calm] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'l2': '[serious] ', 'b4': '[calm] ', 'l3': '[calm] ', 'r2': '[warmly] ', 'r3': '[confident] ', 'r4': '[confident] ', 'r5': '[warmly] ', 'l4': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'l5': '[warmly] ', 'h2': '[warmly] ', 'r6': '[warmly] '}
record(SLUG, lines, VO, TAG)
RO, LA, KA = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'lata', 'kavita')]
SHOTS = [
 # the right answer, and zero marks
 shot({'at': 'a1'}, 'est0', (1, 1.04), '50% 50%'),
 shot(A('a2', pad=-.40), 'est0', (1.04, 1.10), '55% 50%', [st('h', far('a2'), A('a2', 'zero', -.10)), st('z', A('a2', 'zero', -.10))]),
 # who she is
 shot(A('b1', pad=-.80), 'latc', (1, 1.05), '50% 40%', [LA((far('b1'), 'calm'), (A('b1', 'अब', -.1), 'warm'))], fade=True),
 shot(A('b1', 'red', -.35), 'bag4', (1, 1.08), '50% 45%'),
 shot(A('r1', pad=-.45), 'saleL', (1, 1.04), '45% 45%', [RO((far('r1'), 'smile')), LA((far('r1'), 'calm'))]),
 shot(A('l1', pad=-.45), 'latc', (1.02, 1.06), '50% 40%', [LA((far('l1'), 'calm'), (A('l1', 'पर', -.1), 'ask'))]),
 shot(A('b2', pad=-.45), 'nbk', (1, 1.06), '50% 48%'),
 shot(A('b3', pad=-.45), 'dizz', (1, 1.05), '50% 42%', [KA((far('b3'), 'calm'), (A('b3', 'confuse', -.2), 'worry'))]),
 shot(A('b3', 'इसलिए', -.25), 'est0', (1, 1.05), '55% 50%'),
 # two gram
 shot(A('l2', pad=-.55), 'latc', (1.03, 1.05), '50% 40%', [LA((far('l2'), 'calm'))]),
 shot(A('l2', 'twelve', -.25), 'gap2', (1, 1.05), '50% 48%', [st('b', A('l2', 'Two', -.12))], off=True),
 shot(A('b4', pad=-.75), 'saleL', (1.03, 1.10), '40% 42%', [RO((far('b4'), 'calm'), (A('b4', 'पर', -.1), 'worry')), LA((far('b4'), 'stern'))]),
 shot(A('l3', pad=-.60), 'latc', (1.03, 1.06), '50% 40%', [LA((far('l3'), 'calm'))]),
 shot(A('l3', 'जो', -.20), 'board', (1, 1.08), '50% 48%', [st('b', A('l3', 'वहीं', -.12))], off=True),
 # he solves it again, line by line
 shot(A('r2', pad=-1.70), 'rohc', (1.02, 1.08), '50% 40%', [RO((far('r2'), 'worry'), (A('r2', pad=-.6), 'calm'), (A('r2', 'पूरा', -.1), 'warm'))]),
 shot(A('r3', pad=-.60), 'estL', (1, 1.03), '45% 48%', [st('n', A('r3', E, .10))], off=True),
 shot(A('r4', pad=-.35), 'estL', (1.03, 1.06), '45% 48%', [st('n', far('r4'), A('r4', 'net', -.12)), st('b', A('r4', 'net', -.12))], off=True),
 shot(A('r5', pad=-.40), 'stone2', (1, 1.05), '50% 48%', [st('b', A('r5', 'two', -.12))], off=True),
 shot(A('r5', 'उन', -.25), 'rohc', (1, 1.03), '50% 40%', [RO((far('r5'), 'smile'))]),
 shot(A('l4', pad=-.70), 'latc', (1.03, 1.08), '50% 40%', [LA((far('l4'), 'calm'), (A('l4', 'और', -.1), 'ask'))]),
 shot(A('l4', E, .20), 'rohc', (1.05, 1.08), '50% 40%', [RO((far('l4'), 'worry'), (A('l4', E, .55), 'sad'))]),
 shot(A('e1', pad=-.55), 'estL', (1, 1.03), '45% 48%', [st('b', far('e1'), A('e1', 'making', -.12)), st('c', A('e1', 'making', -.12))], fade=True),
 shot(A('e2', pad=-.30), 'estL', (1.03, 1.05), '45% 48%', [st('c', far('e2'), A('e2', 'stones', -.12)), st('d', A('e2', 'stones', -.12))]),
 shot(A('e3', pad=-.30), 'estL', (1.05, 1.07), '45% 48%', [st('d', far('e3'), A('e3', 'GST', -.12)), st('e', A('e3', 'GST', -.12))]),
 shot(A('e4', pad=-.45), 'estL', (1.07, 1.0), '45% 48%', [st('e', far('e4'), A('e4', 'पूरा', -.12)), st('t', A('e4', 'पूरा', -.12))]),
 shot(A('e4', 'final', -.30), 'fin', (1, 1.05), '50% 50%'),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('a', A('g1', 'sample', -.10)), st('b', A('g1', 'colleague', -.10)), st('c', A('g1', 'line', -.10)), st('d', A('g1', 'line', -.10, n=2)), st('e', A('g1', 'समझाइए', -.10))], fade=True),
 # the red pen again
 shot(A('h1', pad=-1.10), 'latc', (1, 1.04), '50% 40%', [LA((far('h1'), 'calm'), (A('h1', 'फिर', .0), 'stern'))], fade=True),
 shot(A('h1', 'red', -.20), 'tent', (1, 1.04), '50% 50%'),
 shot(A('h1', 'और', -.20), 'rohc', (1.03, 1.10), '50% 40%', [RO((far('h1'), 'worry'))]),
 shot(A('l5', pad=-1.15), 'tent', (1.04, 1.08), '50% 50%', [st('x', A('l5', pad=-.50))], off=True),
 shot(A('l5', 'अब', -.25), 'latc', (1.03, 1.06), '50% 40%', [LA((far('l5'), 'warm'))]),
 shot(A('h2', pad=-.50), 'phx', (1, 1.05), '50% 48%'),
 shot(A('h2', 'घर', -.35), 'rohp', (1, 1.03), '50% 42%', [RO((far('h2'), 'smile'))]),
 shot(A('r6', pad=-.35), 'rohp', (1.05, 1.08), '50% 42%', [RO((far('r6'), 'up'))]),
 shot(A('r6', E, .45), 'wall4', (1, 1.08), '60% 48%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Explain Every Line", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Lata ma'am": "Reva", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
