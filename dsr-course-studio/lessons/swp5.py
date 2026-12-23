#!/usr/bin/env python3
# Selling Without Pressure, lesson 5: "It's Too Expensive"
# Everybody says the same sentence: "yeh bahut expensive hai". A boy has the full amount and says it too, because he wants to know why.
# One customer never tells her reason. Ritu never learns it. Only the viewer does, in the last seconds.
# python3 lessons/swp5.py [order]
from lessonkit import *
SLUG = 'its-too-expensive'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
R1, R2 = V('ritu', 'Ritu', 'ritu'), V('ritu', 'Ritu', 'ritu2')
S1, S2 = V('sneha', 'Sneha', 'sneha'), V('sneha', 'Sneha', 'sneha2')
B1, B2 = V('veer', 'Veer', 'veer'), V('veer', 'Veer', 'veer2')
AR = V('arjun', 'Arjun', 'arjun')
lines = [
 N1('a1', 'इस बच्चे के पास, पूरा amount था।', 'Is bachche ke paas, poora amount tha.', .9),
 N1('a2', 'फिर भी उसने कहा, यह flask बहुत expensive है।', 'Phir bhi usne kaha, yeh flask bahut expensive hai.', .5),
 N1('a3', 'और ऋतु ने, इसका reason, ग़लत समझा।', 'Aur Ritu ne, iska reason, galat samjha.', .6),
 N1('b1', 'ऋतु नहीं चाहती थी, कि किसी customer को, price की वजह से, embarrassment हो।', 'Ritu nahi chahti thi, ki kisi customer ko, price ki wajah se, embarrassment ho.', 1.5),
 N1('b2', 'इसलिए, जब भी कोई customer कहता, यह expensive है, वो तुरंत, कम price वाला option दिखा देती थी।', 'Isliye, jab bhi koi customer kehta, yeh expensive hai, woh turant, kam price wala option dikha deti thi.', .5),
 N1('c1', 'उस दिन सुबह, स्नेहा ने, यह flask देखा।', 'Us din subah, Sneha ne, yeh flask dekha.', 1.3),
 S1('s1', 'Flask तो अच्छा है। पर यह, बहुत expensive है।', 'Flask toh achha hai. Par yeh, bahut expensive hai.', .6),
 R1('r1', 'Ma\'am, यह steel bottle देखिए। इसका price, सिर्फ़ तीन सौ निन्यानवे रुपये है।', 'Ma\'am, yeh steel bottle dekhiye. Iska price, sirf 399 rupaye hai.', .5),
 S1('s2', 'नहीं, thank you.', 'Nahi, thank you.', .7),
 N1('c2', 'ऋतु को लगा, शायद स्नेहा का budget, इससे भी कम है।', 'Ritu ko laga, shayad Sneha ka budget, isse bhi kam hai.', 1.0),
 N2('d1', 'शाम को, counter पर एक गुल्लक दिखी। और उसके साथ, नौ साल का वीर।', 'Shaam ko, counter par ek gullak dikhi. Aur uske saath, 9 saal ka Veer.', 2.0),
 B1('v1', 'Ma\'am, यह flask, मुझे अपनी दीदी के लिए चाहिए। पर यह तो, बहुत expensive है।', 'Ma\'am, yeh flask, mujhe apni Didi ke liye chahiye. Par yeh toh, bahut expensive hai.', .8),
 N2('d2', 'ऋतु ने गुल्लक देखी। और तुरंत, वही steel bottle दिखा दी।', 'Ritu ne gullak dekhi. Aur turant, wahi steel bottle dikha di.', .8),
 B1('v2', 'Ma\'am, पैसे तो पूरे हैं।', 'Ma\'am, paise toh poore hain.', 1.0),
 B1('v3', 'पर यह दोनों, एक जैसे दिखते हैं। फिर यह flask, इतना expensive क्यों है?', 'Par yeh dono, ek jaise dikhte hain. Phir yeh flask, itna expensive kyun hai?', 1.3),
 N2('d3', 'पहली बार, ऋतु ने दोनों products को, customer की नज़र से देखा।', 'Pehli baar, Ritu ne dono products ko, customer ki nazar se dekha.', 2.4),
 R1('r2', 'Beta, इस bottle में, एक wall है। और इस flask में, दो walls हैं। इसलिए इसमें चाय, कई घंटों तक, गरम रहती है।', 'Beta, is bottle mein, ek wall hai. Aur is flask mein, do walls hain. Isliye ismein chai, kai ghanton tak, garam rehti hai.', 1.1),
 B2('v4', 'तो दीदी को, hospital की duty पर, रात को भी, गरम चाय मिलेगी?', 'Toh Didi ko, hospital ki duty par, raat ko bhi, garam chai milegi?', .7),
 R1('r3', 'हाँ, beta.', 'Haan, beta.', .5),
 B2('v5', 'फिर तो यह flask, expensive नहीं है।', 'Phir toh yeh flask, expensive nahi hai.', .9),
 N3('e1', 'वीर ने, अपना reason बता दिया था। पर कई customers, अपना reason नहीं बताते।', 'Veer ne, apna reason bata diya tha. Par kai customers, apna reason nahi bataate.', 1.7),
 N3('e2', 'इसलिए, कोई option दिखाने से पहले, politely पूछिए।', 'Isliye, koi option dikhane se pehle, politely poochhiye.', .5),
 R2('r4', 'Ma\'am, क्या मैं जान सकती हूँ, यह आपको expensive क्यों लग रहा है?', 'Ma\'am, kya main jaan sakti hoon, yeh aapko expensive kyun lag raha hai?', .5),
 N3('e3', 'अगर reason budget है, तो उसी budget में, अच्छा option दिखाइए।', 'Agar reason budget hai, toh usi budget mein, achha option dikhaiye.', 1.0),
 N3('e4', 'अगर reason value है, तो बताइए, कि इस price में, customer को क्या मिलेगा।', 'Agar reason value hai, toh bataiye, ki is price mein, customer ko kya milega.', .7),
 N3('e5', 'और अगर reason comparison है, तो दोनों products को, साथ में compare कीजिए। और जो सच है, वही बताइए।', 'Aur agar reason comparison hai, toh dono products ko, saath mein compare kijiye. Aur jo sach hai, wahi bataiye.', .7),
 N3('g1', 'अगले दिन, अर्जुन store में आए।', 'Agle din, Arjun store mein aaye.', 1.5),
 AR('x1', 'यह तो, बहुत expensive है।', 'Yeh toh, bahut expensive hai.', .6),
 R2('r5', 'Sir, क्या मैं जान सकती हूँ, क्यों?', 'Sir, kya main jaan sakti hoon, kyun?', .5),
 AR('x2', 'Online, ऐसा ही flask, सात सौ निन्यानवे रुपये का है।', 'Online, aisa hi flask, 799 rupaye ka hai.', .5),
 R2('r6', 'जी sir, वहाँ price कम है। पर वो flask, five hundred ml का है। और यह, one litre का। आपके लिए, कौनसा सही रहेगा?', 'Ji sir, wahan price kam hai. Par woh flask, 500 ml ka hai. Aur yeh, 1 litre ka. Aapke liye, kaunsa sahi rahega?', .6),
 N3('g2', 'इस बार, customer को, अपने question का, honest answer मिला।', 'Is baar, customer ko, apne question ka, honest answer mila.', .9),
 N4('h1', 'आज, अपने colleague के साथ, practice कीजिए। Colleague customer बनेंगे, और कहेंगे, यह expensive है। आप पहले reason पूछिए। फिर budget, value, और comparison, तीनों पर, honest answer दीजिए।', 'Aaj, apne colleague ke saath, practice kijiye. Colleague customer banenge, aur kahenge, yeh expensive hai. Aap pehle reason poochhiye. Phir budget, value, aur comparison, teeno par, honest answer dijiye.', 1.5),
 N4('i1', 'और स्नेहा का reason? वो ऋतु को, कभी पता नहीं चला।', 'Aur Sneha ka reason? Woh Ritu ko, kabhi pata nahi chala.', 2.0),
 N4('i2', 'उसी रात, hospital जाने से पहले, स्नेहा को अपने bag में, यही flask मिला।', 'Usi raat, hospital jaane se pehle, Sneha ko apne bag mein, yahi flask mila.', 1.1),
 S2('s3', 'वीर, यह तो, बहुत expensive है।', 'Veer, yeh toh, bahut expensive hai.', 1.8),
 B2('v6', 'दीदी, मेरी cycle ख़रीदते time, आपने price नहीं देखा था।', 'Didi, meri cycle khareedte time, aapne price nahi dekha tha.', 1.0),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "ritu": "u85ZUJcrmMUUrog2JcvZ", "sneha": "xccfcojYYGnqTTxwZEDU", "veer": "bA58y3FqVI6b6gTNh0oT", "arjun": "hC0z6DOwpu8grDLQlXgI"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=Z, b1=W_, b2=C, c1=C, s1=C, r1=W_, s2=C, c2=C, d1=W_, v1=C, d2=C, v2=C, v3=C, d3=Z, r2=W_, v4=C, r3=W_, v5=W_, e1=C, e2=F_, r4=W_, e3=F_, e4=F_, e5=F_, g1=C, x1=C, r5=W_, x2=C, r6=W_, g2=W_, h1=F_, i1=Z, i2=C, s3=W_, v6=W_)
