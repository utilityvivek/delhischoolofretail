#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 1: "Skin and Shade Basics"
# She read the 8 o'clock news without one mistake, and all night one question came to her phone: "Aap beemar hain kya?" The foundation that Tara had given her was two shades too light, and Tara had meant it kindly: at home she had always heard that light is better.
# In daylight Tara sees in the mirror that her own face has two colours too. "Toh aaj, two match dhoondhte hain. Ek mera. Ek aapka."
# python3 lessons/bea1.py [order]
from lessonkit import *
SLUG = 'skin-and-shade-basics'
narrator_1 = V('narrator', None, 'narrator')
tara_1 = V('tara', 'Tara', 'tara')
ishani_1 = V('ishani', 'Ishani', 'ishani')
narrator_2 = V('narrator', None, 'narrator2')
ishani_2 = V('ishani', 'Ishani', 'ishani2')
narrator_3 = V('narrator', None, 'narrator3')
tara_2 = V('tara', 'Tara', 'tara2')
narrator_4 = V('narrator', None, 'narrator4')
ishani_3 = V('ishani', 'Ishani', 'ishani3')
lines = [
 narrator_1('a1', 'इशानी ने, TV पर, रात की news पढ़ी। एक भी ग़लती नहीं।', 'Ishani ne, TV par, raat ki news padhi. Ek bhi galti nahi.', 0.9),
 narrator_1('a2', 'फिर भी, सुबह तक, उनके phone पर, एक ही question आता रहा।', 'Phir bhi, subah tak, unke phone par, ek hi question aata raha.', 1.0),
 narrator_1('a3', 'आप, बीमार हैं क्या?', 'Aap, beemar hain kya?', 0.7),
 narrator_1('b1', 'Next morning, इशानी, हमारे store में आईं।', 'Next morning, Ishani, hamare store mein aayin.', 1.5),
 tara_1('t1', "Ma'am! कल मैंने, आपको, TV पर देखा!", "Ma'am! Kal maine, aapko, TV par dekha!", 0.7),
 ishani_1('i1', 'मैं, news पढ़ रही थी। और लोग, मेरा face पढ़ रहे थे।', 'Main, news padh rahi thi. Aur log, mera face padh rahe the.', 0.9),
 narrator_1('b2', 'वह foundation, तारा ने ही दिया था। इशानी की skin से, two shades light।', 'Woh foundation, Tara ne hi diya tha. Ishani ki skin se, 2 shades light.', 1.6),
 tara_1('t2', "Ma'am, two shades light लीजिए। Camera पर, ज़्यादा अच्छा लगेगा।", "Ma'am, 2 shades light lijiye. Camera par, zyada achha lagega.", 0.8),
 narrator_1('b3', 'तारा का intention, अच्छा था। बचपन से, उसने घर में, यही सुना था, कि light shade बेहतर होता है।', 'Tara ka intention, achha tha. Bachpan se, usne ghar mein, yahi suna tha, ki light shade behtar hota hai.', 1.0),
 ishani_1('i2', 'मैं complaint करने नहीं आई, तारा। मैं, अपना shade ढूँढने आई हूँ।', 'Main complaint karne nahi aayi, Tara. Main, apna shade dhoondhne aayi hoon.', 1.3),
 narrator_2('b4', 'दोनों, mirror लेकर, daylight में आईं। और तारा ने, ध्यान से देखा। इशानी का face, उनकी neck से, अलग था।', 'Dono, mirror lekar, daylight mein aayin. Aur Tara ne, dhyaan se dekha. Ishani ka face, unki neck se, alag tha.', 1.3),
 narrator_2('b5', 'और, उसका अपना face भी।', 'Aur, uska apna face bhi.', 1.5),
 ishani_2('i3', 'तो आज, two match ढूँढते हैं। एक मेरा। एक आपका।', 'Toh aaj, 2 match dhoondhte hain. Ek mera. Ek aapka.', 2.2),
 narrator_3('e1', 'Shade match करने के लिए, पहले, depth देखिए। Skin light है, medium है, या deep है।', 'Shade match karne ke liye, pehle, depth dekhiye. Skin light hai, medium hai, ya deep hai.', 1.5),
 narrator_3('e2', 'फिर, undertone देखिए। Golden हो, तो warm। Pink हो, तो cool। दोनों का balance हो, तो neutral।', 'Phir, undertone dekhiye. Golden ho, toh warm. Pink ho, toh cool. Dono ka balance ho, toh neutral.', 0.8),
 narrator_3('e3', 'Three shades, jawline पर लगाइए। हाथ पर नहीं, क्योंकि हाथ का shade, face से अलग हो सकता है।', '3 shades, jawline par lagaiye. Haath par nahi, kyunki haath ka shade, face se alag ho sakta hai.', 0.8),
 narrator_3('e4', 'कुछ minutes रुकिए। फिर, daylight में देखिए। जो shade, skin में ग़ायब हो जाए, वही match है।', 'Kuch minutes rukiye. Phir, daylight mein dekhiye. Jo shade, skin mein gayab ho jaaye, wahi match hai.', 0.8),
 ishani_2('i4', 'पर तारा, अब कुछ दिख ही नहीं रहा।', 'Par Tara, ab kuch dikh hi nahi raha.', 1.1),
 tara_2('t3', "जी, Ma'am। इसी को, match कहते हैं।", "Ji, ma'am. Isi ko, match kehte hain.", 0.7),
 narrator_3('e5', 'India में, skin के बहुत सारे shades हैं। इसलिए, light से deep तक, हर shade, सामने रखिए।', 'India mein, skin ke bahut saare shades hain. Isliye, light se deep tak, har shade, saamne rakhiye.', 1.3),
 narrator_3('e6', 'और customer से, fair दिखने की बात, कभी मत कीजिए। सिर्फ़ इतना कहिए। यह, आपका match है।', 'Aur customer se, fair dikhne ki baat, kabhi mat kijiye. Sirf itna kahiye. Yeh, aapka match hai.', 0.9),
 narrator_3('e7', 'Customer, light shade माँगें, तो मना मत कीजिए। दोनों shades, jawline पर दिखाइए। Choice, customer की है।', 'Customer, light shade maangein, toh mana mat kijiye. Dono shades, jawline par dikhaiye. Choice, customer ki hai.', 0.9),
 narrator_3('g1', 'आज, three colleagues के साथ practice कीजिए, जिनका skin tone, अलग-अलग हो। हर एक का match, daylight में ढूँढिए।', 'Aaj, 3 colleagues ke saath practice kijiye, jinka skin tone, alag-alag ho. Har ek ka match, daylight mein dhoondhiye.', 1.4),
 narrator_4('j1', 'उस रात, news के बाद, सिर्फ़ एक message आया। तारा के phone पर।', 'Us raat, news ke baad, sirf ek message aaya. Tara ke phone par.', 1.9),
 ishani_3('i5', 'तारा, आज, सबने, सिर्फ़ news सुनी।', 'Tara, aaj, sabne, sirf news suni.', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'tara': 'KYiVPerWcenyBTIvWbfY', 'ishani': 'y2H4TwIU5I2L0JXOdBeX'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'a3': '[calm] ', 'b1': '[warmly] ', 't1': '[warmly] ', 'i1': '[calm] ', 'b2': '[calm] ', 't2': '[warmly] ', 'b3': '[calm] ', 'i2': '[warmly] ', 'b4': '[calm] ', 'b5': '[calm] ', 'i3': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'i4': '[calm] ', 't3': '[warmly] ', 'e5': '[confident] ', 'e6': '[confident] ', 'e7': '[confident] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'i5': '[warmly] '}
record(SLUG, lines, VO, TAG)
TL, TK, TA, IL, IN, IS, NI, KJ, RT, RH = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('taral', 'tarak', 'tara', 'ishl', 'ishn', 'ishani', 'nikhilstaff', 'kajal', 'ritu', 'rohit')]; INL = lambda *m, **k: who_('ishnl', *m, **k)
SHOTS = [
 # the 8 o'clock news, without one mistake: but her face is two shades lighter than her neck
 shot({'at': 'a1'}, 'news', (1, 1.05), '50% 45%', [INL((far('a1'), 'calm'), (A('a1', 'एक', -.1), 'smile'))]),
 shot(A('a1', 'एक', -.35), 'news', (1.16, 1.26), '44% 38%', [INL((far('a1'), 'calm'), (A('a1', 'ग़लती', -.1), 'smile'))]),
 # all night, one question
 shot(A('a2', pad=-.45), 'msgs', (1, 1.05), '40% 45%', [st('a', A('a2', 'सुबह', -.05)), st('b', A('a2', 'phone', -.05)), st('c', A('a2', 'एक', -.05)), st('d', A('a2', 'आता', -.05)), st('x', A('a3', pad=-.10))]),
 shot(A('a3', E, .22), 'news', (1.30, 1.36), '44% 36%', [INL((far('a3'), 'worry'))]),
 # next morning she comes to the store
 shot(A('b1', pad=-.80), 'ent', (1, 1.05), '55% 60%', [TL((far('b1'), 'smile')), IL((far('b1'), 'calm'), (A('b1', 'store', .1), 'warm'))], fade=True),
 shot(A('t1', pad=-.35), 'tarc', (1, 1.05), '50% 40%', [TL((far('t1'), 'smile'))]),
 shot(A('i1', pad=-.45), 'ishc', (1, 1.05), '50% 40%', [IL((far('i1'), 'calm'), (A('i1', 'लोग', -.1), 'warm'))]),
 shot(A('i1', E, .18), 'tarc', (1.05, 1.08), '50% 40%', [TL((far('i1'), 'smile'), (A('i1', E, .45), 'worry'))]),
 # the foundation was given by Tara: two shades too light
 shot(A('b2', pad=-.50), 'shd', (1, 1.05), '50% 50%', [st('a', A('b2', 'skin', -.12)), st('b', A('b2', 'two', -.12))]),
 shot(A('t2', pad=-.55), 'flash', (1, 1.05), '50% 45%', [TL((far('t2'), 'smile'), (A('t2', 'ज़्यादा', -.1), 'warm')), IN((far('t2'), 'calm'), (A('t2', E, .0), 'smile'))], fade=True),
 shot(A('b3', pad=-.55), 'chl', (1, 1.08), '50% 50%', [TK((far('b3'), 'calm'), (A('b3', 'light', -.1), 'smile'))], fade=True),
 # not a complaint: she looks for her own shade
 shot(A('i2', pad=-.75), 'ishc', (1.03, 1.08), '50% 40%', [IL((far('i2'), 'calm'), (A('i2', 'अपना', -.1), 'warm'))], fade=True),
 # in daylight the mirror shows it: her face and her neck are two colours
 shot(A('b4', pad=-.75), 'door', (1, 1.05), '50% 50%', [TL((far('b4'), 'calm'), (A('b4', 'ध्यान', -.1), 'worry')), IL((far('b4'), 'calm'))]),
 shot(A('b4', 'इशानी', -.45), 'doorI', (1.02, 1.10), '45% 42%', [IL((far('b4'), 'calm'))]),
 # and Tara's own face too
 shot(A('b5', pad=-.65), 'mirT', (1, 1.10), '50% 45%', [TL((far('b5'), 'worry'), (A('b5', E, .5), 'sad'))]),
 shot(A('i3', pad=-.75), 'doorI', (1.10, 1.14), '45% 42%', [IL((far('i3'), 'warm'), (A('i3', 'आपका', -.1), 'smile'))]),
 shot(A('i3', 'आपका', -.30), 'door', (1.04, 1.09), '45% 45%', [TL((far('i3'), 'sad'), (A('i3', 'आपका', .2), 'warm')), IL((far('i3'), 'warm'), (A('i3', E, .1), 'smile'))]),
 # first the depth
 shot(A('e1', pad=-.75), 'three', (1, 1.05), '50% 50%', [NI((far('e1'), 'calm'), (A('e1', 'light', -.1), 'smile')), KJ((far('e1'), 'calm'), (A('e1', 'medium', -.1), 'smile')), IS((far('e1'), 'calm'), (A('e1', 'deep', -.1), 'smile')), st('a', A('e1', 'light', -.12)), st('b', A('e1', 'medium', -.12)), st('c', A('e1', 'deep', -.12))], [chip(A('e1', 'depth', -.05), '1. Depth', A('e1', 'Skin', -.10))], fade=True),
 # then the undertone
 shot(A('e2', pad=-.40), 'und', (1, 1.05), '50% 50%', [st('a', A('e2', 'Golden', -.12)), st('b', A('e2', 'Pink', -.12)), st('c', A('e2', 'दोनों', -.12))], [chip(A('e2', 'undertone', -.05), '2. Undertone', A('e2', 'Golden', -.20))]),
 # three shades on the jawline, not on the hand
 shot(A('e3', pad=-.45), 'jaw', (1, 1.05), '52% 60%', [st('a', A('e3', 'jawline', -.25)), st('b', A('e3', 'jawline', .10)), st('c', A('e3', 'jawline', .45))], [chip(A('e3', 'Three', -.05), '3. Jawline', A('e3', 'हाथ', -.40))]),
 shot(A('e3', 'हाथ', -.35), 'hnd', (1, 1.05), '50% 50%'),
 # a few minutes later, in daylight: the shade that disappears is the match
 shot(A('e4', pad=-.40), 'jaw', (1.05, 1.13), '52% 60%', [st('c', far('e4'), A('e4', 'ग़ायब', -.10)), st('m', A('e4', 'ग़ायब', -.10))]),
 shot(A('i4', pad=-.45), 'doorM', (1.02, 1.07), '45% 42%', [IS((far('i4'), 'calm'), (A('i4', 'दिख', -.1), 'warm'))]),
 shot(A('t3', pad=-.40), 'doorT', (1.02, 1.07), '50% 42%', [TA((far('t3'), 'warm'), (A('t3', 'match', -.1), 'smile'))]),
 # every shade of India on the counter, and never a word about "fair"
 shot(A('e5', pad=-.65), 'row', (1, 1.05), '50% 50%', [st('a', A('e5', 'light', -.10)), st('b', A('e5', 'deep', -.10)), st('c', A('e5', 'सामने', -.10))], fade=True),
 shot(A('e6', pad=-.45), 'say', (1, 1.05), '50% 50%', [st('a', A('e6', 'fair', -.10)), st('b', A('e6', 'यह', -.12))]),
 # they ask for a light shade: show both, the choice is theirs
 shot(A('e7', pad=-.45), 'jaw2', (1, 1.05), '52% 60%', [st('a', A('e7', 'दोनों', -.10)), st('b', A('e7', 'jawline', -.10))]),
 shot(A('e7', 'Choice', -.40), 'chc', (1, 1.04), '50% 50%', [st('a', A('e7', 'Choice', .10))]),
 # today's practice
 shot(A('g1', pad=-.70), 'prac3', (1, 1.05), '50% 50%', [NI((far('g1'), 'calm'), (A('g1', 'practice', -.1), 'smile')), RT((far('g1'), 'calm'), (A('g1', 'practice', .0), 'smile')), RH((far('g1'), 'calm'), (A('g1', 'practice', .1), 'smile'))], fade=True),
 shot(A('g1', 'practice', .55), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'जिनका', .10)), st('b', A('g1', 'हर', -.10)), st('c', A('g1', 'daylight', -.05))]),
 # that night: only one message
 shot(A('j1', pad=-1.10), 'news2', (1, 1.05), '50% 45%', [IN((far('j1'), 'smile'))], fade=True),
 shot(A('j1', 'सिर्फ़', -.45), 'msgT', (1, 1.05), '50% 50%', [st('a', A('j1', 'message', -.10))]),
 shot(A('i5', pad=-.45), 'news2', (1.10, 1.16), '46% 40%', [IN((far('i5'), 'warm'), (A('i5', 'सिर्फ़', -.1), 'smile'))]),
 shot(A('i5', E, .20), 'tarz', (1, 1.05), '50% 45%', [TA((far('i5'), 'calm'), (A('i5', E, .45), 'warm'), (A('i5', E, 1.1), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Skin and Shade Basics", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Tara": "Sia", "Ishani": "Kanika N", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
