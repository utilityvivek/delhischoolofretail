#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 5: "Complete the Look"
# Nine white shirts and one red, one green sock. Rohit describes ever more colours to his old friend Arjun, who sees red and green alike and has worn only white since the whole class laughed; Rohit laughed the most.
# So today he does not describe, he shows: light and dark. At the end both friends wear one red and one green sock.
# python3 lessons/fas5.py [order]
from lessonkit import *
SLUG = 'complete-the-look'
narrator_1 = V('narrator', None, 'narrator')
rohit_1 = V('rohit', 'Rohit', 'rohit')
arjun_1 = V('arjun', 'Arjun', 'arjun')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
arjun_2 = V('arjun', 'Arjun', 'arjun2')
arjun_3 = V('arjun', 'Arjun', 'arjun3')
narrator_2 = V('narrator', None, 'narrator2')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
narrator_3 = V('narrator', None, 'narrator3')
arjun_4 = V('arjun', 'Arjun', 'arjun4')
rohit_4 = V('rohit', 'Rohit', 'rohit4')
narrator_4 = V('narrator', None, 'narrator4')
sneha_1 = V('sneha', 'Sneha', 'sneha')
arjun_5 = V('arjun', 'Arjun', 'arjun5')
rohit_5 = V('rohit', 'Rohit', 'rohit5')
lines = [
 narrator_1('a1', 'अर्जुन के पास, nine shirts हैं। और सारी, white।', 'Arjun ke paas, 9 shirts hain. Aur saari, white.', 0.9),
 narrator_1('a2', 'उसके पुराने friend, रोहित को लगता है, कि अर्जुन boring है। पर reason, कुछ और था।', 'Uske purane friend, Rohit ko lagta hai, ki Arjun boring hai. Par reason, kuch aur tha.', 0.7),
 narrator_1('b1', 'कल, स्नेहा को, hospital में, best nurse का award मिलेगा। और अर्जुन को, अच्छा दिखना है।', 'Kal, Sneha ko, hospital mein, Best Nurse ka award milega. Aur Arjun ko, achha dikhna hai.', 1.3),
 rohit_1('r1', 'अर्जुन, इस बार, white नहीं! Olive jacket, rust sweater, और maroon muffler। Superb लगेगा!', 'Arjun, is baar, white nahi! Olive jacket, rust sweater, aur maroon muffler. Superb lagega!', 0.7),
 arjun_1('j1', 'नहीं, रोहित। बस, एक white shirt, दे दीजिए।', 'Nahi, Rohit. Bas, ek white shirt, de dijiye.', 0.8),
 narrator_1('b2', 'रोहित ने, फिर समझाया। इस बार, और भी ज़्यादा colours के name लेकर।', 'Rohit ne, phir samjhaya. Is baar, aur bhi zyada colours ke name lekar.', 0.9),
 narrator_1('b3', 'तभी, उसने, अर्जुन के socks देखे।', 'Tabhi, usne, Arjun ke socks dekhe.', 1.0),
 rohit_2('r2', 'अर्जुन, आपके socks! एक red है, और एक green।', 'Arjun, aapke socks! Ek red hai, aur ek green.', 1.9),
 arjun_2('j2', 'कौन सा, red है?', 'Kaun sa, red hai?', 1.3),
 arjun_2('j3', 'मुझे, red और green, एक जैसे दिखते हैं। बचपन से।', 'Mujhe, red aur green, ek jaise dikhte hain. Bachpan se.', 2.0),
 arjun_3('j4', 'College में भी, यही हुआ था। पूरी class, हँसी थी। तब से, मैं, सिर्फ़ white पहनता हूँ।', 'College mein bhi, yahi hua tha. Poori class, hansi thi. Tab se, main, sirf white pehenta hoon.', 0.8),
 narrator_2('c1', 'रोहित को, वह दिन याद था। उस दिन, सबसे ज़्यादा, वही हँसा था। पर उसने, कभी नहीं पूछा, कि सिर्फ़ white, क्यों।', 'Rohit ko, woh din yaad tha. Us din, sabse zyada, wahi hansa tha. Par usne, kabhi nahi poocha, ki sirf white, kyun.', 2.0),
 rohit_3('r3', 'अर्जुन, आज मैं, बताऊँगा नहीं। दिखाऊँगा।', 'Arjun, aaj main, bataunga nahi. Dikhaunga.', 1.8),
 narrator_3('e1', 'Complete look का मतलब, बहुत सारी चीज़ें नहीं। सिर्फ़ एक piece, जो outfit को पूरा कर दे।', 'Complete look ka matlab, bahut saari cheezein nahi. Sirf ek piece, jo outfit ko poora kar de.', 1.2),
 narrator_3('e2', 'Three चीज़ें, match कीजिए। Colour। Light shirt के साथ, dark jacket।', '3 cheezein, match kijiye. Colour. Light shirt ke saath, dark jacket.', 0.8),
 narrator_3('e2b', 'Occasion। Award function है, तो jacket। Hoodie नहीं। और season। December की शाम है, तो कुछ warm।', 'Occasion. Award function hai, toh jacket. Hoodie nahi. Aur season. December ki shaam hai, toh kuch warm.', 0.5),
 narrator_3('e3', 'फिर, describe मत कीजिए। दिखाइए। Shirt के ऊपर, jacket रखिए। और customer को, mirror के सामने लाइए।', 'Phir, describe mat kijiye. Dikhaiye. Shirt ke upar, jacket rakhiye. Aur customer ko, mirror ke saamne laaiye.', 0.9),
 arjun_4('j5', 'Light के साथ, dark। यह तो, मुझे भी, दिखता है।', 'Light ke saath, dark. Yeh toh, mujhe bhi, dikhta hai.', 1.1),
 rohit_4('r4', 'बस, यही एक piece, चाहिए था।', 'Bas, yahi ek piece, chahiye tha.', 0.7),
 narrator_3('g1', 'आज के stock से, three looks बनाइए। Office, wedding, और travel। और एक colleague को, बिना कुछ कहे, दिखाइए।', 'Aaj ke stock se, 3 looks banaiye. Office, wedding, aur travel. Aur ek colleague ko, bina kuch kahe, dikhaiye.', 1.5),
 narrator_4('h1', 'अगले दिन, award के बाद।', 'Agle din, award ke baad.', 1.6),
 sneha_1('s1', 'अर्जुन, यह jacket, बहुत अच्छी है। पर यह socks?', 'Arjun, yeh jacket, bahut achhi hai. Par yeh socks?', 0.8),
 arjun_5('j6', 'यह, मैंने, जानकर पहने हैं।', 'Yeh, maine, jaankar pehne hain.', 0.8),
 sneha_1('s2', 'और रोहित, आपने भी?', 'Aur Rohit, aapne bhi?', 1.1),
 rohit_5('r5', 'यह, complete look है।', 'Yeh, complete look hai.', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'arjun': 'hC0z6DOwpu8grDLQlXgI', 'sneha': 'xccfcojYYGnqTTxwZEDU'}
TAG = {'a1': '[warmly] ', 'a2': '[warmly] ', 'b1': '[warmly] ', 'r1': '[confident] ', 'j1': '[calm] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'r2': '[warmly] ', 'j2': '[calm] ', 'j3': '[calm] ', 'j4': '[calm] ', 'c1': '[calm] ', 'r3': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e2b': '[confident] ', 'e3': '[confident] ', 'j5': '[warmly] ', 'r4': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 's1': '[warmly] ', 'j6': '[warmly] ', 's2': '[warmly] ', 'r5': '[warmly] '}
record(SLUG, lines, VO, TAG)
RO, AW, AJ, SA, RC, SH = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'arjunw', 'arjunj', 'snehaa', 'rohitc', 'sneha')]
SHOTS = [
 # nine white shirts
 shot({'at': 'a1'}, 'wr9', (1, 1.08), '50% 40%', [], [chip(A('a1', 'nine', -.05), '9 shirts')]),
 shot(A('a2', pad=-.35), 'saleA', (1, 1.05), '45% 42%', [RO((far('a2'), 'smile')), AW((far('a2'), 'calm'))]),
 shot(A('a2', 'reason', -.25), 'arjc', (1, 1.05), '50% 40%', [AW((far('a2'), 'sad'))]),
 # tomorrow is Sneha's evening
 shot(A('b1', pad=-.85), 'arjc', (1, 1.04), '50% 40%', [AW((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'और', -.25), 'saleA', (1, 1.03), '55% 42%', [RO((far('b1'), 'smile')), AW((far('b1'), 'warm'))]),
 shot(A('r1', pad=-.45), 'rohf', (1, 1.04), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('r1', 'Olive', -.25), 'col3', (1, 1.05), '50% 50%', [st('a', far('r1'), A('r1', 'rust', -.10)), st('b', A('r1', 'rust', -.10), A('r1', 'maroon', -.10)), st('c', A('r1', 'maroon', -.10))], [chip(A('r1', 'Olive', -.05), 'Olive', A('r1', 'rust', -.15)), chip(A('r1', 'rust', -.10), 'Rust', A('r1', 'maroon', -.15)), chip(A('r1', 'maroon', -.10), 'Maroon')]),
 shot(A('j1', pad=-.55), 'arjc', (1, 1.05), '50% 40%', [AW((far('j1'), 'calm'), (A('j1', 'white', -.2), 'sad'))]),
 shot(A('b2', pad=-.45), 'saleA', (1.02, 1.06), '45% 42%', [RO((far('b2'), 'smile')), AW((far('b2'), 'sad'))]),
 # the socks
 shot(A('b3', pad=-.55), 'rohf', (1.04, 1.07), '50% 40%', [RO((far('b3'), 'smile'), (A('b3', 'socks', -.3), 'calm'))]),
 shot(A('b3', 'socks', -.15), 'sok', (1, 1.05), '50% 50%', [st('y', far('b3'))]),
 shot(A('r2', pad=-.40), 'rohf', (1.07, 1.11), '50% 40%', [RO((far('r2'), 'worry'))]),
 shot(A('r2', 'red', -.35), 'sok', (1.08, 1.14), '45% 40%', [st('y', far('r2'))]),
 shot(A('j2', pad=-.65), 'arjc', (1.02, 1.05), '50% 40%', [AW((far('j2'), 'calm'))]),
 # through his eyes
 shot(A('j2', E, .35), 'sok', (1.05, 1.10), '45% 40%', [st('y', far('j2'), A('j2', E, 1.35)), st('x', A('j2', E, .95))]),
 shot(A('j3', 'एक', -.30), 'arjc', (1.04, 1.08), '50% 40%', [AW((far('j3'), 'sad'))]),
 shot(A('j4', pad=-.55), 'arjc', (1, 1.03), '50% 40%', [AW((far('j4'), 'calm'))]),
 shot(A('j4', 'पूरी', -.45), 'clg', (1, 1.05), '45% 45%', [who_('ro0', (far('j4'), 'smile')), who_('c2', (far('j4'), 'smile')), who_('c1', (far('j4'), 'smile')), who_('aj0', (far('j4'), 'calm'), (A('j4', 'हँसी', -.2), 'sad'))], fade=True),
 shot(A('j4', 'तब', -.30), 'arjc', (1, 1.05), '50% 40%', [AW((far('j4'), 'sad'))], fade=True),
 shot(A('c1', pad=-1.30), 'rohf', (1, 1.05), '50% 40%', [RO((far('c1'), 'worry'))]),
 shot(A('c1', 'सबसे', -.30), 'clg', (1.14, 1.24), '52% 38%', [who_('ro0', (far('c1'), 'smile')), who_('c2', (far('c1'), 'smile')), who_('c1', (far('c1'), 'smile')), who_('aj0', (far('c1'), 'sad'))], fade=True),
 shot(A('c1', 'पर', -.25), 'rohf', (1.05, 1.11), '50% 40%', [RO((far('c1'), 'sad'))], fade=True),
 shot(A('r3', pad=-1.20), 'saleA', (1, 1.05), '45% 42%', [RO((far('r3'), 'calm'), (A('r3', 'दिखाऊँगा', -.2), 'warm')), AW((far('r3'), 'calm'), (A('r3', E, .0), 'warm'))]),
 # one piece that completes it
 shot(A('e1', pad=-.60), 'fmm', (1, 1.05), '58% 45%', [st('j', A('e1', 'पूरा', -.20))], fade=True),
 shot(A('e2', pad=-.45), 'crd5', (1, 1.03), '50% 48%', [st('a', A('e2', 'match', -.05))]),
 shot(A('e2', 'Light', -.25), 'fmm', (1.03, 1.08), '58% 45%', [st('j', A('e2', 'dark', -.10))]),
 shot(A('e2b', pad=-.35), 'crd5', (1, 1.05), '50% 48%', [st('b', far('e2b'), A('e2b', 'season', -.15)), st('c', A('e2b', 'season', -.15))]),
 shot(A('e3', pad=-.60), 'saleA', (1, 1.03), '45% 42%', [RO((far('e3'), 'warm')), AW((far('e3'), 'calm'))]),
 shot(A('e3', 'Shirt', -.25), 'fmm', (1.02, 1.05), '58% 45%', [st('j', A('e3', 'jacket', -.10))]),
 shot(A('e3', 'customer', -.30), 'mira', (1, 1.06), '50% 42%', [AJ((far('e3'), 'calm'), (A('e3', E, -.3), 'warm'))]),
 shot(A('j5', pad=-.65), 'fmm', (1.04, 1.08), '58% 45%', [st('x', far('j5'))]),
 shot(A('j5', 'यह', -.25), 'arjj', (1, 1.06), '50% 40%', [AJ((far('j5'), 'calm'), (A('j5', 'मुझे', -.1), 'warm'), (A('j5', E, -.2), 'smile'))]),
 shot(A('r4', pad=-.40), 'saleC', (1, 1.04), '45% 42%', [RO((far('r4'), 'warm')), AJ((far('r4'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.80), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'Office', -.1), A('g1', 'wedding', -.1)), st('p2', A('g1', 'wedding', -.1), A('g1', 'travel', -.1)), st('p3', A('g1', 'travel', -.1))], fade=True),
 # the evening
 shot(A('h1', pad=-1.10), 'saleS', (1, 1.04), '50% 40%', [SA((far('h1'), 'smile')), AJ((far('h1'), 'smile'))], fade=True),
 shot(A('s1', 'यह', -.25), 'sneh', (1, 1.04), '50% 40%', [SA((far('s1'), 'smile'), (A('s1', 'पर', -.1), 'ask'))]),
 shot(A('s1', E, -.10), 'fee1', (1, 1.05), '50% 50%'),
 shot(A('j6', 'मैंने', -.30), 'arjh', (1, 1.05), '50% 40%', [AJ((far('j6'), 'warm'), (A('j6', E, -.2), 'smile'))]),
 shot(A('s2', pad=-.45), 'sneh', (1.03, 1.06), '50% 40%', [SA((far('s2'), 'ask'), (A('s2', E, -.2), 'smile'))]),
 shot(A('r5', pad=-.55), 'rohh', (1, 1.05), '50% 40%', [RC((far('r5'), 'warm'), (A('r5', E, .0), 'smile'))]),
 shot(A('r5', E, .55), 'fee2', (1, 1.08), '50% 50%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Complete the Look", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Arjun": "Yash M", "Sneha": "Kanika", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
