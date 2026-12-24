#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 2: "Fit and Size Without Embarrassment"
# Kavita cuts the size label out of everything she buys. Rohit, who only wants to help, calls her size through the whole store. "Galti, mere size ki hai."
# Ritu measures her, says no number aloud, and brings three kurtas of three brands: M, L, XL. All three fit. At the billing counter the scissors are not needed this time.
# python3 lessons/fas2.py [order]
from lessonkit import *
SLUG = 'fit-and-size'
narrator_1 = V('narrator', None, 'narrator')
kavita_1 = V('kavita', 'Kavita', 'kavita')
rohit_1 = V('rohit', 'Rohit', 'rohit')
kavita_2 = V('kavita', 'Kavita', 'kavita2')
ritu_1 = V('ritu', 'Ritu', 'ritu')
narrator_2 = V('narrator', None, 'narrator2')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
kavita_3 = V('kavita', 'Kavita', 'kavita3')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
kavita_4 = V('kavita', 'Kavita', 'kavita4')
lines = [
 narrator_1('a1', 'कविता, हर नए कपड़े का, size label, सबसे पहले काट देती हैं।', 'Kavita, har naye kapde ka, size label, sabse pehle kaat deti hain.', 0.9),
 narrator_1('a2', 'कभी किसी ने नहीं पूछा, क्यों।', 'Kabhi kisi ne nahi poocha, kyun.', .9),
 narrator_1('b1', 'उस दिन, trial room से, उनकी धीमी सी आवाज़ आई।', 'Us din, trial room se, unki dheemi si aawaaz aayi.', 1.7),
 kavita_1('k1', 'ऋतु, यह कुर्ता, मुझे fit नहीं हो रहा।', 'Ritu, yeh kurta, mujhe fit nahi ho raha.', 0.7),
 narrator_1('b2', 'रोहित, help करना चाहता था। इसलिए उसने, पूरे store के सामने कहा।', 'Rohit, help karna chahta tha. Isliye usne, poore store ke saamne kaha.', 0.8),
 rohit_1('r1', "ऋतु! Ma'am को, बड़ा size चाहिए! XL लाइए!", "Ritu! Ma'am ko, bada size chahiye! XL laaiye!", 0.6),
 narrator_1('b3', 'पूरा store, एक second के लिए, चुप हो गया।', 'Poora store, ek second ke liye, chup ho gaya.', 2.2),
 narrator_1('b3b', 'रोहित की intention, अच्छी थी। पर customer का size, सिर्फ़, customer की बात है।', 'Rohit ki intention, achhi thi. Par customer ka size, sirf, customer ki baat hai.', 1.0),
 kavita_2('k2', 'रहने दीजिए। फिर कभी।', 'Rehne dijiye. Phir kabhi.', 1.4),
 ritu_1('i1', "Ma'am, sorry। ग़लती, हमारी है।", "Ma'am, sorry. Galti, hamari hai.", 1.1),
 kavita_2('k3', 'नहीं, ऋतु। ग़लती, मेरे size की है।', 'Nahi, Ritu. Galti, mere size ki hai.', 1.3),
 narrator_2('c1', 'वह, सच में, यही मानती थीं। इसीलिए, हर label, काट देती थीं।', 'Woh, sach mein, yahi maanti thin. Isiliye, har label, kaat deti thin.', 2.6),
 ritu_2('i2', "Ma'am, क्या मैं, आपका measurement ले सकती हूँ? सिर्फ़, one minute।", "Ma'am, kya main, aapka measurement le sakti hoon? Sirf, 1 minute.", 1.6),
 narrator_3('e1', 'पहले, permission। फिर, tape को सीधा रखिए। न loose, न tight।', 'Pehle, permission. Phir, tape ko seedha rakhiye. Na loose, na tight.', 1.4),
 narrator_3('e2', 'Chest और hip, सबसे wide point पर। Waist, सबसे narrow point पर।', 'Chest aur hip, sabse wide point par. Waist, sabse narrow point par.', 0.7),
 narrator_3('e3', 'Inseam, मतलब pant की inner length। यह, customer की अच्छी fitting वाली pant को, table पर रखकर, measure कीजिए।', 'Inseam, matlab pant ki inner length. Yeh, customer ki achhi fitting waali pant ko, table par rakhkar, measure kijiye.', 0.7),
 narrator_4('b4', 'ऋतु ने, number, ज़ोर से नहीं बोला। सिर्फ़, लिख लिया। फिर वह, three kurte लाई।', 'Ritu ne, number, zor se nahi bola. Sirf, likh liya. Phir woh, 3 kurte laayi.', 1.3),
 ritu_3('i3', "Ma'am, यह three kurte, three अलग brands के हैं। और तीनों, आपको fit आएँगे।", "Ma'am, yeh 3 kurte, 3 alag brands ke hain. Aur teenon, aapko fit aayenge.", 0.8),
 kavita_3('k4', 'M? L? और XL? तीनों, मेरे?', 'M? L? Aur XL? Teenon, mere?', 1.1),
 ritu_3('i4', "जी, ma'am। आप, वही हैं। सिर्फ़ label, बदल जाता है।", "Ji, ma'am. Aap, wahi hain. Sirf label, badal jaata hai.", 1.3),
 narrator_3('e4', 'हर brand का size chart, अलग होता है। एक brand का M, दूसरे brand के XL जितना, हो सकता है। इसलिए, label से नहीं, measurement से चलिए।', 'Har brand ka size chart, alag hota hai. Ek brand ka M, doosre brand ke XL jitna, ho sakta hai. Isliye, label se nahi, measurement se chaliye.', 1.3),
 narrator_3('e5', 'और कभी मत कहिए, कि आपको, बड़ा size चाहिए। यह कहिए।', 'Aur kabhi mat kahiye, ki aapko, bada size chahiye. Yeh kahiye.', 0.7),
 rohit_2('r2', "Ma'am, चलिए, next fit try करते हैं।", "Ma'am, chaliye, next fit try karte hain.", 0.7),
 narrator_3('g1', 'आज, two colleagues का measurement लीजिए। फिर, three brands के size chart में, उनका size देखिए।', 'Aaj, 2 colleagues ka measurement lijiye. Phir, 3 brands ke size chart mein, unka size dekhiye.', 1.5),
 narrator_4('h1', 'Billing के time, ऋतु ने, scissors आगे रखी। कविता, हर बार, माँगती थीं।', 'Billing ke time, Ritu ne, scissors aage rakhi. Kavita, har baar, maangti thin.', 2.0),
 kavita_4('k5', 'नहीं, ऋतु। इस बार, रहने दीजिए।', 'Nahi, Ritu. Is baar, rehne dijiye.', 2.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kavita': 'EPxOXSi3HI8SSCmHimu3', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'ritu': 'u85ZUJcrmMUUrog2JcvZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'k1': '[calm] ', 'b2': '[warmly] ', 'r1': '[confident] ', 'b3': '[calm] ', 'b3b': '[calm] ', 'k2': '[calm] ', 'i1': '[warmly] ', 'k3': '[serious] ', 'c1': '[calm] ', 'i2': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'b4': '[warmly] ', 'i3': '[warmly] ', 'k4': '[calm] ', 'i4': '[warmly] ', 'e4': '[confident] ', 'e5': '[confident] ', 'r2': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k5': '[warmly] '}
record(SLUG, lines, VO, TAG)
RI, KA, RO = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('ritu', 'kavita', 'rohit')]
SHOTS = [
 # she cuts every size label out
 shot({'at': 'a1'}, 'snp', (1, 1.06), '45% 55%', [st('c', A('a1', 'काट', .05))]),
 shot(A('a2', pad=-.45), 'lbm', (1, 1.06), '50% 50%'),
 # a quiet voice, and a loud one
 shot(A('b1', pad=-.95), 'saleK', (1, 1.04), '55% 42%', [RI((far('b1'), 'warm')), KA((far('b1'), 'calm'), (A('b1', 'धीमी', -.1), 'worry'))], fade=True),
 shot(A('k1', pad=-.45), 'kavc', (1, 1.05), '50% 40%', [KA((far('k1'), 'worry'))]),
 shot(A('b2', pad=-.45), 'rohf', (1, 1.04), '50% 40%', [RO((far('b2'), 'smile'))]),
 shot(A('r1', pad=-.35), 'rohf', (1.08, 1.13), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('r1', E, .15), 'turn', (1, 1.07), '50% 40%', [who_('sunita', (far('r1'), 'ask')), who_('joshi', (far('r1'), 'ask')), who_('anjali', (far('r1'), 'ask'))]),
 shot(A('b3', 'चुप', -.15), 'kavc', (1.02, 1.07), '50% 40%', [KA((far('b3'), 'sad'))]),
 shot(A('b3b', pad=-.45), 'rohf', (1, 1.05), '50% 40%', [RO((far('b3b'), 'calm'), (A('b3b', 'पर', -.1), 'worry'))]),
 shot(A('k2', pad=-.85), 'saleK', (1, 1.03), '55% 42%', [RI((far('k2'), 'worry')), KA((far('k2'), 'sad'))]),
 shot(A('i1', pad=-.45), 'ritc', (1, 1.03), '50% 40%', [RI((far('i1'), 'worry'))]),
 shot(A('k3', pad=-.65), 'kavc', (1, 1.08), '50% 40%', [KA((far('k3'), 'sad'))]),
 shot(A('c1', pad=-1.60), 'lbm', (1.02, 1.12), '50% 50%', fade=True),
 shot(A('c1', 'इसीलिए', -.35), 'snp', (1.08, 1.12), '45% 55%', [st('c', A('c1', 'काट', .05))]),
 # the measurement
 shot(A('i2', pad=-.90), 'saleK', (1, 1.04), '45% 42%', [RI((far('i2'), 'warm')), KA((far('i2'), 'calm'), (A('i2', E, -.4), 'warm'))], fade=True),
 shot(A('e1', pad=-.60), 'ritc', (1, 1.03), '50% 40%', [RI((far('e1'), 'warm'))]),
 shot(A('e1', 'tape', -.30), 'tape', (1, 1.05), '60% 45%', [st('chest', far('e1'))]),
 shot(A('e2', pad=-.40), 'tape', (1.02, 1.08), '60% 45%', [st('chest', far('e2'), A('e2', 'hip', -.15)), st('hip', A('e2', 'hip', -.15), A('e2', 'Waist', -.20)), st('waist', A('e2', 'Waist', -.20))], [chip(A('e2', 'Chest', -.05), 'Chest: widest', A('e2', 'hip', -.20)), chip(A('e2', 'hip', -.15), 'Hip: widest', A('e2', 'Waist', -.25)), chip(A('e2', 'Waist', -.20), 'Waist: narrowest')]),
 shot(A('e3', pad=-.45), 'ins', (1, 1.05), '55% 50%', [st('t', A('e3', 'inner', -.15))]),
 # nobody hears the number
 shot(A('b4', pad=-.80), 'ritc', (1, 1.03), '50% 40%', [RI((far('b4'), 'calm'), (A('b4', 'सिर्फ़', -.1), 'warm'))]),
 shot(A('b4', 'सिर्फ़', -.25), 'wrt', (1, 1.05), '50% 50%', [st('w', A('b4', 'लिख', .35)), thing('hand', 700, 380, [A('b4', 'सिर्फ़', -.20, x=0, y=0, dur=.6), A('b4', 'लिख', .30, x=30, y=60, dur=.5)], d=.5)]),
 shot(A('b4', 'फिर', -.20), 'k3', (1, 1.04), '50% 45%', [st('a', far('b4'), A('b4', 'three', -.05)), st('b', A('b4', 'three', -.05), A('b4', 'three', .25)), st('c', A('b4', 'three', .25))]),
 shot(A('i3', pad=-.45), 'saleK', (1, 1.04), '45% 42%', [RI((far('i3'), 'smile')), KA((far('i3'), 'calm'), (A('i3', 'fit', .0), 'worry'))]),
 shot(A('k4', pad=-.70), 'k3', (1.02, 1.08), '50% 50%', [st('c', far('k4'), A('k4', pad=-.05)), st('f1', A('k4', pad=-.05), A('k4', 'और', -.55)), st('f2', A('k4', 'और', -.55), A('k4', 'और', .10)), st('f3', A('k4', 'और', .10))]),
 shot(A('k4', 'तीनों', -.20), 'kavc', (1.02, 1.07), '50% 40%', [KA((far('k4'), 'ask'), (A('k4', E, .2), 'warm'))]),
 shot(A('i4', pad=-.65), 'ritc', (1, 1.04), '50% 40%', [RI((far('i4'), 'warm'))]),
 shot(A('i4', 'label', -.10), 'kavc', (1.03, 1.08), '50% 40%', [KA((far('i4'), 'warm'), (A('i4', 'बदल', .0), 'smile'))]),
 # three brands, three charts, one chest
 shot(A('e4', pad=-.85), 'chart', (1, 1.05), '50% 48%', [st('a', far('e4'), A('e4', 'अलग', -.1)), st('b', A('e4', 'अलग', -.1), A('e4', 'दूसरे', -.2)), st('c', A('e4', 'दूसरे', -.2))], fade=True),
 shot(A('e4', 'इसलिए', -.20), 'wrt', (1.05, 1.10), '45% 50%', [st('w', far('e4')), thing('hand', 700, 380, [], d=.5)]),
 shot(A('e5', pad=-.45), 'rohf', (1.02, 1.05), '50% 40%', [RO((far('e5'), 'calm'))]),
 shot(A('r2', pad=-.45), 'saleR', (1, 1.04), '45% 42%', [RO((far('r2'), 'warm')), KA((far('r2'), 'warm'), (A('r2', E, -.3), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'measurement', .1), A('g1', 'three', -.1)), st('p2', A('g1', 'three', -.1))], fade=True),
 # at the counter
 shot(A('h1', pad=-1.10), 'bil', (1, 1.06), '50% 50%', fade=True),
 shot(A('h1', 'हर', -.30), 'kavs', (1, 1.03), '50% 40%', [KA((far('h1'), 'calm'))]),
 shot(A('k5', pad=-1.60), 'bil', (1.06, 1.10), '45% 50%'),
 shot(A('k5', pad=-.45), 'kavs', (1.03, 1.10), '50% 40%', [KA((far('k5'), 'calm'), (A('k5', 'इस', -.1), 'warm'), (A('k5', E, .2), 'smile'))]),
 shot(A('k5', E, 2.0), 'bil', (1.10, 1.20), '40% 48%', fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Fit and Size Without Embarrassment", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Rohit": "Niraj", "Ritu": "Shivani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
