#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 4: "Clean Testers, Clean Hands"
# The store closes, the lights go off, and on the glass of the door a small hand is glowing. In the morning Vikram had put harmless training powder on the cap of one lipstick tester; in blue light the store shows the whole day. Ritu saw a customer use the tester straight on her lips and said nothing: saying no felt rude.
# The small hand is Pihu's. She never saw a tester. Ritu had only given her a toffee. A week later: "Store band hua. Lights off huin. Aur kuch nahi chamka."
# python3 lessons/bea4.py [order]
from lessonkit import *
SLUG = 'clean-testers-clean-hands'
narrator_1 = V('narrator', None, 'narrator')
ritu_1 = V('ritu', 'Ritu', 'ritu')
vikram_1 = V('vikram', 'Vikram', 'vikram')
narrator_2 = V('narrator', None, 'narrator2')
pihu_1 = V('pihu', 'Pihu', 'pihu')
vikram_2 = V('vikram', 'Vikram', 'vikram2')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
lines = [
 narrator_1('a1', 'Store बंद हुआ। Lights off हुईं। और दरवाज़े के glass पर, एक छोटा हाथ, चमक रहा था।', 'Store band hua. Lights off huin. Aur darwaze ke glass par, ek chhota haath, chamak raha tha.', 0.9),
 ritu_1('r1', 'Sir, यह, किसका हाथ है?', 'Sir, yeh, kiska haath hai?', 1.0),
 vikram_1('v1', 'सुबह, मैंने, एक lipstick tester की cap पर, training powder लगाया था। Harmless powder, जो सिर्फ़, blue light में दिखता है।', 'Subah, maine, ek lipstick tester ki cap par, training powder lagaya tha. Harmless powder, jo sirf, blue light mein dikhta hai.', 0.9),
 narrator_1('b1', 'Blue light में, store ने, पूरा दिन, दिखा दिया।', 'Blue light mein, store ne, poora din, dikha diya.', 1.3),
 narrator_1('b2', 'सुबह, एक customer ने, वही tester, सीधा अपने lips पर लगाया था।', 'Subah, ek customer ne, wahi tester, seedha apne lips par lagaya tha.', 1.0),
 ritu_1('r5', 'Sir, मैंने देखा था। पर customer को रोकना, मुझे, rude लगा।', 'Sir, maine dekha tha. Par customer ko rokna, mujhe, rude laga.', 0.9),
 narrator_1('b3', 'Powder, cap से, ऋतु के हाथ पर आया। हाथ से, billing counter पर। और वहाँ से, उसके चाय के cup पर।', 'Powder, cap se, Ritu ke haath par aaya. Haath se, billing counter par. Aur wahan se, uske chai ke cup par.', 1.0),
 ritu_1('r2', 'पर Sir, इतना छोटा हाथ?', 'Par sir, itna chhota haath?', 1.2),
 narrator_2('b4', 'दोपहर को, पीहू, अपनी Mumma के साथ आई थी। उसने, कोई tester, देखा भी नहीं था।', 'Dopahar ko, Pihu, apni Mumma ke saath aayi thi. Usne, koi tester, dekha bhi nahi tha.', 1.3),
 narrator_2('b5', 'ऋतु ने उसे, सिर्फ़, एक toffee दी थी।', 'Ritu ne use, sirf, ek toffee di thi.', 0.9),
 pihu_1('p1', 'Thank you, ऋतु दीदी!', 'Thank you, Ritu didi!', 0.8),
 vikram_2('v2', 'यह, powder था, ऋतु। हर बार, powder नहीं होता।', 'Yeh, powder tha, Ritu. Har baar, powder nahi hota.', 2.4),
 narrator_2('b6', 'और lipstick का रास्ता, इससे भी छोटा है। एक customer से, सीधे next customer तक।', 'Aur lipstick ka raasta, isse bhi chhota hai. Ek customer se, seedhe next customer tak.', 0.9),
 ritu_2('r3', 'पर Sir, मैं, customer को, मना कैसे करूँ?', 'Par sir, main, customer ko, mana kaise karun?', 1.0),
 vikram_2('v3', 'मना मत कीजिए। कुछ बेहतर, offer कीजिए।', 'Mana mat kijiye. Kuch behtar, offer kijiye.', 0.8),
 ritu_3('r4', "Ma'am, मैं आपके लिए, fresh applicator लाती हूँ।", "Ma'am, main aapke liye, fresh applicator laati hoon.", 1.3),
 narrator_3('e1', 'First। हर customer से पहले, अपने hands clean कीजिए।', 'First. Har customer se pehle, apne hands clean kijiye.', 1.2),
 narrator_3('e2', 'Second। हर customer को, fresh applicator दीजिए। Lipstick, कभी सीधे lips पर नहीं। Eye product, कभी सीधे eyes पर नहीं।', 'Second. Har customer ko, fresh applicator dijiye. Lipstick, kabhi seedhe lips par nahi. Eye product, kabhi seedhe eyes par nahi.', 0.8),
 narrator_3('e3', 'Third। No double dipping। Used applicator, tester को, दोबारा touch नहीं करता।', 'Third. No double dipping. Used applicator, tester ko, dobara touch nahi karta.', 0.8),
 narrator_3('e4', 'Fourth। जिस दिन tester open हो, उसी दिन, उस पर, opening date लिखिए।', 'Fourth. Jis din tester open ho, usi din, us par, opening date likhiye.', 0.8),
 narrator_3('e5', 'किसी ने, tester, सीधा skin पर लगाया हो, तो उसे, तुरंत stand से हटा दीजिए।', 'Kisi ne, tester, seedha skin par lagaya ho, toh use, turant stand se hata dijiye.', 0.8),
 narrator_3('g1', 'आज, एक tester stand, clean कीजिए। और हर tester पर, opening date लिखिए।', 'Aaj, ek tester stand, clean kijiye. Aur har tester par, opening date likhiye.', 1.3),
 narrator_4('j0', 'उस दिन से, ऋतु ने, हर customer को, fresh applicator offer किया। किसी ने, बुरा नहीं माना।', 'Us din se, Ritu ne, har customer ko, fresh applicator offer kiya. Kisi ne, bura nahi maana.', 1.6),
 narrator_4('j1', 'One week बाद, विक्रम ने, वही powder, फिर लगाया। किसी को, बताए बिना।', '1 week baad, Vikram ne, wahi powder, phir lagaya. Kisi ko, bataye bina.', 1.1),
 narrator_4('j2', 'Store बंद हुआ। Lights off हुईं।', 'Store band hua. Lights off huin.', 1.2),
 narrator_4('j3', 'और, कुछ नहीं चमका।', 'Aur, kuch nahi chamka.', 2.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'vikram': 'qDuRKMlYmrm8trt5QyBn', 'pihu': 'nUX4UWK0Tf1qh5zvFZWR'}
TAG = {'a1': '[calm] ', 'r1': '[serious] ', 'v1': '[calm] ', 'b1': '[calm] ', 'b2': '[calm] ', 'r5': '[serious] ', 'b3': '[calm] ', 'r2': '[serious] ', 'b4': '[warmly] ', 'b5': '[warmly] ', 'p1': '[warmly] ', 'v2': '[calm] ', 'b6': '[calm] ', 'r3': '[serious] ', 'v3': '[warmly] ', 'r4': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'g1': '[confident] ', 'j0': '[warmly] ', 'j1': '[warmly] ', 'j2': '[calm] ', 'j3': '[warmly] '}
record(SLUG, lines, VO, TAG)
RI, VI, PI, ME, KV = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('ritu', 'vikram', 'pihu', 'meera', 'kavita')]; DAT = pen_rows(SLUG, 'dat')
SHOTS = [
 # the lights go out, and a small hand shines on the glass of the door
 shot({'at': 'a1'}, 'drkL', (1, 1.03), '55% 55%'),
 shot(A('a1', 'off', .10), 'drkD', (1.03, 1.10), '58% 58%', [st('g', A('a1', 'एक', -.10))]),
 shot(A('a1', 'हाथ', -.20), 'gls', (1, 1.10), '50% 50%'),
 shot(A('r1', pad=-.35), 'ritd', (1, 1.05), '50% 40%', [RI((far('r1'), 'worry'), (A('r1', 'किसका', -.1), 'ask'))]),
 # training powder on one cap: only the blue light shows it
 shot(A('v1', pad=-.35), 'vikd', (1, 1.03), '50% 40%', [VI((far('v1'), 'calm'), (A('v1', 'मैंने', -.1), 'warm'))]),
 shot(A('v1', 'lipstick', -.45), 'capL', (1, 1.05), '50% 50%', [thing('hand', 0, 0, [A('v1', 'cap', -.45, x=-34, y=16, dur=.28), A('v1', 'cap', -.10, x=20, y=30, dur=.28), A('v1', 'cap', .25, x=-24, y=44, dur=.30), A('v1', 'training', .05, x=16, y=20, dur=.35), A('v1', 'लगाया', .15, x=120, y=-460, dur=.7)])], fade=True),
 shot(A('v1', 'Harmless', -.35), 'capD', (1.02, 1.09), '45% 45%', [st('g', A('v1', 'blue', -.10))], fade=True),
 shot(A('b1', pad=-.45), 'trl', (1, 1.06), '50% 55%', [st('c', A('b1', 'store', -.10))]),
 # in the morning: a tester straight on the lips
 shot(A('b2', pad=-.60), 'cust', (1, 1.05), '55% 45%', [RI((far('b2'), 'calm'), (A('b2', 'सीधा', -.1), 'worry')), ME((far('b2'), 'calm'), (A('b2', 'लगाया', -.1), 'smile'))], fade=True),
 shot(A('r5', pad=-.45), 'ritd', (1.03, 1.08), '50% 40%', [RI((far('r5'), 'worry'), (A('r5', 'पर', -.1), 'sad'))], fade=True),
 # from the cap to her hand, to the counter, to her tea
 shot(A('b3', pad=-.45), 'trl', (1.55, 1.68), '3% 62%', [st('a', A('b3', 'cap', -.12))]),
 shot(A('b3', 'ऋतु', -.30), 'hndg', (1, 1.05), '50% 50%', [st('g', A('b3', 'पर', -.35))]),
 shot(A('b3', 'हाथ', -.25, n=2), 'trl', (1.50, 1.60), '62% 78%', [st('a', far('b3'), A('b3', 'billing', -.10)), st('b', A('b3', 'billing', -.10))]),
 shot(A('b3', 'और', -.20), 'trl', (1.50, 1.60), '96% 62%', [st('b', far('b3'), A('b3', 'चाय', -.10)), st('c', A('b3', 'चाय', -.10))]),
 shot(A('r2', pad=-.45), 'ritd', (1.05, 1.10), '50% 40%', [RI((far('r2'), 'worry'), (A('r2', 'इतना', -.1), 'ask'))]),
 # Pihu had not even looked at a tester. She got one toffee
 shot(A('b4', pad=-.65), 'pih', (1, 1.06), '48% 60%', [KV((far('b4'), 'smile')), PI((far('b4'), 'smile'), (A('b4', 'उसने', -.1), 'warm'))], fade=True),
 shot(A('b5', pad=-.40), 'tof', (1, 1.06), '50% 45%'),
 shot(A('p1', pad=-.35), 'pihc', (1, 1.05), '50% 45%', [PI((far('p1'), 'smile'))]),
 shot(A('p1', E, .28), 'gls', (1.10, 1.24), '50% 50%'),
 shot(A('v2', pad=-.35), 'vikd', (1.02, 1.07), '50% 40%', [VI((far('v2'), 'calm'), (A('v2', 'हर', -.1), 'stern'))]),
 # the way of a lipstick is even shorter
 shot(A('b6', pad=-.45), 'pth', (1, 1.05), '50% 50%', [st('a', A('b6', 'एक', -.10)), st('b', A('b6', 'सीधे', -.10)), st('c', A('b6', 'next', -.10))]),
 shot(A('r3', pad=-.45), 'ritb', (1, 1.05), '50% 40%', [RI((far('r3'), 'worry'))]),
 shot(A('v3', pad=-.35), 'vikn', (1, 1.05), '50% 40%', [VI((far('v3'), 'calm'), (A('v3', 'कुछ', -.1), 'warm'), (A('v3', 'offer', -.1), 'smile'))]),
 shot(A('r4', pad=-.45), 'two4', (1, 1.06), '50% 45%', [RI((far('r4'), 'warm'), (A('r4', 'fresh', -.1), 'smile')), ME((far('r4'), 'calm'), (A('r4', 'fresh', .1), 'warm'), (A('r4', E, .05), 'smile'))]),
 # first: clean hands
 shot(A('e1', pad=-.70), 'wsh', (1, 1.05), '50% 55%', over=[chip(A('e1', 'First', .05), '1. Hands clean')], fade=True),
 # second: a fresh applicator, never straight on lips or eyes
 shot(A('e2', pad=-.40), 'app', (1, 1.05), '50% 50%', [st('a', A('e2', 'applicator', -.20))], [chip(A('e2', 'Second', .05), '2. Fresh applicator')]),
 shot(A('e2', 'Lipstick', -.35), 'nol', (1, 1.05), '50% 50%', [st('a', A('e2', 'Lipstick', -.12)), st('b', A('e2', 'Eye', -.12))]),
 # third: the used applicator does not go back
 shot(A('e3', pad=-.40), 'dip', (1, 1.05), '45% 50%', [st('a', A('e3', 'No', -.12)), thing('hand', 40, -120, [A('e3', 'Third', -.10, x=-80, y=70, dur=.55), A('e3', 'Third', .55, x=20, y=-70, dur=.45), A('e3', 'applicator', -.10, x=-60, y=20, dur=.9), A('e3', 'नहीं', -.35, x=420, y=-640, dur=.8)])], [chip(A('e3', 'Third', .05), '3. Dobara touch nahi', A('e3', 'No', -.25))]),
 # fourth: the opening date
 shot(A('e4', pad=-.40), 'dat', (1, 1.05), '50% 50%', DAT([(A('e4', 'उसी', .30), 'a1', 1.05)], first=A('e4', 'open', -.10), away=A('e4', 'opening', .30)), [chip(A('e4', 'Fourth', .05), '4. Opening date')]),
 shot(A('e5', pad=-.40), 'rem', (1, 1.05), '50% 50%', [st('a', A('e5', 'तुरंत', -.10), A('e5', 'हटा', -.12)), st('b', A('e5', 'हटा', -.12))]),
 # today's practice
 shot(A('g1', pad=-.70), 'stn', (1, 1.04), '50% 50%', fade=True),
 shot(A('g1', 'clean', -.40), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'clean', .05), A('g1', 'opening', -.10)), st('b', A('g1', 'opening', -.10))]),
 # nobody minded
 shot(A('j0', pad=-.80), 'two4', (1.04, 1.10), '50% 45%', [RI((far('j0'), 'smile')), ME((far('j0'), 'warm'), (A('j0', 'किसी', -.1), 'smile'))], fade=True),
 shot(A('j1', pad=-.60), 'vikp', (1, 1.05), '50% 45%', [VI((far('j1'), 'calm'), (A('j1', 'किसी', -.1), 'smile'))]),
 # again the lights go out: nothing shines
 shot(A('j2', pad=-.60), 'drkL', (1, 1.03), '55% 55%', fade=True),
 shot(A('j2', 'off', .10), 'drkD', (1.03, 1.16), '58% 58%'),
 shot(A('j3', E, .45), 'ritd', (1.02, 1.05), '50% 40%', [RI((far('j3'), 'calm'), (A('j3', E, .95), 'smile'))]),
 shot(A('j3', E, 2.75), 'vikd', (1.02, 1.05), '50% 40%', [VI((far('j3'), 'warm'), (A('j3', E, 3.2), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Clean Testers, Clean Hands", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Vikram": "Vikram", "Pihu": "Mini", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
