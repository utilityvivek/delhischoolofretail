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
 narrator_1('b1', "लता ma'am, maths की teacher थीं। अब वह, retired हैं। पर red pen, आज भी, उनके bag में रहता है।", "Lata ma'am, maths ki teacher thin. Ab woh, retired hain. Par red pen, aaj bhi, unke bag mein rehta hai.", 1.5),
 rohit_1('r1', "Ma'am, total, one lakh, forty-four thousand, two hundred rupees।", "Ma'am, total, 1,44,200 rupees.", 0.9),
 lata_1('l1', 'Answer सही होगा। पर steps, कहाँ हैं?', 'Answer sahi hoga. Par steps, kahan hain?', 0.9),
 narrator_1('b2', 'यह बात, रोहित ने, school में भी, बहुत बार सुनी थी।', 'Yeh baat, Rohit ne, school mein bhi, bahut baar suni thi.', 0.9),
 narrator_1('b3', 'उसे लगता था, इतने सारे numbers से, customer confuse हो जाता है। इसलिए वह, सिर्फ़ total बताता था।', 'Use lagta tha, itne saare numbers se, customer confuse ho jaata hai. Isliye woh, sirf total batata tha.', 0.9),
 lata_1('l2', 'Scale पर, twelve gram था। यहाँ, ten gram लिखा है। Two gram, कहाँ गए?', 'Scale par, 12 gram tha. Yahan, 10 gram likha hai. 2 gram, kahan gaye?', 1.1),
 narrator_2('b4', 'Answer, रोहित के पास था। पर अब वह, answer नहीं, excuse लग रहा था।', 'Answer, Rohit ke paas tha. Par ab woh, answer nahi, excuse lag raha tha.', 1.3),
 lata_2('l3', 'मेरी class में, जो step नहीं लिखा जाता था, ग़लती, वहीं मिलती थी।', 'Meri class mein, jo step nahi likha jaata tha, galti, wahin milti thi.', 1.2),
 rohit_2('r2', "Ma'am, one minute दीजिए। मैं, पूरा solve करके दिखाता हूँ।", "Ma'am, 1 minute dijiye. Main, poora solve karke dikhata hoon.", 2.0),
 rohit_2('r3', 'Step one, आज का rate। Twenty-two karat का one gram, twelve thousand rupees।', 'Step 1, aaj ka rate. 22 karat ka 1 gram, 12,000 rupees.', 1.0),
 rohit_2('r4', 'Step two, net weight। मतलब, सिर्फ़ gold का weight। Ten gram।', 'Step 2, net weight. Matlab, sirf gold ka weight. 10 gram.', 0.8),
 rohit_2('r5', "बाकी two gram, stones हैं, ma'am। Stones, अलग weigh होते हैं। उन पर, gold का rate नहीं लगता।", "Baaki 2 gram, stones hain, ma'am. Stones, alag weigh hote hain. Un par, gold ka rate nahi lagta.", 0.8),
 lata_2('l4', 'मतलब, यह step, मेरे फ़ायदे का था। और आपने, यही नहीं बताया?', 'Matlab, yeh step, mere fayde ka tha. Aur aapne, yahi nahi bataya?', 1.2),
 narrator_3('e1', 'Step three, making charge। यहाँ, ten percent। Twelve thousand rupees।', 'Step 3, making charge. Yahan, 10%. 12,000 rupees.', 1.8),
 narrator_3('e2', 'Step four, stones। अपनी अलग line में। Eight thousand rupees।', 'Step 4, stones. Apni alag line mein. 8,000 rupees.', 0.7),
 narrator_3('e3', 'Step five, GST। Three percent। Four thousand, two hundred rupees।', 'Step 5, GST. 3%. 4,200 rupees.', 0.7),
 narrator_3('e4', 'यह पूरा estimate, लिखकर दीजिए। Bill बनने से पहले। और final bill में, hallmarking charge भी, अलग दिखाइए।', 'Yeh poora estimate, likhkar dijiye. Bill banne se pehle. Aur final bill mein, hallmarking charge bhi, alag dikhaiye.', 0.9),
 narrator_3('g1', 'आज, एक sample estimate, अपने colleague को, line by line समझाइए।', 'Aaj, ek sample estimate, apne colleague ko, line by line samjhaiye.', 1.2),
 narrator_4('h1', "लता ma'am ने, फिर red pen उठाया। और रोहित, school के दिनों की तरह, चुप हो गया।", "Lata ma'am ne, phir red pen uthaya. Aur Rohit, school ke dinon ki tarah, chup ho gaya.", 1.8),
 lata_3('l5', 'Ten out of ten। अब, bill बनाइए।', '10 out of 10. Ab, bill banaiye.', 1.8),
 narrator_4('h2', 'रोहित ने, उस page की photo ली। और तुरंत, घर phone किया।', 'Rohit ne, us page ki photo li. Aur turant, ghar phone kiya.', 1.2),
 rohit_3('r6', 'Maa! Maths में, ten out of ten!', 'Maa! Maths mein, 10 out of 10!', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'lata': 'BXUKIxoBpejOSibmBoGx'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'r1': '[confident] ', 'l1': '[calm] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'l2': '[serious] ', 'b4': '[calm] ', 'l3': '[calm] ', 'r2': '[warmly] ', 'r3': '[confident] ', 'r4': '[confident] ', 'r5': '[warmly] ', 'l4': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'l5': '[warmly] ', 'h2': '[warmly] ', 'r6': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Explain Every Line", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Lata ma'am": "Reva", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
