#!/usr/bin/env python3
# Selling Without Pressure, lesson 9: "Turning Shoppers into Repeat Customers"
# Kavita is the most regular customer, and nobody knows her name. Only the salesman whose first day it is: until yesterday he collected the trolleys in the parking,
# and she was the only one who thanked him by name. Rohit knows her face and is ashamed to ask after so many years. Last line: the opening question from the other side.
# python3 lessons/swp9.py [order]
from lessonkit import *
SLUG = 'repeat-customers'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2, K3 = [V('kavita', 'Kavita', 'kavita' + s) for s in ('', '2', '3')]
R1, R2 = [V('rohit', 'Rohit', 'rohit' + s) for s in ('', '2')]
D1 = V('dev', 'Dev', 'dev'); P1 = V('pihu', 'Pihu', 'pihu'); U1 = V('monu', 'Monu', 'monu')
lines = [
 N1('a1', 'कविता, इस store की, सबसे regular customer हैं।', 'Kavita, is store ki, sabse regular customer hain.', .9),
 N1('a2', 'पर उनका नाम, यहाँ, कोई नहीं जानता।', 'Par unka naam, yahan, koi nahi jaanta.', .6),
 N1('a3', 'सिर्फ़ एक salesman जानता है। और उसका, आज, job पर पहला दिन है।', 'Sirf ek salesman jaanta hai. Aur uska, aaj, job par pehla din hai.', .6),
 N1('b1', 'रोहित को, उनका face याद है। उनकी shopping list भी, याद है। बस, नाम नहीं पता।', 'Rohit ko, unka face yaad hai. Unki shopping list bhi, yaad hai. Bas, naam nahi pata.', 1.0),
 N1('b2', 'और इतने साल बाद, नाम पूछना, उसे embarrassing लगता है।', 'Aur itne saal baad, naam poochhna, use embarrassing lagta hai.', .5),
 K1('k1', 'वो blue pack वाली cookies, आज मिलेंगी?', 'Woh blue pack wali cookies, aaj milengi?', .8),
 R1('r1', 'नहीं, ma\'am। Next customer, please.', 'Nahi, ma\'am. Next customer, please.', .5),
 N1('c1', 'हर Sunday, यही question। और हर Sunday, यही answer।', 'Har Sunday, yahi question. Aur har Sunday, yahi answer.', .8),
 N1('c2', 'रोहित को लगता था, कि regular customer तो, हमेशा आएँगे।', 'Rohit ko lagta tha, ki regular customer toh, hamesha aayenge.', .6),
 N1('c3', 'पर कविता के घर के पास, एक नया store, open हो गया है। आज, वो यहाँ, last time आई हैं।', 'Par Kavita ke ghar ke paas, ek naya store, open ho gaya hai. Aaj, woh yahan, last time aayi hain.', .7),
 D1('v1', 'Good morning, कविता ma\'am।', 'Good morning, Kavita ma\'am.', 1.3),
 K1('k2', 'आपको, मेरा नाम, कैसे पता?', 'Aapko, mera naam, kaise pata?', 1.2),
 D1('v2', 'Ma\'am, कल तक मैं, parking में, trolley collect करता था।', 'Ma\'am, kal tak main, parking mein, trolley collect karta tha.', 2.4),
 D1('v3', 'सब मुझे, trolley वाला, कहते थे। सिर्फ़ आप, मुझे, मेरे नाम से बुलाती थीं।', 'Sab mujhe, trolley wala, kehte the. Sirf aap, mujhe, mere naam se bulati thin.', .7),
 K2('k3', 'Thank you, देव।', 'Thank you, Dev.', .9),
 D1('v4', 'इसलिए एक दिन, मैंने भी, आपका नाम पूछ लिया।', 'Isliye ek din, maine bhi, aapka naam poochh liya.', .9),
 D1('v5', 'और पीहू, हर Sunday, parking में, एक ही question पूछती थी।', 'Aur Pihu, har Sunday, parking mein, ek hi question poochhti thi.', .8),
 P1('p1', 'Mumma, cookies मिल गईं?', 'Mumma, cookies mil gayin?', .5),
 D1('v6', 'Ma\'am, वो cookies, Friday को आ रही हैं। मैंने stock team से, confirm किया है।', 'Ma\'am, woh cookies, Friday ko aa rahi hain. Maine stock team se, confirm kiya hai.', 1.2),
 K2('k4', 'इतने साल में, पहली बार, किसी ने, date बताई है।', 'Itne saal mein, pehli baar, kisi ne, date batayi hai.', .8),
 N2('e1', 'Shopper को, repeat customer बनाने के लिए, सिर्फ़ तीन छोटी बातें।', 'Shopper ko, repeat customer banane ke liye, sirf 3 chhoti baatein.', 1.8),
 N2('e2', 'पहली। उनकी एक बात, note कीजिए। वही, जो उन्होंने, ख़ुद बताई हो। कोई private detail नहीं।', 'Pehli. Unki ek baat, note kijiye. Wahi, jo unhone, khud batayi ho. Koi private detail nahi.', .6),
 N2('e3', 'दूसरी। नाम लेकर, thank you बोलिए। नाम नहीं पता? तो politely, पूछ लीजिए।', 'Doosri. Naam lekar, thank you boliye. Naam nahi pata? Toh politely, poochh lijiye.', .7),
 N2('e4', 'तीसरी। बताइए, कि store में, नया क्या आ रहा है। और date वही बताइए, जो confirm हो।', 'Teesri. Bataiye, ki store mein, naya kya aa raha hai. Aur date wahi bataiye, jo confirm ho.', .7),
 N3('f1', 'Friday को, कविता फिर आईं।', 'Friday ko, Kavita phir aayin.', 1.5),
 R2('r2', 'Ma\'am, आप इतने साल से, आ रही हैं। और मैंने कभी, आपका नाम, नहीं पूछा।', 'Ma\'am, aap itne saal se, aa rahi hain. Aur maine kabhi, aapka naam, nahi poochha.', .8),
 K3('k5', 'मुझे आपका नाम, पहले दिन से पता है, रोहित। आपके badge पर लिखा है।', 'Mujhe aapka naam, pehle din se pata hai, Rohit. Aapke badge par likha hai.', 1.0),
 R2('r3', 'Thank you, कविता ma\'am। पीहू की cookies, मैंने अलग रख दी हैं। और next Sunday, इनका family pack भी, आ रहा है।', 'Thank you, Kavita ma\'am. Pihu ki cookies, maine alag rakh di hain. Aur next Sunday, inka family pack bhi, aa raha hai.', 1.8),
 N4('g1', 'आज अपने दो regular customers की, एक-एक बात, note कीजिए। और अगली बार, उनका नाम लेकर, thank you बोलिए।', 'Aaj apne 2 regular customers ki, ek-ek baat, note kijiye. Aur agli baar, unka naam lekar, thank you boliye.', 1.3),
 N4('h1', 'Parking में, आज, एक नया helper है।', 'Parking mein, aaj, ek naya helper hai.', 1.4),
 K3('k6', 'Thank you, मोनू।', 'Thank you, Monu.', .8),
 U1('u1', 'Ma\'am, आपको, मेरा नाम, कैसे पता?', 'Ma\'am, aapko, mera naam, kaise pata?', 1.1),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kavita': 'EPxOXSi3HI8SSCmHimu3', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'dev': 'ejEbxInt9RlLEamjv6DW', 'pihu': 'nUX4UWK0Tf1qh5zvFZWR', 'monu': 'RqadSoGRddCVWh9BG5oC'}
C, W_, F_ = '[calm] ', '[warmly] ', '[friendly] '
TAG = dict(a1=C, a2=C, a3=C, b1=W_, b2=W_, k1=C, r1='[quickly] ', c1=C, c2=W_, c3=C, v1='[cheerfully] ', k2='[surprised] ', v2=W_, v3=W_, k3=F_, v4=W_, v5=W_, p1='[curious] ', v6=F_, k4=W_, e1=F_, e2=F_, e3=F_, e4=F_, f1=W_, r2='[softly] ', k5=W_, r3=W_, g1=F_, h1=W_, k6=F_, u1='[surprised] ')
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'saleK', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.06 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Turning Shoppers into Repeat Customers", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Rohit": "Niraj", "Dev": "Ketan M", "Pihu": "Mini", "Monu": "Lone", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
