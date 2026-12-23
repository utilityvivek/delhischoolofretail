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
 N1('a2', 'कभी, lunch break पर नहीं जाता। कभी, leave पर भी नहीं जाता।', 'Kabhi, lunch break par nahi jaata. Kabhi, leave par bhi nahi jaata.', .65),
 N1('a3', 'फिर भी, सबसे ज़्यादा items, वही sell करता है।', 'Phir bhi, sabse zyada items, wahi sell karta hai.', .65),
 N1('b1', 'यह mannequin। क्योंकि यह, सिर्फ़ shirt नहीं दिखाता। Complete look दिखाता है।', 'Yeh mannequin. Kyunki yeh, sirf shirt nahi dikhata. Complete look dikhata hai.', 1.3),
 N1('b2', 'और देव? उसके हर bill में, सिर्फ़ एक item होता था।', 'Aur Dev? Uske har bill mein, sirf ek item hota tha.', .7),
 N1('b3', 'उसे लगता था, कि second item suggest करना, customer पर pressure डालना है।', 'Use lagta tha, ki second item suggest karna, customer par pressure daalna hai.', .6),
 N1('c1', 'फिर, अंजलि आई। दो दिन बाद, उसका पहला interview था।', 'Phir, Anjali aayi. 2 din baad, uska pehla interview tha.', 1.2),
 A1('n1', 'मुझे, बिल्कुल यही look चाहिए। Complete.', 'Mujhe, bilkul yahi look chahiye. Complete.', .7),
 N1('c2', 'Coat, sweater, और muffler। पहली बार, देव के bill में, तीन items थे।', 'Coat, sweater, aur muffler. Pehli baar, Dev ke bill mein, 3 items the.', .8),
 N1('c3', 'पर fitting room का curtain, बहुत देर तक, close रहा।', 'Par fitting room ka curtain, bahut der tak, close raha.', 1.2),
 D1('v1', 'Ma\'am, सब ठीक है?', 'Ma\'am, sab theek hai?', 1.2),
 A2('n2', 'Mannequin पर, यह look, perfect लगता है। पर इसमें, मैं कहीं, दिख ही नहीं रही।', 'Mannequin par, yeh look, perfect lagta hai. Par isme, main kahin, dikh hi nahi rahi.', 2.6),
 D1('v2', 'Ma\'am, आपका interview, किस city में है?', 'Ma\'am, aapka interview, kis city mein hai?', 2.4),
 A2('n3', 'Chennai में।', 'Chennai mein.', .7),
 N2('d1', 'Chennai में, December में भी, गर्मी होती है। और यह, winter look था।', 'Chennai mein, December mein bhi, garmi hoti hai. Aur yeh, winter look tha.', 1.0),
 N2('d2', 'Store का best salesman, सब कुछ दिखा सकता है। पर एक question, नहीं पूछ सकता।', 'Store ka best salesman, sab kuch dikha sakta hai. Par ek question, nahi poochh sakta.', 1.1),
 N2('e1', 'Second item, fitting room के पास suggest कीजिए। वहाँ customer, ख़ुद को देख रहा होता है। और पहले, permission माँगिए।', 'Second item, fitting room ke paas suggest kijiye. Wahan customer, khud ko dekh raha hota hai. Aur pehle, permission maangiye.', 1.4),
 D2('v3', 'Ma\'am, क्या मैं, एक suggestion दे सकता हूँ?', 'Ma\'am, kya main, ek suggestion de sakta hoon?', .5),
 N2('e2', 'फिर तीन बातें, match कीजिए। Colour। Occasion। और season।', 'Phir 3 baatein, match kijiye. Colour. Occasion. Aur season.', .7),
 D2('v4', 'यह light blue shirt, आपने ख़ुद पसंद की थी। इसके साथ, navy colour, अच्छा लगेगा।', 'Yeh light blue shirt, aapne khud pasand ki thi. Iske saath, navy colour, achha lagega.', .8),
 D2('v5', 'Interview के लिए, blazer। और Chennai के लिए, light cotton।', 'Interview ke liye, blazer. Aur Chennai ke liye, light cotton.', .5),
 N2('e3', 'सिर्फ़ एक item। क्योंकि customer, mannequin नहीं है।', 'Sirf ek item. Kyunki customer, mannequin nahi hai.', .8),
 A2('n4', 'हाँ। अब, मैं दिख रही हूँ।', 'Haan. Ab, main dikh rahi hoon.', 2.6),
 N3('g1', 'आज, तीन complete looks बनाइए। हर look में, colour, occasion, और season, match कीजिए।', 'Aaj, 3 complete looks banaiye. Har look mein, colour, occasion, aur season, match kijiye.', 2.0),
 N3('h1', 'कुछ दिन बाद, एक customer, mannequin के सामने, रुक गए।', 'Kuch din baad, ek customer, mannequin ke saamne, ruk gaye.', 1.9),
 O1('o1', 'बेटा, यह complete look, मुझे मिल सकता है?', 'Beta, yeh complete look, mujhe mil sakta hai?', .9),
 D3('v6', 'जी, sir। पर पहले बताइए, आपको जाना कहाँ है?', 'Ji, sir. Par pehle bataiye, aapko jaana kahan hai?', .8),
 O1('o2', 'मेरी बेटी के, नए office।', 'Meri beti ke, naye office.', 1.5),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'dev': 'ejEbxInt9RlLEamjv6DW', 'anjali': 'u85ZUJcrmMUUrog2JcvZ', 'mohan': 'xZp4zaaBzoWhWxxrcAij'}
