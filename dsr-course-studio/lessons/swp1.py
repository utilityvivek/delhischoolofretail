#!/usr/bin/env python3
# Selling Without Pressure, lesson 1: Sell Benefits, Not Features
# Nikhil once had no answer for a customer, so he learns every specification by heart. His perfect answer hides the one thing Sharma ji needed.
# python3 lessons/swp1.py [order]
from lessonkit import *
SLUG = 'sell-benefits-not-features'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2 = V('nikhil', 'Nikhil', 'nikhil'), V('nikhil', 'Nikhil', 'nikhil2')
X1, X2 = V('sharmaji', 'Sharma ji', 'sharmaji'), V('sharmaji', 'Sharma ji', 'sharmaji2')
lines = [
 N1('a1', 'निखिल ने इस kettle के बारे में, सब कुछ सही बताया।', 'Nikhil ne is kettle ke baare mein, sab kuch sahi bataya.', .9),
 N1('a2', 'एक भी बात ग़लत नहीं थी।', 'Ek bhi baat galat nahi thi.', .5),
 N1('a3', 'फिर भी, शर्मा जी kettle ख़रीदे बिना चले गए।', 'Phir bhi, Sharma ji kettle khareede bina chale gaye.', .7),
 N1('b1', 'पहले हफ़्ते में, एक customer ने निखिल से एक question पूछा था। निखिल के पास, उसका answer नहीं था।', 'Pehle hafte mein, ek customer ne Nikhil se ek question poocha tha. Nikhil ke paas, uska answer nahi tha.', 1.4),
 N1('b2', 'उस दिन से वो हर रात, product brochures याद करने लगा। ताकि कोई भी customer, answer के बिना वापस न जाए।', 'Us din se woh har raat, product brochures yaad karne laga. Taaki koi bhi customer, answer ke bina wapas na jaaye.', .8),
 X1('s1', 'बेटा, मुझे घर के लिए, एक electric kettle चाहिए।', 'Beta, mujhe ghar ke liye, ek electric kettle chahiye.', 1.5),
 K1('n1', 'सर, यह kettle पंद्रह सौ watt की है। Capacity, डेढ़ litre। Food grade steel body। Concealed heating element। और, auto cut-off।', 'Sir, yeh kettle 1,500 watt ki hai. Capacity, 1.5 litre. Food grade steel body. Concealed heating element. Aur, auto cut-off.', .6),
 N1('c1', 'निखिल ने उन्हें brochure भी दिया। शर्मा जी smile करते रहे। निखिल को लगा, वो सब समझ गए हैं।', 'Nikhil ne unhe brochure bhi diya. Sharma ji smile karte rahe. Nikhil ko laga, woh sab samajh gaye hain.', .8),
 X1('s2', 'अच्छा। मैं, सोचकर बताऊँगा।', 'Achha. Main, sochkar bataunga.', .8),
 N2('c2', 'उस शाम निखिल को, kettle के पास, वही brochure मिला।', 'Us shaam Nikhil ko, kettle ke paas, wahi brochure mila.', 1.8),
 N2('c3', 'Auto cut-off पर, pen से एक circle बना था। और साथ में, एक question mark।', 'Auto cut-off par, pen se ek circle bana tha. Aur saath mein, ek question mark.', .8),
 N2('c4', 'उसी सुबह, शर्मा जी के घर पर, चाय का बर्तन जल गया था। वो, gas बंद करना भूल गए थे।', 'Usi subah, Sharma ji ke ghar par, chai ka bartan jal gaya tha. Woh, gas band karna bhool gaye the.', 2.4),
 N2('c5', 'जो feature उन्हें चाहिए था, निखिल ने वो बताया था। पर उसका मतलब, नहीं बताया था।', 'Jo feature unhe chahiye tha, Nikhil ne woh bataya tha. Par uska matlab, nahi bataya tha.', 1.2),
 K1('n2', 'मैंने kettle के बारे में, सब बता दिया। पर उनके काम की बात, नहीं बताई।', 'Maine kettle ke baare mein, sab bata diya. Par unke kaam ki baat, nahi batayi.', 1.3),
 N3('d1', 'Feature बताता है, कि product में क्या है। Benefit बताता है, कि customer को उससे क्या मिलेगा।', 'Feature batata hai, ki product mein kya hai. Benefit batata hai, ki customer ko usse kya milega.', 1.6),
 N3('d2', 'दोनों को जोड़ने के लिए, यह line याद रखिए। So you can. यानी, जिससे आप।', 'Dono ko jodne ke liye, yeh line yaad rakhiye. So you can. Yaani, jisse aap.', .9),
 N3('d3', 'Step number one. Feature को, आसान words में बताइए। पानी boil होते ही, kettle अपने आप off हो जाती है।', 'Step number one. Feature ko, aasaan words mein bataiye. Paani boil hote hi, kettle apne aap off ho jaati hai.', 1.0),
 N3('d4', 'Step number two. उसका benefit बताइए। जिससे आपको, बार-बार check नहीं करना पड़ता।', 'Step number two. Uska benefit bataiye. Jisse aapko, baar-baar check nahi karna padta.', .9),
 N3('d5', 'Step number three. पूरी list मत बताइए। वही benefit बताइए, जो इस customer के काम का है।', 'Step number three. Poori list mat bataiye. Wahi benefit bataiye, jo is customer ke kaam ka hai.', .9),
 N3('d6', 'और हर दिन, सिर्फ़ तीन products सीखिए। हर product की, एक benefit line के साथ।', 'Aur har din, sirf 3 products seekhiye. Har product ki, ek benefit line ke saath.', 1.0),
 N4('e1', 'दो दिन बाद, शर्मा जी फिर से store में आए। इस बार निखिल ने, brochure नहीं दिया।', '2 din baad, Sharma ji phir se store mein aaye. Is baar Nikhil ne, brochure nahi diya.', 1.6),
 K2('n3', 'सर, पानी boil होते ही, यह kettle अपने आप off हो जाती है। जिससे आपको, बार-बार check नहीं करना पड़ता।', 'Sir, paani boil hote hi, yeh kettle apne aap off ho jaati hai. Jisse aapko, baar-baar check nahi karna padta.', .9),
 X2('s3', 'बेटा, परसों मेरी चाय का बर्तन जल गया था। मैंने घर पर, किसी को नहीं बताया।', 'Beta, parson meri chai ka bartan jal gaya tha. Maine ghar par, kisi ko nahi bataya.', 2.2),
 X2('s4', 'मुझे, यही kettle चाहिए।', 'Mujhe, yahi kettle chahiye.', 1.3),
 N4('f1', 'अपनी अगली शिफ़्ट पर, पाँच products चुनिए। और हर product के लिए, एक benefit line लिखिए।', 'Apni agli shift par, 5 products chuniye. Aur har product ke liye, ek benefit line likhiye.', 1.8),
 X2('s5', 'बेटा, एक question और। यह पंद्रह सौ watt का मतलब, क्या है?', 'Beta, ek question aur. Yeh 1,500 watt ka matlab, kya hai?', 1.5),
 K2('n4', 'पानी जल्दी boil होता है, सर। जिससे आपको, चाय के लिए ज़्यादा wait नहीं करना पड़ता।', 'Paani jaldi boil hota hai, sir. Jisse aapko, chai ke liye zyada wait nahi karna padta.', .9),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "nikhil": "sd5bV3QomAJtiGe812sZ", "sharmaji": "PboFIQ6kckfADmG3UQYF"}
