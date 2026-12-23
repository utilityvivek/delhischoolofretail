#!/usr/bin/env python3
# Selling Without Pressure, lesson 6: "Helping Customers Who Are Comparing"
# All his childhood Nikhil was compared with "Sharma ji ka beta". So a lower online price hurts him like a school report, and he talks badly about other stores.
# The customer's daughter works in the store opposite. She had sent her mother to him, for a true reason he never mentions.
# python3 lessons/swp6.py [order]
from lessonkit import *
SLUG = 'customers-who-compare'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2 = V('nikhil', 'Nikhil', 'nikhil'), V('nikhil', 'Nikhil', 'nikhil2')
S1 = V('sunita', 'Sunita ji', 'sunita')
X1 = V('sharmaji', 'Sharma ji', 'sharmaji')
Y1, Y2 = V('sbeta', 'Customer', 'sbeta'), V('sbeta', 'Customer', 'sbeta2')
lines = [
 N1('a1', 'बचपन से, निखिल को, एक ही person से compare किया गया।', 'Bachpan se, Nikhil ko, ek hi person se compare kiya gaya.', .9),
 N1('a2', 'शर्मा जी के बेटे से।', 'Sharma ji ke bete se.', .75),
 N1('a3', 'Exam हो, या cricket match, घर पर, एक ही बात होती थी। शर्मा जी का बेटा, फिर से first आया है।', 'Exam ho, ya cricket match, ghar par, ek hi baat hoti thi. Sharma ji ka beta, phir se first aaya hai.', .7),
 N1('b1', 'आज निखिल, electronics store में काम करता है। पर जब भी कोई customer कहता है, online price कम है, निखिल को, वही feeling आती है।', 'Aaj Nikhil, electronics store mein kaam karta hai. Par jab bhi koi customer kehta hai, online price kam hai, Nikhil ko, wahi feeling aati hai.', 1.5),
 N1('b2', 'जैसे किसी ने, फिर से कह दिया हो, कि वो कम है।', 'Jaise kisi ne, phir se keh diya ho, ki woh kam hai.', .45),
 N1('b3', 'फिर वो, अपने store को defend करने के लिए, दूसरे stores को, ग़लत बताने लगता है।', 'Phir woh, apne store ko defend karne ke liye, doosre stores ko, galat bataane lagta hai.', .7),
 N1('c1', 'उस दिन, सुनीता जी को, यह speaker पसंद आया।', 'Us din, Sunita ji ko, yeh speaker pasand aaya.', 1.4),
 S1('s1', 'Beta, यही speaker, online, पाँच सौ रुपये कम में मिल रहा है।', 'Beta, yahi speaker, online, 500 rupaye kam mein mil raha hai.', .6),
 K1('k1', 'Ma\'am, online पर, अक्सर duplicate product मिलता है।', 'Ma\'am, online par, aksar duplicate product milta hai.', .5),
 S1('s2', 'सामने वाले store में भी, price कम है।', 'Saamne wale store mein bhi, price kam hai.', .6),
 K1('k2', 'Ma\'am, वहाँ के staff को, products की knowledge ही नहीं है।', 'Ma\'am, wahan ke staff ko, products ki knowledge hi nahi hai.', .45),
 S1('s3', 'मेरी बेटी, उसी store में काम करती है।', 'Meri beti, usi store mein kaam karti hai.', 1.4),
 S1('s4', 'और उसी ने मुझे, यहाँ भेजा है।', 'Aur usi ne mujhe, yahan bheja hai.', 3.5),
 K1('k3', 'उन्होंने, आपको यहाँ क्यों भेजा?', 'Unhone, aapko yahan kyun bheja?', 1.9),
 S1('s5', 'उसने कहा, हमारे पास, demo speaker नहीं है। आप वहाँ, sound सुनकर, decide कीजिए।', 'Usne kaha, hamare paas, demo speaker nahi hai. Aap wahan, sound sunkar, decide kijiye.', .6),
 N2('d1', 'जो reason, निखिल को बताना चाहिए था, वो reason, दूसरे store ने बता दिया।', 'Jo reason, Nikhil ko bataana chahiye tha, woh reason, doosre store ne bata diya.', 1.3),
 K1('k4', 'Sorry, ma\'am. मुझे, ऐसा नहीं कहना चाहिए था।', 'Sorry, ma\'am. Mujhe, aisa nahi kehna chahiye tha.', 1.1),
 N3('e1', 'याद रखिए। Customer, price को compare करता है। आपको नहीं।', 'Yaad rakhiye. Customer, price ko compare karta hai. Aapko nahi.', 5.2),
 N3('e2', 'इसलिए, दूसरे store को, ग़लत मत बताइए। अगर वहाँ price कम है, तो सच बोलिए।', 'Isliye, doosre store ko, galat mat bataiye. Agar wahan price kam hai, toh sach boliye.', .8),
 N3('e3', 'फिर बताइए, कि customer को यहाँ, ऐसा क्या मिलेगा, जो वहाँ नहीं मिलेगा।', 'Phir bataiye, ki customer ko yahan, aisa kya milega, jo wahan nahi milega.', .7),
 N3('f1', 'निखिल ने, अपने store से ख़रीदने के, तीन true reasons लिखे।', 'Nikhil ne, apne store se khareedne ke, 3 true reasons likhe.', 1.3),
 N3('f2', 'पहला, customer यहाँ, product को try कर सकते हैं।', 'Pehla, customer yahan, product ko try kar sakte hain.', .7),
 N3('f3', 'दूसरा, product को, आज ही घर ले जा सकते हैं।', 'Doosra, product ko, aaj hi ghar le jaa sakte hain.', .8),
 N3('f4', 'और तीसरा reason, निखिल ने, अपने regular customer से पूछा।', 'Aur teesra reason, Nikhil ne, apne regular customer se poocha.', .9),
 K2('k5', 'शर्मा जी, आप हमेशा, यहाँ क्यों आते हैं?', 'Sharma ji, aap hamesha, yahan kyun aate hain?', .6),
 X1('x1', 'Beta, online price, कम हो सकता है। पर यहाँ, कोई मेरी बात सुनता है।', 'Beta, online price, kam ho sakta hai. Par yahan, koi meri baat sunta hai.', .8),
 N4('g1', 'अगले हफ़्ते, store में, एक नए customer आए।', 'Agle hafte, store mein, ek naye customer aaye.', 3.8),
 Y1('y1', 'यही speaker, online, पाँच सौ रुपये कम में मिल रहा है।', 'Yahi speaker, online, 500 rupaye kam mein mil raha hai.', .6),
 K2('k6', 'आप सही कह रहे हैं, sir. Online price कम है। पर यहाँ आप, sound सुनकर देखिए। Speaker, आज ही घर ले जाइए। और कोई problem हो, तो मैं, आपकी help करूँगा।', 'Aap sahi keh rahe hain, sir. Online price kam hai. Par yahan aap, sound sunkar dekhiye. Speaker, aaj hi ghar le jaiye. Aur koi problem ho, toh main, aapki help karunga.', .6),
 K2('k7', 'आप compare कीजिए। जो option सही लगे, वही choose कीजिए।', 'Aap compare kijiye. Jo option sahi lage, wahi choose kijiye.', .7),
 N4('h1', 'आज, अपने store से ख़रीदने के, तीन true reasons लिखिए। फिर, अपने supervisor से पूछिए, क्या यह तीनों reasons, हमारे store में, सच हैं?', 'Aaj, apne store se khareedne ke, 3 true reasons likhiye. Phir, apne supervisor se poochhiye, kya yeh teeno reasons, hamare store mein, sach hain?', 1.9),
 Y2('y2', 'तो आप हैं, निखिल।', 'Toh aap hain, Nikhil.', 2.1),
 K2('k8', 'जी sir. आप, मुझे जानते हैं?', 'Ji sir. Aap, mujhe jaante hain?', .6),
 Y2('y3', 'मैं, शर्मा जी का बेटा हूँ।', 'Main, Sharma ji ka beta hoon.', .8),
 Y2('y4', 'पापा मुझे, रोज़, आपसे compare करते हैं।', 'Papa mujhe, roz, aapse compare karte hain.', 2.7),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "nikhil": "sd5bV3QomAJtiGe812sZ", "sunita": "JSZ6mrlwqYAjKBo9OVaS", "sharmaji": "PboFIQ6kckfADmG3UQYF", "sbeta": "H9oourY5nVeVuzarh4D5"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=C, b1=C, b2=Z, b3=C, c1=W_, s1=C, k1=F_, s2=C, k2=F_, s3=C, s4=C, k3=C, s5=W_, d1=Z, k4=Z, e1=F_, e2=F_, e3=F_, f1=W_, f2=F_, f3=F_, f4=C, k5=W_, x1=W_, g1=C, y1=C, k6=W_, k7=W_, h1=F_, y2=W_, k8=C, y3=C, y4=W_)
