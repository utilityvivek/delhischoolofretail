#!/usr/bin/env python3
# Selling Without Pressure, lesson 8: "Enrolling Customers in the Loyalty Programme"
# Joshi ji, a retired postman, receives a birthday message for a woman called Meera. A postman does not delete somebody else's letter: he brings it to the store.
# Ritu had insisted on a number and never said why, so Meera gave a wrong last digit. Her husband works on a ship and calls from unknown numbers.
# python3 lessons/swp8.py [order]
from lessonkit import *
SLUG = 'loyalty-programme'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
J1, J2, J3 = [V('joshi', 'Joshi ji', 'joshi' + s) for s in ('', '2', '3')]
R1, R2 = [V('ritu', 'Ritu', 'ritu' + s) for s in ('', '2')]
M1, M2, M3 = [V('meera', 'Meera', 'meera' + s) for s in ('', '2', '3')]
lines = [
 N1('a1', 'आज सुबह, जोशी जी को, एक birthday message आया।', 'Aaj subah, Joshi ji ko, ek birthday message aaya.', 0.9),
 N1('a2', 'पर आज, उनका birthday नहीं है।', 'Par aaj, unka birthday nahi hai.', 0.6),
 N1('a3', 'और उनका नाम, मीरा भी नहीं है।', 'Aur unka naam, Meera bhi nahi hai.', 0.6),
 N1('b1', 'जोशी जी, retired postman हैं। पैंतीस साल तक, उन्होंने, हर letter, सही address पर पहुँचाया।', 'Joshi ji, retired postman hain. 35 saal tak, unhone, har letter, sahi address par pahunchaya.', 1.0),
 N1('b2', 'इसलिए उन्होंने, यह message delete नहीं किया। वो इसे deliver करने, store आए।', 'Isliye unhone, yeh message delete nahi kiya. Woh ise deliver karne, store aaye.', 0.5),
 J1('j1', 'Good morning, बेटा। यह मीरा जी, कौन हैं? मैं, उनका message deliver करने आया हूँ।', 'Good morning, beta. Yeh Meera ji, kaun hain? Main, unka message deliver karne aaya hoon.', 1.1),
 R1('r1', 'Sir, यह number तो, मीरा ma\'am का है।', 'Sir, yeh number toh, Meera ma\'am ka hai.', 0.7),
 J1('j2', 'नहीं बेटा। यह number, बीस साल से, मेरा है।', 'Nahi beta. Yeh number, 20 saal se, mera hai.', 0.4),
 N1('c1', 'रितु को, पिछले month का एक bill, याद आया।', 'Ritu ko, pichhle month ka ek bill, yaad aaya.', 1.4, drop=True),
 R1('r2', 'Ma\'am, अपना mobile number बताइए।', 'Ma\'am, apna mobile number bataiye.', 1.5),
 M1('m1', 'क्या number देना, ज़रूरी है?', 'Kya number dena, zaroori hai?', 0.4),
 R1('r3', 'जी ma\'am। Please, बताइए।', 'Ji ma\'am. Please, bataiye.', 0.35),
 N1('c2', 'रितु चाहती थी, कि हर customer को, loyalty points मिलें। इसलिए वो, number के लिए, insist करती थी।', 'Ritu chahti thi, ki har customer ko, loyalty points milein. Isliye woh, number ke liye, insist karti thi.', 0.6),
 N1('c3', 'उस दिन मीरा ने, नाम सही बताया। Birthday सही बताया। और number का last digit, ग़लत बताया।', 'Us din Meera ne, naam sahi bataya. Birthday sahi bataya. Aur number ka last digit, galat bataya.', 0.7),
 J1('j3', 'मैं, यहीं wait करूँगा, बेटा। Postman, message deliver किए बिना, घर नहीं जाता।', 'Main, yahin wait karunga, beta. Postman, message deliver kiye bina, ghar nahi jaata.', 1.0),
 N2('d1', 'शाम को, मीरा आई। और आज, सच में, उनका birthday था।', 'Shaam ko, Meera aayi. Aur aaj, sach mein, unka birthday tha.', 1.4),
 J2('j4', 'मीरा जी? आपके लिए, एक message है। Happy birthday.', 'Meera ji? Aapke liye, ek message hai. Happy birthday.', 0.7),
 M1('m2', 'Thank you. पर यह message, आपके पास, कैसे आया?', 'Thank you. Par yeh message, aapke paas, kaise aaya?', 0.5),
 J2('j5', 'आपके number में, और मेरे number में, सिर्फ़ एक digit का difference है।', 'Aapke number mein, aur mere number mein, sirf ek digit ka difference hai.', 0.6),
 M2('m3', 'Hello?', 'Hello?', 2.5),
 M2('m4', 'नहीं। मुझे, loan नहीं चाहिए।', 'Nahi. Mujhe, loan nahi chahiye.', 1.2),
 M2('m5', 'मेरे husband, ship पर काम करते हैं। उनका call, हमेशा, unknown number से आता है।', 'Mere husband, ship par kaam karte hain. Unka call, hamesha, unknown number se aata hai.', 1.1),
 M2('m6', 'इसलिए मैं, हर unknown call, receive करती हूँ।', 'Isliye main, har unknown call, receive karti hoon.', 0.5, drop=True),
 M2('m7', 'रितु, आपने मेरा number पूछा था। पर यह नहीं बताया, कि क्यों।', 'Ritu, aapne mera number poocha tha. Par yeh nahi bataya, ki kyun.', 1.0),
 J2('j6', 'बेटा, signature से पहले, मैं हमेशा बताता था, कि letter कहाँ से आया है।', 'Beta, signature se pehle, main hamesha batata tha, ki letter kahan se aaya hai.', 2.0),
 N3('e1', 'याद रखिए। Number से पहले, benefit बताइए। सिर्फ़ एक line में।', 'Yaad rakhiye. Number se pehle, benefit bataiye. Sirf ek line mein.', 1.1),
 R2('r4', 'Ma\'am, loyalty programme में, आपको हर bill पर, points मिलते हैं। अगले bill में, इन points से, discount मिलता है।', 'Ma\'am, loyalty programme mein, aapko har bill par, points milte hain. Agle bill mein, in points se, discount milta hai.', 0.5),
 N3('e2', 'फिर पूछिए। पर insist मत कीजिए। Customer no कहें, तो number के बिना भी, bill बनता है।', 'Phir poochhiye. Par insist mat kijiye. Customer no kahein, toh number ke bina bhi, bill banta hai.', 0.7),
 N3('e3', 'और यह बताइए, कि number, किस काम के लिए use होगा। सिर्फ़ messages? या calls भी? वही बताइए, जो सच है।', 'Aur yeh bataiye, ki number, kis kaam ke liye use hoga. Sirf messages? Ya calls bhi? Wahi bataiye, jo sach hai.', 0.6),
 R2('r5', 'मीरा ma\'am, इस number पर, सिर्फ़ points और offers के messages आएँगे। कोई call, नहीं आएगा। क्या आप, join करना चाहेंगी?', 'Meera ma\'am, is number par, sirf points aur offers ke messages aayenge. Koi call, nahi aayega. Kya aap, join karna chahengi?', 1.2),
 M3('m8', 'Last digit, seven नहीं। Nine है।', 'Last digit, 7 nahi. 9 hai.', 1.6),
 R2('r6', 'Sir, मैं आपका number, अभी delete कर देती हूँ।', 'Sir, main aapka number, abhi delete kar deti hoon.', 1.3),
 J3('j7', 'Delete मत कीजिए, बेटा।', 'Delete mat kijiye, beta.', 0.8),
 J3('j8', 'मेरे phone पर, सिर्फ़ OTP आते हैं। आज बहुत साल बाद, किसी ने, birthday पर wish किया।', 'Mere phone par, sirf OTP aate hain. Aaj bahut saal baad, kisi ne, birthday par wish kiya.', 0.8),
 J3('j9', 'नाम ग़लत था। दिन भी ग़लत था। पर, अच्छा लगा।', 'Naam galat tha. Din bhi galat tha. Par, achha laga.', 1.0),
 N4('f1', 'उसी रात, ship से भी, call आया।', 'Usi raat, ship se bhi, call aaya.', 2.1),
 N4('g1', 'आज, पाँच bills पर, loyalty programme offer कीजिए। पहले benefit बताइए। और insist मत कीजिए।', 'Aaj, 5 bills par, loyalty programme offer kijiye. Pehle benefit bataiye. Aur insist mat kijiye.', 1.2),
 N4('h1', 'बारह August को, जोशी जी को, फिर एक message आया। इस बार, नाम भी सही था। और दिन भी।', '12 August ko, Joshi ji ko, phir ek message aaya. Is baar, naam bhi sahi tha. Aur din bhi.', 1.5),
 N4('h2', 'और फिर, एक unknown number से, call आया।', 'Aur phir, ek unknown number se, call aaya.', 1.0),
 J3('j10', 'Hello?', 'Hello?', 1.8),
 M3('m9', 'जोशी जी? मैं, मीरा। आपके लिए, एक message है।', 'Joshi ji? Main, Meera. Aapke liye, ek message hai.', 0.6),
 M3('m10', 'Happy birthday.', 'Happy birthday.', 0.9),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "joshi": "iBRcUZbbi4hxPMzDCm71", "ritu": "u85ZUJcrmMUUrog2JcvZ", "meera": "eBGZ6ogyEfEpTLS0qE9E"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=C, b1=W_, b2=W_, j1=W_, r1=C, j2=W_, c1=C, r2=F_, m1=C, r3=F_, c2=W_, c3=C, j3=W_, d1=C, j4=W_, m2=C, j5=W_, m3=W_, m4=C, m5=C, m6=C, m7=C, j6=W_, e1=F_, r4=W_, e2=F_, e3=F_, r5=W_, m8=W_, r6=C, j7=C, j8=C, j9=W_, f1=W_, g1=F_, h1=W_, h2=C, j10=C, m9=W_, m10=W_)
