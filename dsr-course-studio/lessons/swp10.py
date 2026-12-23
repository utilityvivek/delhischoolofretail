#!/usr/bin/env python3
# Selling Without Pressure, lesson 10: "Fashion: The Second Item"
# The best salesman of the store never says a word: the mannequin, because it shows a complete look. Anjali buys its whole look for her first interview,
# and cannot find herself in the mirror. The mannequin never asked where she is going. Dev asks, and adds one single item.
# python3 lessons/swp10.py [order]
from lessonkit import *
SLUG = 'fashion-second-item'
N1, N2, N3 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3')]
D1, D2, D3 = [V('dev', 'Dev', 'dev' + s) for s in ('', '2', '3')]
A1, A2 = [V('anjali', 'Anjali', 'anjali' + s) for s in ('', '2')]
O1 = V('mohan', 'Mohan ji', 'mohan')
lines = [
 N1('a1', 'इस store में, एक salesman है, जो कभी कुछ नहीं बोलता।', 'Is store mein, ek salesman hai, jo kabhi kuch nahi bolta.', .9),
 N1('a2', 'कभी, lunch break पर नहीं जाता। कभी, leave पर भी नहीं जाता।', 'Kabhi, lunch break par nahi jaata. Kabhi, leave par bhi nahi jaata.', .5),
 N1('a3', 'फिर भी, सबसे ज़्यादा items, वही sell करता है।', 'Phir bhi, sabse zyada items, wahi sell karta hai.', .5),
 N1('b1', 'यह mannequin। क्योंकि यह, सिर्फ़ shirt नहीं दिखाता। Complete look दिखाता है।', 'Yeh mannequin. Kyunki yeh, sirf shirt nahi dikhata. Complete look dikhata hai.', 1.3),
 N1('b2', 'और देव? उसके हर bill में, सिर्फ़ एक item होता था।', 'Aur Dev? Uske har bill mein, sirf ek item hota tha.', .7),
 N1('b3', 'उसे लगता था, कि second item suggest करना, customer पर pressure डालना है।', 'Use lagta tha, ki second item suggest karna, customer par pressure daalna hai.', .6),
 N1('c1', 'फिर, अंजलि आई। दो दिन बाद, उसका पहला interview था।', 'Phir, Anjali aayi. 2 din baad, uska pehla interview tha.', 1.2),
 A1('n1', 'मुझे, बिल्कुल यही look चाहिए। Complete.', 'Mujhe, bilkul yahi look chahiye. Complete.', .7),
 N1('c2', 'Coat, sweater, और muffler। पहली बार, देव के bill में, तीन items थे।', 'Coat, sweater, aur muffler. Pehli baar, Dev ke bill mein, 3 items the.', .8),
 N1('c3', 'पर fitting room का curtain, बहुत देर तक, close रहा।', 'Par fitting room ka curtain, bahut der tak, close raha.', .9),
 D1('v1', 'Ma\'am, सब ठीक है?', 'Ma\'am, sab theek hai?', 1.2),
 A2('n2', 'Mannequin पर, यह look, perfect लगता है। पर इसमें, मैं कहीं, दिख ही नहीं रही।', 'Mannequin par, yeh look, perfect lagta hai. Par isme, main kahin, dikh hi nahi rahi.', 1.8),
 D1('v2', 'Ma\'am, आपका interview, किस city में है?', 'Ma\'am, aapka interview, kis city mein hai?', 2.4),
 A2('n3', 'Chennai में।', 'Chennai mein.', .7),
 N2('d1', 'Chennai में, December में भी, गर्मी होती है। और यह, winter look था।', 'Chennai mein, December mein bhi, garmi hoti hai. Aur yeh, winter look tha.', 1.0),
 N2('d2', 'Store का best salesman, सब कुछ दिखा सकता है। पर एक question, नहीं पूछ सकता।', 'Store ka best salesman, sab kuch dikha sakta hai. Par ek question, nahi poochh sakta.', .8),
 N2('e1', 'Second item, fitting room के पास suggest कीजिए। वहाँ customer, ख़ुद को देख रहा होता है। और पहले, permission माँगिए।', 'Second item, fitting room ke paas suggest kijiye. Wahan customer, khud ko dekh raha hota hai. Aur pehle, permission maangiye.', 1.4),
 D2('v3', 'Ma\'am, क्या मैं, एक suggestion दे सकता हूँ?', 'Ma\'am, kya main, ek suggestion de sakta hoon?', .5),
 N2('e2', 'फिर तीन बातें, match कीजिए। Colour। Occasion। और season।', 'Phir 3 baatein, match kijiye. Colour. Occasion. Aur season.', .7),
 D2('v4', 'यह light blue shirt, आपने ख़ुद पसंद की थी। इसके साथ, navy colour, अच्छा लगेगा।', 'Yeh light blue shirt, aapne khud pasand ki thi. Iske saath, navy colour, achha lagega.', .8),
 D2('v5', 'Interview के लिए, blazer। और Chennai के लिए, light cotton।', 'Interview ke liye, blazer. Aur Chennai ke liye, light cotton.', .5),
 N2('e3', 'सिर्फ़ एक item। क्योंकि customer, mannequin नहीं है।', 'Sirf ek item. Kyunki customer, mannequin nahi hai.', .8),
 A2('n4', 'हाँ। अब, मैं दिख रही हूँ।', 'Haan. Ab, main dikh rahi hoon.', 1.8),
 N3('g1', 'आज, तीन complete looks बनाइए। हर look में, colour, occasion, और season, match कीजिए।', 'Aaj, 3 complete looks banaiye. Har look mein, colour, occasion, aur season, match kijiye.', 1.8),
 N3('h1', 'कुछ दिन बाद, एक customer, mannequin के सामने, रुक गए।', 'Kuch din baad, ek customer, mannequin ke saamne, ruk gaye.', 1.5),
 O1('o1', 'बेटा, यह complete look, मुझे मिल सकता है?', 'Beta, yeh complete look, mujhe mil sakta hai?', .9),
 D3('v6', 'जी, sir। पर पहले बताइए, आपको जाना कहाँ है?', 'Ji, sir. Par pehle bataiye, aapko jaana kahan hai?', .8),
 O1('o2', 'मेरी बेटी के, नए office।', 'Meri beti ke, naye office.', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'dev': 'ejEbxInt9RlLEamjv6DW', 'anjali': 'u85ZUJcrmMUUrog2JcvZ', 'mohan': 'xZp4zaaBzoWhWxxrcAij'}
C, W_, F_ = '[calm] ', '[warmly] ', '[confident] '
TAG = dict(a1=C, a2=C, a3=C, b1=W_, b2=W_, b3=C, c1=W_, n1=F_, c2=W_, c3=C, v1=W_, n2=C, v2=W_, n3=C, d1=C, d2=C, e1=F_, v3=W_, e2=F_, v4=W_, v5=W_, e3=F_, n4=W_, g1=F_, h1=W_, o1=W_, v6=W_, o2=W_)
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'manq', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Fashion: The Second Item", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Dev": "Ketan M", "Anjali": "Shivani", "Mohan ji": "Danish", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