record(SLUG, lines, VO, TAG)
NK = lambda *m, **k: who_('nikhilstaff', *m, **k); SU = lambda *m, **k: who_('sunita', *m, **k); SJ = lambda *m, **k: who_('sharmaji', *m, **k); SB = lambda *m, **k: who_('sbeta', *m, **k); KI = lambda *m, **k: who_('kiran', *m, **k); CH = lambda *m, **k: who_('chota', *m, **k)
BEAT = 60 / 92   # the song of the speaker: its rings light up on every beat
# the pen: its point on the picture, and for every row where the lime begins, where it ends, where the letters stand (1920 px)
TIP = (444, 315); ROW = {1: (490, 1590, 380), 2: (478, 1622, 598), 3: (470, 1657, 828)}; WHOLE = (187, 1753)
def pen_at(row, x=None): return (ROW[row][0] if x is None else x) - TIP[0], ROW[row][2] - TIP[1]
def pen_writes(n, row, at, dur=1.1): a, b, y = ROW[row]; f = lambda v: round((v - WHOLE[0]) / (WHOLE[1] - WHOLE[0]), 4); return st(n, at, wipe=dur, **{'from': f(a), 'to': f(b)}), {**at, 'x': b - TIP[0], 'y': y - TIP[1], 'dur': dur, 'spring': True}
def pen(row, keys, x=None): p = pen_at(row, x); return thing('pen', p[0], p[1], keys, d=.6)
W1, W2, W3 = pen_writes('n1', 1, A('f2', 'पहला', .0), 1.15), pen_writes('n2', 2, A('f3', 'दूसरा', .0), 1.0), pen_writes('n3', 3, A('x1', E, 1.60), 1.0)
def rings(at, w, pad, n, off=0, BEAT=BEAT): return [st('on', A(at, w, pad))] + [st('on2', A(at, w, round(pad + off + BEAT * i, 3)), A(at, w, round(pad + off + BEAT * i + .20, 3))) for i in range(n)]
SHOTS = [
 # the boy who is always second
 shot({'at': 'a1'}, 'chota', (1, 1.07), '40% 60%', [CH((far('a1'), 'calm'), (A('a1', 'compare', -.10), 'sad'))]),
 shot(A('a2', pad=-.35), 'cups', (1.16, 1.24), '49% 100%'),
 shot(A('a3', pad=-.35), 'rcard', (1, 1.03), '50% 50%', [st('r2', A('a3', 'Exam', .50))]),
 shot(A('a3', 'cricket', -.12), 'cups', (1, 1.05), '80% 100%', [st('c1', A('a3', 'cricket', .28))]),
 shot(A('a3', 'घर', -.15), 'chota', (1.30, 1.37), '30% 62%', [CH((far('a3'), 'sad'))]),
 shot(A('a3', 'शर्मा', -.20), 'cups', (1.30, 1.40), '48% 100%', [st('c1', far('a3'))]),
 shot(A('a3', 'first', -.30), 'rcard', (1.04, 1.09), '66% 50%', [st('r2', far('a3')), st('hl', A('a3', 'first', -.05))]),
 # today: the same feeling
 shot(A('b1', pad=-.55), 'nik', (1, 1.05), '50% 42%', [NK((far('b1'), 'warm'), (A('b1', 'पर', -.05), 'calm'))], [chip(A('b1', pad=-.25), 'Aaj', A('b1', 'पर', -.2))], fade=True),
 shot(A('b1', 'कहता', -.25), 'cmps', (1, 1.05), '66% 50%', [st('hl', A('b1', 'कम', -.10))]),
 shot(A('b1', 'निखिल', -.25, n=2), 'rcard', (1.02, 1.06), '66% 50%', [st('r2', far('b1')), st('hl', far('b1'))]),
 shot(A('b2', pad=-.25), 'chota', (1.34, 1.40), '30% 62%', [CH((far('b2'), 'sad'))]),
 shot(A('b2', 'कि', -.10, n=2), 'niks', (1, 1.05), '50% 42%', [NK((far('b2'), 'sad'))]),
 shot(A('b3', pad=-.30), 'nik', (1.04, 1.08), '50% 42%', [NK((far('b3'), 'worry'), (A('b3', 'defend', -.1), 'calm'))]),
 shot(A('b3', 'दूसरे', -.20), 'beti', (1.04, 1.10), '50% 20%'),
 # the customer whose daughter works opposite
 shot(A('c1', pad=-.80), 'saleN', (1, 1.04), '50% 6%', [NK((far('c1'), 'warm')), SU((far('c1'), 'warm'))], fade=True),
 shot(A('c1', 'यह', -.15), 'spk', (1.02, 1.07), '45% 55%'),
 shot(A('s1', pad=-.28), 'sunc', (1, 1.05), '50% 42%', [SU((far('s1'), 'warm'), (A('s1', 'online', -.1), 'calm'))]),
 shot(A('s1', 'पाँच', -.25), 'cmps', (1.05, 1.10), '66% 50%', [st('hl', A('s1', 'पाँच', .0))]),
 shot(A('k1', pad=-.28), 'nik', (1, 1.04), '50% 42%', [NK((far('k1'), 'calm'))]),
 shot(A('s2', pad=-.30), 'sunc', (1.03, 1.07), '50% 42%', [SU((far('s2'), 'calm'))]),
 shot(A('k2', pad=-.25), 'saleN', (1.06, 1.12), '30% 6%', [NK((far('k2'), 'calm')), SU((far('k2'), 'calm'))]),
 # no music from here
 shot(A('k2', E, .35), 'sunc', (1.05, 1.12), '50% 42%', [SU((far('k2'), 'calm'))]),
 shot(A('s3', E, .35), 'nik', (1.05, 1.08), '50% 42%', [NK((far('s3'), 'calm'), (A('s3', E, .55), 'ask'))]),
 shot(A('s3', E, 1.40), 'beti', (1, 1.05), '46% 45%', [KI((far('s3'), 'warm'), (A('s3', E, 2.2), 'smile'), seqs=[G('w', 's3', E, 1.42, None, 1.95)])]),
 shot(A('s4', pad=-.20), 'sunc', (1.08, 1.13), '50% 42%', [SU((far('s4'), 'warm'))]),
 shot(A('s4', E, .55), 'niks', (1.02, 1.08), '50% 42%', [NK((far('s4'), 'worry'), (A('s4', E, 1.3), 'sad'))]),
 shot(A('s5', pad=-.35), 'sunc', (1.02, 1.06), '50% 42%', [SU((far('s5'), 'warm'))]),
 shot(A('s5', 'sound', -.30), 'spk', (1.04, 1.10), '45% 40%', [thing('press', 520, -420, [A('s5', E, -.62, x=0, y=0, dur=.62), A('s5', E, .30, x=560, y=-460, dur=.75)], d=.6)] + rings('s5', E, .10, 3, .55)),
 shot(A('d1', 'निखिल', -.30), 'niks', (1.05, 1.10), '50% 42%', [NK((far('d1'), 'sad'))]),
 shot(A('d1', 'दूसरे', -.45), 'beti', (1.08, 1.12), '46% 45%', [KI((far('d1'), 'smile'))]),
 shot(A('d1', E, .45), 'niks', (1.02, 1.06), '50% 42%', [NK((far('d1'), 'sad'))]),
 shot(A('k4', E, .35), 'sunc', (1.02, 1.06), '50% 42%', [SU((far('k4'), 'calm'), (A('k4', E, .75), 'warm'))]),
 shot(A('k4', E, 1.90), 'spk', (1.08, 1.13), '45% 55%', rings('k4', E, 1.0, 5, .197)),
 shot(A('k4', E, 3.05), 'saleN', (1, 1.03), '50% 6%', [NK((far('k4'), 'warm')), SU((far('k4'), 'smile'))]),
 # the method
 shot(A('e1', pad=-.45), 'cmps', (1, 1.05), '55% 50%', [st('hl', A('e1', 'price', -.05))], fade=True),
 shot(A('e1', 'आपको', -.30), 'nik', (1.03, 1.08), '50% 42%', [NK((far('e1'), 'calm'), (A('e1', 'नहीं', .0), 'warm'))], [chip(A('e1', 'आपको', -.05), 'Aapko nahi')]),
 shot(A('e2', pad=-.35), 'say2', (1.06, 1.10), '30% 50%', [st('no', A('e2', 'मत', -.10), A('e2', 'अगर', -.15)), st('b', A('e2', 'अगर', -.15)), st('yes', A('e2', 'सच', -.08))]),
 shot(A('e3', pad=-.35), 'cmps', (1.10, 1.17), '40% 55%', [st('plus', A('e3', 'ऐसा', -.05))]),
 shot(A('f1', pad=-.65), 'notb', (1.13, 1.16), '0% 0%', [thing('pen', 1500, 420, [A('f1', 'अपने', -.5, x=900, y=130, dur=.9), A('f1', 'reasons', -.1, x=870, y=80, dur=.6)], d=.6)], [chip(A('f1', pad=-.35), 'Usi raat', A('f1', 'अपने', .0))], fade=True),
 shot(A('f2', pad=-.40), 'notb', (1.13, 1.16), '0% 0%', [W1[0], pen(1, [W1[1]])]),
 shot(A('f2', 'try', -.45), 'spk', (1.02, 1.08), '45% 55%', rings('f2', 'try', -.45, 3, .15, 60 / 98)),
 shot(A('f3', pad=-.35), 'notb', (1.13, 1.16), '0% 0%', [st('n1', far('f3')), W2[0], pen(2, [W2[1]])]),
 shot(A('f3', 'आज', -.35), 'bago', (1, 1.05), '60% 50%', [st('in', A('f3', 'ले', -.10))]),
 shot(A('f4', pad=-.35), 'notb', (1.13, 1.16), '0% 0%', [st('n2', far('f4'), A('f4', 'तीसरा', .0)), st('nq', A('f4', 'तीसरा', .0)), pen(2, [A('f4', 'तीसरा', -.05, x=pen_at(3, 1180)[0], y=pen_at(3)[1], dur=.7)], 1500)]),
 shot(A('f4', 'अपने', -.20), 'sharma', (1, 1.04), '50% 42%', [SJ((far('f4'), 'calm'), (A('f4', 'पूछा', .0), 'warm'))]),
 shot(A('k5', pad=-.25), 'nik', (1, 1.05), '50% 42%', [NK((far('k5'), 'warm'))]),
 shot(A('x1', pad=-.35), 'sharma', (1.03, 1.12), '50% 42%', [SJ((far('x1'), 'warm'), (A('x1', 'पर', -.1), 'calm'), (A('x1', 'सुनता', .1), 'warm'))]),
 shot(A('x1', E, .55), 'nik', (1.05, 1.09), '50% 42%', [NK((far('x1'), 'calm'), (A('x1', E, .85), 'warm'))]),
 shot(A('x1', E, 1.45), 'notb', (1.13, 1.16), '0% 0%', [st('nq', far('x1')), W3[0], pen(3, [W3[1]])]),
 # a week later: a customer who compares
 shot(A('g1', pad=-.40), 'trio', (1.10, 1.15), '22% 45%', [SB((far('g1'), 'calm'))], [chip(A('g1', pad=-.15), 'Agle hafte', A('g1', E, .1))], fade=True),
 shot(A('y1', pad=-.28), 'sonc', (1, 1.04), '50% 42%', [SB((far('y1'), 'calm'))]),
 shot(A('y1', 'पाँच', -.20), 'nik', (1.02, 1.07), '50% 42%', [NK((far('y1'), 'calm'), (A('y1', 'कम', .0), 'worry'), (A('y1', E, .20), 'warm'))]),
 shot(A('k6', 'पर', -.25), 'spk', (1.04, 1.09), '45% 45%', [thing('press', 520, -420, [A('k6', 'पर', -.20, x=0, y=0, dur=.72), A('k6', 'sound', .30, x=560, y=-460, dur=.75)], d=.6)] + rings('k6', 'sound', .0, 3, .25, 60 / 98)),
 shot(A('k6', 'Speaker', -.25), 'bago', (1.02, 1.08), '60% 50%', [st('in', A('k6', 'ले', -.10))], [chip(A('k6', 'आज', -.05), 'Aaj hi')]),
 shot(A('k6', 'और', -.25), 'saleY', (1, 1.06), '40% 42%', [NK((far('k6'), 'warm')), SB((far('k6'), 'calm'), (A('k6', 'help', .0), 'warm'))]),
 shot(A('k7', pad=-.30), 'nik', (1.03, 1.06), '50% 42%', [NK((far('k7'), 'warm'))]),
 shot(A('k7', 'जो', -.25), 'sonc', (1.03, 1.09), '50% 42%', [SB((far('k7'), 'calm'), (A('k7', 'वही', .0), 'warm'))]),
 # the practice
 shot(A('h1', pad=-.70), 'bago', (1.04, 1.09), '60% 55%', [st('in', far('h1'))], fade=True),
 shot(A('h1', 'तीन', -.50), 'plan', (1.06, 1.11), '0% 0%', [st('p1', A('h1', 'तीन', .0), A('h1', 'true', .10)), st('p2', A('h1', 'true', .10), A('h1', 'reasons', .20)), st('p3', A('h1', 'reasons', .20), A('h1', 'सच', -.10)), st('p4', A('h1', 'सच', -.10))]),
 # who he is
 shot(A('y2', pad=-1.40), 'saleY', (1.03, 1.07), '60% 42%', [NK((far('y2'), 'smile')), SB((far('y2'), 'warm'))], fade=True),
 shot(A('y2', pad=-.30), 'sonc', (1.02, 1.06), '50% 42%', [SB((far('y2'), 'warm'))]),
 shot(A('k8', pad=-.30), 'nik', (1, 1.05), '50% 42%', [NK((far('k8'), 'warm'), (A('k8', 'आप', -.1), 'ask'))]),
 shot(A('y3', pad=-.35), 'sonc', (1.04, 1.11), '50% 42%', [SB((far('y3'), 'warm'))]),
 shot(A('y3', E, .30), 'nik', (1.08, 1.13), '50% 42%', [NK((far('y3'), 'ask'))]),
 shot(A('y3', E, 1.35), 'cups', (1.16, 1.24), '49% 100%', [st('c1', far('y3'))], tone='flash'),
 shot(A('y4', pad=-.40), 'trio', (1, 1.05), '50% 45%', [SJ((far('y4'), 'warm'), (A('y4', 'compare', .0), 'smile')), SB((far('y4'), 'warm'))]),
 shot(A('y4', E, .40), 'nik', (1, 1.05), '50% 42%', [NK((far('y4'), 'ask'), (A('y4', E, .80), 'smile'))]),
 shot(A('y4', E, 2.30), 'chota', (1.02, 1.12), '34% 60%', [CH((far('y4'), 'calm'), (A('y4', E, 3.1), 'warm'))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Helping Customers Who Are Comparing", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Sunita ji": "AB", "Sharma ji": "Sanjay", "Customer": "Neeraj", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
