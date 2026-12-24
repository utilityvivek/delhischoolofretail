#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 3: "A Demo That Works"
# Dev's demo is perfect, so perfect that Joshi ji does not buy: "Aap bahut achha chala lete hain, beta. Par main, nahi chala paunga."
# The second demo Dev gives with both hands behind his back. The retired postman dictates his first message: "Dak aa gayi."
# python3 lessons/eis3.py [order]
from lessonkit import *
SLUG = 'a-demo-that-works'
narrator_1 = V('narrator', None, 'narrator')
dev_1 = V('dev', 'Dev', 'dev')
joshi_1 = V('joshi', 'Joshi ji', 'joshi')
narrator_2 = V('narrator', None, 'narrator2')
narrator_4 = V('narrator', None, 'narrator4')
dev_2 = V('dev', 'Dev', 'dev2')
narrator_3 = V('narrator', None, 'narrator3')
joshi_2 = V('joshi', 'Joshi ji', 'joshi2')
dev_3 = V('dev', 'Dev', 'dev3')
joshi_3 = V('joshi', 'Joshi ji', 'joshi3')
lines = [
 narrator_1('a1', 'देव का demo, perfect था।', 'Dev ka demo, perfect tha.', 0.9),
 narrator_1('a2', 'इतना perfect, कि customer ने, phone ख़रीदा ही नहीं।', 'Itna perfect, ki customer ne, phone khareeda hi nahi.', 0.8),
 narrator_1('b1', 'जोशी जी, retired postman हैं। पैंतीस साल तक, उन्होंने दूसरों के letters deliver किए। अब वह, ख़ुद message भेजना, सीखना चाहते थे।', 'Joshi ji, retired postman hain. 35 saal tak, unhone doosron ke letters deliver kiye. Ab woh, khud message bhejna, seekhna chahte the.', 1.3),
 dev_1('d1', 'Sir, यह देखिए। Triple camera। Gaming mode। Split screen। और यह, AI editing!', 'Sir, yeh dekhiye. Triple camera. Gaming mode. Split screen. Aur yeh, AI editing!', 0.8),
 narrator_1('b2', 'दस minute तक, देव की fingers, screen पर चलती रहीं। जोशी जी, बस, देखते रहे।', '10 minute tak, Dev ki fingers, screen par chalti rahin. Joshi ji, bas, dekhte rahe.', 0.8),
 joshi_1('j1', 'बेटा, आप बहुत अच्छा चला लेते हैं।', 'Beta, aap bahut achha chala lete hain.', 0.9),
 dev_1('d2', 'Thank you, sir!', 'Thank you, sir!', 0.5),
 joshi_1('j2', 'पर मैं, नहीं चला पाऊँगा।', 'Par main, nahi chala paunga.', 1.2),
 narrator_2('c1', 'देव के demo ने, सिर्फ़ एक चीज़ prove की थी। कि phone, देव चला सकता है।', 'Dev ke demo ne, sirf ek cheez prove ki thi. Ki phone, Dev chala sakta hai.', 2.4),
 narrator_2('c2', 'Phone, पूरे ten minute, देव के हाथ में ही रहा।', 'Phone, poore 10 minute, Dev ke haath mein hi raha.', 0.8),
 narrator_4('c2b', 'और जोशी जी ने, उसे, एक बार भी touch नहीं किया था।', 'Aur Joshi ji ne, use, ek baar bhi touch nahi kiya tha.', 0.8),
 narrator_2('c3', 'दो दिन बाद, जोशी जी, groceries लेने आए।', '2 din baad, Joshi ji, groceries lene aaye.', 1.4),
 dev_2('d3', 'Sir, सिर्फ़ two minute दीजिए। इस बार, मैं phone को, हाथ नहीं लगाऊँगा।', 'Sir, sirf 2 minute dijiye. Is baar, main phone ko, haath nahi lagaunga.', 0.7),
 narrator_3('e1', 'Demo से पहले, three चीज़ें check कीजिए। Phone charged हो। Clean हो। और internet से connected हो।', 'Demo se pehle, 3 cheezein check kijiye. Phone charged ho. Clean ho. Aur internet se connected ho.', 1.2),
 narrator_4('e1b', 'Battery low हो, तो demo, वहीं ख़त्म।', 'Battery low ho, toh demo, wahin khatam.', 0.6),
 narrator_3('e2', 'फिर phone, customer के हाथ में दीजिए। और अपने हाथ, पीछे रखिए।', 'Phir phone, customer ke haath mein dijiye. Aur apne haath, peeche rakhiye.', 0.7),
 narrator_3('e3', 'सिर्फ़ three चीज़ें दिखाइए। वही, जो इस customer के काम की हैं।', 'Sirf 3 cheezein dikhaiye. Wahi, jo is customer ke kaam ki hain.', 0.7),
 narrator_4('e3b', 'Student को, gaming mode। Travel करने वाले को, battery। और जोशी जी को? बड़ा text, photo वाले contacts, और voice।', 'Student ko, gaming mode. Travel karne wale ko, battery. Aur Joshi ji ko? Bada text, photo wale contacts, aur voice.', 0.7),
 dev_2('d4', 'Sir, यहाँ, text का size, बड़ा कीजिए।', 'Sir, yahan, text ka size, bada kijiye.', 1.2),
 joshi_2('j3', 'अरे वाह। यह तो, साफ़ दिख रहा है।', 'Arey waah. Yeh toh, saaf dikh raha hai.', 0.9),
 dev_2('d5', 'अब, इस photo पर tap कीजिए। यह, मीरा जी का number है।', 'Ab, is photo par tap kijiye. Yeh, Meera ji ka number hai.', 0.8),
 dev_2('d6', 'और यह mic दबाकर, बस, बोलिए। Phone, ख़ुद लिख देगा।', 'Aur yeh mic dabakar, bas, boliye. Phone, khud likh dega.', 0.7),
 joshi_2('j4', 'मैं बोलूँगा, और यह लिखेगा?', 'Main bolunga, aur yeh likhega?', 0.8),
 narrator_3('e4', 'और demo को, एक question से, finish कीजिए।', 'Aur demo ko, ek question se, finish kijiye.', 1.0),
 dev_3('d7', 'Sir, सबसे पहला message, आप किसे भेजना चाहेंगे?', 'Sir, sabse pehla message, aap kise bhejna chahenge?', 0.7),
 joshi_2('j5', 'आपको, बेटा।', 'Aapko, beta.', 1.8),
 narrator_3('g1', 'आज, एक colleague को, two minute का demo दीजिए। Phone, उनके हाथ में। और आपके हाथ, पीछे।', 'Aaj, ek colleague ko, 2 minute ka demo dijiye. Phone, unke haath mein. Aur aapke haath, peeche.', 1.7),
 narrator_3('h1', 'उस शाम, देव के phone पर, जोशी जी का, पहला message आया।', 'Us shaam, Dev ke phone par, Joshi ji ka, pehla message aaya.', 1.7),
 narrator_3('h2', 'बस, छोटे से words। वही, जो वह, पैंतीस साल तक, हर घर के बाहर बोलते थे।', 'Bas, chhote se words. Wahi, jo woh, 35 saal tak, har ghar ke bahar bolte the.', 0.8),
 joshi_3('j6', 'डाक, आ गई है!', 'Daak, aa gayi hai!', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'dev': 'ejEbxInt9RlLEamjv6DW', 'joshi': 'iBRcUZbbi4hxPMzDCm71'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'd1': '[confident] ', 'b2': '[calm] ', 'j1': '[warmly] ', 'd2': '[warmly] ', 'j2': '[calm] ', 'c1': '[calm] ', 'c2': '[calm] ', 'c2b': '[calm] ', 'c3': '[warmly] ', 'd3': '[warmly] ', 'e1': '[confident] ', 'e1b': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e3b': '[confident] ', 'd4': '[warmly] ', 'j3': '[warmly] ', 'd5': '[warmly] ', 'd6': '[warmly] ', 'j4': '[warmly] ', 'e4': '[confident] ', 'd7': '[warmly] ', 'j5': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'h2': '[warmly] ', 'j6': '[warmly] '}
record(SLUG, lines, VO, TAG)
DE, JO = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('dev', 'joshi')]
SHOTS = [
 # a perfect demo
 shot({'at': 'a1'}, 'dph', (1, 1.04), '45% 45%', [st('b', A('a1', 'demo', .1), A('a1', 'perfect', .1)), st('c', A('a1', 'perfect', .1))]),
 shot(A('a2', pad=-.40), 'devc', (1, 1.03), '50% 40%', [DE((far('a2'), 'smile'), (A('a2', 'ख़रीदा', -.1), 'calm'))]),
 # a retired postman
 shot(A('b1', pad=-.75), 'josc', (1, 1.03), '50% 40%', [JO((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'पैंतीस', -.25), 'post', (1, 1.05), '55% 50%', fade=True),
 shot(A('b1', 'अब', -.20), 'josc', (1.02, 1.05), '50% 40%', [JO((far('b1'), 'smile'))]),
 shot(A('d1', pad=-.45), 'saleJ', (1, 1.03), '45% 42%', [DE((far('d1'), 'smile')), JO((far('d1'), 'calm'))]),
 shot(A('d1', 'Triple', -.25), 'dph', (1, 1.04), '45% 45%', [st('b', A('d1', 'Gaming', -.05), A('d1', 'Split', -.05)), st('c', A('d1', 'Split', -.05), A('d1', 'AI', -.35)), st('d', A('d1', 'AI', -.35))]),
 shot(A('b2', pad=-.35), 'saleJ', (1.03, 1.07), '50% 42%', [DE((far('b2'), 'smile')), JO((far('b2'), 'calm'), (A('b2', 'जोशी', .0), 'sad'))]),
 shot(A('j1', pad=-.50), 'josc', (1, 1.03), '50% 40%', [JO((far('j1'), 'warm'))]),
 shot(A('d2', pad=-.25), 'devc', (1, 1.03), '50% 40%', [DE((far('d2'), 'smile'))]),
 shot(A('j2', pad=-.65), 'josc', (1.04, 1.08), '50% 40%', [JO((far('j2'), 'calm'), (A('j2', 'नहीं', .0), 'sad'))]),
 # what the demo proved
 shot(A('j2', E, .55), 'devc', (1.04, 1.10), '50% 40%', [DE((far('j2'), 'calm'))]),
 shot(A('c1', 'कि', -.25), 'dph', (1.04, 1.10), '45% 45%', [st('d', far('c1'))], tone='flash'),
 shot(A('c2', pad=-.40), 'saleJ', (1.06, 1.12), '40% 45%', [DE((far('c2'), 'smile')), JO((far('c2'), 'sad'))], tone='flash'),
 shot(A('c2b', pad=-.40), 'devc', (1.06, 1.12), '50% 40%', [DE((far('c2b'), 'calm'))]),
 # two minutes
 shot(A('c3', pad=-.75), 'josc', (1, 1.03), '50% 40%', [JO((far('c3'), 'warm'))], fade=True),
 shot(A('d3', pad=-.40), 'devc', (1, 1.04), '50% 40%', [DE((far('d3'), 'warm'), (A('d3', 'हाथ', .0), 'smile'))]),
 # the method
 shot(A('e1', pad=-.60), 'c3', (1, 1.03), '50% 50%', [st('a', A('e1', 'charged', -.10), A('e1', 'Clean', -.10)), st('b', A('e1', 'Clean', -.10), A('e1', 'connected', -.30)), st('c', A('e1', 'connected', -.30))], fade=True),
 shot(A('e1b', pad=-.35), 'low', (1, 1.05), '30% 55%'),
 shot(A('e2', pad=-.40), 'saleK', (1, 1.05), '50% 45%', [DE((far('e2'), 'warm')), JO((far('e2'), 'calm'), (A('e2', 'अपने', .0), 'warm'))]),
 shot(A('e3', pad=-.40), 'devc', (1, 1.03), '50% 40%', [DE((far('e3'), 'smile'))]),
 shot(A('e3b', pad=-.40), 't3', (1, 1.03), '50% 50%', [st('a', A('e3b', 'Student', -.05), A('e3b', 'Travel', -.10)), st('b', A('e3b', 'Travel', -.10), A('e3b', 'और', -.10)), st('c', A('e3b', 'और', -.10))]),
 # the phone is in his hand
 shot(A('d4', pad=-.65), 'saleK', (1.02, 1.05), '50% 42%', [DE((far('d4'), 'warm')), JO((far('d4'), 'ask'))]),
 shot(A('d4', 'बड़ा', -.30), 'jph', (1, 1.05), '45% 45%', [st('b', A('d4', 'बड़ा', .10))]),
 shot(A('j3', pad=-.45), 'josc', (1, 1.04), '50% 40%', [JO((far('j3'), 'smile'))]),
 shot(A('d5', pad=-.45), 'jph', (1.02, 1.07), '45% 40%', [st('c', far('d5'))]),
 shot(A('d5', 'यह', -.25), 'saleK', (1.02, 1.05), '50% 42%', [DE((far('d5'), 'warm')), JO((far('d5'), 'smile'))]),
 shot(A('d6', pad=-.40), 'devc', (1, 1.02), '50% 40%', [DE((far('d6'), 'warm'))]),
 shot(A('d6', 'बस', -.25), 'jph', (1.02, 1.07), '45% 50%', [st('m', far('d6'), A('d6', 'बोलिए', .0)), st('r', A('d6', 'बोलिए', .0))]),
 shot(A('j4', pad=-.40), 'josc', (1, 1.04), '50% 40%', [JO((far('j4'), 'ask'), (A('j4', 'यह', .0), 'smile'))]),
 shot(A('e4', pad=-.45), 'endq', (1, 1.04), '60% 55%'),
 shot(A('d7', pad=-.40), 'saleK', (1, 1.05), '45% 42%', [DE((far('d7'), 'warm')), JO((far('d7'), 'calm'), (A('d7', E, .2), 'warm'))]),
 shot(A('j5', pad=-.55), 'josc', (1.03, 1.06), '50% 40%', [JO((far('j5'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'उनके', .1), A('g1', 'और', .0)), st('p2', A('g1', 'और', .0), A('g1', 'पीछे', .0)), st('p3', A('g1', 'पीछे', .0))], fade=True),
 # that evening
 shot(A('h1', pad=-.80), 'dph', (1, 1.05), '45% 45%', [st('n', far('h1'))], fade=True),
 shot(A('h2', pad=-.35), 'devc', (1, 1.03), '50% 40%', [DE((far('h2'), 'warm'))]),
 shot(A('h2', 'पैंतीस', -.40), 'post', (1.03, 1.08), '55% 50%', fade=True),
 shot(A('j6', pad=-.75), 'homv', (1, 1.05), '40% 40%', [JO((far('j6'), 'warm'), (A('j6', 'आ', .0), 'smile'))], fade=True),
 shot(A('j6', E, .60), 'dph', (1.02, 1.12), '45% 40%', [st('m', far('j6'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "A Demo That Works", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Dev": "Dev", "Joshi ji": "Joshi", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
