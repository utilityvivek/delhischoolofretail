#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 3: "The Fitting Room Is the Sale"
# Eight pieces go in, seven come out. Tara, in her first week, was too shy to count aloud. One wrong question would lose the customer; the open question finds the cardigan: Sunita ji is still wearing it under her shawl.
# At night three pieces have not come back to the rail: all three were billed.
# python3 lessons/fas3.py [order]
from lessonkit import *
SLUG = 'fitting-room-is-the-sale'
narrator_1 = V('narrator', None, 'narrator')
tara_1 = V('tara', 'Tara', 'tara')
narrator_2 = V('narrator', None, 'narrator2')
tara_2 = V('tara', 'Tara', 'tara2')
sunita_1 = V('sunita', 'Sunita ji', 'sunita')
narrator_3 = V('narrator', None, 'narrator3')
tara_3 = V('tara', 'Tara', 'tara3')
narrator_4 = V('narrator', None, 'narrator4')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
tara_4 = V('tara', 'Tara', 'tara4')
lines = [
 narrator_1('a1', 'Eight कपड़े, trial room में गए। Seven, बाहर आए।', '8 kapde, trial room mein gaye. 7, baahar aaye.', 0.9),
 narrator_1('a2', 'और जो एक missing था, वही, उस दिन की, सबसे अच्छी sale थी।', 'Aur jo ek missing tha, wahi, us din ki, sabse achhi sale thi.', .9),
 narrator_1('b1', 'तारा का, यह पहला week था। Customer के सामने, कपड़े count करना, उसे अच्छा नहीं लगता था।', 'Tara ka, yeh pehla week tha. Customer ke saamne, kapde count karna, use achha nahi lagta tha.', 1.6),
 tara_1('t1', 'निखिल, उन्हें लगेगा, कि मैं, उन पर doubt कर रही हूँ।', 'Nikhil, unhe lagega, ki main, un par doubt kar rahi hoon.', 1.1),
 narrator_1('b2', 'इसलिए, जब सुनीता जी अंदर गईं, तो तारा ने, चुपचाप count किया। Eight। पर उन्हें, बताया नहीं।', 'Isliye, jab Sunita ji andar gayin, toh Tara ne, chupchaap count kiya. 8. Par unhe, bataya nahi.', 1.2),
 narrator_1('b3', 'Twenty minute बाद, वह बाहर आईं। तारा ने, फिर count किया। Seven।', '20 minute baad, woh baahar aayin. Tara ne, phir count kiya. 7.', 1.6),
 narrator_1('b4', 'एक maroon cardigan, नहीं था। Room, ख़ाली था। Hook भी, ख़ाली था।', 'Ek maroon cardigan, nahi tha. Room, khaali tha. Hook bhi, khaali tha.', 1.4),
 narrator_2('b5', 'अब, एक ग़लत question, और सुनीता जी, यहाँ, दोबारा नहीं आएँगी।', 'Ab, ek galat question, aur Sunita ji, yahan, dobara nahi aayengi.', 1.6),
 tara_2('t2', "Ma'am, इन सब में, आपको सबसे अच्छा, क्या लगा?", "Ma'am, in sab mein, aapko sabse achha, kya laga?", 2.4),
 sunita_1('u1', 'यह! इतना अच्छा लगा, कि मैंने, इसे उतारा ही नहीं।', 'Yeh! Itna achha laga, ki maine, ise utaara hi nahi.', 1.3),
 narrator_2('b6', 'Cardigan, उनकी shawl के नीचे था।', 'Cardigan, unki shawl ke neeche tha.', 1.6),
 sunita_1('u2', 'पर बेटा, आप पहले बता देतीं, कि eight हैं। तो मैं, ख़ुद याद रखती।', 'Par beta, aap pehle bata detin, ki 8 hain. Toh main, khud yaad rakhti.', 1.2),
 narrator_2('c1', 'Count, doubt नहीं है। Count, customer की भी, help है।', 'Count, doubt nahi hai. Count, customer ki bhi, help hai.', 2.0),
 narrator_3('e1', 'इसलिए, trial से पहले, customer के साथ, count कीजिए।', 'Isliye, trial se pehle, customer ke saath, count kijiye.', 1.5),
 tara_3('t3', "Ma'am, यह, eight pieces हैं।", "Ma'am, yeh, 8 pieces hain.", 0.6),
 narrator_3('e2', 'Number, लिख लीजिए। और trial के बाद, फिर count कीजिए।', 'Number, likh lijiye. Aur trial ke baad, phir count kijiye.', 1.0),
 narrator_3('e3', 'Customer को माँगना न पड़े। दूसरा size, पहले से तैयार रखिए।', 'Customer ko maangna na pade. Doosra size, pehle se taiyaar rakhiye.', 1.3),
 narrator_3('e4', 'वह बाहर आएँ, तो एक open question पूछिए। आपको, इसमें, कैसा लग रहा है?', 'Woh baahar aayein, toh ek open question poochiye. Aapko, ismein, kaisa lag raha hai?', 1.2),
 narrator_3('e5', 'Piece कम हो, तो politely पूछिए, और room check कीजिए। Customer का bag, कभी check मत कीजिए।', 'Piece kam ho, toh politely poochiye, aur room check kijiye. Customer ka bag, kabhi check mat kijiye.', 1.2),
 narrator_3('e6', 'और हर trial के बाद, two minute में, room clear कीजिए। Hook, stool, और floor। Next customer को, पिछले customer का, कुछ भी नहीं मिलना चाहिए।', 'Aur har trial ke baad, 2 minute mein, room clear kijiye. Hook, stool, aur floor. Next customer ko, pichhle customer ka, kuch bhi nahi milna chahiye.', 1.1),
 narrator_3('g1', 'आज, five trials handle कीजिए। और हर trial का count, लिखिए। कितने अंदर, कितने बाहर।', 'Aaj, 5 trials handle kijiye. Aur har trial ka count, likhiye. Kitne andar, kitne baahar.', 2.0),
 narrator_4('h1', 'उस शाम, निखिल ने, तारा की count sheet देखी।', 'Us shaam, Nikhil ne, Tara ki count sheet dekhi.', 2.1),
 nikhil_1('n1', 'तारा, आज, three pieces, वापस नहीं आए?', 'Tara, aaj, 3 pieces, wapas nahi aaye?', 1.4),
 tara_4('t4', 'जी। तीनों का, bill बन गया।', 'Ji. Teenon ka, bill ban gaya.', 1.7),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'tara': 'KYiVPerWcenyBTIvWbfY', 'sunita': 'JSZ6mrlwqYAjKBo9OVaS', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 't1': '[calm] ', 'b2': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 't2': '[warmly] ', 'u1': '[warmly] ', 'b6': '[warmly] ', 'u2': '[warmly] ', 'c1': '[calm] ', 'e1': '[confident] ', 't3': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'e6': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'n1': '[calm] ', 't4': '[warmly] '}
