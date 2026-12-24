#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 1: "The Fabric in Your Hand"
# The customer who cannot see knows the fabric best. Nikhil knows every price and has never really touched a shirt. Desai ji checked cloth in a mill for 30 years, with his eyes and then with his hands;
# tomorrow his daughter marries, and when she leaves home she will put her arms round him: the shirt must be soft for her. He teaches Nikhil with closed eyes; Nikhil reads him the care label nobody ever read to him.
# python3 lessons/fas1.py [order]
from lessonkit import *
SLUG = 'fabric-in-your-hand'
narrator_1 = V('narrator', None, 'narrator')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
desai_1 = V('desai', 'Desai ji', 'desai')
desai_2 = V('desai', 'Desai ji', 'desai2')
narrator_2 = V('narrator', None, 'narrator2')
desai_3 = V('desai', 'Desai ji', 'desai3')
narrator_3 = V('narrator', None, 'narrator3')
desai_4 = V('desai', 'Desai ji', 'desai4')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
nikhil_3 = V('nikhil', 'Nikhil', 'nikhil3')
narrator_4 = V('narrator', None, 'narrator4')
bride_1 = V('bride', 'Beti', 'bride')
lines = [
 narrator_1('a1', 'इस customer ने, shirt को देखा नहीं। सिर्फ़, touch किया।', 'Is customer ne, shirt ko dekha nahi. Sirf, touch kiya.', 0.9),
 narrator_1('a2', 'और two second में बता दिया, कि निखिल ग़लत है।', 'Aur 2 second mein bata diya, ki Nikhil galat hai.', 0.7),
 narrator_1('b1', 'निखिल को, हर shirt के बारे में, सब कुछ याद था। Price, brand, offer।', 'Nikhil ko, har shirt ke baare mein, sab kuch yaad tha. Price, brand, offer.', 1.3),
 nikhil_1('n1', 'Sir, यह shirt, pure cotton है।', 'Sir, yeh shirt, pure cotton hai.', 0.7),
 desai_1('k1', 'नहीं, बेटा। इसमें, polyester भी है।', 'Nahi, beta. Ismein, polyester bhi hai.', 0.9),
 narrator_1('b2', 'निखिल ने, label check किया। Sixty percent cotton। Forty percent polyester।', 'Nikhil ne, label check kiya. 60% cotton. 40% polyester.', 0.9),
 nikhil_1('n2', 'Sir, आपने, label पढ़े बिना, कैसे बताया?', 'Sir, aapne, label padhe bina, kaise bataya?', 0.8),
 desai_1('k2', 'Label, मैं पढ़ नहीं सकता, बेटा। मैं, देख नहीं सकता।', 'Label, main padh nahi sakta, beta. Main, dekh nahi sakta.', 1.0),
 desai_1('k3', 'Thirty years, एक textile mill में, fabric check किया है। पहले आँखों से, फिर, इन हाथों से।', '30 years, ek textile mill mein, fabric check kiya hai. Pehle aankhon se, phir, in haathon se.', 1.6),
 desai_2('k4', 'कल, मेरी बेटी की शादी है। मेरी shirt का colour, सब लोग देखेंगे।', 'Kal, meri beti ki shaadi hai. Meri shirt ka colour, sab log dekhenge.', 1.1),
 desai_2('k5', 'पर घर से जाते time, वह मेरे गले लगेगी। Shirt, उसके लिए, soft होनी चाहिए।', 'Par ghar se jaate time, woh mere gale lagegi. Shirt, uske liye, soft honi chahiye.', 0.8),
 narrator_2('c1', 'निखिल ने, fabric के बारे में, सब पढ़ा था। पर कभी, ध्यान से, touch नहीं किया था।', 'Nikhil ne, fabric ke baare mein, sab padha tha. Par kabhi, dhyaan se, touch nahi kiya tha.', 2.0),
 desai_3('k6', 'आँखें बंद कीजिए, बेटा। अब, इस fabric को, touch कीजिए।', 'Aankhen band kijiye, beta. Ab, is fabric ko, touch kijiye.', 1.1),
 narrator_3('e1', 'Cotton। Soft, और ठंडा। पसीना absorb करता है। पर पहले wash में, थोड़ा shrink हो सकता है।', 'Cotton. Soft, aur thanda. Paseena absorb karta hai. Par pehle wash mein, thoda shrink ho sakta hai.', 1.2),
 narrator_3('e2', 'Linen। थोड़ा rough, और हवादार। गर्मी में best। पर crease, जल्दी आती है।', 'Linen. Thoda rough, aur hawadaar. Garmi mein best. Par crease, jaldi aati hai.', 0.7),
 narrator_3('e3', 'Viscose। इसका fall, silk जैसा है। पर गीला होने पर, यह weak हो जाता है। इसलिए, gentle wash।', 'Viscose. Iska fall, silk jaisa hai. Par geela hone par, yeh weak ho jaata hai. Isliye, gentle wash.', 0.7),
 narrator_3('e4', 'Polyester। Smooth। जल्दी सूखता है, और shrink, बहुत कम होता है। पर गर्मी में, उतना ठंडा नहीं।', 'Polyester. Smooth. Jaldi sookhta hai, aur shrink, bahut kam hota hai. Par garmi mein, utna thanda nahi.', 0.7),
 narrator_3('e5', 'Denim, मोटा और strong cotton है। इसे उल्टा करके, ठंडे पानी में wash कीजिए। Colour, बचा रहेगा।', 'Denim, mota aur strong cotton hai. Ise ulta karke, thande paani mein wash kijiye. Colour, bacha rahega.', 0.7),
 narrator_3('e6', 'और blend, मतलब two fabrics, एक साथ। जैसे, cotton का comfort, और polyester की easy care।', 'Aur blend, matlab 2 fabrics, ek saath. Jaise, cotton ka comfort, aur polyester ki easy care.', 0.7),
 desai_4('k7', 'यह वाली। यह, मेरी बेटी को, अच्छी लगेगी।', 'Yeh waali. Yeh, meri beti ko, achhi lagegi.', 1.3),
 nikhil_2('n3', 'Sir, इसका care label, मैं आपको, पढ़कर सुनाता हूँ।', 'Sir, iska care label, main aapko, padhkar sunaata hoon.', 0.9),
 desai_4('k8', 'यह, आज तक, किसी ने नहीं पढ़ा, बेटा।', 'Yeh, aaj tak, kisi ne nahi padha, beta.', 0.9),
 narrator_3('e7', 'Care label में, five signs होते हैं। Tub, मतलब wash। Triangle, bleach। Square, drying। Iron, press। और circle, dry cleaning। Cross का मतलब है, मत कीजिए।', 'Care label mein, 5 signs hote hain. Tub, matlab wash. Triangle, bleach. Square, drying. Iron, press. Aur circle, dry cleaning. Cross ka matlab hai, mat kijiye.', 1.3),
 nikhil_3('n4', 'Sir, thirty degree पर, gentle wash। Bleach, मत कीजिए। और iron, medium रखिए।', 'Sir, 30 degree par, gentle wash. Bleach, mat kijiye. Aur iron, medium rakhiye.', 0.8),
 narrator_3('g1', 'आज, five garments चुनिए। हर एक को, touch कीजिए। फिर fabric और care, एक line में, एक colleague को बताइए।', 'Aaj, 5 garments chuniye. Har ek ko, touch kijiye. Phir fabric aur care, ek line mein, ek colleague ko bataiye.', 1.5),
 narrator_4('h1', 'अगले दिन, शादी के बाद, घर से जाते time।', 'Agle din, shaadi ke baad, ghar se jaate time.', 1.8),
 bride_1('v1', 'पापा, आपकी shirt, कितनी soft है।', 'Papa, aapki shirt, kitni soft hai.', 1.8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'nikhil': 'sd5bV3QomAJtiGe812sZ', 'desai': 'iLpGCYkFnnGoa4bBSlqm', 'bride': 'mg9npuuaf8WJphS6E0Rt'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'n1': '[confident] ', 'k1': '[warmly] ', 'b2': '[calm] ', 'n2': '[calm] ', 'k2': '[warmly] ', 'k3': '[calm] ', 'k4': '[warmly] ', 'k5': '[warmly] ', 'c1': '[calm] ', 'k6': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'e6': '[confident] ', 'k7': '[warmly] ', 'n3': '[warmly] ', 'k8': '[warmly] ', 'e7': '[confident] ', 'n4': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'v1': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI, DS, DW, BR = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('nikhilstaff', 'desai', 'desaiw', 'bride')]
FEEL = lambda e, a, b: thing('hand', -900, 200, [A(e, pad=-.25, x=0, y=0, dur=.8), A(e, a, .1, x=35, y=95, dur=1.1), A(e, b, .1, x=10, y=20, dur=1.2)], d=.5)
SHOTS = [
 # he touches the shirt, he does not look at it
 shot({'at': 'a1'}, 'touch', (1, 1.07), '55% 55%', [thing('hand', 900, 260, [A('a1', pad=-.55, x=0, y=0, dur=.9), A('a1', 'touch', -.25, x=-70, y=-46, dur=.9), A('a1', E, .1, x=-20, y=26, dur=.9)], d=.5)]),
 shot(A('a2', pad=-.35), 'nikf', (1, 1.05), '50% 40%', [NI((far('a2'), 'calm'), (A('a2', 'निखिल', .0), 'worry'))]),
 # pure cotton?
 shot(A('b1', pad=-.80), 'saleD', (1, 1.04), '45% 42%', [NI((far('b1'), 'smile')), DS((far('b1'), 'calm'))], [chip(A('b1', 'Price', -.05), 'Price', A('b1', 'brand', -.10)), chip(A('b1', 'brand', -.05), 'Brand', A('b1', 'offer', -.10)), chip(A('b1', 'offer', -.05), 'Offer')], fade=True),
 shot(A('n1', pad=-.45), 'nikf', (1, 1.03), '50% 40%', [NI((far('n1'), 'smile'))]),
 shot(A('k1', pad=-.50), 'desc', (1, 1.05), '50% 40%', [DS((far('k1'), 'calm'), (A('k1', 'polyester', .1), 'warm'))]),
 shot(A('b2', pad=-.45), 'lab', (1, 1.06), '50% 50%', [st('p', A('b2', 'polyester', -.35))]),
 shot(A('n2', pad=-.50), 'saleD', (1, 1.04), '45% 42%', [NI((far('n2'), 'worry')), DS((far('n2'), 'calm'))]),
 shot(A('k2', pad=-.60), 'desc', (1, 1.07), '50% 40%', [DS((far('k2'), 'calm'), (A('k2', E, -.2), 'warm'))]),
 # thirty years in a mill: first with his eyes, then with his hands
 shot(A('k3', pad=-1.10), 'saleD', (1.02, 1.05), '55% 42%', [NI((far('k3'), 'worry')), DS((far('k3'), 'calm'))]),
 shot(A('k3', 'एक', -.30), 'mil1', (1, 1.06), '50% 48%', [who_('desaiy', (far('k3'), 'calm'), (A('k3', 'आँखों', .0), 'warm'))], fade=True),
 shot(A('k3', 'फिर', -.25), 'mil2', (1.03, 1.09), '50% 60%', [who_('desai', (far('k3'), 'calm'), (A('k3', 'हाथों', .0), 'warm'))]),
 # a shirt for one hug
 shot(A('k4', pad=-.70), 'desc', (1, 1.03), '50% 40%', [DS((far('k4'), 'warm'))], fade=True),
 shot(A('k4', 'मेरी', -.25, n=2), 'shr3', (1, 1.05), '50% 50%'),
 shot(A('k5', pad=-.50), 'desc', (1.02, 1.08), '50% 40%', [DS((far('k5'), 'calm'), (A('k5', 'गले', -.1), 'smile'), (A('k5', 'Shirt', .1), 'warm'))]),
 shot(A('c1', pad=-1.30), 'nikf', (1, 1.05), '50% 40%', [NI((far('c1'), 'calm'), (A('c1', 'पर', -.1), 'worry'))]),
 shot(A('c1', 'ध्यान', -.30), 'touch', (1.10, 1.16), '40% 45%', [thing('hand', 900, 260, [], d=.5)]),
 # eyes closed
 shot(A('k6', pad=-.60), 'saleD', (1, 1.04), '45% 42%', [NI((far('k6'), 'warm'), (A('k6', 'बंद', .3), 'shut')), DS((far('k6'), 'warm'))], fade=True),
 shot(A('k6', 'अब', -.20), 'nikf', (1.02, 1.08), '50% 40%', [NI((far('k6'), 'shut'))]),
 shot(A('e1', pad=-.40), 'cot', (1, 1.05), '50% 45%', [st('l1', A('e1', 'ठंडा', -.1)), st('l2', A('e1', 'absorb', -.1)), st('l3', A('e1', 'shrink', -.1)), FEEL('e1', 'Soft', 'absorb')]),
 shot(A('e2', pad=-.45), 'linn', (1, 1.05), '50% 45%', [st('l1', A('e2', 'rough', -.1)), st('l2', A('e2', 'best', -.1)), st('l3', A('e2', 'crease', -.1)), FEEL('e2', 'rough', 'गर्मी')]),
 shot(A('e3', pad=-.45), 'vis', (1, 1.05), '50% 45%', [st('l1', A('e3', 'silk', -.1)), st('l2', A('e3', 'weak', -.1)), st('l3', A('e3', 'gentle', -.1)), FEEL('e3', 'fall', 'गीला')]),
 shot(A('e4', pad=-.45), 'nikf', (1.04, 1.06), '50% 40%', [NI((far('e4'), 'shut'))]),
 shot(A('e4', 'Smooth', -.30), 'pol', (1, 1.05), '50% 45%', [st('l1', A('e4', 'Smooth', .1)), st('l2', A('e4', 'shrink', -.1)), st('l3', A('e4', 'गर्मी', -.1)), thing('hand', 0, 0, [A('e4', 'जल्दी', .1, x=40, y=90, dur=1.1), A('e4', 'shrink', .1, x=5, y=10, dur=1.2)], d=.5)]),
 shot(A('e5', pad=-.45), 'den', (1, 1.05), '50% 45%', [st('l1', A('e5', 'strong', -.1)), st('l2', A('e5', 'उल्टा', -.1)), st('l3', A('e5', 'ठंडे', -.1)), FEEL('e5', 'मोटा', 'उल्टा')]),
 shot(A('e6', pad=-.45), 'ble', (1, 1.05), '50% 45%', [st('l1', A('e6', 'two', -.1)), st('l2', A('e6', 'cotton', -.1)), st('l3', A('e6', 'polyester', -.1)), FEEL('e6', 'blend', 'cotton')]),
 # this one
 shot(A('k7', pad=-.80), 'shso', (1, 1.06), '50% 50%', [thing('hand', 900, 260, [A('k7', pad=-.55, x=0, y=0, dur=.9), A('k7', 'यह', .1, n=2, x=-60, y=-40, dur=1.0)], d=.5)], fade=True),
 shot(A('k7', 'बेटी', -.20), 'desc', (1.02, 1.07), '50% 40%', [DS((far('k7'), 'warm'), (A('k7', 'अच्छी', .0), 'smile'))]),
 shot(A('n3', pad=-.45), 'saleD', (1, 1.03), '45% 42%', [NI((far('n3'), 'warm')), DS((far('n3'), 'calm'))]),
 shot(A('k8', pad=-.40), 'desc', (1, 1.05), '50% 40%', [DS((far('k8'), 'calm'), (A('k8', 'किसी', .0), 'warm'))]),
 # five signs
 shot(A('e7', pad=-.80), 'care', (1, 1.05), '50% 50%', [st('s1', A('e7', 'Tub', -.10), A('e7', 'Triangle', -.10)), st('s2', A('e7', 'Triangle', -.10), A('e7', 'Square', -.10)), st('s3', A('e7', 'Square', -.10), A('e7', 'Iron', -.10)), st('s4', A('e7', 'Iron', -.10), A('e7', 'circle', -.10)), st('s5', A('e7', 'circle', -.10), A('e7', 'Cross', -.10)), st('x', A('e7', 'Cross', -.10))], fade=True),
 shot(A('n4', pad=-.45), 'saleD', (1, 1.03), '45% 42%', [NI((far('n4'), 'warm')), DS((far('n4'), 'warm'))]),
 shot(A('n4', 'gentle', -.15), 'shl', (1, 1.05), '50% 50%', [st('w1', far('n4'), A('n4', 'Bleach', -.10)), st('w2', A('n4', 'Bleach', -.10), A('n4', 'iron', -.10)), st('w3', A('n4', 'iron', -.10))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'touch', -.10), A('g1', 'care', -.10)), st('p2', A('g1', 'care', -.10))], fade=True),
 # the next evening, at the door
 shot(A('h1', pad=-1.10), 'bid', (1, 1.05), '50% 42%', [DW((far('h1'), 'warm')), BR((far('h1'), 'warm'), (A('h1', E, .5), 'shut'))], fade=True),
 shot(A('v1', pad=-.50), 'bid', (1.10, 1.24), '46% 38%', [DW((far('v1'), 'warm'), (A('v1', 'soft', .1), 'sad'), (A('v1', E, .9), 'smile')), BR((far('v1'), 'shut'), (A('v1', E, .6), 'smile'), (A('v1', E, 1.6), 'shut'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "The Fabric in Your Hand", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Desai ji": "Nazir", "Beti": "Aisha", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