C, W_, F_ = '[calm] ', '[warmly] ', '[confident] '
TAG = dict(a1=C, a2=C, a3=C, b1=W_, b2=W_, b3=C, c1=W_, n1=F_, c2=W_, c3=C, v1=W_, n2=C, v2=W_, n3=C, d1=C, d2=C, e1=F_, v3=W_, e2=F_, v4=W_, v5=W_, e3=F_, n4=W_, g1=F_, h1=W_, o1=W_, v6=W_, o2=W_)
record(SLUG, lines, VO, TAG)
DE, AN, AW, AB, OM = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('dev', 'anjali', 'anjw', 'anjb', 'mohan')]
SHOTS = [
 # a salesman who never speaks: is it Dev?
 shot({'at': 'a1'}, 'devc', (1, 1.06), '50% 40%', [DE((far('a1'), 'calm'))]),
 shot(A('a2', pad=-.35), 'curt', (1, 1.05), '40% 45%', [DE((far('a2'), 'calm'))]),
 shot(A('a3', pad=-.35), 'cou', (1, 1.05), '50% 60%', [st('three', far('a3'))]),
 shot(A('b1', pad=-.35), 'manq', (1, 1.05), '50% 45%'),
 shot(A('b1', 'क्योंकि', -.20), 'form', (1, 1.05), '50% 50%'),
 shot(A('b1', 'Complete', -.25), 'manq', (1.18, 1.26), '50% 35%', [], [chip(A('b1', 'Complete', -.05), 'Complete look', A('b2', pad=-.35))]),
 shot(A('b2', pad=-.35), 'devc', (1.03, 1.06), '50% 40%', [DE((far('b2'), 'warm'))]),
 shot(A('b2', 'bill', -.35), 'cou', (1.02, 1.07), '50% 60%'),
 shot(A('b3', pad=-.35), 'curt', (1.10, 1.16), '28% 35%', [DE((far('b3'), 'calm'), (A('b3', 'pressure', -.1), 'worry'))]),
 # Anjali wants all of it
 shot(A('c1', pad=-.65), 'saleN', (1, 1.03), '50% 40%', [DE((far('c1'), 'warm')), AN((far('c1'), 'calm'), (A('c1', 'interview', -.1), 'warm'))], fade=True),
 shot(A('n1', pad=-.35), 'saleN', (1.20, 1.26), '92% 30%', [DE((far('n1'), 'calm')), AN((far('n1'), 'warm'), (A('n1', 'Complete', .1), 'smile'))]),
 shot(A('c2', pad=-.40), 'manq', (1.05, 1.10), '50% 40%'),
 shot(A('c2', 'पहली', -.25), 'cou', (1.03, 1.10), '50% 60%', [st('three', far('c2'))]),
 shot(A('c3', pad=-.60), 'curt', (1, 1.05), '40% 45%', [DE((far('c3'), 'warm'), (A('c3', 'देर', .0), 'worry'))], fade=True),
 shot(A('v1', pad=-.35), 'curt', (1.08, 1.11), '35% 38%', [DE((far('v1'), 'worry'))]),
 shot(A('v1', E, .45), 'mirw', (1, 1.05), '50% 40%', [AW((far('v1'), 'calm'), (A('v1', E, 1.3), 'worry'))]),
 shot(A('n2', pad=-.35), 'angw', (1, 1.03), '50% 40%', [AW((far('n2'), 'calm'))]),
 shot(A('n2', 'पर', -.25, n=2), 'angw', (1.14, 1.20), '50% 30%', [AW((far('n2'), 'calm'), (A('n2', 'दिख', -.1), 'sad'))]),
 shot(A('n2', E, .45), 'mirw', (1.06, 1.12), '50% 35%', [AW((far('n2'), 'sad'))]),
 shot(A('v2', pad=-.55), 'devc', (1, 1.04), '50% 40%', [DE((far('v2'), 'calm'), (A('v2', 'city', .0), 'warm'))]),
 shot(A('n3', pad=-.30), 'angw', (1.03, 1.05), '50% 40%', [AW((far('n3'), 'calm'), (A('n3', E, .05), 'ask'))]),
 shot(A('d1', pad=-.40), 'chen', (1, 1.06), '50% 50%'),
 shot(A('d1', 'winter', -.45), 'mirw', (1.02, 1.07), '50% 40%', [AW((far('d1'), 'worry'))]),
 shot(A('d2', pad=-.45), 'manq', (1.02, 1.06), '50% 42%'),
 shot(A('d2', 'पर', -.20), 'manq', (1.30, 1.38), '50% 16%'),
 # the method
 shot(A('e1', pad=-.60), 'curt', (1, 1.04), '45% 45%', [DE((far('e1'), 'warm'))], [term(A('e1', 'Second', -.10), 'Second item', 'Fitting room ke paas', A('e1', 'वहाँ', -.35))], fade=True),
 shot(A('e1', 'वहाँ', -.25), 'mirw', (1, 1.05), '50% 40%', [AW((far('e1'), 'calm'))]),
 shot(A('e1', 'पहले', -.35), 'devc', (1.04, 1.07), '50% 40%', [DE((far('e1'), 'calm'), (A('e1', 'permission', .0), 'warm'))], [chip(A('e1', 'permission', -.05), 'Permission', A('v3', pad=-.35))]),
 shot(A('v3', pad=-.30), 'curt', (1.06, 1.10), '35% 38%', [DE((far('v3'), 'warm'))]),
 shot(A('e2', pad=-.40), 'crd3', (1, 1.05), '50% 50%', [st('c', A('e2', 'Colour', -.15), A('e2', 'Occasion', -.15)), st('o', A('e2', 'Occasion', -.15), A('e2', 'season', -.15)), st('all', A('e2', 'season', -.15))]),
 shot(A('v4', pad=-.35), 'form', (1, 1.05), '50% 50%'),
 shot(A('v4', 'आपने', -.18), 'devc', (1.02, 1.05), '50% 40%', [DE((far('v4'), 'warm'))]),
 shot(A('v4', 'इसके', -.20), 'form', (1.05, 1.09), '50% 50%', [st('bl', A('v4', 'navy', -.10))], [chip(A('v4', 'navy', .0), 'Colour', A('v5', pad=-.35))]),
 shot(A('v5', pad=-.30), 'devc', (1.05, 1.07), '50% 40%', [DE((far('v5'), 'warm'))], [chip(A('v5', 'blazer', -.05), 'Occasion', A('v5', 'और', -.30))]),
 shot(A('v5', 'और', -.20), 'chen', (1.04, 1.09), '50% 50%'),
 shot(A('v5', 'light', -.15), 'form', (1.12, 1.17), '50% 60%', [st('bl', far('v5'))], [chip(A('v5', 'light', -.05), 'Season', A('e3', pad=-.35))]),
 shot(A('e3', pad=-.35), 'form', (1, 1.04), '50% 50%', [st('bl', far('e3'))], [chip(A('e3', 'एक', -.05), 'Sirf 1 item', A('e3', 'क्योंकि', -.30))]),
 shot(A('e3', 'क्योंकि', -.20), 'manq', (1.08, 1.13), '50% 38%'),
 shot(A('e3', E, .50), 'mirb', (1, 1.05), '50% 40%', [AB((far('e3'), 'calm'), (A('e3', E, 1.35), 'warm'))], fade=True),
 shot(A('n4', pad=-.40), 'angb', (1, 1.04), '50% 40%', [AB((far('n4'), 'warm'), (A('n4', 'दिख', .0), 'smile'))]),
 shot(A('n4', E, .40), 'mirb', (1.08, 1.13), '50% 36%', [AB((far('n4'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.55), 'plan', (1, 1.05), '50% 40%', [st('p1', A('g1', 'colour', -.10), A('g1', 'occasion', -.10)), st('p2', A('g1', 'occasion', -.10), A('g1', 'season', -.10)), st('p3', A('g1', 'season', -.10))], fade=True),
 # another customer in front of the mannequin
 shot(A('h1', pad=-.65), 'manp', (1, 1.05), '55% 45%', fade=True),
 shot(A('h1', 'mannequin', -.20), 'saleO', (1, 1.02), '50% 40%', [DE((far('h1'), 'calm')), OM((far('h1'), 'calm'))]),
 shot(A('o1', pad=-.35), 'mohanc', (1, 1.05), '50% 40%', [OM((far('o1'), 'warm'))]),
 shot(A('v6', pad=-.35), 'saleO', (1.03, 1.05), '45% 40%', [DE((far('v6'), 'smile')), OM((far('v6'), 'warm'))]),
 shot(A('v6', 'पर', -.18), 'devc', (1, 1.05), '50% 40%', [DE((far('v6'), 'warm'))]),
 shot(A('v6', E, .30), 'saleO', (1.20, 1.24), '88% 30%', [DE((far('v6'), 'warm')), OM((far('v6'), 'calm'), (A('v6', E, .75), 'warm'))]),
 shot(A('o2', pad=-.40), 'mohanc', (1.04, 1.12), '50% 40%', [OM((far('o2'), 'warm'), (A('o2', 'नए', .1), 'smile'))]),
 shot(A('o2', E, 1.40), 'manp', (1.02, 1.08), '55% 45%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.03 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Fashion: The Second Item", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Dev": "Ketan M", "Anjali": "Shivani", "Mohan ji": "Danish", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