record(SLUG, lines, VO, TAG)
JO, JC, RI, ME = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('joshi', 'joshic', 'ritu', 'meera')]; JU = lambda *m: who('joshiu', [(c, q) for c, q in m])
ck = lambda a: st('ck', far(a))
SHOTS = [
 # a message for somebody else
 shot({'at': 'a1'}, 'phj', (1, 1.05), '50% 45%', [st('m1', A('a1', 'birthday', -.20))]),
 shot(A('a2', pad=-.30), 'homj', (1, 1.05), '40% 35%', [JO((far('a2'), 'calm'), (A('a2', 'birthday', .1), 'ask'))]),
 shot(A('a3', pad=-.30), 'phj', (1.10, 1.17), '50% 70%', [st('m1', far('a3'))]),
 # a postman
 shot(A('b1', pad=-.50), 'bagw', (1, 1.05), '30% 45%', fade=True),
 shot(A('b1', 'पैंतीस', -.25), 'post', (1, 1.07), '45% 35%', [JU((far('b1'), 'smile'), (A('b1', 'सही', .0), 'warm'))], tone='flash'),
 shot(A('b2', pad=-.30), 'homj', (1.10, 1.15), '35% 25%', [JO((far('b2'), 'calm'), (A('b2', 'delete', .1), 'warm'))]),
 shot(A('b2', 'वो', -.25), 'bagw', (1.03, 1.07), '30% 45%', [st('gone', A('b2', 'deliver', -.05))]),
 shot(A('b2', 'store', -.20), 'est', (1, 1.05), '45% 30%', [JC((far('b2'), 'calm'), (A('b2', E, .1), 'warm'))]),
 shot(A('j1', pad=-.30), 'saleJ', (1, 1.03), '50% 40%', [RI((far('j1'), 'warm')), JC((far('j1'), 'warm'))]),
 shot(A('j1', 'यह', -.20), 'joc', (1, 1.05), '50% 30%', [JC((far('j1'), 'warm'), (A('j1', 'कौन', .0), 'calm'), (A('j1', 'deliver', .0), 'smile'))]),
 shot(A('r1', pad=-.25), 'ritu', (1, 1.03), '50% 50%', [RI((far('r1'), 'calm'))]),
 shot(A('r1', 'number', -.15), 'scr', (1, 1.05), '40% 70%', [st('c', far('r1'))]),
 shot(A('j2', pad=-.22), 'joc', (1.05, 1.09), '50% 30%', [JC((far('j2'), 'calm'), (A('j2', 'मेरा', .0), 'warm'))]),
 shot(A('j2', E, .12), 'ritu', (1.04, 1.07), '50% 50%', [RI((far('j2'), 'calm'), (A('j2', E, .35), 'worry'))]),
 # last month
 shot(A('r2', pad=-.65), 'bil', (1, 1.04), '50% 70%', (), [chip(A('r2', pad=-.55), 'Pichhla month', A('r2', 'mobile', .12))], fade=True),
 shot(A('r2', 'mobile', .15), 'saleM', (1, 1.03), '50% 40%', [RI((far('r2'), 'warm')), ME((far('r2'), 'calm'))]),
 shot(A('m1', pad=-.22), 'meera', (1, 1.04), '50% 40%', [ME((far('m1'), 'calm'), (A('m1', 'ज़रूरी', .0), 'ask'))]),
 shot(A('r3', pad=-.20), 'ritu', (1.02, 1.05), '50% 50%', [RI((far('r3'), 'warm'))]),
 shot(A('c2', pad=-.35), 'pts', (1, 1.05), '40% 60%', [st('t1', A('c2', 'हर', -.05)), st('t2', A('c2', 'customer', .0)), st('t3', A('c2', 'points', -.05))]),
 shot(A('c2', 'इसलिए', -.25), 'saleM', (1.04, 1.08), '50% 40%', [RI((far('c2'), 'calm'), (A('c2', 'insist', -.1), 'warm')), ME((far('c2'), 'calm'), (A('c2', 'insist', .0), 'worry'))]),
 shot(A('c3', pad=-.35), 'scr', (1, 1.03), '50% 50%', [st('a', A('c3', 'नाम', .15), A('c3', 'Birthday', .15)), st('b', A('c3', 'Birthday', .15), A('c3', 'number', .0)), st('c', A('c3', 'number', .0), A('c3', 'digit', -1.0))]),
 shot(A('c3', 'last', -.25), 'scr', (1.30, 1.36), '62% 92%', [st('c', far('c3'), A('c3', 'ग़लत', -.05)), st('d', A('c3', 'ग़लत', -.05))]),
 shot(A('j3', pad=-.40), 'joc', (1, 1.04), '50% 30%', [JC((far('j3'), 'calm'), (A('j3', 'wait', .0), 'warm'))]),
 shot(A('j3', 'Postman', -.25), 'wait', (1, 1.05), '55% 30%', [JC((far('j3'), 'calm'), (A('j3', 'घर', .0), 'warm')), st('w2', A('j3', E, .25), A('j3', E, .70)), st('w3', A('j3', E, .70))]),
 # her birthday
 shot(A('d1', pad=-.45), 'saleM', (1, 1.03), '50% 40%', [ck('d1'), RI((far('d1'), 'smile')), ME((far('d1'), 'warm'))], fade=True),
 shot(A('d1', 'और', -.20), 'saleM', (1.34, 1.42), '50% 96%', [ck('d1'), RI((far('d1'), 'smile')), ME((far('d1'), 'smile'))]),
 shot(A('j4', pad=-.35), 'duoJ', (1, 1.04), '50% 35%', [JC((far('j4'), 'warm')), ME((far('j4'), 'calm'))]),
 shot(A('j4', 'एक', -.15), 'phj', (1.05, 1.10), '50% 60%', [st('m1', far('j4'))]),
 shot(A('j4', 'Happy', -.20), 'joc', (1.04, 1.08), '50% 30%', [JC((far('j4'), 'smile'))]),
 shot(A('m2', pad=-.25), 'meec', (1, 1.03), '50% 40%', [ME((far('m2'), 'smile'))]),
 shot(A('m2', 'पर', -.15), 'meera', (1.04, 1.08), '50% 40%', [ME((far('m2'), 'calm'), (A('m2', 'कैसे', .0), 'ask'))]),
 shot(A('j5', pad=-.25), 'duoJ', (1.08, 1.12), '30% 30%', [JC((far('j5'), 'calm'), (A('j5', 'सिर्फ़', .0), 'warm')), ME((far('j5'), 'worry'))]),
 shot(A('j5', 'सिर्फ़', -.15), 'scr', (1.32, 1.38), '62% 92%', [st('d', far('j5'))]),
 shot(A('j5', E, .15), 'ritu', (1.03, 1.05), '50% 50%', [RI((far('j5'), 'worry'))]),
 # an unknown number. No music from here
 shot(A('m3', pad=-1.45), 'phm', (1, 1.04), '50% 50%', [st('r1', far('m3')), st('r2', A('m3', pad=-1.25), A('m3', pad=-1.0)), st('r2', A('m3', pad=-.75), A('m3', pad=-.45))]),
 shot(A('m3', pad=-.25), 'meh', (1, 1.05), '45% 45%', [ME((far('m3'), 'smile'), (A('m3', E, .50), 'calm'), (A('m3', E, .95), 'sad'))]),
 shot(A('m4', E, .30), 'meera', (1, 1.03), '50% 40%', [ME((far('m5'), 'sad'), (A('m5', pad=-.05), 'calm'))]),
 shot(A('m5', 'ship', -.20), 'ship', (1, 1.05), '50% 55%', fade=True),
 shot(A('m5', 'हमेशा', -.20), 'meera', (1.05, 1.09), '50% 40%', [ME((far('m5'), 'calm'), (A('m5', 'आता', .0), 'sad'))]),
 shot(A('m7', pad=-.40), 'saleM', (1.03, 1.06), '50% 40%', [ck('m7'), RI((far('m7'), 'worry')), ME((far('m7'), 'calm'))]),
 shot(A('m7', 'पर', -.18), 'meera', (1.08, 1.12), '50% 40%', [ME((far('m7'), 'calm'), (A('m7', 'क्यों', -.1), 'sad'))]),
 shot(A('m7', E, .25), 'ritu', (1.05, 1.10), '50% 50%', [RI((far('m7'), 'worry'), (A('m7', E, .95), 'sad'))]),
 shot(A('j6', pad=-.40), 'jos', (1, 1.03), '50% 30%', [JC((far('j6'), 'calm'))]),
 shot(A('j6', 'मैं', -.20), 'post', (1.10, 1.17), '42% 30%', [JU((far('j6'), 'warm'), (A('j6', 'letter', .0), 'smile'))], tone='flash'),
 # the method
 shot(A('e1', pad=-.45), 'ritw', (1, 1.05), '50% 50%', [RI((far('e1'), 'calm'), (A('e1', 'benefit', .0), 'warm'))], [chip(A('e1', 'benefit', -.10), 'Pehle benefit', A('r4', pad=-.35))], fade=True),
 shot(A('r4', pad=-.30), 'saleM', (1, 1.03), '45% 40%', [RI((far('r4'), 'warm')), ME((far('r4'), 'calm'), (A('r4', 'आपको', .0), 'warm'))]),
 shot(A('r4', 'आपको', -.20), 'pts', (1, 1.07), '50% 60%', [st('t1', A('r4', 'हर', -.05)), st('t2', A('r4', 'bill', .10)), st('t3', A('r4', 'points', -.05)), st('d', A('r4', 'discount', -.10))]),
 shot(A('e2', pad=-.40), 'ritw', (1.05, 1.08), '50% 50%', [RI((far('e2'), 'warm'))], [chip(A('e2', pad=-.15), 'Phir poochhiye', A('e2', 'Customer', -.40))]),
 shot(A('e2', 'insist', -.15), 'meec', (1.02, 1.06), '50% 40%', [ME((far('e2'), 'calm'))]),
 shot(A('e2', 'Customer', -.25), 'bil', (1, 1.05), '50% 70%', [st('ok', A('e2', 'बिना', .10))]),
 shot(A('e3', pad=-.35), 'use8', (1, 1.08), '50% 55%', [st('m', A('e3', 'messages', -.10), A('e3', 'calls', -.10)), st('c', A('e3', 'calls', -.10), A('e3', 'सच', -.15)), st('ok', A('e3', 'सच', -.15))]),
 # asked again, this time with the reason
 shot(A('r5', pad=-.55), 'saleM', (1.02, 1.05), '50% 40%', [ck('r5'), RI((far('r5'), 'warm')), ME((far('r5'), 'calm'))]),
 shot(A('r5', 'सिर्फ़', -.20), 'ritw', (1.02, 1.05), '50% 50%', [RI((far('r5'), 'warm'))]),
 shot(A('r5', 'कोई', -.18), 'meec', (1.04, 1.08), '50% 40%', [ME((far('r5'), 'calm'), (A('r5', 'नहीं', .15), 'warm'))]),
 shot(A('r5', 'क्या', -.18), 'ritw', (1.06, 1.09), '50% 50%', [RI((far('r5'), 'warm'), (A('r5', 'join', .0), 'smile'))]),
 shot(A('m8', pad=-.85), 'meec', (1, 1.04), '50% 40%', [ME((far('m8'), 'calm'), (A('m8', pad=-.35), 'warm'), (A('m8', 'Nine', .0), 'smile'))]),
 shot(A('m8', 'Nine', -.10), 'scr', (1.30, 1.36), '62% 92%', [st('d', far('m8'), A('m8', 'Nine', .10)), st('e', A('m8', 'Nine', .10))]),
 # a message he wants to keep
 shot(A('r6', pad=-.40), 'ritu', (1.02, 1.06), '50% 50%', [RI((far('r6'), 'calm'))]),
 shot(A('j7', pad=-.55), 'saleJ', (1.03, 1.05), '55% 40%', [RI((far('j7'), 'worry')), JC((far('j7'), 'calm'))]),
 shot(A('j8', pad=-.45), 'jos', (1, 1.05), '50% 30%', [JC((far('j8'), 'calm'), (A('j8', 'OTP', .0), 'sad'))]),
 shot(A('j8', 'आज', -.25), 'homj', (1.12, 1.17), '35% 25%', [JO((far('j8'), 'calm'), (A('j8', 'किसी', .0), 'smile'))], tone='flash'),
 shot(A('j8', 'birthday', -.15), 'jos', (1.05, 1.09), '50% 30%', [JC((far('j8'), 'calm'), (A('j8', 'wish', .0), 'warm'))]),
 shot(A('j9', pad=-.40), 'meera', (1.02, 1.05), '50% 40%', [ME((far('j9'), 'calm'), (A('j9', 'ग़लत', .0), 'sad'))]),
 shot(A('j9', 'दिन', -.15), 'ritu', (1.04, 1.07), '50% 50%', [RI((far('j9'), 'sad'))]),
 shot(A('j9', 'पर', -.25), 'jos', (1.08, 1.13), '50% 30%', [JC((far('j9'), 'calm'), (A('j9', 'अच्छा', .0), 'warm'), (A('j9', E, .10), 'smile'))]),
 # the same night
 shot(A('f1', pad=-.80), 'ship', (1, 1.05), '40% 45%', fade=True),
 shot(A('f1', 'call', -.35), 'mehn', (1, 1.05), '45% 45%', [ME((far('f1'), 'warm'), (A('f1', 'आया', .0), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.45), 'plan', (1, 1.05), '50% 40%', [*[st(f'p{i}', A('g1', 'पाँच', .30 * i - .25), A('g1', 'पाँच', .30 * i + .05) if i < 5 else A('g1', 'benefit', -.10)) for i in range(1, 6)], st('p6', A('g1', 'benefit', -.10), A('g1', 'insist', -.10)), st('p7', A('g1', 'insist', -.10))], fade=True),
 # his own birthday
 shot(A('h1', pad=-.60), 'bagw', (1, 1.03), '30% 45%', (), [chip(A('h1', pad=-.35), '12 August', A('h1', 'एक', -.25))], fade=True),
 shot(A('h1', 'एक', -.25), 'phj', (1, 1.05), '50% 50%', [st('m2', far('h1'))]),
 shot(A('h1', 'और', -.20), 'homj', (1.03, 1.09), '35% 25%', [JO((far('h1'), 'warm'), (A('h1', 'दिन', .0), 'smile'))]),
 shot(A('h2', pad=-.35), 'phj', (1, 1.05), '50% 50%', [st('c1', far('h2')), *[st('c2', A('h2', pad=.55 * i), A('h2', pad=.55 * i + .28)) for i in range(7)]]),
 shot(A('j10', pad=-.70), 'hom2', (1, 1.03), '45% 45%', [JO((far('j10'), 'calm'), (A('j10', pad=-.05), 'ask'))]),
 shot(A('m9', pad=-.22), 'mehd', (1, 1.04), '45% 45%', [ME((far('m9'), 'warm'))]),
 shot(A('m9', 'आपके', -.22), 'hom2', (1.05, 1.08), '45% 45%', [JO((far('m9'), 'calm'), (A('m9', 'message', .1), 'warm'))]),
 shot(A('m10', pad=-.30), 'mehd', (1.05, 1.08), '45% 45%', [ME((far('m10'), 'warm'), (A('m10', pad=.1), 'smile'))]),
 shot(A('m10', E, .22), 'hom2', (1, 1.08), '42% 42%', [JO((far('m10'), 'warm'), (A('m10', E, .60), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {**{k: 1.08 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, **{k: 1.12 for k in ('joshi', 'joshi2', 'joshi3')}, 'ritu': 1.06, 'ritu2': 1.08, 'meera': 1.05, 'meera2': 1.05, 'meera3': 1.05}, "lesson": {"title": "Enrolling Customers in the Loyalty Programme", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 4.8, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Joshi ji": "Grandpa Danish", "Ritu": "Shivani", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
