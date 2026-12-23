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
 shot({'at': 'a1'}, 'ringt', (1, 1.07), '40% 60%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Helping Customers Decide: Soft Closing", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Arjun": "Yash M", "Sneha": "Kanika", "Coffee counter": "Riya", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
