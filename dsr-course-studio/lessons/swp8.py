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
JO = lambda *m, **k: who_('joshi', *m, **k); RI = lambda *m, **k: who_('ritu', *m, **k); ME = lambda *m, **k: who_('meera', *m, **k)
SHOTS = [shot({'at': 'a1'}, 'scr', (1, 1.05), '50% 50%')]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {**{k: 1.08 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, **{k: 1.12 for k in ('joshi', 'joshi2', 'joshi3')}, 'ritu': 1.06, 'ritu2': 1.08, 'meera': 1.05, 'meera2': 1.05, 'meera3': 1.05}, "lesson": {"title": "Enrolling Customers in the Loyalty Programme", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 4.8, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Joshi ji": "Grandpa Danish", "Ritu": "Shivani", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
