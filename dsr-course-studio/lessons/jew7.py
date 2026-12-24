#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 7: "Show It Safely"
# In the evening the guard comes into the store with the store's own diamond ring in his pocket. In the morning Nikhil had put two trays in front of Mohan ji without a count ("aap toh apne hain") and turned round to bring him a glass of water. All day he then suspected every stranger, and never the one he trusts.
# It was a drill with Harpreet's permission. Counting is not doubt: it protects everybody from doubt. Next day: "Pehle, tray lock. Phir, paani."
# python3 lessons/jew7.py [order]
from lessonkit import *
SLUG = 'show-it-safely'
narrator_1 = V('narrator', None, 'narrator')
mohan_1 = V('mohan', 'Mohan ji', 'mohan')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
narrator_2 = V('narrator', None, 'narrator2')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
mohan_2 = V('mohan', 'Mohan ji', 'mohan2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
nikhil_3 = V('nikhil', 'Nikhil', 'nikhil3')
mohan_3 = V('mohan', 'Mohan ji', 'mohan3')
lines = [
 narrator_1('a1', 'शाम को, store में, एक security guard आया।', 'Shaam ko, store mein, ek security guard aaya.', 0.9),
 narrator_1('a2', 'और उसकी जेब में, हमारी ही, diamond ring थी।', 'Aur uski jeb mein, hamari hi, diamond ring thi.', 0.8),
 mohan_1('m1', 'निखिल बेटा, यह ring, सुबह eleven बजे से, मेरी जेब में है।', 'Nikhil beta, yeh ring, subah 11 baje se, meri jeb mein hai.', 1.0),
 narrator_1('b1', 'सुबह, मोहन जी, अपनी बेटी के लिए, ring देखने आए थे। निखिल, उन्हें रोज़, good morning कहता है।', 'Subah, Mohan ji, apni beti ke liye, ring dekhne aaye the. Nikhil, unhe roz, good morning kehta hai.', 1.7),
 nikhil_1('n1', 'मोहन जी, आप तो, अपने हैं। आराम से देखिए।', 'Mohan ji, aap toh, apne hain. Aaram se dekhiye.', 0.9),
 narrator_1('b2', 'उसने, two trays, एक साथ रख दीं। और count, नहीं किया। अपनों के सामने, count क्यों करना?', 'Usne, 2 trays, ek saath rakh di. Aur count, nahi kiya. Apnon ke saamne, count kyun karna?', 0.9),
 mohan_1('m2', 'बेटा, एक glass पानी मिलेगा?', 'Beta, ek glass paani milega?', 1.0),
 narrator_2('b3', 'निखिल, पानी लेने के लिए मुड़ा। सिर्फ़, five seconds के लिए।', 'Nikhil, paani lene ke liye muda. Sirf, 5 seconds ke liye.', 0.9),
 narrator_2('b4', 'शाम को, tray में, एक ring कम थी।', 'Shaam ko, tray mein, ek ring kam thi.', 1.9),
 narrator_2('b5', 'निखिल ने, पूरे दिन के customers को, याद किया। और एक-एक पर, doubt किया।', 'Nikhil ne, poore din ke customers ko, yaad kiya. Aur ek-ek par, doubt kiya.', 1.6),
 narrator_2('b6', 'सिर्फ़ एक नाम, उसने, नहीं सोचा।', 'Sirf ek naam, usne, nahi socha.', 1.0),
 nikhil_2('n2', 'मोहन जी, आपने?', 'Mohan ji, aapne?', 2.1),
 mohan_2('m3', 'Harpreet सर की permission से, बेटा। यह, एक drill थी।', 'Harpreet sir ki permission se, beta. Yeh, ek drill thi.', 1.1),
 mohan_2('m4', 'मैंने, कुछ नहीं किया। मैंने सिर्फ़, एक glass पानी माँगा।', 'Maine, kuch nahi kiya. Maine sirf, ek glass paani maanga.', 1.0),
 mohan_2('m5', 'आज आपने, कितने innocent लोगों पर doubt किया? सुबह count करते, तो किसी पर, नहीं करना पड़ता।', 'Aaj aapne, kitne innocent logon par doubt kiya? Subah count karte, toh kisi par, nahi karna padta.', 1.6),
 narrator_3('b7', 'Count, doubt नहीं है। Count, सबको, doubt से बचाता है।', 'Count, doubt nahi hai. Count, sabko, doubt se bachata hai.', 1.8),
 narrator_3('e1', 'Rule one। एक time पर, सिर्फ़ एक tray।', 'Rule 1. Ek time par, sirf ek tray.', 1.3),
 narrator_3('e2', 'Rule two। Three pieces दिखाए, तो बोलिए, three। वापस आए, तो फिर गिनिए। One, two, three।', 'Rule 2. 3 pieces dikhaye, toh boliye, 3. Wapas aaye, toh phir giniye. 1, 2, 3.', 0.8),
 narrator_3('e3', 'Rule three। Tray को, हर बार lock कीजिए। Tray open है, तो मुड़िए मत।', 'Rule 3. Tray ko, har baar lock kijiye. Tray open hai, toh mudiye mat.', 0.8),
 narrator_3('e4', 'Rule four। High-value set के लिए, two people। एक दिखाए, और एक count करे।', 'Rule 4. High-value set ke liye, 2 people. Ek dikhaye, aur ek count kare.', 0.8),
 narrator_3('g1', 'आज, एक colleague को, three pieces दिखाइए। पूरे count के साथ।', 'Aaj, ek colleague ko, 3 pieces dikhaiye. Poore count ke saath.', 1.2),
 narrator_4('h1', 'अगले दिन, मोहन जी, फिर आए।', 'Agle din, Mohan ji, phir aaye.', 1.9),
 nikhil_3('n3', 'मोहन जी, three rings। One, two, three।', 'Mohan ji, 3 rings. 1, 2, 3.', 0.9),
 mohan_3('m6', 'बेटा, एक glass पानी मिलेगा?', 'Beta, ek glass paani milega?', 1.3),
 nikhil_3('n4', 'ज़रूर, मोहन जी। पहले, tray lock। फिर, पानी।', 'Zaroor, Mohan ji. Pehle, tray lock. Phir, paani.', 1.2),
 mohan_3('m7', 'शाबाश, बेटा। अब, सच में, Anjali के लिए, ring दिखाइए।', 'Shabash, beta. Ab, sach mein, Anjali ke liye, ring dikhaiye.', 2.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'mohan': 'xZp4zaaBzoWhWxxrcAij', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'm1': '[calm] ', 'b1': '[warmly] ', 'n1': '[warmly] ', 'b2': '[calm] ', 'm2': '[warmly] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'b6': '[calm] ', 'n2': '[calm] ', 'm3': '[calm] ', 'm4': '[calm] ', 'm5': '[warmly] ', 'b7': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'n3': '[confident] ', 'm6': '[warmly] ', 'n4': '[warmly] ', 'm7': '[warmly] '}
record(SLUG, lines, VO, TAG)
MO, MP, NI, DE, SH, KA, RA, SU = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('mohan', 'mohanp', 'nikhilstaff', 'dev', 'sharmaji', 'kavita', 'raghav', 'sunita')]
SHOTS = [
 # a guard, and our ring in his pocket
 shot({'at': 'a1'}, 'mohc', (1, 1.05), '50% 40%', [MO((far('a1'), 'calm'))]),
 shot(A('a2', pad=-.35), 'pock', (1, 1.10), '50% 40%'),
 shot(A('m1', pad=-.55), 'mohc', (1.04, 1.07), '50% 40%', [MO((far('m1'), 'calm'), (A('m1', 'यह', -.1), 'stern'))]),
 shot(A('m1', 'मेरी', -.30), 'rct7', (1, 1.07), '50% 45%'),
 # in the morning he was a customer
 shot(A('b1', pad=-.90), 'saleM1', (1, 1.05), '50% 45%', [NI((far('b1'), 'smile')), MP((far('b1'), 'smile'), (A('b1', 'ring', -.1), 'up'))], fade=True),
 shot(A('n1', pad=-.45), 'nikc', (1, 1.04), '50% 40%', [NI((far('n1'), 'smile'), (A('n1', 'अपने', -.1), 'warm'))]),
 shot(A('b2', pad=-.45), 'tr2', (1, 1.05), '50% 48%'),
 shot(A('b2', 'अपनों', -.25), 'nikc', (1.03, 1.06), '50% 40%', [NI((far('b2'), 'smile'))]),
 shot(A('m2', pad=-.50), 'mohp', (1, 1.04), '50% 40%', [MP((far('m2'), 'calm'), (A('m2', 'पानी', -.1), 'smile'))]),
 shot(A('b3', pad=-.45), 'nikb', (1, 1.07), '50% 48%'),
 # one ring is missing
 shot(A('b4', pad=-1.05), 'tray1', (1, 1.06), '50% 48%', [st('m', A('b4', 'एक', -.12))], fade=True),
 shot(A('b5', pad=-1.00), 'nikc', (1.02, 1.05), '50% 40%', [NI((far('b5'), 'calm'), (A('b5', pad=-.5), 'worry'))]),
 shot(A('b5', 'customers', -.35), 'sus7', (1, 1.05), '50% 42%', [SH((far('b5'), 'smile')), KA((far('b5'), 'smile')), RA((far('b5'), 'smile')), SU((far('b5'), 'smile')), st('q1', A('b5', 'एक-एक', -.25)), st('q2', A('b5', 'एक-एक', .15)), st('q3', A('b5', 'एक-एक', .55)), st('q4', A('b5', 'एक-एक', .95))]),
 shot(A('b6', pad=-.50), 'nikc', (1.04, 1.06), '50% 40%', [NI((far('b6'), 'worry'))]),
 shot(A('b6', 'नहीं', -.40), 'mohp', (1.02, 1.05), '50% 40%', [MP((far('b6'), 'calm'))]),
 shot(A('b6', E, .30), 'rct7', (1.05, 1.10), '50% 45%'),
 shot(A('n2', pad=-.45), 'nikc', (1.05, 1.09), '50% 40%', [NI((far('n2'), 'worry'))]),
 # a drill
 shot(A('m3', pad=-.50), 'mohc', (1.02, 1.05), '50% 40%', [MO((far('m3'), 'calm'))]),
 shot(A('m4', pad=-.45), 'mohc', (1.07, 1.11), '50% 40%', [MO((far('m4'), 'calm'))]),
 shot(A('m4', E, .30), 'nikc', (1.05, 1.08), '50% 40%', [NI((far('m5'), 'sad'))]),
 shot(A('m5', pad=-.10), 'mohc', (1.05, 1.07), '50% 40%', [MO((far('m5'), 'stern'))]),
 shot(A('m5', 'innocent', -.30), 'sus7', (1.05, 1.0), '50% 42%', [SH((far('m5'), 'worry')), KA((far('m5'), 'worry')), RA((far('m5'), 'worry')), SU((far('m5'), 'worry'))] + [st(q, far('m5')) for q in ('q1', 'q2', 'q3', 'q4')]),
 shot(A('m5', 'सुबह', -.25), 'mohc', (1.07, 1.12), '50% 40%', [MO((far('m5'), 'stern'), (A('m5', 'किसी', -.1), 'warm'))]),
 shot(A('b7', pad=-.80), 'cnt7', (1, 1.05), '50% 50%', [st('a', far('b7')), st('b', A('b7', 'Count', -.12, n=2))]),
 # four rules
 shot(A('e1', pad=-.60), 'tr2', (1, 1.05), '50% 48%', [st('one', A('e1', 'सिर्फ़', -.12))], fade=True),
 shot(A('e2', pad=-.40), 'tray3', (1, 1.05), '50% 48%', [st('a', A('e2', 'Three', -.10)), st('b', A('e2', 'Three', .22)), st('c', A('e2', 'Three', .54))]),
 shot(A('e2', 'वापस', -.25), 'back3', (1, 1.05), '50% 48%', [st('a', A('e2', 'One', -.10)), st('b', A('e2', 'two', -.10, n=2)), st('c', A('e2', 'three', -.10, n=2))]),
 shot(A('e3', pad=-.40), 'lock', (1, 1.05), '50% 48%', [dict(k='seq', n='lid', layer=True, keys=[A('e3', 'lock', -1.10, to=1, dur=1.1)]), st('k', A('e3', 'lock', .05))]),
 shot(A('e3', 'open', -.55), 'nikb', (1.03, 1.08), '50% 48%'),
 shot(A('e4', pad=-.45), 'two7', (1, 1.05), '50% 45%', [NI((far('e4'), 'smile')), DE((far('e4'), 'calm'), (A('e4', 'count', -.1), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('a', A('g1', 'three', -.10)), st('b', A('g1', 'दिखाइए', -.10)), st('c', A('g1', 'count', -.10)), st('d', A('g1', 'साथ', -.05))], fade=True),
 # the next day
 shot(A('h1', pad=-1.05), 'saleM1', (1, 1.05), '50% 45%', [NI((far('h1'), 'smile')), MP((far('h1'), 'smile'))], fade=True),
 shot(A('n3', pad=-.45), 'nikc', (1, 1.03), '50% 40%', [NI((far('n3'), 'smile'))]),
 shot(A('n3', 'One', -.35), 'tray3', (1.02, 1.05), '50% 48%', [st('a', A('n3', 'One', -.10)), st('b', A('n3', 'two', -.10)), st('c', A('n3', 'three', -.10, n=2))]),
 shot(A('m6', pad=-.70), 'mohp', (1, 1.05), '50% 40%', [MP((far('m6'), 'calm'), (A('m6', 'पानी', .0), 'up'))]),
 shot(A('n4', pad=-.55), 'nikc', (1.02, 1.05), '50% 40%', [NI((far('n4'), 'smile'))]),
 shot(A('n4', 'पहले', -.12), 'lock', (1, 1.04), '50% 48%', [dict(k='seq', n='lid', layer=True, keys=[A('n4', 'tray', -.60, to=1, dur=.95)]), st('k', A('n4', 'lock', .17))]),
 shot(A('n4', 'पानी', -.30), 'wat7', (1, 1.05), '50% 48%'),
 shot(A('m7', pad=-.70), 'mohp', (1.02, 1.08), '50% 40%', [MP((far('m7'), 'smile'), (A('m7', 'शाबाश', .0), 'warm'), (A('m7', 'सच', -.1), 'up'))]),
 shot(A('m7', E, .40), 'last7', (1, 1.08), '55% 48%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Show It Safely", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Mohan ji": "Danish", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
