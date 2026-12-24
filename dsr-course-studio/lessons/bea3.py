#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 3: "Suggest, Don't Push"
# Nikhil walks past the poster in front of the store every day, and one thing on it he has never noticed. A customer in a tracksuit asks for a moisturiser; he offers her a concealer for the mark at her eyebrow. "Maine, is mark ke baare mein, kuch poocha tha?"
# She is the boxing champion on the poster. The photographer wanted to remove the mark and she said no: "Yeh mark nahi, mera medal hai." One main product, one simple reason, one lower-price choice, and never a flaw that nobody mentioned.
# python3 lessons/bea3.py [order]
from lessonkit import *
SLUG = 'suggest-dont-push'
narrator_1 = V('narrator', None, 'narrator')
himani_1 = V('himani', 'Himani', 'himani')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
himani_2 = V('himani', 'Himani', 'himani2')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
narrator_2 = V('narrator', None, 'narrator2')
narrator_3 = V('narrator', None, 'narrator3')
nikhil_3 = V('nikhil', 'Nikhil', 'nikhil3')
himani_3 = V('himani', 'Himani', 'himani3')
narrator_4 = V('narrator', None, 'narrator4')
nikhil_4 = V('nikhil', 'Nikhil', 'nikhil4')
lines = [
 narrator_1('a1', 'हमारे store के बाहर, एक poster है। निखिल, उसे रोज़ देखता है।', 'Hamare store ke bahar, ek poster hai. Nikhil, use roz dekhta hai.', 0.9),
 narrator_1('a2', 'फिर भी, उस poster की एक बात, उसने कभी notice नहीं की।', 'Phir bhi, us poster ki ek baat, usne kabhi notice nahi ki.', 0.8),
 narrator_1('b1', 'उस सुबह, एक customer आईं। Tracksuit में, सीधे practice से।', 'Us subah, ek customer aayin. Tracksuit mein, seedhe practice se.', 1.4),
 himani_1('h1', 'Good morning। मैं, दिन में four times, face wash करती हूँ। Skin, dry हो जाती है। एक moisturiser दिखाइए।', 'Good morning. Main, din mein 4 times, face wash karti hoon. Skin, dry ho jaati hai. Ek moisturiser dikhaiye.', 0.8),
 nikhil_1('n1', "ज़रूर, Ma'am। और आपके इस mark के लिए, concealer भी है। Two minutes में, mark दिखेगा ही नहीं।", "Zaroor, ma'am. Aur aapke is mark ke liye, concealer bhi hai. 2 minutes mein, mark dikhega hi nahi.", 0.7),
 himani_1('h2', 'मैंने, इस mark के बारे में, कुछ पूछा था?', 'Maine, is mark ke baare mein, kuch poocha tha?', 1.6),
 narrator_1('b2', 'निखिल, help करना चाहता था। School में, उसके glasses पर, रोज़ comment होते थे। उसे लगा, हर कोई, कुछ छुपाना चाहता है।', 'Nikhil, help karna chahta tha. School mein, uske glasses par, roz comment hote the. Use laga, har koi, kuch chhupana chahta hai.', 2.0),
 himani_2('h3', 'एक minute। बाहर का poster, ध्यान से देखिए।', 'Ek minute. Bahar ka poster, dhyaan se dekhiye.', 1.0),
 nikhil_2('n2', "Ma'am। यह तो, आप हैं!", "Ma'am. Yeh toh, aap hain!", 1.7),
 narrator_2('b3', 'हिमानी। National boxing champion। और poster पर, eyebrow के पास, वही mark।', 'Himani. National boxing champion. Aur poster par, eyebrow ke paas, wahi mark.', 0.9),
 himani_2('h4', 'Photographer ने कहा था, mark edit कर देते हैं। मैंने मना कर दिया। यह, national final का है। यह mark नहीं, मेरा medal है।', 'Photographer ne kaha tha, mark edit kar dete hain. Maine mana kar diya. Yeh, national final ka hai. Yeh mark nahi, mera medal hai.', 0.9),
 nikhil_2('n3', "Sorry, Ma'am। आपने जो बताया, मैंने सुना नहीं। और जो नहीं बताया, मैंने वही देखा।", "Sorry, ma'am. Aapne jo bataya, maine suna nahi. Aur jo nahi bataya, maine wahi dekha.", 1.5),
 narrator_3('e1', 'First। सिर्फ़ उसी concern पर बात कीजिए, जो customer ने, ख़ुद बताया है।', 'First. Sirf usi concern par baat kijiye, jo customer ne, khud bataya hai.', 1.6),
 narrator_3('e4', 'Mark, age, या weight पर, अपनी तरफ़ से, कभी comment मत कीजिए।', 'Mark, age, ya weight par, apni taraf se, kabhi comment mat kijiye.', 0.7),
 narrator_3('e2', 'Second। One main product, और one simple reason।', 'Second. 1 main product, aur 1 simple reason.', 0.8),
 nikhil_3('n4', "Ma'am, यह moisturiser, four ninety-nine rupees का है। Face wash के बाद, यह, skin को soft रखता है।", "Ma'am, yeh moisturiser, 499 rupees ka hai. Face wash ke baad, yeh, skin ko soft rakhta hai.", 0.6),
 narrator_3('e3', 'Third। One lower-price choice।', 'Third. 1 lower-price choice.', 0.8),
 nikhil_3('n5', 'और यह, two forty-nine rupees का है। काम वही है, बस pack छोटा है। Choice, आपकी है।', 'Aur yeh, 249 rupees ka hai. Kaam wahi hai, bas pack chhota hai. Choice, aapki hai.', 0.6),
 himani_3('h5', 'Small pack दीजिए। यह, मेरे gym bag में रहेगा।', 'Small pack dijiye. Yeh, mere gym bag mein rahega.', 0.9),
 narrator_3('g1', 'आज, two budgets के लिए, suggest करने की practice कीजिए। एक customer का budget, three hundred rupees है। दूसरे का, one thousand।', 'Aaj, 2 budgets ke liye, suggest karne ki practice kijiye. Ek customer ka budget, 300 rupees hai. Doosre ka, 1,000.', 1.4),
 narrator_4('j1', 'Next week, हिमानी फिर आईं। अपनी पूरी team के साथ।', 'Next week, Himani phir aayin. Apni poori team ke saath.', 1.8),
 narrator_4('j2', 'सबके face पर, कोई न कोई mark था। और निखिल ने, सिर्फ़ एक question पूछा।', 'Sabke face par, koi na koi mark tha. Aur Nikhil ne, sirf ek question poocha.', 0.9),
 nikhil_4('n6', 'Good morning। आज, आपको, क्या चाहिए?', 'Good morning. Aaj, aapko, kya chahiye?', 0.7),
 himani_3('h6', 'निखिल, आपके glasses, टेढ़े हैं।', 'Nikhil, aapke glasses, tedhe hain.', 1.3),
 nikhil_4('n7', "Ma'am, मैंने पूछा था?", "Ma'am, maine poocha tha?", 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'himani': 'FtcqBL9uKtROtyotPjvE', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[calm] ', 'h1': '[calm] ', 'n1': '[warmly] ', 'h2': '[serious] ', 'b2': '[calm] ', 'h3': '[calm] ', 'n2': '[serious] ', 'b3': '[warmly] ', 'h4': '[warmly] ', 'n3': '[serious] ', 'e1': '[confident] ', 'e4': '[confident] ', 'e2': '[confident] ', 'n4': '[confident] ', 'e3': '[confident] ', 'n5': '[confident] ', 'h5': '[warmly] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'j2': '[warmly] ', 'n6': '[warmly] ', 'h6': '[warmly] ', 'n7': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI, HI, NK, BA, BB, BC, BD, HB = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('nikhilstaff', 'himani', 'nikk', 'bxa', 'bxb', 'bxc', 'bxd', 'himanib')]
TEAM = lambda *m: [BA(*m), BB(*m), HI(*m), BC(*m), BD(*m)]
SHOTS = [
 # a poster at the door; there is one thing in it that he never noticed
 shot({'at': 'a1'}, 'frt', (1, 1.05), '50% 50%', [NI((far('a1'), 'calm'), (A('a1', 'रोज़', -.1), 'smile'))]),
 shot(A('a2', pad=-.40), 'frt', (1.22, 1.32), '22% 45%', [NI((far('a2'), 'smile'))]),
 # a customer comes straight from her practice
 shot(A('b1', pad=-.80), 'ent', (1, 1.05), '55% 55%', [NI((far('b1'), 'smile')), HI((far('b1'), 'warm'), (A('b1', 'सीधे', -.1), 'smile'))], fade=True),
 shot(A('h1', pad=-.35), 'himc', (1, 1.04), '50% 40%', [HI((far('h1'), 'smile'), (A('h1', 'मैं', -.1), 'warm'))]),
 # she says what she needs; he looks at her mark
 shot(A('h1', 'Skin', -.30), 'himc', (1.45, 1.70), '57% 27%', [HI((far('h1'), 'calm'))]),
 shot(A('h1', 'एक', -.25), 'himc', (1.03, 1.06), '50% 40%', [HI((far('h1'), 'warm'), (A('h1', 'दिखाइए', -.1), 'smile'))]),
 shot(A('n1', pad=-.40), 'nikc', (1, 1.06), '50% 40%', [NI((far('n1'), 'smile'))]),
 shot(A('n1', E, .10), 'himc', (1.06, 1.09), '50% 40%', [HI((far('n1'), 'calm'), (A('n1', E, .45), 'stern'))]),
 shot(A('h2', pad=-.40), 'himc', (1.12, 1.18), '50% 38%', [HI((far('h2'), 'stern'))]),
 shot(A('h2', E, .30), 'nikc', (1.06, 1.10), '50% 40%', [NI((far('h2'), 'worry'), (A('h2', E, 1.0), 'sad'))]),
 # he wanted to help: his own glasses, at school
 shot(A('b2', 'School', -.50), 'sch', (1, 1.06), '50% 45%', [NK((far('b2'), 'calm'), (A('b2', 'glasses', -.1), 'worry'), (A('b2', 'comment', -.1), 'sad'))], fade=True),
 shot(A('b2', 'उसे', -.35), 'sch', (1.45, 1.58), '49% 33%', [NK((far('b2'), 'sad'))]),
 shot(A('h3', pad=-.65), 'himc', (1.02, 1.06), '50% 40%', [HI((far('h3'), 'calm'), (A('h3', 'बाहर', -.1), 'warm'))], fade=True),
 # the woman on the poster stands in front of him
 shot(A('h3', E, .25), 'post2', (1, 1.03), '50% 45%', [NI((far('h3'), 'calm'), (A('h3', E, .9), 'ask')), HI((far('h3'), 'warm'))]),
 shot(A('n2', pad=-.35), 'post2', (1.05, 1.09), '45% 35%', [NI((far('n2'), 'ask'), (A('n2', 'आप', -.1), 'smile')), HI((far('n2'), 'warm'), (A('n2', E, -.1), 'smile'))]),
 shot(A('b3', pad=-.40), 'pos', (1, 1.05), '50% 45%'),
 shot(A('b3', 'eyebrow', -.55), 'posz', (1, 1.12), '48% 15%'),
 # she did not let them edit it
 shot(A('h4', pad=-.40), 'himc', (1, 1.05), '50% 40%', [HI((far('h4'), 'calm'), (A('h4', 'मना', -.1), 'smile'))]),
 shot(A('h4', 'यह', -.35), 'fin', (1, 1.06), '50% 45%', [HB((far('h4'), 'warm'), (A('h4', 'final', -.1), 'smile'))]),
 shot(A('h4', 'यह', -.25, n=2), 'himc', (1.05, 1.10), '50% 40%', [HI((far('h4'), 'warm'), (A('h4', 'medal', -.1), 'smile'))]),
 shot(A('n3', pad=-.55), 'nikc', (1.02, 1.08), '50% 40%', [NI((far('n3'), 'sad'), (A('n3', 'आपने', -.1), 'worry'), (A('n3', 'और', -.1), 'sad'))]),
 # first: only the concern the customer has told you
 shot(A('e1', pad=-.75), 'con', (1, 1.05), '50% 50%', over=[chip(A('e1', 'First', .05), '1. Customer ka concern')], fade=True),
 shot(A('e4', pad=-.35), 'nos', (1, 1.05), '50% 50%', [st('a', A('e4', 'Mark', -.10)), st('b', A('e4', 'age', -.12)), st('c', A('e4', 'weight', -.12))]),
 # second: one main product, one simple reason
 shot(A('e2', pad=-.40), 'prd', (1, 1.05), '40% 50%', [st('a', A('e2', 'One', -.10)), st('b', A('e2', 'one', -.10))], [chip(A('e2', 'Second', .05), '2. Main product, 1 reason')]),
 shot(A('n4', pad=-.30), 'two4', (1, 1.05), '50% 45%', [NI((far('n4'), 'warm'), (A('n4', 'moisturiser', -.1), 'smile')), HI((far('n4'), 'calm'), (A('n4', 'four', .2), 'warm'))]),
 shot(A('n4', 'Face', -.30), 'nikc', (1.02, 1.06), '50% 40%', [NI((far('n4'), 'warm'), (A('n4', 'soft', -.1), 'smile'))]),
 # third: one choice at a lower price
 shot(A('e3', pad=-.35), 'prd', (1.03, 1.07), '60% 50%', [st('b', far('e3'), A('e3', 'One', -.10)), st('c', A('e3', 'One', -.10))], [chip(A('e3', 'Third', .05), '3. Lower-price choice')]),
 shot(A('n5', pad=-.30), 'two4', (1.05, 1.09), '50% 50%', [NI((far('n5'), 'smile'), (A('n5', 'बस', -.1), 'warm')), HI((far('n5'), 'warm'), (A('n5', 'काम', -.1), 'smile'))]),
 shot(A('n5', 'Choice', -.30), 'nikc', (1.04, 1.07), '50% 40%', [NI((far('n5'), 'warm'), (A('n5', 'आपकी', -.1), 'smile'))]),
 shot(A('h5', pad=-.35), 'himc', (1.02, 1.07), '50% 40%', [HI((far('h5'), 'warm'), (A('h5', 'gym', -.1), 'smile'))]),
 # today's practice
 shot(A('g1', pad=-.75), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'three', -.10), A('g1', 'one', -.10)), st('b', A('g1', 'one', -.10))], fade=True),
 # she comes back with her whole team, and every face has its mark
 shot(A('j1', pad=-1.10), 'team', (1.08, 1.0), '50% 40%', TEAM((far('j1'), 'warm'), (A('j1', 'team', -.1), 'smile')), fade=True),
 shot(A('j2', pad=-.40), 'team', (1.28, 1.38), '30% 26%', TEAM((far('j2'), 'warm'))),
 shot(A('j2', 'और', -.35), 'nikw', (1, 1.03), '50% 40%', [NI((far('j2'), 'calm'), (A('j2', 'सिर्फ़', -.1), 'warm'))]),
 shot(A('n6', pad=-.35), 'nikw', (1.04, 1.08), '50% 40%', [NI((far('n6'), 'smile'), (A('n6', 'क्या', -.1), 'ask'))]),
 # and she says something that he did not ask
 shot(A('h6', pad=-.55), 'himc', (1.02, 1.07), '50% 40%', [HI((far('h6'), 'warm'), (A('h6', 'glasses', -.1), 'ask'))]),
 shot(A('n7', pad=-.45), 'nikw', (1.05, 1.09), '50% 40%', [NI((far('n7'), 'calm'), (A('n7', 'मैंने', -.1), 'warm'), (A('n7', E, .1), 'smile'))]),
 shot(A('n7', E, .55), 'team', (1.05, 1.0), '50% 40%', TEAM((far('n7'), 'smile'))),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Suggest, Don't Push", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Himani": "Yashvi G", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
