#!/usr/bin/env python3
# Selling Without Pressure, lesson 2: Suggesting the Right Product
# Nikhil suggests the shoes he loves himself and asks only for the size. They are a daughter's gift for the guard he greets every morning, who hides that he cannot wear them.
# python3 lessons/swp2.py [order]
from lessonkit import *
SLUG = 'suggest-the-right-product'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2 = V('nikhil', 'Nikhil', 'nikhil'), V('nikhil', 'Nikhil', 'nikhil2')
M1, M2 = V('mohan', 'Mohan ji', 'mohan'), V('mohan', 'Mohan ji', 'mohan2')
A1, A2 = V('anjali', 'Anjali', 'anjali'), V('anjali', 'Anjali', 'anjali2')
lines = [
 N1('a1', 'इस box में, बिल्कुल नए shoes हैं। एक बेटी ने, अपने पापा को gift किए हैं।', 'Is box mein, bilkul naye shoes hain. Ek beti ne, apne papa ko gift kiye hain.', .9),
 N1('a2', 'पापा हर सुबह, इन्हें देखते हैं।', 'Papa har subah, inhe dekhte hain.', .6),
 N1('a3', 'और हर सुबह, box वापस बंद कर देते हैं।', 'Aur har subah, box wapas band kar dete hain.', .5),
 M1('m1', 'Good morning, बेटा।', 'Good morning, beta.', 1.7),
 N1('b1', 'यह मोहन जी हैं। Mall के security guard। वो हर सुबह, निखिल को good morning कहते हैं।', 'Yeh Mohan ji hain. Mall ke security guard. Woh har subah, Nikhil ko good morning kehte hain.', .5),
 N1('b2', 'उस दिन store में, अंजलि आईं।', 'Us din store mein, Anjali aayin.', 1.2),
 A1('j1', 'मुझे gift के लिए, shoes चाहिए।', 'Mujhe gift ke liye, shoes chahiye.', .6),
 K1('n1', 'ज़रूर, ma\'am। कौन सा size चाहिए?', 'Zaroor, ma\'am. Kaunsa size chahiye?', .5),
 A1('j2', 'नौ number।', '9 number.', .4),
 K1('n2', 'Ma\'am, यह white shoes हमारे best seller हैं। मुझे भी, यही सबसे ज़्यादा पसंद हैं।', 'Ma\'am, yeh white shoes humare best seller hain. Mujhe bhi, yahi sabse zyada pasand hain.', .6),
 N1('b3', 'निखिल ने झूठ नहीं बोला था। उसने दिल से, अपने favourite shoes suggest किए। अंजलि ने, वही shoes ख़रीद लिए।', 'Nikhil ne jhooth nahi bola tha. Usne dil se, apne favourite shoes suggest kiye. Anjali ne, wahi shoes khareed liye.', .8),
 N2('c1', 'पाँच दिन बाद, निखिल ने देखा। मोहन जी अपने पुराने shoes पर, tape लगा रहे थे।', '5 din baad, Nikhil ne dekha. Mohan ji apne purane shoes par, tape laga rahe the.', 1.7),
 K1('n3', 'सर, आप नए shoes क्यों नहीं ख़रीद लेते?', 'Sir, aap naye shoes kyun nahi khareed lete?', .8),
 M1('m2', 'नए shoes हैं, बेटा। मेरी बेटी ने gift किए हैं। आपके ही store से।', 'Naye shoes hain, beta. Meri beti ne gift kiye hain. Aapke hi store se.', 1.0),
 M1('m3', 'बहुत सुंदर हैं। पर उनका sole पतला है, और मेरी duty पूरे दिन की है। शाम तक, पैर दुखने लगते हैं।', 'Bahut sundar hain. Par unka sole patla hai, aur meri duty poore din ki hai. Shaam tak, pair dukhne lagte hain.', 1.5),
 M1('m4', 'मेरी बेटी को, यह बात मत बताइएगा। वो बहुत ख़ुश थी।', 'Meri beti ko, yeh baat mat bataiyega. Woh bahut khush thi.', .9),
 K1('n4', 'मैंने उनसे, सिर्फ़ size पूछा था।', 'Maine unse, sirf size poocha tha.', 2.0),
 N3('d1', 'निखिल ने वो product suggest किया, जो उसे ख़ुद पसंद था। पर उसने customer की need नहीं पूछी।', 'Nikhil ne woh product suggest kiya, jo use khud pasand tha. Par usne customer ki need nahi poochi.', 1.6),
 N3('d2', 'इसलिए, एक suggestion से पहले, दो questions पूछिए।', 'Isliye, ek suggestion se pehle, 2 questions poochiye.', .7),
 N3('d3', 'पहला question। यह किसके लिए है?', 'Pehla question. Yeh kiske liye hai?', .8),
 N3('d4', 'दूसरा question। वो इसे, दिन में कैसे use करेंगे?', 'Doosra question. Woh ise, din mein kaise use karenge?', .8),
 N3('d5', 'फिर, दो options दिखाइए। दोनों options, customer की need से match होने चाहिए।', 'Phir, 2 options dikhaiye. Dono options, customer ki need se match hone chahiye.', .9),
 N3('d6', 'और दोनों में से, एक option recommend कीजिए। साथ में, उसका reason भी बताइए।', 'Aur dono mein se, ek option recommend kijiye. Saath mein, uska reason bhi bataiye.', .8),
 N4('e1', 'अगले हफ़्ते, अंजलि वही box लेकर, store में आईं।', 'Agle hafte, Anjali wahi box lekar, store mein aayin.', 1.6),
 A2('j3', 'यह shoes, मैंने gift किए थे। पर यह, एक दिन भी use नहीं हुए।', 'Yeh shoes, maine gift kiye the. Par yeh, ek din bhi use nahi hue.', .7),
 N4('e2', 'निखिल को reason पता था। पर उसने, मोहन जी की बात नहीं बताई। उसने, दो questions पूछे।', 'Nikhil ko reason pata tha. Par usne, Mohan ji ki baat nahi batayi. Usne, 2 questions pooche.', 1.0),
 K2('n5', 'Ma\'am, यह shoes किसके लिए हैं?', 'Ma\'am, yeh shoes kiske liye hain?', .7),
 A2('j4', 'मेरे पापा के लिए।', 'Mere papa ke liye.', .4),
 K2('n6', 'और वो इन्हें, दिन में कैसे use करेंगे?', 'Aur woh inhe, din mein kaise use karenge?', .5),
 A2('j5', 'वो security guard हैं। उनकी duty, पूरे दिन की होती है।', 'Woh security guard hain. Unki duty, poore din ki hoti hai.', .5),
 A2('j6', 'मैंने यह, सोचा ही नहीं था।', 'Maine yeh, socha hi nahi tha.', 1.9),
 K2('n7', 'Ma\'am, यह दो options हैं। मैं, यह black shoes recommend करूँगा। क्योंकि इनका sole cushioned है। जिससे पापा को, duty पर ज़्यादा आराम मिलेगा।', 'Ma\'am, yeh 2 options hain. Main, yeh black shoes recommend karunga. Kyunki inka sole cushioned hai. Jisse papa ko, duty par zyada aaram milega.', 1.3),
 N4('e3', 'हरप्रीत सर ने, bill और shoes check किए। फिर उन्होंने, exchange approve किया।', 'Harpreet sir ne, bill aur shoes check kiye. Phir unhone, exchange approve kiya.', .9),
 N4('f1', 'अपनी अगली शिफ़्ट पर, तीन customers को product suggest कीजिए। पर suggestion से पहले, हर customer से, दो questions पूछिए।', 'Apni agli shift par, 3 customers ko product suggest kijiye. Par suggestion se pehle, har customer se, 2 questions poochiye.', 1.5),
 M2('m5', 'बेटा, आपने मेरी बेटी को, कुछ बताया था?', 'Beta, aapne meri beti ko, kuch bataya tha?', 1.7),
 K2('n8', 'नहीं, सर। मैंने सिर्फ़, दो questions पूछे थे।', 'Nahi, sir. Maine sirf, 2 questions pooche the.', .8),
 M2('m6', 'आज पूरे दिन, मुझे अपने shoes, एक बार भी याद नहीं आए।', 'Aaj poore din, mujhe apne shoes, ek baar bhi yaad nahi aaye.', 1.6),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "nikhil": "sd5bV3QomAJtiGe812sZ", "mohan": "xZp4zaaBzoWhWxxrcAij", "anjali": "u85ZUJcrmMUUrog2JcvZ"}
