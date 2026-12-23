#!/usr/bin/env python3
# Selling Without Pressure, lesson 12: "Beauty: One Step in a Routine"
# In every engagement photo Sneha smiles, and in none of them can you see her ring: she hides her hands. In the store she says "Meri skin, bahut dry ho gayi hai",
# and Ritu, happy for the bride, suggests five steps for her face. Days later Ritu has a cut on her finger, and the nurse on night duty washes her hands before and after.
# "Par aap, sirf mera face dekh rahi thin."      python3 lessons/swp12.py [order]
from lessonkit import *
SLUG = 'one-step-routine'
N1, N2, N3 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3')]
R1, R2, R3 = [V('ritu', 'Ritu', 'ritu' + s) for s in ('', '2', '3')]
S1, S2, S3 = [V('sneha', 'Sneha', 'sneha' + s) for s in ('', '2', '3')]
J1 = V('arjun', 'Arjun', 'arjun')
lines = [
 N1('a1', 'Engagement की photos में, सब लोग, सबसे पहले, ring देखते हैं।', 'Engagement ki photos mein, sab log, sabse pehle, ring dekhte hain.', .9),
 J1('j1', 'स्नेहा, camera को, अपनी ring दिखाइए।', 'Sneha, camera ko, apni ring dikhaiye.', .6),
 N1('a2', 'स्नेहा ने smile की। पर अपने हाथ, hide कर लिए।', 'Sneha ne smile ki. Par apne haath, hide kar liye.', .9),
 N1('a3', 'हर photo में, उसकी smile है। Ring, किसी photo में नहीं है।', 'Har photo mein, uski smile hai. Ring, kisi photo mein nahi hai.', .8),
 N1('b1', 'दो दिन बाद, स्नेहा, एक beauty store गई।', '2 din baad, Sneha, ek beauty store gayi.', 1.2),
 S1('s1', 'मेरी skin, बहुत dry हो गई है।', 'Meri skin, bahut dry ho gayi hai.', .7),
 R1('r1', 'कोई special occasion है, ma\'am?', 'Koi special occasion hai, ma\'am?', .7),
 S1('s2', 'जी। अगले महीने, मेरी शादी है।', 'Ji. Agle mahine, meri shaadi hai.', .6),
 N1('b2', 'ऋतु, ख़ुश हो गई। वह चाहती थी, कि शादी के दिन, स्नेहा का face, glow करे।', 'Ritu, khush ho gayi. Woh chahti thi, ki shaadi ke din, Sneha ka face, glow kare.', .8),
 R1('r2', 'तो आपको चाहिए, face wash, toner, serum, cream, और mask। रोज़, five steps। और seven days में, आपका face, glow करेगा!', 'Toh aapko chahiye, face wash, toner, serum, cream, aur mask. Roz, 5 steps. Aur 7 days mein, aapka face, glow karega!', .8),
 S1('s3', 'मैं, सोच कर बताऊँगी।', 'Main, soch kar bataungi.', 1.6),
 N1('b3', 'पाँच products। और bill पर, zero।', '5 products. Aur bill par, zero.', .9),
 N1('b4', 'ऋतु को लगा, price ज़्यादा था।', 'Ritu ko laga, price zyada tha.', .6),
 N2('c1', 'उसी हफ़्ते, एक carton open करते हुए, ऋतु की finger पर, cut लग गया। Hospital में, night duty पर, एक nurse थी।', 'Usi hafte, ek carton open karte hue, Ritu ki finger par, cut lag gaya. Hospital mein, night duty par, ek nurse thi.', 1.4),
 N2('c2', 'स्नेहा।', 'Sneha.', 1.1),
 N2('c3', 'उसने हाथ wash किए। Bandage लगाया। और फिर से, हाथ wash किए।', 'Usne haath wash kiye. Bandage lagaya. Aur phir se, haath wash kiye.', 1.0),
 R2('r3', 'Ma\'am, आप, एक रात में, कितनी बार, hand wash करती हैं?', 'Ma\'am, aap, ek raat mein, kitni baar, hand wash karti hain?', .8),
 S2('s4', 'हर patient से पहले। और हर patient के बाद।', 'Har patient se pehle. Aur har patient ke baad.', .7),
 N2('c4', 'तब ऋतु ने, पहली बार, स्नेहा के हाथ देखे।', 'Tab Ritu ne, pehli baar, Sneha ke haath dekhe.', 1.1),
 R2('r4', 'Ma\'am, आपने कहा था, आपकी skin, dry है।', 'Ma\'am, aapne kaha tha, aapki skin, dry hai.', 1.9),
 S2('s5', 'जी। पर आप, सिर्फ़ मेरा face, देख रही थीं।', 'Ji. Par aap, sirf mera face, dekh rahi thin.', 1.0),
 N2('d1', 'उस दिन भी, उसके हाथ, hidden थे। और ऋतु ने, एक question, नहीं पूछा था। Skin dry है, पर कहाँ?', 'Us din bhi, uske haath, hidden the. Aur Ritu ne, ek question, nahi poocha tha. Skin dry hai, par kahan?', 2.4),
 N2('e1', 'इसलिए पहले, customer का concern समझिए। Problem क्या है? कहाँ है? और कब से है?', 'Isliye pehle, customer ka concern samjhiye. Problem kya hai? Kahan hai? Aur kab se hai?', 1.2),
 N2('e2', 'फिर, routine में, सिर्फ़ one step suggest कीजिए। Five नहीं। एक step, customer रोज़ follow कर सकता है। और अगर वह product, skin को suit न करे, तो reason भी, clear रहता है।', 'Phir, routine mein, sirf 1 step suggest kijiye. 5 nahi. Ek step, customer roz follow kar sakta hai. Aur agar woh product, skin ko suit na kare, toh reason bhi, clear rehta hai.', .7),
 N2('e3', 'और बताइए, कि result में, कितना time लग सकता है। पर guarantee, कभी मत दीजिए।', 'Aur bataiye, ki result mein, kitna time lag sakta hai. Par guarantee, kabhi mat dijiye.', .7),
 R3('r5', 'Ma\'am, सिर्फ़ एक product। Hand cream। हर hand wash के बाद, इसे use कीजिए।', 'Ma\'am, sirf ek product. Hand cream. Har hand wash ke baad, ise use kijiye.', 1.3),
 S3('s6', 'और seven days में, result?', 'Aur 7 days mein, result?', .7),
 R3('r6', 'नहीं, ma\'am। कुछ weeks लग सकते हैं। हर skin, अलग होती है। मैं, guarantee नहीं दे सकती।', 'Nahi, ma\'am. Kuch weeks lag sakte hain. Har skin, alag hoti hai. Main, guarantee nahi de sakti.', .9),
 S3('s7', 'Thank you। One step, मैं follow कर सकती हूँ।', 'Thank you. 1 step, main follow kar sakti hoon.', 1.4),
 N3('g1', 'आज, एक customer से, उनका concern पूछिए। और उस एक concern के लिए, सिर्फ़ एक product, suggest कीजिए।', 'Aaj, ek customer se, unka concern poochiye. Aur us ek concern ke liye, sirf ek product, suggest kijiye.', 1.8),
 N3('h1', 'अगले महीने, शादी की photos आईं। स्नेहा के हाथ, अभी भी, perfect नहीं थे।', 'Agle mahine, shaadi ki photos aayin. Sneha ke haath, abhi bhi, perfect nahi the.', 1.9),
 N3('h2', 'पर इस बार, उसने, hide नहीं किए।', 'Par is baar, usne, hide nahi kiye.', .8),
 S3('s8', 'ऋतु, आपने हमारी photo देखी?', 'Ritu, aapne hamari photo dekhi?', 1.4),
 R3('r7', 'जी, ma\'am। और इस बार, मैंने सबसे पहले, आपके हाथ देखे।', 'Ji, ma\'am. Aur is baar, maine sabse pehle, aapke haath dekhe.', .8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'sneha': 'xccfcojYYGnqTTxwZEDU', 'arjun': 'hC0z6DOwpu8grDLQlXgI'}
C, W_, F_ = '[calm] ', '[warmly] ', '[confident] '
TAG = dict(a1=C, j1=W_, a2=C, a3=C, b1=C, s1=C, r1=W_, s2=W_, b2=W_, r2=F_, s3=C, b3=C, b4=C, c1=C, c2=C, c3=C, r3=C, s4=C, c4=C, r4=C, s5=C, d1=C, e1=F_, e2=F_, e3=F_, r5=W_, s6=W_, r6=C, s7=W_, g1=F_, h1=C, h2=W_, s8=W_, r7=W_)
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'pho', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Beauty: One Step in a Routine", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Sneha": "Kanika", "Arjun": "Yash M", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
