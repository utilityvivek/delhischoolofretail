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
KA, RO, DE, DO, PI, MO = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('kavita', 'rohit', 'dev', 'devo', 'pihu', 'monu')]
ck = lambda a: st('ck', far(a))
SHOTS = [
 # the most regular customer has no name
 shot({'at': 'a1'}, 'saleK', (1, 1.05), '50% 40%', [RO((far('a1'), 'calm')), KA((far('a1'), 'warm'))]),
 shot(A('a2', pad=-.30), 'kavc', (1, 1.05), '50% 40%', [KA((far('a2'), 'calm'))]),
 shot(A('a3', pad=-.30), 'devc', (1, 1.05), '50% 40%', [DE((far('a3'), 'warm'), (A('a3', 'पहला', .0), 'smile'))]),
 # Rohit knows everything but this
 shot(A('b1', pad=-.55), 'rohc', (1, 1.05), '50% 42%', [RO((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'shopping', -.30), 'saleK', (1.12, 1.18), '50% 45%', [RO((far('b1'), 'calm')), KA((far('b1'), 'calm'))]),
 shot(A('b1', 'बस', -.20), 'rohs', (1.02, 1.06), '50% 42%', [RO((far('b1'), 'calm'), (A('b1', 'नहीं', .0), 'worry'))]),
 shot(A('b2', 'embarrassing', -.90), 'rohs', (1.16, 1.22), '50% 30%', [RO((far('b2'), 'worry'), (A('b2', 'embarrassing', .1), 'sad'))]),
 shot(A('k1', pad=-.35), 'saleK', (1.02, 1.05), '50% 40%', [RO((far('k1'), 'calm')), KA((far('k1'), 'calm'), (A('k1', 'cookies', .0), 'ask'))]),
 shot(A('k1', E, .10), 'shlf', (1, 1.05), '50% 60%'),
 shot(A('r1', 'Next', -.15), 'saleK', (1.06, 1.09), '45% 40%', [RO((far('r1'), 'calm')), KA((far('r1'), 'calm'))]),
 shot(A('c1', pad=-.30), 'kavc', (1.03, 1.06), '50% 40%', [KA((far('c1'), 'ask'), (A('c1', 'question', .2), 'calm'))]),
 shot(A('c1', 'और', -.15), 'shlf', (1.06, 1.13), '50% 60%'),
 shot(A('c2', pad=-.30), 'rohc', (1.03, 1.08), '50% 42%', [RO((far('c2'), 'warm'), (A('c2', 'हमेशा', .0), 'smile'))]),
 shot(A('c3', pad=-.40), 'nst9', (1.33, 1.39), '50% 2%', fade=True),
 shot(A('c3', 'आज', -.25), 'kavc', (1.05, 1.12), '50% 40%', [KA((far('c3'), 'calm'), (A('c3', 'last', .0), 'sad'))]),
 # the first day of the new salesman
 shot(A('v1', pad=-.75), 'saleD', (1, 1.03), '50% 35%', [DE((far('v1'), 'warm')), KA((far('v1'), 'calm'))], fade=True),
 shot(A('v1', E, .15), 'kavc', (1, 1.05), '50% 40%', [KA((far('v1'), 'calm'), (A('k2', pad=-.35), 'ask'))]),
 shot(A('k2', E, .15), 'rohs', (1.04, 1.09), '50% 42%', [RO((far('k2'), 'calm'), (A('k2', E, .50), 'worry'))]),
 shot(A('k2', E, 1.25), 'devc', (1.04, 1.07), '50% 40%', [DE((far('k2'), 'calm'), (A('v2', pad=-.15), 'warm'))]),
 # until yesterday
 shot(A('v2', 'कल', -.20), 'trow', (1, 1.06), '45% 35%', [DO((far('v2'), 'warm'))], tone='flash'),
 shot(A('v3', pad=-.35), 'devc', (1.05, 1.09), '50% 40%', [DE((far('v3'), 'calm'), (A('v3', 'सिर्फ़', .0), 'warm'))]),
 shot(A('v3', 'सिर्फ़', -.18), 'kavc', (1.02, 1.07), '50% 40%', [KA((far('v3'), 'calm'), (A('v3', 'नाम', .0), 'warm'))]),
 shot(A('k3', pad=-.55), 'parkD', (1, 1.05), '50% 40%', [KA((far('k3'), 'warm')), DO((far('k3'), 'calm'), (A('k3', 'देव', .0), 'smile'))], tone='flash'),
 shot(A('v4', pad=-.35), 'saleD', (1.03, 1.06), '50% 35%', [DE((far('v4'), 'warm')), KA((far('v4'), 'warm'), (A('v4', 'नाम', .0), 'smile'))]),
 shot(A('v5', pad=-.35), 'devc', (1, 1.04), '50% 40%', [DE((far('v5'), 'warm'))]),
 shot(A('v5', 'parking', -.25), 'parkP', (1, 1.08), '45% 35%', [KA((far('v5'), 'warm'), (A('p1', E, .15), 'sad')), PI((far('v5'), 'calm'), (A('p1', pad=-.2), 'ask'), (A('p1', E, .35), 'sad'))], tone='flash'),
 shot(A('v6', pad=-.35), 'saleD', (1.05, 1.08), '45% 35%', [DE((far('v6'), 'warm')), KA((far('v6'), 'calm'), (A('v6', 'Friday', .1), 'ask'))]),
 shot(A('v6', 'मैंने', -.20), 'stok', (1, 1.05), '50% 55%', [st('d', far('v6'), A('v6', 'confirm', -.10)), st('ok', A('v6', 'confirm', -.10))]),
 shot(A('k4', pad=-.35), 'kavc', (1.02, 1.07), '50% 40%', [KA((far('k4'), 'calm'), (A('k4', 'पहली', .0), 'warm'), (A('k4', E, .05), 'smile'))]),
 shot(A('k4', E, .35), 'rohs', (1.06, 1.12), '50% 42%', [RO((far('k4'), 'calm'), (A('k4', E, .70), 'sad'))]),
 # three small things
 shot(A('e1', pad=-.50), 'saleD', (1, 1.03), '50% 35%', [DE((far('e1'), 'smile')), KA((far('e1'), 'smile'))], fade=True),
 shot(A('e1', 'सिर्फ़', -.25), 'devc', (1.04, 1.08), '50% 40%', [DE((far('e1'), 'warm'), (A('e1', E, -.2), 'smile'))], [term(A('e1', 'तीन', -.10), 'Repeat customer', '3 chhoti baatein', A('e2', pad=-.35))]),
 shot(A('e2', pad=-.35), 'note9', (1, 1.06), '50% 40%', [st('n1', A('e2', 'एक', -.10), A('e2', 'private', -.10)), st('n2', A('e2', 'private', -.10))]),
 shot(A('e3', pad=-.35), 'saleD', (1.08, 1.12), '50% 35%', [DE((far('e3'), 'warm')), KA((far('e3'), 'calm'), (A('e3', 'thank', .1), 'smile'))]),
 shot(A('e3', 'thank', .55), 'devc', (1, 1.03), '50% 40%', [DE((far('e3'), 'warm'))], [chip(A('e3', 'thank', .60), 'Naam + thank you', A('e3', 'पता', .30))]),
 shot(A('e3', 'तो', -.15), 'kavc', (1.03, 1.07), '50% 40%', [KA((far('e3'), 'warm'), (A('e3', 'पूछ', .0), 'smile'))]),
 shot(A('e4', pad=-.35), 'stok', (1, 1.08), '50% 50%', [st('d', A('e4', 'date', -.10), A('e4', 'confirm', -.10)), st('ok', A('e4', 'confirm', -.10))]),
 # Friday
 shot(A('f1', pad=-.60), 'shlf', (1, 1.05), '50% 60%', [st('full', far('f1'))], [chip(A('f1', pad=-.35), 'Friday', A('f1', 'कविता', -.25))], fade=True),
 shot(A('f1', 'कविता', -.25), 'saleK', (1, 1.03), '50% 40%', [ck('f1'), RO((far('f1'), 'calm')), KA((far('f1'), 'smile'))]),
 shot(A('r2', pad=-.35), 'rohs', (1, 1.03), '50% 42%', [RO((far('r2'), 'calm'))]),
 shot(A('r2', 'और', -.20), 'rohs', (1.17, 1.23), '50% 30%', [RO((far('r2'), 'calm'), (A('r2', 'नाम', .0), 'sad'))]),
 shot(A('r2', E, .20), 'kavc', (1, 1.06), '50% 40%', [KA((far('r2'), 'calm'), (A('k5', 'पहले', .0), 'warm'))]),
 shot(A('k5', 'रोहित', -.20), 'rohc', (1.02, 1.05), '50% 42%', [RO((far('k5'), 'calm'), (A('k5', 'रोहित', .25), 'worry'))]),
 shot(A('k5', 'आपके', -.18), 'bdg9', (1, 1.07), '50% 55%'),
 shot(A('k5', E, .20), 'rohc', (1.06, 1.11), '50% 42%', [RO((far('k5'), 'worry'), (A('k5', E, .75), 'warm'), (A('k5', E, 1.25), 'smile'))]),
 shot(A('r3', pad=-.30), 'saleK', (1.03, 1.06), '50% 40%', [ck('r3'), RO((far('r3'), 'warm')), KA((far('r3'), 'warm'), (A('r3', 'कविता', .1), 'smile'))]),
 shot(A('r3', 'पीहू', -.20), 'cook', (1, 1.03), '45% 60%'),
 shot(A('r3', 'और', -.15), 'rohc', (1, 1.03), '50% 42%', [RO((far('r3'), 'warm'))]),
 shot(A('r3', 'family', -.25), 'cook', (1.04, 1.09), '60% 60%', [st('fam', A('r3', 'family', -.05))]),
 # the practice
 shot(A('g1', pad=-.45), 'plan', (1, 1.05), '50% 40%', [st('p1', A('g1', 'एक-एक', -.10), A('g1', 'note', .0)), st('p2', A('g1', 'note', .0), A('g1', 'उनका', -.10)), st('p3', A('g1', 'उनका', -.10))], fade=True),
 # the car park again
 shot(A('h1', pad=-.65), 'parkM', (1, 1.05), '55% 40%', [KA((far('h1'), 'calm')), MO((far('h1'), 'calm'))], fade=True),
 shot(A('k6', pad=-.30), 'parkM', (1.16, 1.21), '35% 30%', [KA((far('k6'), 'warm'), (A('k6', E, .0), 'smile')), MO((far('k6'), 'calm'), (A('k6', E, .1), 'ask'))]),
 shot(A('u1', pad=-.35), 'parkM', (1.02, 1.05), '70% 40%', [KA((far('u1'), 'smile')), MO((far('u1'), 'ask'))]),
 shot(A('u1', E, .45), 'devc', (1, 1.07), '50% 40%', [DE((far('u1'), 'warm'), (A('u1', E, .85), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.06 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Turning Shoppers into Repeat Customers", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Rohit": "Niraj", "Dev": "Ketan M", "Pihu": "Mini", "Monu": "Lone", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
