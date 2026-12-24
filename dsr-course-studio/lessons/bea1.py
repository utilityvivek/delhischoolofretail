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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Skin and Shade Basics", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Tara": "Sia", "Ishani": "Kanika N", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