record(SLUG, lines, VO, TAG)
RI = lambda *m, **k: who_('ritu', *m, **k); SN = lambda *m, **k: who_('sneha', *m, **k); SH = lambda *m, **k: who_('snehan', *m, **k); VE = lambda *m, **k: who_('veer', *m, **k); VH = lambda *m, **k: who_('veerh', *m, **k); AJ = lambda *m, **k: who_('arjun', *m, **k); MO = lambda *m, **k: who_('mohan', *m, **k)
hand = lambda at, w, pad=0: thing('put', 1100, -60, [A(at, w, pad, x=0, y=0, dur=1.0)], d=.6)
SHOTS = [
 # a full money bank, and still "expensive"
 shot({'at': 'a1'}, 'gulc', (1.70, 1.80), '0% 88%', [st('open', far('a1'))]),
 shot(A('a1', 'पूरा', -.20), 'veep', (1, 1.05), '50% 79%', [st('open', far('a1')), VE((far('a1'), 'calm'), (A('a2', 'expensive', -.1), 'worry'))]),
 shot(A('a3', pad=-.35), 'ritu', (1, 1.05), '50% 42%', [RI((far('a3'), 'warm'), (A('a3', 'ग़लत', .0), 'worry'))]),
 # her habit, and why it is a kind one
 shot(A('b1', pad=-.70), 'ritu', (1.04, 1.09), '50% 42%', [RI((far('b1'), 'warm'), (A('b1', 'embarrassment', -.1), 'worry'))], fade=True),
 shot(A('b2', pad=-.35), 'saleG', (1, 1.04), '50% 45%', [RI((far('b2'), 'warm')), MO((far('b2'), 'warm'))]),
 shot(A('b2', 'तुरंत', -.30), 'offr', (1.25, 1.32), '75% 35%', [hand('b2', 'तुरंत', .05)]),
 shot(A('b2', 'दिखा', -.15), 'saleG', (1.08, 1.12), '60% 45%', [RI((far('b2'), 'smile')), MO((far('b2'), 'smile'))]),
 # the morning
 shot(A('c1', pad=-.55), 'flsk', (1, 1.05), '40% 50%', [], [chip(A('c1', pad=-.35), 'Usi din, subah')], fade=True),
 shot(A('c1', 'यह', -.25), 'saleS', (1, 1.04), '50% 45%', [RI((far('c1'), 'warm')), SN((far('c1'), 'warm'))]),
 shot(A('s1', pad=-.30), 'snec', (1, 1.06), '50% 42%', [SN((far('s1'), 'warm'), (A('s1', 'पर', -.05), 'calm'))]),
 shot(A('r1', pad=-.30), 'ritu', (1, 1.03), '50% 42%', [RI((far('r1'), 'warm'))]),
 shot(A('r1', 'bottle', -.10), 'flsk', (1.50, 1.60), '95% 50%'),
 shot(A('s2', pad=-.40), 'snec', (1.05, 1.08), '50% 42%', [SN((far('s2'), 'calm'), (A('s2', 'thank', -.1), 'warm'))]),
 shot(A('c2', pad=-.45), 'saleS', (1.06, 1.10), '15% 40%', [RI((far('c2'), 'calm')), SN((far('c2'), 'calm'))]),
 shot(A('c2', 'शायद', -.25), 'ritu', (1.04, 1.10), '50% 42%', [RI((far('c2'), 'worry'))]),
 # the evening
 shot(A('d1', pad=-.95), 'gulc', (1.10, 1.18), '6% 85%', [], [chip(A('d1', pad=-.6), 'Usi shaam')], fade=True),
 shot(A('d1', 'और', -.30), 'veep', (1, 1.06), '50% 79%', [VE((far('d1'), 'calm'), (A('d1', 'वीर', -.1), 'warm'))]),
 shot(A('v1', pad=-.35), 'veec', (1, 1.05), '50% 42%', [VE((far('v1'), 'warm'))]),
 shot(A('v1', 'पर', -.25), 'veep', (1.14, 1.20), '50% 79%', [VE((far('v1'), 'worry'))]),
 shot(A('d2', pad=-.40), 'gulc', (1.02, 1.06), '50% 30%', [hand('d2', 'steel', -.15)]),
 shot(A('v2', pad=-.45), 'veec', (1.04, 1.07), '50% 42%', [VE((far('v2'), 'calm'))]),
 shot(A('v2', 'पैसे', -.20), 'gulc', (1.10, 1.17), '18% 92%', [st('open', far('v2'))]),
 # the question. No music from here
 shot(A('v3', pad=-.35), 'samw', (1, 1.04), '50% 50%'),
 shot(A('v3', 'फिर', -.30), 'veec', (1.05, 1.13), '50% 42%', [VE((far('v3'), 'calm'), (A('v3', 'क्यों', -.1), 'worry'))]),
 shot(A('v3', E, .85), 'ritu', (1.08, 1.14), '50% 42%', [RI((far('v3'), 'warm'), (A('v3', E, 1.25), 'calm'))]),
 shot(A('d3', 'दोनों', -.30), 'samw', (1.05, 1.13), '50% 45%'),
 # one wall, two walls
 shot(A('r2', pad=-.45), 'ritu', (1.02, 1.05), '50% 42%', [RI((far('r2'), 'warm'))]),
 shot(A('r2', 'bottle', -.25), 'samw', (1.02, 1.06), '40% 60%', [st('c1', A('r2', 'एक', -.10)), st('c2', A('r2', 'दो', -.10))]),
 shot(A('r2', 'इसलिए', -.05), 'veec', (1.06, 1.09), '50% 42%', [VE((far('r2'), 'calm'), (A('r2', 'इसमें', -.05), 'warm'))]),
 shot(A('r2', 'चाय', .30), 'samw', (1.00, 1.06), '70% 40%', [st('hot', far('r2'))], [chip(A('r2', 'कई', .05), 'Kai ghanton tak garam')]),
 shot(A('v4', pad=-.30), 'veec', (1, 1.05), '50% 42%', [VE((far('v4'), 'warm'))]),
 shot(A('v4', 'रात', -.25), 'veep', (1.14, 1.20), '50% 79%', [VE((far('v4'), 'warm'), (A('v4', 'गरम', .0), 'smile'))]),
 shot(A('r3', pad=-.25), 'ritu', (1.05, 1.08), '50% 42%', [RI((far('r3'), 'warm'))]),
 shot(A('v5', pad=-.45), 'veec', (1.04, 1.12), '50% 42%', [VE((far('v5'), 'warm'), (A('v5', 'नहीं', -.05), 'smile'))]),
 # the method
 shot(A('e1', pad=-.75), 'veep', (1, 1.04), '50% 79%', [st('open', far('e1')), VE((far('e1'), 'smile'))], fade=True),
 shot(A('e1', 'पर', -.25), 'snec', (1, 1.05), '50% 42%', [SN((far('e1'), 'calm'))]),
 shot(A('e2', pad=-.35), 'offr', (1.25, 1.32), '75% 35%', [thing('put', 0, 0, [A('e2', 'पहले', -.35, x=1100, y=-60, dur=1.1)], d=.6)]),
 shot(A('r4', pad=-.35), 'ritu', (1, 1.06), '50% 42%', [RI((far('r4'), 'warm'))]),
 shot(A('e3', pad=-.55), 'cards', (1.06, 1.08), '44% 0%', [st('k1', A('e3', 'budget', -.10))]),
 shot(A('e3', 'उसी', -.25), 'flsk', (1.46, 1.56), '95% 50%'),
 shot(A('e4', pad=-.35), 'cards', (1.06, 1.08), '50% 0%', [st('k2', A('e4', 'value', -.10))]),
 shot(A('e4', 'बताइए', -.25), 'samw', (1.00, 1.06), '70% 40%', [st('hot', far('e4'))]),
 shot(A('e5', pad=-.35), 'cards', (1.06, 1.08), '56% 0%', [st('k3', A('e5', 'comparison', -.10))]),
 shot(A('e5', 'दोनों', -.30), 'samw', (1, 1.05), '50% 50%'),
 shot(A('e5', 'और', -.25, n=2), 'ritu', (1.03, 1.07), '50% 42%', [RI((far('e5'), 'calm'), (A('e5', 'सच', .0), 'warm'))]),
 # the next day
 shot(A('g1', pad=-.65), 'arjc', (1, 1.05), '50% 42%', [AJ((far('g1'), 'warm'), (A('x1', pad=-.1), 'calm'))], [chip(A('g1', pad=-.4), 'Agle din', A('g1', E, .3))], fade=True),
 shot(A('r5', pad=-.30), 'ritu', (1, 1.04), '50% 42%', [RI((far('r5'), 'warm'))]),
 shot(A('x2', pad=-.25), 'arjc', (1.04, 1.07), '50% 42%', [AJ((far('x2'), 'calm'))]),
 shot(A('x2', 'ऐसा', .20), 'cmp', (1.00, 1.06), '70% 40%'),
 shot(A('r6', pad=-.35), 'ritu', (1.03, 1.06), '50% 42%', [RI((far('r6'), 'warm'))]),
 shot(A('r6', 'पर', -.25), 'cmp', (1.02, 1.07), '50% 30%', [st('ml', A('r6', 'five', -.10))]),
 shot(A('r6', 'आपके', -.30), 'ritu', (1, 1.05), '50% 42%', [RI((far('r6'), 'warm'))]),
 shot(A('g2', pad=-.45), 'arjc', (1, 1.05), '50% 42%', [AJ((far('g2'), 'calm'), (A('g2', 'honest', -.1), 'warm'))]),
 # the practice
 shot(A('h1', pad=-.70), 'plan', (1, 1.03), '50% 48%', fade=True),
 shot(A('h1', 'और', -.25), 'flsk', (1.40, 1.50), '15% 50%'),
 shot(A('h1', 'आप', -.30), 'plan', (1.02, 1.05), '50% 48%', [st('p1', A('h1', 'reason', -.10), A('h1', 'budget', -.10)), st('p2', A('h1', 'budget', -.10), A('h1', 'value', -.10)), st('p3', A('h1', 'value', -.10), A('h1', 'comparison', -.10)), st('p4', A('h1', 'comparison', -.10))]),
 # the reason Ritu never hears
 shot(A('i1', pad=-.85), 'snec', (1.02, 1.08), '50% 42%', [SN((far('i1'), 'calm'))], fade=True),
 shot(A('i1', 'वो', -.25), 'ritu', (1.02, 1.07), '50% 42%', [RI((far('i1'), 'calm'), (A('i1', 'कभी', .0), 'worry'))]),
 shot(A('i2', pad=-.60), 'sneh', (1, 1.03), '50% 42%', [SH((far('i2'), 'calm'))], [chip(A('i2', pad=-.35), 'Usi raat', A('i2', 'स्नेहा', -.3))], fade=True),
 shot(A('i2', 'स्नेहा', -.25), 'bagf', (1, 1.10), '42% 30%'),
 shot(A('s3', pad=-.40), 'sneh', (1.03, 1.07), '50% 42%', [SH((far('s3'), 'sad'))]),
 shot(A('v6', pad=-.45), 'veeh', (1, 1.06), '45% 42%', [VH((far('v6'), 'warm'))]),
 shot(A('v6', E, .30), 'sneh', (1.07, 1.11), '50% 42%', [SH((far('v6'), 'sad'), (A('v6', E, .95), 'warm'))]),
 shot(A('v6', E, 1.95), 'hosp', (1, 1.05), '50% 86%', [SH((far('v6'), 'warm'), (A('v6', E, 3.2), 'smile'))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "It's Too Expensive", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.6, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Sneha": "Kanika", "Veer": "Kavya (a boy)", "Arjun": "Yash M", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
