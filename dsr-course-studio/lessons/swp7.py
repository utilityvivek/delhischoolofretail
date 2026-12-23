#!/usr/bin/env python3
# Selling Without Pressure, lesson 7: "Helping Customers Decide: Soft Closing"
# Sneha looks at one engagement ring every morning, Arjun looks at the same ring every evening. Both are afraid of one big question.
# Rohit asks both of them "leni hai, ya nahi?" and both put the ring back. At a coffee counter he learns what a small question can do.
# python3 lessons/swp7.py [order]
from lessonkit import *
SLUG = 'soft-closing'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
R1, R2 = V('rohit', 'Rohit', 'rohit'), V('rohit', 'Rohit', 'rohit2')
J1, J2, J3 = V('arjun', 'Arjun', 'arjun'), V('arjun', 'Arjun', 'arjun2'), V('arjun', 'Arjun', 'arjun3')
S1, S2 = V('sneha', 'Sneha', 'sneha'), V('sneha', 'Sneha', 'sneha2')
P1 = V('barista', 'Coffee counter', 'barista')
lines = [
 N1('a1', 'यह ring, स्नेहा, हर सुबह देखती है।', 'Yeh ring, Sneha, har subah dekhti hai.', .9),
 N1('a2', 'और यही ring, अर्जुन, हर शाम देखता है।', 'Aur yahi ring, Arjun, har shaam dekhta hai.', .7),
 N1('a3', 'दोनों, अच्छे friends हैं। और दोनों, एक दूसरे से, प्यार करते हैं। पर यह बात, अभी तक, किसी ने नहीं कही।', 'Dono, achhe friends hain. Aur dono, ek doosre se, pyaar karte hain. Par yeh baat, abhi tak, kisi ne nahi kahi.', .9),
 N1('a4', 'अर्जुन, स्नेहा से, शादी के लिए पूछना चाहता है। पर उसे डर है, कि answer, no होगा।', 'Arjun, Sneha se, shaadi ke liye poochhna chahta hai. Par use dar hai, ki answer, no hoga.', .8),
 N1('a5', 'और स्नेहा को लगता है, कि अर्जुन, कभी नहीं पूछेगा। क्योंकि स्नेहा की family में, उसका छोटा भाई, वीर भी है।', 'Aur Sneha ko lagta hai, ki Arjun, kabhi nahi poochhega. Kyonki Sneha ki family mein, uska chhota bhai, Veer bhi hai.', .7),
 N1('b1', 'इस jewellery store में, रोहित काम करता है। उसे, direct बात करना पसंद है।', 'Is jewellery store mein, Rohit kaam karta hai. Use, direct baat karna pasand hai.', 1.4),
 N1('b2', 'उसे लगता है, कि direct question से, customer का time बचता है।', 'Use lagta hai, ki direct question se, customer ka time bachta hai.', .5),
 J1('j1', 'रोहित, क्या इस ring का size, बाद में change हो सकता है?', 'Rohit, kya is ring ka size, baad mein change ho sakta hai?', .9),
 R1('r1', 'हो सकता है। पर अर्जुन, आपको यह ring लेनी है, या नहीं?', 'Ho sakta hai. Par Arjun, aapko yeh ring leni hai, ya nahi?', .5),
 J1('j2', 'मैं, सोचकर बताऊँगा।', 'Main, sochkar bataunga.', 1.6),
 N1('c1', 'अगली सुबह, night duty के बाद, स्नेहा आई।', 'Agli subah, night duty ke baad, Sneha aayi.', 2.2),
 S1('s1', 'देखिए, यह ring, बिल्कुल मेरे size की है।', 'Dekhiye, yeh ring, bilkul mere size ki hai.', .6),
 R1('r2', 'तो ma\'am, आपको यह ring लेनी है, या नहीं?', 'Toh ma\'am, aapko yeh ring leni hai, ya nahi?', .5),
 S1('s2', 'नहीं।', 'Nahi.', 1.3),
 S1('s3', 'Engagement ring, कोई ख़ुद के लिए, नहीं ख़रीदता।', 'Engagement ring, koi khud ke liye, nahi khareedta.', 1.0),
 N2('d1', 'उसी दिन, lunch break में, रोहित, coffee counter पर, सिर्फ़ menu देख रहा था।', 'Usi din, lunch break mein, Rohit, coffee counter par, sirf menu dekh raha tha.', 2.9),
 P1('p1', 'Sir, coffee, hot, या cold?', 'Sir, coffee, hot, ya cold?', .5, off=True),
 R2('r3', 'Cold.', 'Cold.', .45),
 P1('p2', 'Regular cup, या large?', 'Regular cup, ya large?', .35, off=True),
 R2('r4', 'Regular.', 'Regular.', .4),
 N2('d2', 'किसी ने, रोहित से, यह नहीं पूछा, कि coffee लेनी है, या नहीं। फिर भी, coffee, उसके हाथ में थी।', 'Kisi ne, Rohit se, yeh nahi poocha, ki coffee leni hai, ya nahi. Phir bhi, coffee, uske haath mein thi.', 1.0),
 N3('e1', 'याद रखिए। Product लेना है, या नहीं? यह, एक बड़ा question है। इससे customer को, pressure feel होता है।', 'Yaad rakhiye. Product lena hai, ya nahi? Yeh, ek bada question hai. Isse customer ko, pressure feel hota hai.', 1.5),
 N3('e2', 'इसलिए, पहले, buying signals देखिए। Customer, वही product, बार-बार देखते हैं।', 'Isliye, pehle, buying signals dekhiye. Customer, wahi product, baar-baar dekhte hain.', .8),
 N3('e3', 'Size, delivery, या exchange के बारे में, पूछते हैं।', 'Size, delivery, ya exchange ke baare mein, poochhte hain.', .6),
 N3('e4', 'या ऐसे बात करते हैं, जैसे वो product, उनका ही है।', 'Ya aise baat karte hain, jaise woh product, unka hi hai.', .6),
 N3('e5', 'Signal दिखे, तो एक छोटा question पूछिए। कौन सा colour? कौन सा size? कौन सी delivery date? इसे कहते हैं, soft close.', 'Signal dikhe, toh ek chhota question poochhiye. Kaun sa colour? Kaun sa size? Kaun si delivery date? Ise kehte hain, soft close.', .9),
 N3('e6', 'और अगर customer को, सोचने का time चाहिए, तो उन्हें, time दीजिए।', 'Aur agar customer ko, sochne ka time chahiye, toh unhe, time dijiye.', .8),
 N4('g1', 'उसी शाम, अर्जुन फिर आया। और उसने, वही ring, फिर से देखी।', 'Usi shaam, Arjun phir aaya. Aur usne, wahi ring, phir se dekhi.', 1.5),
 R2('r5', 'अर्जुन, इस ring के लिए, red box अच्छा लगेगा, या blue?', 'Arjun, is ring ke liye, red box achha lagega, ya blue?', 1.1),
 J2('j3', 'Blue. स्नेहा को, blue colour पसंद है।', 'Blue. Sneha ko, blue colour pasand hai.', .9),
 J2('j4', 'रोहित, मैं, यह ring ले रहा हूँ। पर मुझे, स्नेहा का ring size, नहीं पता।', 'Rohit, main, yeh ring le raha hoon. Par mujhe, Sneha ka ring size, nahi pata.', 2.9),
 R2('r6', 'यही size, सही रहेगा।', 'Yahi size, sahi rahega.', 1.5),
 N4('h1', 'आज, अपने एक customer के साथ, soft close use कीजिए। Product लेना है, या नहीं, यह मत पूछिए। एक छोटा question पूछिए।', 'Aaj, apne ek customer ke saath, soft close use kijiye. Product lena hai, ya nahi, yeh mat poochhiye. Ek chhota question poochhiye.', 2.0),
 N4('i1', 'अगली सुबह, अर्जुन के पास, ring थी। और, एक बड़ा question.', 'Agli subah, Arjun ke paas, ring thi. Aur, ek bada question.', 1.8),
 J3('j5', 'स्नेहा... क्या आप...', 'Sneha... kya aap...', 1.4),
 J3('j6', 'हमारा घर, आपके hospital के पास होना चाहिए, या वीर के school के पास?', 'Hamara ghar, aapke hospital ke paas hona chahiye, ya Veer ke school ke paas?', 2.4),
 S2('s4', 'वीर के school के पास।', 'Veer ke school ke paas.', 2.8),
 S2('s5', 'अब यह ring, आप पहनाएँगे, या मैं, ख़ुद पहन लूँ?', 'Ab yeh ring, aap pehnaayenge, ya main, khud pehen loon?', 2.8),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "rohit": "e7ZLhtmSbbkWc2nP51X6", "arjun": "hC0z6DOwpu8grDLQlXgI", "sneha": "xccfcojYYGnqTTxwZEDU", "barista": "ZI6I4a3UGgs1DXxqWjBV"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=W_, a4=C, a5=C, b1=W_, b2=C, j1=C, r1=F_, j2=C, c1=C, s1=W_, r2=F_, s2=C, s3=C, d1=W_, p1=W_, r3=C, p2=W_, r4=C, d2=W_, e1=F_, e2=F_, e3=F_, e4=F_, e5=F_, e6=W_, g1=C, r5=W_, j3=W_, j4=C, r6=W_, h1=F_, i1=C, j5=C, j6=W_, s4=W_, s5=W_)
