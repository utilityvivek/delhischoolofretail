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
 narrator_1('a2', 'और जो एक missing था, वही, उस दिन की, सबसे अच्छी sale थी।', 'Aur jo ek missing tha, wahi, us din ki, sabse achhi sale thi.', 0.7),
 narrator_1('b1', 'तारा का, यह पहला week था। Customer के सामने, कपड़े count करना, उसे अच्छा नहीं लगता था।', 'Tara ka, yeh pehla week tha. Customer ke saamne, kapde count karna, use achha nahi lagta tha.', 1.3),
 tara_1('t1', 'निखिल, उन्हें लगेगा, कि मैं, उन पर doubt कर रही हूँ।', 'Nikhil, unhe lagega, ki main, un par doubt kar rahi hoon.', 0.7),
 narrator_1('b2', 'इसलिए, जब सुनीता जी अंदर गईं, तो तारा ने, चुपचाप count किया। Eight। पर उन्हें, बताया नहीं।', 'Isliye, jab Sunita ji andar gayin, toh Tara ne, chupchaap count kiya. 8. Par unhe, bataya nahi.', 0.9),
 narrator_1('b3', 'Twenty minute बाद, वह बाहर आईं। तारा ने, फिर count किया। Seven।', '20 minute baad, woh baahar aayin. Tara ne, phir count kiya. 7.', 1.0),
 narrator_1('b4', 'एक maroon cardigan, नहीं था। Room, ख़ाली था। Hook भी, ख़ाली था।', 'Ek maroon cardigan, nahi tha. Room, khaali tha. Hook bhi, khaali tha.', 0.9),
 narrator_2('b5', 'अब, एक ग़लत question, और सुनीता जी, यहाँ, दोबारा नहीं आएँगी।', 'Ab, ek galat question, aur Sunita ji, yahan, dobara nahi aayengi.', 1.2),
 tara_2('t2', "Ma'am, इन सब में, आपको सबसे अच्छा, क्या लगा?", "Ma'am, in sab mein, aapko sabse achha, kya laga?", 1.6),
 sunita_1('u1', 'यह! इतना अच्छा लगा, कि मैंने, इसे उतारा ही नहीं।', 'Yeh! Itna achha laga, ki maine, ise utaara hi nahi.', 1.0),
 narrator_2('b6', 'Cardigan, उनकी shawl के नीचे था।', 'Cardigan, unki shawl ke neeche tha.', 0.9),
 sunita_1('u2', 'पर बेटा, आप पहले बता देतीं, कि eight हैं। तो मैं, ख़ुद याद रखती।', 'Par beta, aap pehle bata detin, ki 8 hain. Toh main, khud yaad rakhti.', 0.9),
 narrator_2('c1', 'Count, doubt नहीं है। Count, customer की भी, help है।', 'Count, doubt nahi hai. Count, customer ki bhi, help hai.', 1.4),
 narrator_3('e1', 'इसलिए, trial से पहले, customer के साथ, count कीजिए।', 'Isliye, trial se pehle, customer ke saath, count kijiye.', 1.2),
 tara_3('t3', "Ma'am, यह, eight pieces हैं।", "Ma'am, yeh, 8 pieces hain.", 0.6),
 narrator_3('e2', 'Number, लिख लीजिए। और trial के बाद, फिर count कीजिए।', 'Number, likh lijiye. Aur trial ke baad, phir count kijiye.', 0.6),
 narrator_3('e3', 'Customer को माँगना न पड़े। दूसरा size, पहले से तैयार रखिए।', 'Customer ko maangna na pade. Doosra size, pehle se taiyaar rakhiye.', 0.8),
 narrator_3('e4', 'वह बाहर आएँ, तो एक open question पूछिए। आपको, इसमें, कैसा लग रहा है?', 'Woh baahar aayein, toh ek open question poochiye. Aapko, ismein, kaisa lag raha hai?', 0.8),
 narrator_3('e5', 'Piece कम हो, तो politely पूछिए, और room check कीजिए। Customer का bag, कभी check मत कीजिए।', 'Piece kam ho, toh politely poochiye, aur room check kijiye. Customer ka bag, kabhi check mat kijiye.', 0.8),
 narrator_3('e6', 'और हर trial के बाद, two minute में, room clear कीजिए। Hook, stool, और floor। Next customer को, पिछले customer का, कुछ भी नहीं मिलना चाहिए।', 'Aur har trial ke baad, 2 minute mein, room clear kijiye. Hook, stool, aur floor. Next customer ko, pichhle customer ka, kuch bhi nahi milna chahiye.', 0.8),
 narrator_3('g1', 'आज, five trials handle कीजिए। और हर trial का count, लिखिए। कितने अंदर, कितने बाहर।', 'Aaj, 5 trials handle kijiye. Aur har trial ka count, likhiye. Kitne andar, kitne baahar.', 1.5),
 narrator_4('h1', 'उस शाम, निखिल ने, तारा की count sheet देखी।', 'Us shaam, Nikhil ne, Tara ki count sheet dekhi.', 1.7),
 nikhil_1('n1', 'तारा, आज, three pieces, वापस नहीं आए?', 'Tara, aaj, 3 pieces, wapas nahi aaye?', 0.9),
 tara_4('t4', 'जी। तीनों का, bill बन गया।', 'Ji. Teenon ka, bill ban gaya.', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'tara': 'KYiVPerWcenyBTIvWbfY', 'sunita': 'JSZ6mrlwqYAjKBo9OVaS', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 't1': '[calm] ', 'b2': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 't2': '[warmly] ', 'u1': '[warmly] ', 'b6': '[warmly] ', 'u2': '[warmly] ', 'c1': '[calm] ', 'e1': '[confident] ', 't3': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'e6': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'n1': '[calm] ', 't4': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "The Fitting Room Is the Sale", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Tara": "Sia", "Sunita ji": "AB", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