TAG = {'a1': '[calm] ', 'a3': '[serious] ', 'b1': '[calm] ', 'b2': '[warmly] ', 's1': '[warmly] ', 'n1': '[confident] ', 'c1': '[calm] ', 's2': '[calm] ', 'c2': '[calm] ', 'c3': '[serious] ', 'c4': '[serious] ', 'c5': '[calm] ', 'n2': '[serious] ', 'd1': '[confident] ', 'd2': '[confident] ', 'd3': '[confident] ', 'd4': '[confident] ', 'd5': '[confident] ', 'd6': '[warmly] ', 'e1': '[calm] ', 'n3': '[warmly] ', 's3': '[calm] ', 's4': '[warmly] ', 'f1': '[confident] ', 's5': '[warmly] ', 'n4': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI = lambda *m, **k: who_('nikhilstaff', *m, **k); SH = lambda *m, **k: who_('sharmaji', *m, **k)
SHOTS = [
 # everything he said was right
 shot({'at': 'a1'}, 'ket', (1, 1.05), '50% 48%'),
 shot(A('a1', 'सब', -.20), 'servek', (1, 1.04), '50% 40%', [NI((far('a1'), 'warm'), seqs=[G('g', 'a1', 'सब', -.05)])]),
 shot(A('a3', pad=-.40), 'leave', (1, 1.05), '40% 45%', [NI((far('a3'), 'warm'), (A('a3', 'बिना', -.1), 'worry')), SH((far('a3'), 'calm'))]),
 # the question he could not answer
 shot(A('b1', pad=-.75), 'servek', (1.02, 1.07), '50% 36%', [NI((far('b1'), 'calm'), (A('b1', 'question', .1), 'worry'))], [chip(A('b1', pad=-.4), 'Pehla hafta')], fade=True),
 shot(A('b1', 'निखिल', -.20, n=2), 'nik', (1, 1.05), '50% 42%', [NI((far('b1'), 'sad'))]),
 shot(A('b2', pad=-.45), 'night1', (1, 1.05), '50% 45%', [who_('nikhome', (far('b2'), 'calm'))], fade=True),
 shot(A('b2', 'product', -.15), 'bnight', (1, 1.05), '50% 50%', [thing('finger', 620, 420, [A('b2', 'product', -.10, x=0, y=0, dur=.8), A('b2', 'लगा', .1, x=20, y=95, dur=.9)], d=.6)]),
 shot(A('b2', 'ताकि', -.20), 'night1', (1.05, 1.10), '50% 40%', [who_('nikhome', (far('b2'), 'warm'))]),
 # the perfect answer
 shot(A('s1', pad=-.85), 'meetk', (1, 1.04), '50% 45%', [NI((far('s1'), 'warm')), SH((far('s1'), 'warm'))], fade=True),
 shot(A('n1', pad=-.30), 'servek', (1.02, 1.07), '50% 38%', [NI((far('n1'), 'warm'), seqs=[G('g', 'n1', 'यह', -.1)])]),
 shot(A('n1', 'Food', -.20), 'sharma', (1, 1.04), '50% 42%', [SH((far('n1'), 'warm'), (A('n1', 'Concealed', .1), 'calm'))]),
 shot(A('n1', 'और', -.25), 'nik', (1.02, 1.05), '50% 42%', [NI((far('n1'), 'warm'))]),
 shot(A('c1', pad=-.40), 'giveb', (1, 1.04), '50% 48%', [thing('br', -1250, 60, [A('c1', pad=-.35, x=0, y=0, dur=.9)])]),
 shot(A('c1', 'शर्मा', -.25), 'meetk', (1.03, 1.08), '55% 42%', [NI((far('c1'), 'warm')), SH((far('c1'), 'warm'))]),
 shot(A('s2', pad=-.45), 'sharma', (1.02, 1.06), '50% 42%', [SH((far('s2'), 'calm'))]),
 shot(A('s2', E, -.10), 'leave', (1.02, 1.05), '55% 45%', [NI((far('s2'), 'calm')), SH((far('s2'), 'sad'))]),
 # the brochure
 shot(A('c2', pad=-.50), 'shelfe', (1, 1.05), '52% 50%', over=[chip(A('c2', pad=-.3), 'Usi shaam')], fade=True),
 shot(A('c2', 'वही', -.20), 'nik', (1, 1.04), '50% 42%', [NI((far('c2'), 'worry'))]),
 shot(A('c3', pad=-.45), 'broch', (1, 1.10), '45% 84%', [st('c', far('c3')), st('q', A('c3', 'एक', -.05, n=2))]),
 shot(A('c3', E, .15), 'nik', (1.03, 1.08), '50% 42%', [NI((far('c3'), 'sad'))]),
 # that morning
 shot(A('c4', pad=-.80), 'burn', (1, 1.05), '48% 50%', [st('burnt', A('c4', 'बर्तन', -.05))], [chip(A('c4', pad=-.5), 'Usi subah')], fade=True),
 shot(A('c4', E, -.95), 'burn', (1.10, 1.18), '46% 45%', [st('burnt', far('c4'), A('c4', E, -.05)), st('off', A('c4', E, -.05))]),
 shot(A('c5', pad=-.45), 'broch', (1.02, 1.08), '50% 70%', [st('q', far('c5'))]),
 shot(A('c5', 'पर', -.20), 'sharma', (1.02, 1.07), '50% 42%', [SH((far('c5'), 'sad'))]),
 shot(A('n2', pad=-.55), 'nik', (1.04, 1.10), '50% 42%', [NI((far('n2'), 'sad'), (A('n2', 'पर', .0), 'worry'))]),
 # one line
 shot(A('d1', pad=-.80), 'fb', (1, 1.05), '50% 48%', [st('f', A('d1', 'Feature', .0)), st('b', A('d1', 'Benefit', .0))], fade=True),
 shot(A('d2', pad=-.40), 'servek', (1, 1.03), '50% 40%', [NI((far('d2'), 'calm'))]),
 shot(A('d2', 'So', -.45), 'fb', (1, 1.04), '50% 55%', [st('f', far('d2')), st('b', far('d2')), st('j', A('d2', 'So', -.05))]),
 shot(A('d3', pad=-.60), 'kline', (1, 1.05), '50% 45%', [st('l1', A('d3', 'बताइए', .1)), thing('pen', 760, 420, [A('d3', 'आसान', -.45, x=0, y=0, dur=.8), A('d3', 'आसान', .9, x=860, y=300, dur=.8)], d=.6)], [chip(A('d3', 'Step', .05), 'Step 1: Aasaan words')]),
 shot(A('d3', 'पानी', -.20), 'ket', (1.02, 1.09), '60% 48%', [st('on', far('d3'), A('d3', 'off', -.02))]),
 shot(A('d4', pad=-.60), 'kline', (1.02, 1.07), '50% 60%', [st('l1', far('d4')), st('l2', A('d4', 'जिससे', -.05))], [chip(A('d4', 'Step', .05), 'Step 2: Benefit')]),
 shot(A('d5', pad=-.60), 'broch', (1, 1.05), '50% 55%', [st('one', A('d5', 'वही', -.05))], [chip(A('d5', 'Step', .05), 'Step 3: Ek benefit')]),
 shot(A('d5', 'काम', -.15), 'sharma', (1, 1.04), '50% 42%', [SH((far('d5'), 'calm'), (A('d5', 'काम', .15), 'warm'))]),
 shot(A('d6', pad=-.60), 'three', (1, 1.05), '50% 52%', [st('t1', A('d6', 'तीन', .0)), st('t2', A('d6', 'products', .2)), st('t3', A('d6', 'हर', -.05, n=2))], [chip(A('d6', 'तीन', -.1), 'Har din 3 products')]),
 # he comes back
 shot(A('e1', pad=-.85), 'aisle', (1, 1.04), '50% 42%', [NI((far('e1'), 'calm')), SH((far('e1'), 'calm'))], [chip(A('e1', pad=-.5), '2 din baad')], fade=True),
 shot(A('e1', 'इस', -.20), 'meetk', (1, 1.03), '50% 45%', [NI((far('e1'), 'warm')), SH((far('e1'), 'calm'))]),
 shot(A('n3', pad=-.40), 'nik', (1, 1.04), '50% 42%', [NI((far('n3'), 'warm'))]),
 shot(A('n3', 'यह', -.20), 'ket', (1.04, 1.09), '60% 48%', [st('on', far('n3'), A('n3', 'off', -.02))]),
 shot(A('n3', 'जिससे', -.25), 'aisle', (1.03, 1.08), '45% 42%', [NI((far('n3'), 'warm')), SH((far('n3'), 'calm'))]),
 shot(A('n3', E, .15), 'sharma', (1, 1.09), '50% 42%', [SH((far('n3'), 'calm'), (A('s3', pad=-.3), 'sad'))]),
 shot(A('s3', 'मैंने', -.25), 'aisle', (1.05, 1.10), '62% 42%', [NI((far('s3'), 'calm')), SH((far('s3'), 'sad'))]),
 shot(A('s4', pad=-.70), 'meetk', (1.02, 1.07), '55% 45%', [NI((far('s4'), 'warm'), (A('s4', 'kettle', .0), 'smile')), SH((far('s4'), 'warm'), (A('s4', E, .0), 'smile'))]),
 # your shift
 shot(A('f1', pad=-.70), 'work5', (1, 1.05), '50% 48%', [st('w1', A('f1', 'product', .15, n=2), A('f1', 'एक', .1)), st('w3', A('f1', 'एक', .1), A('f1', 'line', .0)), st('w5', A('f1', 'line', .0)), thing('pen', 760, 300, [A('f1', 'हर', -.55, x=0, y=0, dur=.8), A('f1', 'एक', -.25, x=15, y=230, dur=.5), A('f1', 'line', -.2, x=30, y=430, dur=.4), A('f1', 'लिखिए', .3, x=900, y=560, dur=.8)], d=.6)], [chip(A('f1', 'पाँच', -.1), '5 products, 5 lines')], fade=True),
 # one more question
 shot(A('s5', pad=-.75), 'aisle', (1, 1.04), '55% 42%', [NI((far('s5'), 'calm')), SH((far('s5'), 'warm'))], fade=True),
 shot(A('s5', 'यह', -.25), 'sharma', (1.02, 1.07), '50% 42%', [SH((far('s5'), 'warm'))]),
 shot(A('n4', pad=-.45), 'nik', (1.02, 1.05), '50% 42%', [NI((far('n4'), 'warm'))]),
 shot(A('n4', 'जिससे', -.25), 'aisle', (1.02, 1.09), '50% 42%', [NI((far('n4'), 'warm'), (A('n4', E, .1), 'smile')), SH((far('n4'), 'warm'), (A('n4', 'wait', .1), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Sell Benefits, Not Features", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 3.0, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Sharma ji": "Sanjay", "ids": VO, "model": "eleven_v4, one take each"}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