record(SLUG, lines, VO, TAG)
TA, NI, SW, SO, SP = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('tara', 'nikhilstaff', 'sunitas', 'sunitao', 'sunitap')]
SHOTS = [
 # eight went in, seven came out
 shot({'at': 'a1'}, 'rail8', (1, 1.06), '36% 45%', [st('s7', A('a1', 'Seven', -.05))], [chip(A('a1', pad=.0), '8 in', A('a1', 'Seven', -.10)), chip(A('a1', 'Seven', -.05), '7 out')]),
 shot(A('a2', pad=-.45), 'tarc', (1, 1.06), '50% 40%', [TA((far('a2'), 'worry'), (A('a2', 'सबसे', -.1), 'calm'))]),
 # her first week
 shot(A('b1', pad=-.85), 'saleN', (1, 1.04), '45% 42%', [TA((far('b1'), 'calm')), NI((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'कपड़े', -.25), 'tarc', (1, 1.04), '50% 40%', [TA((far('b1'), 'worry'))]),
 shot(A('t1', pad=-.60), 'saleN', (1.03, 1.06), '45% 42%', [TA((far('t1'), 'worry')), NI((far('t1'), 'calm'))]),
 shot(A('b2', pad=-.65), 'saleB', (1, 1.04), '55% 42%', [TA((far('b2'), 'warm')), SP((far('b2'), 'warm'))]),
 shot(A('b2', 'तारा', -.25), 'rail8', (1, 1.05), '50% 45%', [], [chip(A('b2', 'Eight', -.05), '8')]),
 shot(A('b2', 'पर', -.25), 'tarc', (1.02, 1.05), '50% 40%', [TA((far('b2'), 'worry'))]),
 shot(A('b3', pad=-.75), 'saleT', (1, 1.04), '55% 42%', [TA((far('b3'), 'calm')), SW((far('b3'), 'warm'))]),
 shot(A('b3', 'फिर', -.25), 'sht', (1, 1.05), '50% 45%', [st('o', A('b3', 'Seven', -.05))]),
 # where is it?
 shot(A('b4', pad=-.70), 'rail8', (1.10, 1.30), '30% 42%', [st('s7', far('b4'))]),
 shot(A('b4', 'Room', -.30), 'room', (1, 1.07), '50% 45%', [st('k', far('b4'))]),
 shot(A('b5', pad=-.75), 'tarc', (1.02, 1.08), '50% 40%', [TA((far('b5'), 'worry'))]),
 shot(A('b5', 'सुनीता', -.20), 'sunw', (1, 1.05), '50% 45%', [SW((far('b5'), 'calm'), (A('b5', E, -.3), 'warm'))]),
 # the right question
 shot(A('t2', pad=-1.30), 'saleT', (1, 1.05), '45% 42%', [TA((far('t2'), 'worry'), (A('t2', pad=-.2), 'warm')), SW((far('t2'), 'warm'))]),
 shot(A('u1', pad=-.60), 'suno', (1, 1.08), '50% 60%', [SO((far('u1'), 'smile'))]),
 shot(A('u1', E, .35), 'tarc', (1, 1.03), '50% 40%', [TA((far('u1'), 'worry'), (A('b6', 'shawl', -.2), 'smile'))]),
 shot(A('b6', 'shawl', .05), 'suno', (1.10, 1.16), '50% 80%', [SO((far('b6'), 'smile'))]),
 shot(A('u2', pad=-.40), 'suno', (1, 1.05), '50% 50%', [SO((far('u2'), 'warm'))]),
 shot(A('u2', 'ख़ुद', -.30), 'saleT', (1.02, 1.05), '45% 42%', [TA((far('u2'), 'calm')), SW((far('u2'), 'smile'))]),
 shot(A('c1', pad=-1.10), 'tarc', (1, 1.08), '50% 40%', [TA((far('c1'), 'calm'), (A('c1', 'customer', -.1), 'warm'))]),
 # with the customer, not behind her
 shot(A('e1', pad=-.90), 'rail8', (1, 1.04), '50% 45%', fade=True),
 shot(A('t3', pad=-.45), 'saleB', (1, 1.03), '45% 42%', [TA((far('t3'), 'smile')), SP((far('t3'), 'warm'), (A('t3', E, -.2), 'smile'))]),
 shot(A('e2', pad=-.45), 'sht', (1, 1.05), '50% 42%', [st('o', A('e2', 'फिर', .30))]),
 shot(A('e3', pad=-.75), 'saleB', (1.02, 1.05), '55% 42%', [TA((far('e3'), 'warm')), SP((far('e3'), 'calm'))]),
 shot(A('e3', 'दूसरा', -.25), 'sz2', (1, 1.05), '50% 50%'),
 shot(A('e4', pad=-.65), 'saleT', (1, 1.03), '45% 42%', [TA((far('e4'), 'warm')), SW((far('e4'), 'calm'))]),
 shot(A('e4', 'आपको', -.25), 'tarc', (1, 1.05), '50% 40%', [TA((far('e4'), 'ask'), (A('e4', E, -.3), 'smile'))], [chip(A('e4', 'आपको', -.05), 'Kaisa lag raha hai?')]),
 shot(A('e5', pad=-.60), 'tarc', (1.03, 1.05), '50% 40%', [TA((far('e5'), 'warm'))]),
 shot(A('e5', 'room', -.25), 'room', (1, 1.04), '50% 45%'),
 shot(A('e5', 'Customer', -.25), 'nob', (1, 1.05), '50% 50%'),
 shot(A('e6', pad=-.65), 'room', (1, 1.05), '45% 45%', [st('k', A('e6', 'floor', .25))]),
 shot(A('e6', 'Next', -.20), 'sunw', (1, 1.05), '50% 45%', [SW((far('e6'), 'warm'), (A('e6', E, -.6), 'smile'))]),
 # the practice
 shot(A('g1', pad=-1.00), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'count', -.1), A('g1', 'कितने', -.1, n=2)), st('p2', A('g1', 'कितने', -.1, n=2))], fade=True),
 # that evening
 shot(A('h1', pad=-1.20), 'saleN', (1, 1.04), '55% 42%', [TA((far('h1'), 'calm')), NI((far('h1'), 'calm'))], fade=True),
 shot(A('h1', 'count', -.35), 'eve', (1, 1.05), '50% 45%'),
 shot(A('n1', pad=-.50), 'saleN', (1.02, 1.05), '55% 42%', [TA((far('n1'), 'calm')), NI((far('n1'), 'ask'))]),
 shot(A('n1', 'three', -.10), 'eve', (1.04, 1.09), '60% 48%', [st('m', far('n1'))]),
 shot(A('t4', pad=-1.10), 'tarc', (1, 1.05), '50% 40%', [TA((far('t4'), 'calm'), (A('t4', pad=-.2), 'smile'))]),
 shot(A('t4', 'bill', -.15), 'eve', (1.04, 1.07), '60% 48%', [st('b', A('t4', 'bill', .0))]),
 shot(A('t4', E, 1.0), 'bl3', (1, 1.08), '50% 50%', fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "The Fitting Room Is the Sale", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 6.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Tara": "Sia", "Sunita ji": "AB", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
