#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 4: "Private Means Private"
# Three hooks on the check sheet, four on the wall. Ritu wants to throw it away so that nobody is frightened; then nobody would ever find out who put it there. She closes the room in front of a queue and keeps the reason to herself.
# Sneha, first in the queue, is annoyed and never learns what she was saved from.
# python3 lessons/fas4.py [order]
from lessonkit import *
SLUG = 'private-means-private'
narrator_1 = V('narrator', None, 'narrator')
sneha_1 = V('sneha', 'Sneha', 'sneha')
narrator_2 = V('narrator', None, 'narrator2')
ritu_1 = V('ritu', 'Ritu', 'ritu')
narrator_3 = V('narrator', None, 'narrator3')
harpreet_1 = V('harpreet', 'Harpreet', 'harpreet')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_4 = V('narrator', None, 'narrator4')
sneha_2 = V('sneha', 'Sneha', 'sneha2')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
lines = [
 narrator_1('a1', 'कल रात तक, इस trial room में, three hooks थे।', 'Kal raat tak, is trial room mein, 3 hooks the.', 0.9),
 narrator_1('a2', 'आज सुबह, four हैं।', 'Aaj subah, 4 hain.', 0.9),
 narrator_1('b1', 'ऋतु ने, room की check sheet, फिर से देखी। Hooks, three। उसने, दोबारा count किया। Four।', 'Ritu ne, room ki check sheet, phir se dekhi. Hooks, 3. Usne, dobara count kiya. 4.', 1.3),
 narrator_1('b2', 'नया hook, बाकी hooks जैसा ही था। बस, उसके बीच में, एक छोटा सा, black dot था।', 'Naya hook, baaki hooks jaisa hi tha. Bas, uske beech mein, ek chhota sa, black dot tha.', 0.9),
 narrator_1('b3', 'Sunday था। बाहर, queue लगी थी। और सबसे आगे, स्नेहा थी।', 'Sunday tha. Baahar, queue lagi thi. Aur sabse aage, Sneha thi.', 1.1),
 sneha_1('s1', 'Excuse me। यह room ख़ाली है। क्या मैं, जा सकती हूँ?', 'Excuse me. Yeh room khaali hai. Kya main, jaa sakti hoon?', 0.7),
 narrator_2('b4', 'ऋतु के mind में, पहला idea यह आया। Hook को हटाकर, फेंक देती हूँ। किसी को, पता भी नहीं चलेगा।', 'Ritu ke mind mein, pehla idea yeh aaya. Hook ko hataakar, phenk deti hoon. Kisi ko, pata bhi nahi chalega.', 1.7),
 narrator_2('b5', 'पर तब, यह भी, कभी पता नहीं चलता, कि वह hook, किसने लगाया।', 'Par tab, yeh bhi, kabhi pata nahi chalta, ki woh hook, kisne lagaya.', 0.9),
 ritu_1('i1', "Sorry, ma'am। यह room, अभी बंद है।", "Sorry, ma'am. Yeh room, abhi band hai.", 1.0),
 sneha_1('s2', 'मैं, twenty minute से, wait कर रही हूँ। Reason क्या है?', 'Main, 20 minute se, wait kar rahi hoon. Reason kya hai?', 0.7),
 ritu_1('i2', "Room में, एक problem है, ma'am। दूसरा room, मैं अभी, check करके देती हूँ।", "Room mein, ek problem hai, ma'am. Doosra room, main abhi, check karke deti hoon.", 0.9),
 narrator_3('e1', 'कुछ भी मिले, तो three काम कीजिए। Room, बंद कीजिए। उस चीज़ को, touch मत कीजिए। और manager, और police को, call कीजिए। One, one, two।', 'Kuch bhi mile, toh 3 kaam kijiye. Room, band kijiye. Us cheez ko, touch mat kijiye. Aur manager, aur police ko, call kijiye. 112.', 1.7),
 harpreet_1('p1', 'ऋतु जी, आपने, उसे touch किया?', 'Ritu ji, aapne, use touch kiya?', 1.1),
 ritu_2('i3', 'नहीं, sir।', 'Nahi, sir.', 0.6),
 harpreet_1('p2', 'बहुत सही किया। Police, आ रही है।', 'Bahut sahi kiya. Police, aa rahi hai.', 0.8),
 narrator_3('e2', 'Trial room में, किसी woman को छुपकर देखना, या record करना, crime है। Section seventy-seven, Bharatiya Nyaya Sanhita। पहली बार में ही, one से three years की jail, और fine।', 'Trial room mein, kisi woman ko chhupkar dekhna, ya record karna, crime hai. Section 77, Bharatiya Nyaya Sanhita. Pehli baar mein hi, 1 se 3 years ki jail, aur fine.', 1.4),
 narrator_3('e3', 'इसलिए, हर room को, opening पर, और दिन में कई बार, check कीजिए। Curtain में gap। Extra hook। दीवार में hole। और कोई भी device।', 'Isliye, har room ko, opening par, aur din mein kai baar, check kijiye. Curtain mein gap. Extra hook. Deewar mein hole. Aur koi bhi device.', 1.0),
 narrator_3('e4', 'Trial rooms के पास, phone भी नहीं। आपका भी नहीं।', 'Trial rooms ke paas, phone bhi nahi. Aapka bhi nahi.', 0.9),
 narrator_4('e4b', 'देव, सिर्फ़, घर का message पढ़ रहा था। पर अंदर, customer को यह, कैसे पता?', 'Dev, sirf, ghar ka message padh raha tha. Par andar, customer ko yeh, kaise pata?', 0.6),
 narrator_3('e5', 'और curtain, ख़ुद कभी मत हटाइए। पहले knock कीजिए, और जवाब का wait कीजिए।', 'Aur curtain, khud kabhi mat hataaiye. Pehle knock kijiye, aur jawaab ka wait kijiye.', 0.9),
 narrator_3('g1', 'आज, supervisor के साथ, एक trial room का, पूरा check कीजिए। और hooks count करके, sheet पर लिखिए।', 'Aaj, supervisor ke saath, ek trial room ka, poora check kijiye. Aur hooks count karke, sheet par likhiye.', 1.5),
 narrator_4('h1', 'स्नेहा को, आज तक नहीं पता, कि उस दिन, ऋतु ने उसे, किस चीज़ से बचाया।', 'Sneha ko, aaj tak nahi pata, ki us din, Ritu ne use, kis cheez se bachaya.', 2.1),
 sneha_2('s3', 'अगली बार, please, सारे rooms, खुले रखिए।', 'Agli baar, please, saare rooms, khule rakhiye.', 1.0),
 ritu_3('i4', "जी, ma'am।", "Ji, ma'am.", 1.8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'sneha': 'xccfcojYYGnqTTxwZEDU', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'harpreet': 'jY0hmAM0C7rB85PzKWFO'}
TAG = {'a1': '[calm] ', 'a2': '[serious] ', 'b1': '[calm] ', 'b2': '[calm] ', 'b3': '[warmly] ', 's1': '[calm] ', 'b4': '[calm] ', 'b5': '[serious] ', 'i1': '[warmly] ', 's2': '[calm] ', 'i2': '[calm] ', 'e1': '[confident] ', 'p1': '[calm] ', 'i3': '[calm] ', 'p2': '[warmly] ', 'e2': '[serious] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e4b': '[calm] ', 'e5': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 's3': '[calm] ', 'i4': '[warmly] '}
record(SLUG, lines, VO, TAG)
RI, SN, HA, DE = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('ritu', 'sneha', 'harpreet', 'dev')]
SHOTS = [
 # three hooks yesterday, four today
 shot({'at': 'a1'}, 'hks', (1, 1.04), '45% 45%'),
 shot(A('a2', pad=-.45), 'hks', (1.04, 1.12), '60% 45%', [st('f', A('a2', 'four', -.30))]),
 shot(A('b1', pad=-.80), 'chk', (1, 1.05), '50% 45%', [st('h1', A('b1', 'three', -.05))], fade=True),
 shot(A('b1', 'उसने', -.25), 'ritc', (1, 1.04), '50% 40%', [RI((far('b1'), 'calm'), (A('b1', 'Four', -.1), 'worry'))]),
 shot(A('b2', pad=-.45), 'hks', (1.05, 1.22), '80% 42%', [st('f', far('b2'))]),
 shot(A('b2', 'बीच', -.25), 'hkz', (1, 1.10), '55% 38%', [st('r', A('b2', 'black', -.05))]),
 # and the queue
 shot(A('b3', pad=-.65), 'que', (1, 1.05), '40% 42%', [who_('sneha', (far('b3'), 'calm')), who_('meera', (far('b3'), 'calm')), who_('anjali', (far('b3'), 'calm'))]),
 shot(A('s1', pad=-.45), 'snec', (1, 1.04), '50% 40%', [SN((far('s1'), 'calm'))]),
 # the easy way
 shot(A('b4', pad=-.95), 'ritc', (1, 1.06), '50% 40%', [RI((far('b4'), 'worry'))]),
 shot(A('b4', 'Hook', -.25), 'bin_', (1, 1.05), '50% 50%', [st('i', A('b4', 'फेंक', .15))], [chip(A('b4', 'Hook', .0), 'Only a thought', A('b4', 'किसी', 2.0))], fade=True),
 shot(A('b5', pad=-.55), 'bin_', (1.08, 1.16), '50% 55%', [st('i', far('b5'))]),
 shot(A('b5', 'वह', -.20), 'ritc', (1.03, 1.08), '50% 40%', [RI((far('b5'), 'worry'), (A('b5', E, -.6), 'stern'))], fade=True),
 # room closed
 shot(A('i1', pad=-.55), 'cls', (1, 1.04), '50% 42%', [RI((far('i1'), 'calm'))]),
 shot(A('s2', pad=-.40), 'snec', (1.03, 1.07), '50% 40%', [SN((far('s2'), 'worry'), (A('s2', 'Reason', -.2), 'stern'))]),
 shot(A('i2', pad=-.50), 'ritc', (1.02, 1.05), '50% 40%', [RI((far('i2'), 'calm'), (A('i2', 'दूसरा', .0), 'warm'))]),
 shot(A('i2', 'check', -.30), 'saleS', (1, 1.03), '55% 42%', [RI((far('i2'), 'warm')), SN((far('i2'), 'stern'))]),
 # close, do not touch, call
 shot(A('e1', pad=-.90), 'cls', (1.03, 1.06), '70% 45%', [RI((far('e1'), 'calm'))], fade=True),
 shot(A('e1', 'three', -.10), 'c3', (1, 1.05), '50% 48%', [st('a', A('e1', 'Room', -.10), A('e1', 'उस', -.05)), st('b', A('e1', 'उस', -.05), A('e1', 'manager', -.25)), st('c', A('e1', 'manager', -.25))]),
 shot(A('p1', pad=-.65), 'harc', (1, 1.03), '50% 40%', [HA((far('p1'), 'calm'))]),
 shot(A('i3', pad=-.35), 'ritc', (1, 1.03), '50% 40%', [RI((far('i3'), 'worry'))]),
 shot(A('p2', pad=-.45), 'saleH', (1, 1.05), '55% 42%', [RI((far('p2'), 'worry'), (A('p2', 'किया', .1), 'warm')), HA((far('p2'), 'warm'))]),
 # the law
 shot(A('e2', pad=-.85), 'hkz', (1.04, 1.12), '55% 38%', fade=True),
 shot(A('e2', 'crime', -.10), 'law', (1, 1.05), '50% 45%', [st('k', A('e2', 'पहली', -.10))]),
 # what to check
 shot(A('e3', pad=-.60), 'cls', (1.02, 1.05), '45% 42%', [RI((far('e3'), 'calm'))]),
 shot(A('e3', 'Curtain', -.35), 'b4', (1, 1.05), '50% 48%', [st('a', A('e3', 'Curtain', -.10), A('e3', 'Extra', -.10)), st('b', A('e3', 'Extra', -.10), A('e3', 'दीवार', -.10)), st('c', A('e3', 'दीवार', -.10), A('e3', 'कोई', -.10)), st('d', A('e3', 'कोई', -.10))]),
 shot(A('e4', pad=-.55), 'devp', (1, 1.04), '55% 42%', [st('s', A('e4', 'phone', -.05)), DE((far('e4'), 'smile'))]),
 shot(A('e4b', pad=-.40), 'msg', (1, 1.05), '50% 50%'),
 shot(A('e4b', 'पर', -.25), 'devp', (1.04, 1.08), '45% 42%', [st('s', far('e4b')), DE((far('e4b'), 'smile'), (A('e4b', 'customer', .0), 'worry'))]),
 shot(A('e5', pad=-.65), 'knk', (1, 1.05), '45% 50%', [thing('hand', 40, 60, [A('e5', 'knock', -.10, x=0, y=0, dur=.10), A('e5', 'knock', .02, x=36, y=52, dur=.14), A('e5', 'knock', .20, x=0, y=0, dur=.10), A('e5', 'knock', .32, x=60, y=90, dur=.35)])]),
 # the practice
 shot(A('g1', pad=-.80), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'पूरा', -.1), A('g1', 'hooks', -.1)), st('p2', A('g1', 'hooks', -.1))], fade=True),
 # she never knows
 shot(A('h1', pad=-1.20), 'snec', (1, 1.04), '50% 40%', [SN((far('h1'), 'calm'))], fade=True),
 shot(A('h1', 'ऋतु', -.25), 'hks', (1.02, 1.06), '50% 45%'),
 shot(A('s3', pad=-.55), 'saleS', (1, 1.04), '55% 42%', [RI((far('s3'), 'calm')), SN((far('s3'), 'stern'))]),
 shot(A('i4', pad=-1.10), 'ritc', (1, 1.09), '50% 40%', [RI((far('i4'), 'calm'), (A('i4', pad=-.4), 'warm'), (A('i4', E, 1.2), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Private Means Private", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Sneha": "Kanika", "Ritu": "Shivani", "Harpreet": "Harpreet", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