record(SLUG, lines, VO, TAG)
RO = lambda *m, **k: who_('rohit', *m, **k); AR = lambda *m, **k: who_('arjun', *m, **k); SN = lambda *m, **k: who_('snehan', *m, **k); VE = lambda *m, **k: who_('veerh', *m, **k)
SHOTS = [
 # one ring, two people
 shot({'at': 'a1'}, 'ringt', (1, 1.05), '33% 40%', [st('mo', far('a1')), st('mh', A('a1', 'ring', .10), A('a1', 'ring', .34))]),
 shot(A('a1', 'स्नेहा', -.15), 'snej', (1, 1.04), '50% 40%', [SN((far('a1'), 'warm'), (A('a1', 'हर', .1), 'smile'))]),
 shot(A('a1', 'देखती', -.30), 'ringS', (1, 1.06), '42% 60%', [st('g', A('a1', 'देखती', .25), A('a1', 'देखती', .50))]),
 shot(A('a2', pad=-.45), 'ringt', (1.05, 1.10), '33% 40%', [st('eh', A('a2', 'ring', .10), A('a2', 'ring', .34))]),
 shot(A('a2', 'अर्जुन', -.15), 'arjc', (1, 1.05), '50% 20%', [AR((far('a2'), 'calm'), (A('a2', 'देखता', -.1), 'warm'))]),
 shot(A('a3', pad=-.55), 'ben2', (1, 1.04), '50% 40%', [AR((far('a3'), 'smile')), SN((far('a3'), 'smile'))], fade=True),
 shot(A('a3', 'दोनों', -.20, n=2), 'benA', (1, 1.05), '50% 42%', [AR((far('a3'), 'warm'))]),
 shot(A('a3', 'प्यार', -.15), 'benS', (1, 1.05), '50% 60%', [SN((far('a3'), 'warm'), (A('a3', 'प्यार', .3), 'smile'))]),
 shot(A('a3', 'पर', -.15), 'ben2', (1.06, 1.11), '50% 40%', [AR((far('a3'), 'calm'), (A('a3', 'किसी', -.1), 'worry')), SN((far('a3'), 'calm'))]),
 # two fears
 shot(A('a4', pad=-.35), 'benA', (1.04, 1.09), '50% 42%', [AR((far('a4'), 'warm'), (A('a4', 'पर', -.05), 'worry'))]),
 shot(A('a4', 'answer', -.25), 'benS', (1.04, 1.08), '50% 60%', [SN((far('a4'), 'calm'))]),
 shot(A('a5', pad=-.40), 'hosp', (1, 1.05), '50% 40%', [SN((far('a5'), 'warm'))]),
 shot(A('a5', 'कभी', -.25), 'sneh', (1, 1.05), '50% 35%', [SN((far('a5'), 'calm'), (A('a5', 'पूछेगा', .0), 'sad'))]),
 shot(A('a5', 'उसका', -.30), 'veeh', (1, 1.05), '45% 40%', [VE((far('a5'), 'warm'), (A('a5', 'वीर', .1), 'smile'))]),
 # Rohit, who likes direct questions
 shot(A('b1', pad=-.70), 'rohc', (1, 1.05), '50% 42%', [RO((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'उसे', -.20), 'saleA', (1, 1.04), '50% 40%', [RO((far('b1'), 'smile')), AR((far('b1'), 'calm'))]),
 shot(A('b2', 'direct', -.20), 'rohc', (1.05, 1.10), '50% 42%', [RO((far('b2'), 'calm'), (A('b2', 'बचता', -.1), 'warm'))]),
 shot(A('j1', pad=-.35), 'arjc', (1, 1.04), '50% 20%', [AR((far('j1'), 'calm'))]),
 shot(A('j1', 'size', -.20), 'ringt', (1.03, 1.08), '33% 40%', [st('eh', A('j1', 'change', .0), A('j1', 'change', .25))]),
 shot(A('r1', pad=-.28), 'rohc', (1, 1.03), '50% 42%', [RO((far('r1'), 'warm'))]),
 shot(A('r1', 'पर', -.18), 'saleA', (1.06, 1.12), '40% 40%', [RO((far('r1'), 'calm')), AR((far('r1'), 'warm'), (A('r1', 'लेनी', .0), 'worry'))]),
 shot(A('r1', E, .12), 'arjc', (1.05, 1.11), '50% 20%', [AR((far('r1'), 'worry'))]),
 shot(A('j2', E, .20), 'ringt', (1, 1.03), '45% 45%', [thing('put', 0, 0, [A('j2', E, .85, x=860, y=-560, dur=.80)], d=.6)]),
 # the next morning: Sneha
 shot(A('c1', pad=-.30), 'ringt', (1.03, 1.05), '45% 45%', [st('mo', far('c1'))], [chip(A('c1', pad=-.1), 'Agli subah', A('c1', 'स्नेहा', -.35))], fade=True),
 shot(A('c1', 'स्नेहा', -.30), 'saleS', (1, 1.03), '50% 40%', [RO((far('c1'), 'warm')), SN((far('c1'), 'warm'))]),
 shot(A('s1', pad=-.30), 'snej', (1, 1.04), '50% 40%', [SN((far('s1'), 'warm'))]),
 shot(A('s1', 'बिल्कुल', -.25), 'ringS', (1.03, 1.09), '42% 60%', [st('g', A('s1', 'size', .0), A('s1', 'size', .28))]),
 shot(A('r2', pad=-.28), 'rohc', (1.02, 1.05), '50% 42%', [RO((far('r2'), 'calm'))]),
 # no music from here
 shot(A('r2', 'लेनी', -.15), 'snej', (1.03, 1.06), '50% 70%', [SN((far('r2'), 'warm'), (A('r2', E, .15), 'calm'))]),
 shot(A('s2', E, .12), 'rohc', (1.05, 1.07), '50% 42%', [RO((far('s2'), 'worry'))]),
 shot(A('s3', pad=-.15), 'snej', (1.05, 1.10), '50% 70%', [SN((far('s3'), 'calm'), (A('s3', 'ख़ुद', .0), 'sad'))]),
 shot(A('s3', E, .70), 'saleS', (1.02, 1.04), '50% 40%', [RO((far('s3'), 'calm')), SN((far('s3'), 'sad'))]),
 shot(A('s3', E, 1.70), 'ringt', (1, 1.03), '33% 40%', [st('mo', far('s3'))]),
 # the coffee counter
 shot(A('d1', pad=-.45), 'cofa', (1, 1.04), '50% 42%', [RO((far('d1'), 'calm'))], [chip(A('d1', pad=-.2), 'Lunch break', A('d1', 'सिर्फ़', -.3))], fade=True),
 shot(A('d1', 'सिर्फ़', -.25), 'cofm', (1, 1.05), '20% 45%'),
 shot(A('p1', pad=-.22), 'cups7', (1, 1.03), '50% 60%', [st('hot', A('p1', 'hot', .0), A('p1', 'cold', .0)), st('cold', A('p1', 'cold', .0))]),
 shot(A('r3', pad=-.20), 'cofa', (1.05, 1.07), '50% 42%', [RO((far('r3'), 'warm'))]),
 shot(A('p2', pad=-.20), 'cups7', (1, 1.03), '50% 60%', [st('sz', far('p2'))]),
 shot(A('r4', pad=-.22), 'cofa', (1.02, 1.04), '50% 42%', [RO((far('r4'), 'warm'))]),
 shot(A('d2', pad=-.25), 'cups7', (1.05, 1.12), '22% 70%', [st('sz', far('d2')), st('reg', far('d2'))]),
 shot(A('d2', 'पूछा', -.20), 'cofa', (1.08, 1.12), '50% 42%', [RO((far('d2'), 'calm'), (A('d2', 'या', .0), 'worry'))]),
 shot(A('d2', 'फिर', -.30), 'cofh', (1, 1.03), '50% 100%', [RO((far('d2'), 'calm'), (A('d2', 'coffee', -.1, n=2), 'ask'), (A('d2', E, .05), 'smile'))]),
 # the method
 shot(A('e1', pad=-.55), 'bigq', (1, 1.05), '50% 50%', [st('big', A('e1', 'Product', -.12))], fade=True),
 shot(A('e1', 'इससे', -.20), 'arjc', (1.03, 1.08), '50% 20%', [AR((far('e1'), 'calm'), (A('e1', 'pressure', -.05), 'worry'))]),
 shot(A('e2', pad=-.40), 'saleA', (1.03, 1.07), '60% 40%', [RO((far('e2'), 'calm')), AR((far('e2'), 'calm'), (A('e2', 'signals', .1), 'warm'))], [term(A('e2', 'buying', -.05), 'Buying signals', 'Customer, yes ke paas hai', A('e2', 'Customer', -.25))]),
 shot(A('e2', 'Customer', -.20), 'ringt', (1, 1.08), '33% 40%', [st('mo', far('e2'), A('e2', 'बार-बार', .05)), st('mo', A('e2', 'देखते', .08))], [chip(A('e2', 'Customer', .0), 'Signal 1', A('e2', E, .1))]),
 shot(A('e3', pad=-.30), 'arjc', (1, 1.05), '50% 20%', [AR((far('e3'), 'warm'))], [chip(A('e3', pad=-.05), 'Signal 2', A('e3', E, .1))]),
 shot(A('e4', pad=-.30), 'ringS', (1.02, 1.07), '42% 60%', [st('g', A('e4', 'बात', .0), A('e4', 'बात', .25))], [chip(A('e4', pad=-.05), 'Signal 3', A('e4', E, .2))]),
 shot(A('e4', 'जैसे', -.15), 'snej', (1.02, 1.07), '50% 70%', [SN((far('e4'), 'warm'), (A('e4', 'उनका', -.1), 'smile'))]),
 shot(A('e5', pad=-.45), 'bigq', (1.03, 1.09), '50% 50%', [st('big', far('e5'), A('e5', 'छोटा', -.10))]),
 shot(A('e5', 'कौन', -.25), 'qcards', (1, 1.04), '50% 50%', [st('k1', A('e5', 'colour', -.15), A('e5', 'size', -.15)), st('k2', A('e5', 'size', -.15), A('e5', 'delivery', -.15)), st('k3', A('e5', 'delivery', -.15))]),
 shot(A('e5', 'इसे', -.25), 'rohc', (1, 1.05), '50% 42%', [RO((far('e5'), 'warm'), (A('e5', 'soft', .0), 'smile'))], [term(A('e5', 'soft', -.05), 'Soft close', 'Ek chhota, easy question', A('e6', pad=-.4))]),
 shot(A('e6', pad=-.38), 'saleS', (1.02, 1.07), '50% 40%', [RO((far('e6'), 'warm')), SN((far('e6'), 'calm'), (A('e6', 'time', .0, n=2), 'warm'))]),
 # the same evening
 shot(A('g1', pad=-.55), 'arjc', (1, 1.04), '50% 20%', [AR((far('g1'), 'calm'))], [chip(A('g1', pad=-.25), 'Usi shaam', A('g1', 'फिर', -.05))], fade=True),
 shot(A('g1', 'फिर', -.05), 'saleA', (1, 1.04), '50% 40%', [RO((far('g1'), 'warm')), AR((far('g1'), 'calm'))]),
 shot(A('g1', 'वही', -.25), 'ringt', (1.02, 1.08), '33% 40%', [st('eh', A('g1', 'ring', .15), A('g1', 'ring', .40))]),
 shot(A('g1', E, .10), 'rohc', (1.02, 1.06), '50% 42%', [RO((far('g1'), 'calm'), (A('g1', E, .55), 'warm'))]),
 shot(A('r5', 'red', -.35), 'boxes', (1, 1.05), '50% 55%', [st('hr', A('r5', 'red', -.05), A('r5', 'blue', -.12)), st('hb', A('r5', 'blue', -.12))]),
 shot(A('j3', pad=-.55), 'arjc', (1, 1.06), '50% 20%', [AR((far('j3'), 'calm'), (A('j3', 'स्नेहा', -.05), 'warm'))]),
 shot(A('j3', E, .12), 'rohc', (1.05, 1.08), '50% 42%', [RO((far('j3'), 'warm'), (A('j3', E, .45), 'worry'))]),
 shot(A('j3', E, .95), 'snej', (1.04, 1.07), '60% 80%', [SN((far('j3'), 'warm'))], tone='flash'),
 shot(A('j3', E, 1.75), 'rohc', (1.08, 1.11), '50% 42%', [RO((far('j3'), 'worry'), (A('j3', E, 1.95), 'smile'))]),
 shot(A('j4', pad=-.40), 'arjc', (1.04, 1.08), '50% 20%', [AR((far('j4'), 'calm'), (A('j4', 'ले', .0), 'warm'))]),
 shot(A('j4', 'पर', -.18), 'saleA', (1.05, 1.10), '65% 40%', [RO((far('j4'), 'warm'), (A('j4', 'size', .0), 'smile')), AR((far('j4'), 'worry'))]),
 shot(A('j4', E, .25), 'ringS', (1.05, 1.08), '42% 60%', [st('g', A('j4', E, .45), A('j4', E, .70))], tone='flash'),
 shot(A('r6', pad=-.45), 'rohc', (1, 1.05), '50% 42%', [RO((far('r6'), 'smile'))]),
 shot(A('r6', E, .12), 'boxes', (1.10, 1.17), '80% 60%', [st('in', far('r6')), st('ing', A('r6', E, .55), A('r6', E, .82))]),
 # the practice
 shot(A('h1', pad=-.55), 'rohc', (1.06, 1.12), '50% 42%', [RO((far('h1'), 'warm'), (A('h1', 'soft', .0), 'smile'))], fade=True),   # not a picture with the ring on its stand: Arjun has just bought it
 shot(A('h1', 'Product', -.30), 'plan', (1.10, 1.14), '0% 0%', [st('p1', A('h1', 'मत', -.10)), st('p2', A('h1', 'छोटा', -.10))]),
 # one big question
 shot(A('i1', pad=-.65), 'benB', (1, 1.05), '60% 50%', (), [chip(A('i1', pad=-.35), 'Agli subah', A('i1', 'और', -.30))], fade=True),
 shot(A('i1', 'और', -.25), 'ben2', (1, 1.03), '50% 40%', [AR((far('i1'), 'calm'), (A('i1', 'question', .0), 'worry')), SN((far('i1'), 'warm'))]),
 shot(A('i1', E, .25), 'benA', (1, 1.05), '50% 42%', [AR((far('i1'), 'worry'))]),
 shot(A('j5', E, .10), 'benS', (1, 1.03), '50% 60%', [SN((far('j5'), 'calm'))]),
 shot(A('j5', E, 1.15), 'benA', (1.05, 1.11), '50% 42%', [AR((far('j5'), 'worry'), (A('j6', pad=-.45), 'calm'), (A('j6', 'hospital', .0), 'warm'))]),
 shot(A('j6', 'वीर', -.15), 'benS', (1.02, 1.09), '50% 60%', [SN((far('j6'), 'calm'), (A('j6', E, .75), 'warm'), (A('s4', E, -.05), 'smile'))]),
 shot(A('s4', E, .30), 'benA', (1.02, 1.05), '50% 42%', [AR((far('s4'), 'worry'), (A('s4', E, .60), 'smile'))]),
 shot(A('s4', E, 1.15), 'benB', (1.04, 1.10), '60% 40%', [st('open', A('s4', E, 1.45)), st('g', A('s4', E, 1.80), A('s4', E, 2.05))]),
 shot(A('s5', pad=-.50), 'benS', (1, 1.06), '50% 60%', [SN((far('s5'), 'smile'))]),
 shot(A('s5', E, .30), 'ben2', (1, 1.05), '50% 40%', [AR((far('s5'), 'warm'), (A('s5', E, .55), 'smile')), SN((far('s5'), 'smile'))]),
 shot(A('s5', E, 2.55), 'ringt', (1, 1.06), '33% 45%', [st('mg', far('s5'))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Helping Customers Decide: Soft Closing", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Arjun": "Yash M", "Sneha": "Kanika", "Coffee counter": "Riya", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