TAG = {'a1': '[calm] ', 'a3': '[serious] ', 'm1': '[warmly] ', 'b1': '[warmly] ', 'b2': '[calm] ', 'j1': '[warmly] ', 'n1': '[warmly] ', 'j2': '[calm] ', 'n2': '[confident] ', 'b3': '[calm] ', 'c1': '[calm] ', 'n3': '[calm] ', 'm2': '[warmly] ', 'm3': '[calm] ', 'm4': '[serious] ', 'n4': '[serious] ', 'd1': '[calm] ', 'd2': '[confident] ', 'd3': '[confident] ', 'd4': '[confident] ', 'd5': '[confident] ', 'd6': '[confident] ', 'e1': '[calm] ', 'j3': '[calm] ', 'e2': '[calm] ', 'n5': '[warmly] ', 'j4': '[warmly] ', 'n6': '[calm] ', 'j5': '[calm] ', 'j6': '[serious] ', 'n7': '[warmly] ', 'e3': '[calm] ', 'f1': '[confident] ', 'm5': '[calm] ', 'n8': '[warmly] ', 'm6': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI = lambda *m, **k: who_('nikhilstaff', *m, **k); MJ = lambda *m, **k: who_('mohan', *m, **k); AN = lambda *m, **k: who_('anjali', *m, **k)
SHOTS = [
 # new shoes that nobody wears
 shot({'at': 'a1'}, 'sbox', (1, 1.06), '50% 55%'),
 shot(A('a2', pad=-.40), 'sbox', (1.12, 1.18), '48% 60%'),
 shot(A('a3', pad=-.35), 'sbox', (1.02, 1.06), '50% 55%', [thing('lid', 1250, -420, [A('a3', 'box', -.45, x=0, y=0, dur=1.1)])]),
 # the guard, every morning
 shot(A('m1', pad=-.90), 'gate', (1, 1.04), '50% 45%', [NI((far('m1'), 'warm')), MJ((far('m1'), 'warm'))], [chip(A('m1', pad=-.6), 'Kuch din pehle')], fade=True),
 shot(A('b1', pad=-.25), 'mohanc', (1, 1.05), '50% 42%', [MJ((far('b1'), 'warm'), (A('b1', 'guard', .3), 'smile'))]),
 shot(A('b1', 'वो', -.20), 'gate', (1.04, 1.09), '45% 42%', [NI((far('b1'), 'warm'), (A('b1', 'good', .2), 'smile')), MJ((far('b1'), 'smile'))]),
 # one question: the size
 shot(A('b2', pad=-.70), 'shoea', (1, 1.03), '50% 45%', [NI((far('b2'), 'calm')), AN((far('b2'), 'calm'))], fade=True),
 shot(A('j1', pad=-.25), 'anj', (1, 1.04), '50% 42%', [AN((far('j1'), 'warm'))]),
 shot(A('n1', pad=-.30), 'shoea', (1.03, 1.07), '45% 42%', [NI((far('n1'), 'warm')), AN((far('n1'), 'warm'))]),
 shot(A('n2', pad=-.35), 'serves', (1, 1.05), '50% 40%', [NI((far('n2'), 'warm'), seqs=[G('g', 'n2', 'यह', -.1)])]),
 shot(A('n2', 'मुझे', -.25), 'nik', (1, 1.04), '50% 42%', [NI((far('n2'), 'warm'))]),
 shot(A('b3', pad=-.45), 'whitep', (1, 1.06), '45% 52%'),
 shot(A('b3', 'अंजलि', -.25), 'givebx', (1, 1.04), '50% 50%', [thing('bx', -1300, 40, [A('b3', 'अंजलि', -.20, x=0, y=0, dur=.9)])]),
 shot(A('b3', E, -.35), 'shoea', (1.02, 1.05), '55% 42%', [NI((far('b3'), 'smile')), AN((far('b3'), 'smile'))]),
 # tape on the old shoes
 shot(A('c1', pad=-.80), 'gate', (1, 1.03), '50% 45%', [NI((far('c1'), 'calm')), MJ((far('c1'), 'calm'))], [chip(A('c1', pad=-.5), '5 din baad')], fade=True),
 shot(A('c1', 'मोहन', -.20), 'oldsh', (1, 1.07), '45% 55%', [thing('hand', -900, -160, [A('c1', 'मोहन', .10, x=0, y=0, dur=1.0)])]),
 shot(A('n3', pad=-.35), 'nikg', (1, 1.04), '50% 42%', [NI((far('n3'), 'calm'))]),
 shot(A('m2', pad=-.50), 'mohanc', (1, 1.05), '50% 42%', [MJ((far('m2'), 'warm'))]),
 shot(A('m2', 'आपके', -.25), 'gate', (1.05, 1.10), '45% 42%', [NI((far('m2'), 'calm'), (A('m2', 'store', .1), 'worry')), MJ((far('m2'), 'warm'))]),
 shot(A('m3', pad=-.60), 'mohanc', (1.03, 1.08), '50% 42%', [MJ((far('m3'), 'warm'), (A('m3', 'पर', .0), 'calm'))]),
 shot(A('m3', 'शाम', -.25), 'oldsh', (1.08, 1.13), '55% 60%'),
 shot(A('m4', pad=-.45), 'mohanc', (1.05, 1.12), '50% 42%', [MJ((far('m4'), 'calm'), (A('m4', 'वो', .0), 'sad'))]),
 shot(A('n4', pad=-1.30), 'nikg', (1.02, 1.11), '50% 42%', [NI((far('n4'), 'worry'), (A('n4', 'सिर्फ़', -.1), 'sad'))]),
 # two questions, two options, one recommendation
 shot(A('d1', pad=-.80), 'whitep', (1.04, 1.09), '45% 52%', fade=True),
 shot(A('d1', 'पर', -.20), 'nik', (1, 1.04), '50% 42%', [NI((far('d1'), 'calm'))]),
 shot(A('d2', pad=-.45), 'qcard', (1, 1.03), '50% 45%', over=[chip(A('d2', 'दो', -.1), 'Pehle 2 questions')]),
 shot(A('d3', pad=-.50), 'qcard', (1.03, 1.07), '50% 45%', [st('q1', A('d3', 'यह', -.05))]),
 shot(A('d4', pad=-.50), 'qcard', (1.05, 1.10), '50% 62%', [st('q1', far('d4')), st('q2', A('d4', 'वो', -.05))]),
 shot(A('d5', pad=-.55), 'opts', (1, 1.05), '50% 50%', [st('one', A('d5', 'दो', -.05)), st('two', A('d5', 'options', .05))], [chip(A('d5', 'दो', -.1), '2 options')]),
 shot(A('d6', pad=-.50), 'opts', (1.03, 1.09), '65% 52%', [st('two', far('d6')), st('rec', A('d6', 'recommend', -.05))], [chip(A('d6', 'reason', -.1), '1 recommendation + reason')]),
 # the box comes back
 shot(A('e1', pad=-.85), 'meets', (1, 1.04), '50% 45%', [NI((far('e1'), 'warm')), AN((far('e1'), 'calm'))], [chip(A('e1', pad=-.5), 'Agle hafte')], fade=True),
 shot(A('j3', pad=-.35), 'anj', (1, 1.05), '50% 42%', [AN((far('j3'), 'calm'), (A('j3', 'पर', .0), 'sad'))]),
 shot(A('e2', pad=-.50), 'nik', (1, 1.05), '50% 42%', [NI((far('e2'), 'worry'))]),
 shot(A('e2', 'उसने', -.20, n=2), 'meets', (1.03, 1.06), '45% 42%', [NI((far('e2'), 'calm')), AN((far('e2'), 'sad'))]),
 shot(A('n5', pad=-.35), 'nik', (1.02, 1.05), '50% 42%', [NI((far('n5'), 'warm'))]),
 shot(A('j4', pad=-.20), 'anj', (1.02, 1.05), '50% 42%', [AN((far('j4'), 'warm'))]),
 shot(A('n6', pad=-.25), 'meets', (1.04, 1.08), '40% 42%', [NI((far('n6'), 'calm')), AN((far('n6'), 'calm'))]),
 shot(A('j5', pad=-.25), 'anj', (1.02, 1.06), '50% 42%', [AN((far('j5'), 'warm'), (A('j5', 'पूरे', .1), 'calm'), (A('j5', E, .0), 'worry'))]),
 shot(A('j5', E, .45), 'meets', (1.10, 1.13), '70% 45%', [NI((far('j5'), 'calm')), AN((far('j5'), 'sad'))]),
 shot(A('j6', pad=-.50), 'anj', (1.05, 1.11), '50% 42%', [AN((far('j6'), 'worry'), (A('j6', 'सोचा', .0), 'sad'))]),
 # the right pair
 shot(A('n7', pad=-.80), 'opts', (1, 1.03), '50% 50%', [st('two', far('n7'))]),
 shot(A('n7', 'मैं', -.25), 'nik', (1, 1.04), '50% 42%', [NI((far('n7'), 'warm'))]),
 shot(A('n7', 'क्योंकि', -.25), 'opts', (1.10, 1.16), '80% 45%', [st('two', far('n7')), st('rec', A('n7', 'cushioned', -.05))]),
 shot(A('n7', 'जिससे', -.25), 'meets', (1.02, 1.07), '50% 42%', [NI((far('n7'), 'warm')), AN((far('n7'), 'calm'), (A('n7', 'आराम', .0), 'smile'))]),
 shot(A('e3', pad=-.45), 'harsolo', (1, 1.04), '50% 42%', [who_('harpreet', (far('e3'), 'calm'), (A('e3', 'exchange', .0), 'warm'))]),
 # your shift
 shot(A('f1', pad=-.75), 'work3', (1, 1.05), '50% 48%', [st('w3', A('f1', 'suggestion', -.1), A('f1', 'customer', -.1)), st('w6', A('f1', 'customer', -.1), A('f1', 'questions', -.1)), st('w9', A('f1', 'questions', -.1)), thing('pen', 900, 420, [A('f1', 'suggestion', -1.2, x=0, y=0, dur=.8), A('f1', 'suggestion', .25, x=20, y=150, dur=.6), A('f1', 'customer', .2, x=40, y=300, dur=.6), A('f1', 'questions', .3, x=950, y=520, dur=.8)], d=.6)], [chip(A('f1', 'तीन', -.1), '3 customers')], fade=True),
 # one evening at the gate
 shot(A('m5', pad=-1.0), 'gateev', (1, 1.04), '50% 45%', [NI((far('m5'), 'warm')), MJ((far('m5'), 'calm'))], fade=True),
 shot(A('n8', pad=-.45), 'gateev', (1.06, 1.11), '35% 42%', [NI((far('n8'), 'calm'), (A('n8', 'questions', .0), 'warm')), MJ((far('n8'), 'calm'))]),
 shot(A('m6', pad=-1.05), 'moev', (1, 1.05), '50% 42%', [MJ((far('m6'), 'calm'), (A('m6', pad=-.4), 'warm'))]),
 shot(A('m6', 'एक', -.25), 'feet', (1, 1.08), '50% 65%'),
 shot(A('m6', E, .75), 'gateev', (1.02, 1.06), '50% 42%', [NI((far('m6'), 'smile')), MJ((far('m6'), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Suggesting the Right Product", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 3.0, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Mohan ji": "Danish", "Anjali": "Shivani", "ids": VO, "model": "eleven_v4, one take each"}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
