#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 4: "Read the Labels"
# Mohan ji checks the ID card of every person at the staff gate. Today he asks for the ID card of an iron, and for the first time his uniform is not pressed.
# One of the twenty irons without a BIS mark was sold yesterday. To whom? "Mujhe." Last line: "Haan, beta. Par check, roz karta hoon."
# python3 lessons/eis4.py [order]
from lessonkit import *
SLUG = 'read-the-labels'
narrator_1 = V('narrator', None, 'narrator')
mohan_1 = V('mohan', 'Mohan ji', 'mohan')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
mohan_2 = V('mohan', 'Mohan ji', 'mohan2')
narrator_2 = V('narrator', None, 'narrator2')
nikhil_3 = V('nikhil', 'Nikhil', 'nikhil3')
mohan_3 = V('mohan', 'Mohan ji', 'mohan3')
narrator_3 = V('narrator', None, 'narrator3')
mohan_4 = V('mohan', 'Mohan ji', 'mohan4')
nikhil_4 = V('nikhil', 'Nikhil', 'nikhil4')
lines = [
 narrator_1('a1', 'Mall के staff gate पर, मोहन जी, हर इंसान का, ID card check करते हैं।', 'Mall ke staff gate par, Mohan ji, har insaan ka, ID card check karte hain.', 0.9),
 narrator_1('a2', 'आज, उन्होंने एक iron का, ID card माँगा।', 'Aaj, unhone ek iron ka, ID card maanga.', 0.8),
 narrator_1('a3', 'और आज, पहली बार, उनकी uniform, press नहीं थी।', 'Aur aaj, pehli baar, unki uniform, press nahi thi.', 0.8),
 mohan_1('m1', 'निखिल बेटा, इस iron का, ID card दिखाइए।', 'Nikhil beta, is iron ka, ID card dikhaiye.', 1.2),
 nikhil_1('n1', 'Sir, iron का भी, ID card होता है?', 'Sir, iron ka bhi, ID card hota hai?', 0.7),
 mohan_1('m2', 'हर चीज़ का होता है, बेटा। देखिए।', 'Har cheez ka hota hai, beta. Dekhiye.', 0.6),
 narrator_1('b1', 'निखिल ने, iron को, उल्टा किया। MRP था। Model number था। पर BIS mark की जगह, ख़ाली थी।', 'Nikhil ne, iron ko, ulta kiya. MRP tha. Model number tha. Par BIS mark ki jagah, khaali thi.', 0.9),
 nikhil_2('n2', 'Sir, यह new stock है। शायद, printing में रह गया होगा।', 'Sir, yeh new stock hai. Shayad, printing mein reh gaya hoga.', 0.9),
 mohan_2('m3', 'बेटा, मैं gate पर, शायद बोलने पर, किसी को अंदर नहीं आने देता।', 'Beta, main gate par, shayad bolne par, kisi ko andar nahi aane deta.', 1.0),
 narrator_1('b2', 'निखिल ने, पूरा stock check किया। बीस iron आए थे। किसी पर भी, BIS mark नहीं था। और shelf पर, सिर्फ़ उन्नीस थे।', 'Nikhil ne, poora stock check kiya. 20 iron aaye the. Kisi par bhi, BIS mark nahi tha. Aur shelf par, sirf 19 the.', 1.2),
 nikhil_2('n3', 'एक iron, कल शाम बिक गया। पता नहीं, किसने ख़रीदा।', 'Ek iron, kal shaam bik gaya. Pata nahi, kisne khareeda.', 0.9),
 mohan_2('m4', 'मैंने, बेटा।', 'Maine, beta.', 1.8),
 narrator_2('c1', 'कल रात, मोहन जी ने, label पढ़ा। और iron, switch on नहीं किया।', 'Kal raat, Mohan ji ne, label padha. Aur iron, switch on nahi kiya.', 2.0),
 nikhil_3('n4', 'Sorry, sir। मुझे, shelf पर रखने से पहले, check करना चाहिए था।', 'Sorry, sir. Mujhe, shelf par rakhne se pehle, check karna chahiye tha.', 1.1),
 mohan_3('m5', 'आप store के gate हैं, बेटा। मैं, mall का।', 'Aap store ke gate hain, beta. Main, mall ka.', 0.9),
 narrator_2('d1', 'उसी दिन, सारे iron, shelf से हट गए। Company को वापस गए। और मोहन जी को, पूरा refund मिला।', 'Usi din, saare iron, shelf se hat gaye. Company ko wapas gaye. Aur Mohan ji ko, poora refund mila.', 1.2),
 narrator_3('e1', 'Electronics को, shelf पर रखने से पहले, five चीज़ें check कीजिए।', 'Electronics ko, shelf par rakhne se pehle, 5 cheezein check kijiye.', 1.2),
 narrator_3('e2', 'One। BIS mark, या registration number। Two। Energy star label। Three। MRP। Four। Model और year। Five। Warranty card।', 'One. BIS mark, ya registration number. Two. Energy star label. Three. MRP. Four. Model aur year. Five. Warranty card.', 0.6),
 narrator_3('e3', 'Star label, हर product पर नहीं होता। पर TV, fridge और AC पर, ज़रूर देखिए।', 'Star label, har product par nahi hota. Par TV, fridge aur AC par, zaroor dekhiye.', 0.7),
 narrator_3('e4', 'और जिस product के लिए, BIS ज़रूरी है, उसे BIS mark के बिना बेचना, illegal है।', 'Aur jis product ke liye, BIS zaroori hai, use BIS mark ke bina bechna, illegal hai.', 0.8),
 nikhil_3('n5', 'Sir, यह नया iron। और यह, इसका ID card।', 'Sir, yeh naya iron. Aur yeh, iska ID card.', 1.4),
 mohan_3('m6', 'BIS mark। MRP। Model। Warranty card।', 'BIS mark. MRP. Model. Warranty card.', 0.8),
 mohan_3('m7', 'ठीक है। यह, अंदर आ सकता है।', 'Theek hai. Yeh, andar aa sakta hai.', 1.1),
 narrator_3('g1', 'आज, three products चुनिए। और हर एक पर, यह five चीज़ें ढूँढिए।', 'Aaj, 3 products chuniye. Aur har ek par, yeh 5 cheezein dhoondhiye.', 1.6),
 narrator_3('h1', 'अगली सुबह, मोहन जी की uniform, फिर से, perfect थी।', 'Agli subah, Mohan ji ki uniform, phir se, perfect thi.', 1.6),
 mohan_4('m8', 'Good morning, बेटा। ID card दिखाइए।', 'Good morning, beta. ID card dikhaiye.', 0.8),
 nikhil_4('n6', 'Sir, आप तो मुझे, रोज़ देखते हैं!', 'Sir, aap toh mujhe, roz dekhte hain!', 0.6),
 mohan_4('m9', 'हाँ, बेटा। पर check भी, रोज़ करता हूँ।', 'Haan, beta. Par check bhi, roz karta hoon.', 0.8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'mohan': 'xZp4zaaBzoWhWxxrcAij', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'a3': '[calm] ', 'm1': '[warmly] ', 'n1': '[warmly] ', 'm2': '[warmly] ', 'b1': '[calm] ', 'n2': '[calm] ', 'm3': '[calm] ', 'b2': '[calm] ', 'n3': '[calm] ', 'm4': '[calm] ', 'c1': '[calm] ', 'n4': '[calm] ', 'm5': '[warmly] ', 'd1': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[serious] ', 'n5': '[warmly] ', 'm6': '[warmly] ', 'm7': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'm8': '[warmly] ', 'n6': '[warmly] ', 'm9': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI, MO = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('nikhilstaff', 'mohan')]
SHOTS = [
 # the man who checks every ID card
 shot({'at': 'a1'}, 'gate', (1, 1.04), '50% 42%', [NI((far('a1'), 'smile')), MO((far('a1'), 'warm'))]),
 shot(A('a1', 'ID', -.35), 'idc', (1, 1.05), '30% 50%'),
 shot(A('a2', pad=-.45), 'idc', (1.03, 1.08), '65% 50%', [st('q', A('a2', 'iron', -.10))]),
 shot(A('a3', pad=-.40), 'uniw', (1, 1.06), '35% 50%'),
 # an ID card for an iron?
 shot(A('m1', pad=-.70), 'saleI', (1, 1.04), '50% 42%', [NI((far('m1'), 'calm')), MO((far('m1'), 'calm'))], fade=True),
 shot(A('n1', pad=-.35), 'nik', (1, 1.04), '50% 40%', [NI((far('n1'), 'ask'), (A('n1', 'ID', .0), 'smile'))]),
 shot(A('m2', pad=-.35), 'mohe', (1, 1.04), '50% 40%', [MO((far('m2'), 'warm'))]),
 shot(A('b1', pad=-.45), 'irn', (1, 1.05), '60% 50%', [st('a', A('b1', 'MRP', .10), A('b1', 'ख़ाली', -.50)), st('b', A('b1', 'ख़ाली', -.50))]),
 shot(A('n2', pad=-.45), 'nik', (1, 1.03), '50% 40%', [NI((far('n2'), 'calm'))]),
 shot(A('m3', pad=-.55), 'mohe', (1.03, 1.08), '50% 40%', [MO((far('m3'), 'calm'))]),
 # nineteen
 shot(A('b2', pad=-.65), 'nik', (1.02, 1.05), '50% 40%', [NI((far('b2'), 'worry'))], fade=True),
 shot(A('b2', 'बीस', -.25), 'shf', (1, 1.05), '50% 55%'),
 shot(A('b2', 'और', -.25), 'shf', (1.10, 1.25), '35% 88%'),
 shot(A('n3', pad=-.45), 'cnt', (1, 1.04), '55% 50%', [st('a', A('n3', 'बिक', .0))]),
 shot(A('n3', 'पता', -.25), 'niks', (1, 1.03), '50% 40%', [NI((far('n3'), 'worry'))]),
 shot(A('m4', pad=-.95), 'mohe', (1.05, 1.08), '50% 40%', [MO((far('m4'), 'sad'))]),
 shot(A('m4', E, .28), 'niks', (1.04, 1.09), '50% 40%', [NI((far('m4'), 'worry'), (A('m4', E, 1.0), 'sad'))]),
 # last night
 shot(A('c1', pad=-.30), 'uniw', (1.05, 1.12), '62% 60%', tone='dim'),
 shot(A('n4', pad=-.60), 'niks', (1.05, 1.10), '50% 40%', [NI((far('n4'), 'sad'))]),
 shot(A('m5', pad=-.50), 'mohe', (1.02, 1.07), '50% 40%', [MO((far('m5'), 'warm'))]),
 shot(A('d1', pad=-.60), 'shf', (1, 1.03), '50% 50%', [st('e', A('d1', 'हट', -.20))], fade=True),
 shot(A('d1', 'Company', -.25), 'rfd', (1, 1.05), '55% 50%'),
 # five labels
 shot(A('e1', pad=-.65), 'nik', (1, 1.03), '50% 40%', [NI((far('e1'), 'warm'))], fade=True),
 shot(A('e2', pad=-.35), 'f5', (1, 1.02), '50% 50%', [st('a', A('e2', 'One', -.05), A('e2', 'Two', -.05)), st('b', A('e2', 'Two', -.05), A('e2', 'Three', -.05)), st('c', A('e2', 'Three', -.05), A('e2', 'Four', -.05)), st('d', A('e2', 'Four', -.05), A('e2', 'Five', -.05)), st('e', A('e2', 'Five', -.05))]),
 shot(A('e3', pad=-.40), 'st4', (1, 1.05), '50% 50%'),
 shot(A('e4', pad=-.45), 'wrn', (1, 1.05), '50% 55%'),
 # the new iron
 shot(A('n5', pad=-.75), 'saleI', (1, 1.04), '50% 42%', [NI((far('n5'), 'smile')), MO((far('n5'), 'calm'))], fade=True),
 shot(A('m6', pad=-.40), 'mohe', (1, 1.02), '50% 40%', [MO((far('m6'), 'calm'))]),
 shot(A('m6', 'MRP', -.25), 'irn', (1.02, 1.08), '65% 50%', [st('y', far('m6'))]),
 shot(A('m7', pad=-.55), 'mohe', (1.02, 1.06), '50% 40%', [MO((far('m7'), 'warm'), (A('m7', 'अंदर', .0), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'three', .1), A('g1', 'हर', .0)), st('p2', A('g1', 'हर', .0), A('g1', 'five', .0)), st('p3', A('g1', 'five', .0))], fade=True),
 # the next morning
 shot(A('h1', pad=-.75), 'uni', (1, 1.05), '40% 50%', fade=True),
 shot(A('m8', pad=-.45), 'gate', (1, 1.04), '50% 42%', [NI((far('m8'), 'smile')), MO((far('m8'), 'warm'))]),
 shot(A('n6', pad=-.35), 'gate', (1.12, 1.16), '20% 40%', [NI((far('n6'), 'smile')), MO((far('n6'), 'warm'))]),
 shot(A('m9', pad=-.45), 'mohg', (1, 1.04), '50% 40%', [MO((far('m9'), 'warm'), (A('m9', 'check', .0), 'smile'))]),
 shot(A('m9', E, .55), 'gate', (1.02, 1.08), '50% 42%', [NI((far('m9'), 'smile')), MO((far('m9'), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Read the Labels", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Mohan ji": "Danish", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
