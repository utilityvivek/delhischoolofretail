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
SHOTS = [shot({'at': 'a1'}, 'phon', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Electronics: The Right Accessory", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Mohan ji": "Danish", "Anjali": "Shivani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
