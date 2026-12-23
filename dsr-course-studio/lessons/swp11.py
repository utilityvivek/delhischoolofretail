#!/usr/bin/env python3
# Selling Without Pressure, lesson 11: "Electronics: The Right Accessory"
# Mohan ji's first smartphone comes with five accessories, one of them for a car he does not have, and without the one thing it needs on its first evening:
# the charger. He had asked: "Is box mein, sab kuch hai na?" Nobody was dishonest: Rohit thought he has one at home, he thought it is in the box.
# python3 lessons/swp11.py [order]
from lessonkit import *
SLUG = 'the-right-accessory'
N1, N2, N3 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3')]
R1, R2, R3 = [V('rohit', 'Rohit', 'rohit' + s) for s in ('', '2', '3')]
M1, M2, M3 = [V('mohan', 'Mohan ji', 'mohan' + s) for s in ('', '2', '3')]
A1 = V('anjali', 'Anjali', 'anjali')
lines = [
 N1('a1', 'मोहन जी ने, अपना पहला smartphone ख़रीदा। साथ में, पाँच accessories।', 'Mohan ji ne, apna pehla smartphone khareeda. Saath mein, 5 accessories.', .9),
 N1('a2', 'Cover। Screen guard। Ring holder। Selfie stick। और, car holder।', 'Cover. Screen guard. Ring holder. Selfie stick. Aur, car holder.', .5),
 N1('a3', 'मोहन जी के पास, car नहीं है।', 'Mohan ji ke paas, car nahi hai.', .9),
 N1('b1', 'उनकी बेटी अंजलि, नई job के लिए, Chennai shift हो गई थी। आज रात नौ बजे, दोनों की, पहली video call थी।', 'Unki beti Anjali, nayi job ke liye, Chennai shift ho gayi thi. Aaj raat 9 baje, dono ki, pehli video call thi.', 1.2),
 M1('m1', 'बेटा, इस box में, सब कुछ है ना?', 'Beta, is box mein, sab kuch hai na?', .9),
 R1('r1', 'जी, sir! सब कुछ ready है।', 'Ji, sir! Sab kuch ready hai.', .5),
 N1('b2', 'रोहित को लगता था, जितनी ज़्यादा accessories, उतनी अच्छी service।', 'Rohit ko lagta tha, jitni zyada accessories, utni achhi service.', .7),
 N1('c1', 'रात के, आठ बजकर पचास minute। Battery, सिर्फ़ three percent।', 'Raat ke, 8 bajkar 50 minute. Battery, sirf 3 percent.', 1.4),
 N1('c2', 'मोहन जी ने, phone का box check किया। Charging cable थी। पर charger, नहीं था।', 'Mohan ji ne, phone ka box check kiya. Charging cable thi. Par charger, nahi tha.', .7),
 N1('c3', 'पाँच accessories। और उनमें से कोई भी, phone charge नहीं कर सकती थी।', '5 accessories. Aur unmein se koi bhi, phone charge nahi kar sakti thi.', .8),
 A1('n1', 'Papa! Finally, मैं आपको देख सकती हूँ!', 'Papa! Finally, main aapko dekh sakti hoon!', 2.2),
 M1('m2', 'मैं भी, बेटा। मैं', 'Main bhi, beta. Main...', .6),
 A1('n2', 'Papa? Hello? Papa?', 'Papa? Hello? Papa?', 1.4),
 N1('d1', 'अगली सुबह, mall के gate पर, रोहित रुका।', 'Agli subah, mall ke gate par, Rohit ruka.', 2.2),
 R2('r2', 'Good morning, sir! नया phone, कैसा चल रहा है?', 'Good morning, sir! Naya phone, kaisa chal raha hai?', .6),
 M2('m3', 'बहुत अच्छा है, बेटा।', 'Bahut achha hai, beta.', .8),
 N1('d2', 'पर phone, उनकी table पर, switched off था।', 'Par phone, unki table par, switched off tha.', .8),
 R2('r3', 'Sir? आपका phone, switched off क्यों है?', 'Sir? Aapka phone, switched off kyun hai?', .8),
 M2('m4', 'Box में, सब कुछ था, बेटा। बस, charger नहीं था।', 'Box mein, sab kuch tha, beta. Bas, charger nahi tha.', 1.3),
 R2('r4', 'Sorry, sir। मुझे लगा, charger, आपके घर पर होगा।', 'Sorry, sir. Mujhe laga, charger, aapke ghar par hoga.', 2.2),
 M2('m5', 'और मुझे लगा, box में होगा।', 'Aur mujhe laga, box mein hoga.', .6),
 N2('d3', 'दोनों ने, सिर्फ़ guess किया। Check, किसी ने नहीं किया।', 'Dono ne, sirf guess kiya. Check, kisi ne nahi kiya.', 1.2),
 N2('e1', 'इसलिए सबसे पहले, box की list पढ़िए। आजकल, कई phones के box में, charger नहीं होता।', 'Isliye sabse pehle, box ki list padhiye. Aajkal, kayi phones ke box mein, charger nahi hota.', 1.1),
 N2('e2', 'फिर सोचिए, कि day one पर, इस phone को, क्या चाहिए। सही charger। और safety के लिए, cover, और screen guard।', 'Phir sochiye, ki day 1 par, is phone ko, kya chahiye. Sahi charger. Aur safety ke liye, cover, aur screen guard.', .7),
 N2('e3', 'और जो ज़रूरी नहीं है, वह भी, customer को clearly बताइए।', 'Aur jo zaroori nahi hai, woh bhi, customer ko clearly bataiye.', .7),
 R3('r5', 'Sir, आपका phone, twenty-five watt तक support करता है। तो यह twenty-five watt का charger, आपके लिए सही है।', 'Sir, aapka phone, 25 watt tak support karta hai. Toh yeh 25 watt ka charger, aapke liye sahi hai.', 1.2),
 R3('r6', 'Hundred watt का charger, आपके phone को, और fast charge नहीं करेगा।', '100 watt ka charger, aapke phone ko, aur fast charge nahi karega.', .6),
 N3('f1', 'उस रात, नौ बजे, call फिर आई।', 'Us raat, 9 baje, call phir aayi.', 1.4),
 A1('n3', 'Papa, आज screen से, ग़ायब मत हो जाइएगा!', 'Papa, aaj screen se, gayab mat ho jaaiyega!', .8),
 M3('m6', 'नहीं, बेटा। आज, battery full है।', 'Nahi, beta. Aaj, battery full hai.', .6),
 N3('g1', 'आज, एक phone चुनिए। और उसकी, honest accessory list बनाइए। Day one पर, क्या चाहिए। और क्या, नहीं चाहिए।', 'Aaj, ek phone chuniye. Aur uski, honest accessory list banaiye. Day 1 par, kya chahiye. Aur kya, nahi chahiye.', 2.0),
 R3('r7', 'Sir, sorry। Car holder की, आपको ज़रूरत नहीं थी।', 'Sir, sorry. Car holder ki, aapko zaroorat nahi thi.', 2.0),
 M3('m7', 'ज़रूरत थी, बेटा।', 'Zaroorat thi, beta.', .9),
 M3('m8', 'अब अंजलि, रोज़ मेरे साथ, dinner करती है।', 'Ab Anjali, roz mere saath, dinner karti hai.', 1.8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'mohan': 'xZp4zaaBzoWhWxxrcAij', 'anjali': 'u85ZUJcrmMUUrog2JcvZ'}
C, W_, F_ = '[calm] ', '[warmly] ', '[confident] '
TAG = dict(a1=W_, a2=C, a3=C, b1=W_, m1=W_, r1=F_, b2=W_, c1=C, c2=C, c3=C, n1=W_, m2=W_, n2=C, d1=C, r2=W_, m3=W_, d2=C, r3=C, m4=W_, r4=C, m5=W_, d3=C, e1=F_, e2=F_, e3=F_, r5=W_, r6=W_, f1=W_, n3=W_, m6=W_, g1=F_, r7=C, m7=W_, m8=W_)
record(SLUG, lines, VO, TAG)
RO, MJ, MH, AN = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'mohan', 'mohanh', 'anjali')]
AC = ('Cover', 'Screen', 'Ring', 'Selfie', 'car')
SHOTS = [
 # his first smartphone, five accessories, no car
 shot({'at': 'a1'}, 'saleP', (1, 1.03), '50% 40%', [RO((far('a1'), 'smile')), MJ((far('a1'), 'warm'))]),
 shot(A('a1', 'साथ', -.25), 'phon', (1, 1.03), '50% 60%', []),
 shot(A('a2', pad=-.30), 'phon', (1.03, 1.08), '50% 60%', [st('n%d' % (i + 1), A('a2', w, -.10), A('a2', AC[i + 1], -.10) if i < 4 else None) for i, w in enumerate(AC)]),
 shot(A('a3', pad=-.45), 'cych', (1, 1.05), '55% 45%'),
 # tonight at nine
 shot(A('b1', pad=-.60), 'angc', (1, 1.04), '50% 45%', [AN((far('b1'), 'smile'))], fade=True),
 shot(A('b1', 'आज', -.30), 'mohe', (1, 1.05), '50% 40%', [MJ((far('b1'), 'warm'), (A('b1', 'पहली', .0), 'smile'))]),
 shot(A('m1', pad=-.45), 'saleP', (1.06, 1.09), '60% 40%', [RO((far('m1'), 'warm')), MJ((far('m1'), 'calm'))]),
 shot(A('r1', pad=-.30), 'rohe', (1, 1.04), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('b2', pad=-.35), 'saleP', (1, 1.03), '45% 40%', [RO((far('b2'), 'smile')), MJ((far('b2'), 'warm'))]),
 shot(A('b2', 'जितनी', -.20), 'phon', (1, 1.05), '50% 60%', [st('n5', far('b2'))]),
 # ten minutes before the call
 shot(A('c1', pad=-.65), 'phm', (1, 1.06), '50% 50%', fade=True),
 shot(A('c2', pad=-.40), 'mohn', (1, 1.03), '50% 40%', [MH((far('c2'), 'worry'))]),
 shot(A('c2', 'Charging', -.35), 'boxn', (1, 1.10), '60% 55%'),
 shot(A('c3', pad=-.35), 'phon', (1.03, 1.08), '60% 60%', [st('n5', far('c3'))]),
 shot(A('c3', 'phone', -.25), 'mohn', (1.03, 1.06), '50% 40%', [MH((far('c3'), 'worry'))]),
 shot(A('c3', E, .35), 'phm', (1, 1.04), '50% 45%', [st('i', far('c3'))]),
 shot(A('n1', pad=-.30), 'angc', (1.03, 1.06), '50% 42%', [AN((far('n1'), 'smile'))]),
 shot(A('m2', pad=-.35), 'mohn', (1.05, 1.07), '50% 40%', [MH((far('m2'), 'smile'))]),
 shot(A('m2', E, .02), 'phm', (1.04, 1.06), '50% 45%', [st('off', far('m2'), A('m2', E, .75)), st('bl', A('m2', E, .75))]),
 shot(A('n2', pad=-.25), 'angc', (1.04, 1.08), '50% 42%', [AN((far('n2'), 'worry'))]),
 shot(A('n2', E, .25), 'mohn', (1.06, 1.10), '50% 40%', [MH((far('n2'), 'sad'))]),
 # the next morning at the gate
 shot(A('d1', pad=-.70), 'gate2', (1, 1.03), '50% 40%', [RO((far('d1'), 'warm')), MJ((far('d1'), 'calm'))], fade=True),
 shot(A('r2', pad=-.30), 'rohw', (1, 1.04), '50% 40%', [RO((far('r2'), 'warm'))]),
 shot(A('m3', pad=-.45), 'mohg', (1, 1.03), '50% 40%', [MJ((far('m3'), 'warm'))]),
 shot(A('d2', pad=-.35), 'gath', (1, 1.07), '50% 45%'),
 shot(A('r3', pad=-.40), 'rohg', (1, 1.04), '50% 40%', [RO((far('r3'), 'calm'), (A('r3', E, .1), 'worry'))]),
 shot(A('m4', pad=-.55), 'mohg', (1.03, 1.08), '50% 40%', [MJ((far('m4'), 'calm'), (A('m4', 'बस', -.1), 'warm'))]),
 shot(A('m4', E, .45), 'rohg', (1.04, 1.09), '50% 40%', [RO((far('m4'), 'worry'), (A('m4', E, 1.1), 'sad'))]),
 shot(A('r4', 'मुझे', -.20), 'gate2', (1.06, 1.09), '40% 40%', [RO((far('r4'), 'calm')), MJ((far('r4'), 'calm'))]),
 shot(A('m5', pad=-.30), 'mohg', (1.05, 1.08), '50% 40%', [MJ((far('m5'), 'warm'))]),
 shot(A('d3', pad=-.40), 'gate2', (1, 1.03), '50% 40%', [RO((far('d3'), 'worry')), MJ((far('d3'), 'warm'))]),
 shot(A('d3', 'Check', -.25), 'boxn', (1.10, 1.16), '66% 62%'),
 # what is in the box, what it needs, what it does not need
 shot(A('e1', pad=-.60), 'rohe', (1, 1.04), '50% 40%', [RO((far('e1'), 'calm'))], [term(A('e1', 'box', -.10), 'Box ki list', 'Sabse pehle padhiye', A('e1', 'आजकल', -.45))], fade=True),
 shot(A('e1', 'आजकल', -.30), 'lst', (1, 1.05), '50% 50%', [st('l1', A('e1', 'आजकल', .1), A('e1', 'box', -.1, n=2)), st('l2', A('e1', 'box', -.1, n=2), A('e1', 'charger', .15)), st('l3', A('e1', 'charger', .15))]),
 shot(A('e2', pad=-.35), 'day1', (1, 1.03), '50% 50%', [st('d1', A('e2', 'सही', -.05))]),
 shot(A('e2', 'safety', -.25), 'phon', (1.12, 1.18), '40% 75%', [st('n1', A('e2', 'cover', -.10), A('e2', 'screen', -.10)), st('n2', A('e2', 'screen', -.10))]),
 shot(A('e3', pad=-.35), 'day1', (1.03, 1.08), '50% 50%', [st('d2', far('e3'), A('e3', 'ज़रूरी', -.10)), st('d3', A('e3', 'ज़रूरी', -.10))]),
 shot(A('r5', pad=-.60), 'saleQ', (1, 1.03), '45% 40%', [RO((far('r5'), 'warm')), MJ((far('r5'), 'calm'))], fade=True),
 shot(A('r5', 'twenty-five', -.25), 'chg', (1, 1.04), '45% 50%'),
 shot(A('r5', 'आपके', -.25), 'rohe', (1.03, 1.05), '50% 40%', [RO((far('r5'), 'warm'))]),
 shot(A('r6', pad=-.35), 'chg', (1, 1.03), '50% 50%', [st('big', far('r6'))]),
 shot(A('r6', 'आपके', -.20), 'saleQ', (1.08, 1.11), '35% 38%', [RO((far('r6'), 'calm')), MJ((far('r6'), 'calm'), (A('r6', 'fast', .0), 'warm'))]),
 shot(A('r6', 'नहीं', -.15), 'chg', (1.03, 1.06), '50% 50%', [st('same', far('r6'))]),
 # nine o'clock again
 shot(A('f1', pad=-.55), 'phm', (1, 1.05), '50% 45%', [st('f', far('f1'))], fade=True),
 shot(A('n3', pad=-.40), 'angc', (1, 1.04), '50% 42%', [AN((far('n3'), 'smile'))]),
 shot(A('m6', pad=-.30), 'mohn', (1, 1.05), '50% 40%', [MH((far('m6'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.60), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'honest', -.10), A('g1', 'क्या', -.10)), st('p2', A('g1', 'क्या', -.10), A('g1', 'क्या', -.10, n=2)), st('p3', A('g1', 'क्या', -.10, n=2))], fade=True),
 # the car holder
 shot(A('r7', pad=-.85), 'cych', (1.04, 1.09), '60% 30%', fade=True),
 shot(A('r7', 'Car', -.55), 'rohg', (1, 1.05), '50% 40%', [RO((far('r7'), 'calm'), (A('r7', E, .1), 'worry'))]),
 shot(A('m7', pad=-.45), 'mohg', (1, 1.05), '50% 40%', [MJ((far('m7'), 'warm'))]),
 shot(A('m8', 'रोज़', -.20), 'din', (1, 1.05), '55% 50%', fade=True),
 shot(A('m8', E, .55), 'mohd', (1, 1.05), '50% 45%', [MH((far('m8'), 'warm'), (A('m8', E, 1.6), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Electronics: The Right Accessory", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Mohan ji": "Danish", "Anjali": "Shivani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
