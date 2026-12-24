#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 4: "Private Means Private"
# Three hooks on the check sheet, four on the wall. Ritu wants to throw it away so that nobody is frightened; then nobody would ever find out who put it there. She closes the room in front of a queue and keeps the reason to herself.
# Sneha, first in the queue, is annoyed and never learns what she was saved from.
# python3 lessons/fas4.py [order]
from lessonkit import *
SLUG = 'private-means-private'
narrator_1 = V('narrator', None, 'narrator')
sneha_1 = V('sneha', 'Sneha', 'sneha')
narrator_2 = V('narrator', None, 'narrator2')
ritu_1 = V('ritu', 'Ritu', 'ritu')
narrator_3 = V('narrator', None, 'narrator3')
harpreet_1 = V('harpreet', 'Harpreet', 'harpreet')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_4 = V('narrator', None, 'narrator4')
sneha_2 = V('sneha', 'Sneha', 'sneha2')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
lines = [
 narrator_1('a1', 'कल रात तक, इस trial room में, three hooks थे।', 'Kal raat tak, is trial room mein, 3 hooks the.', 0.9),
 narrator_1('a2', 'आज सुबह, four हैं।', 'Aaj subah, 4 hain.', 0.9),
 narrator_1('b1', 'ऋतु ने, room की check sheet, फिर से देखी। Hooks, three। उसने, दोबारा count किया। Four।', 'Ritu ne, room ki check sheet, phir se dekhi. Hooks, 3. Usne, dobara count kiya. 4.', 1.3),
 narrator_1('b2', 'नया hook, बाकी hooks जैसा ही था। बस, उसके बीच में, एक छोटा सा, black dot था।', 'Naya hook, baaki hooks jaisa hi tha. Bas, uske beech mein, ek chhota sa, black dot tha.', 0.9),
 narrator_1('b3', 'Sunday था। बाहर, queue लगी थी। और सबसे आगे, स्नेहा थी।', 'Sunday tha. Baahar, queue lagi thi. Aur sabse aage, Sneha thi.', 1.1),
 sneha_1('s1', 'Excuse me। यह room ख़ाली है। क्या मैं, जा सकती हूँ?', 'Excuse me. Yeh room khaali hai. Kya main, jaa sakti hoon?', 0.7),
 narrator_2('b4', 'ऋतु के mind में, पहला idea यह आया। Hook को हटाकर, फेंक देती हूँ। किसी को, पता भी नहीं चलेगा।', 'Ritu ke mind mein, pehla idea yeh aaya. Hook ko hataakar, phenk deti hoon. Kisi ko, pata bhi nahi chalega.', 1.3),
 narrator_2('b5', 'पर तब, यह भी, कभी पता नहीं चलता, कि वह hook, किसने लगाया।', 'Par tab, yeh bhi, kabhi pata nahi chalta, ki woh hook, kisne lagaya.', 0.9),
 ritu_1('i1', "Sorry, ma'am। यह room, अभी बंद है।", "Sorry, ma'am. Yeh room, abhi band hai.", 1.0),
 sneha_1('s2', 'मैं, twenty minute से, wait कर रही हूँ। Reason क्या है?', 'Main, 20 minute se, wait kar rahi hoon. Reason kya hai?', 0.7),
 ritu_1('i2', "Room में, एक problem है, ma'am। दूसरा room, मैं अभी, check करके देती हूँ।", "Room mein, ek problem hai, ma'am. Doosra room, main abhi, check karke deti hoon.", 0.9),
 narrator_3('e1', 'कुछ भी मिले, तो three काम कीजिए। Room, बंद कीजिए। उस चीज़ को, touch मत कीजिए। और manager, और police को, call कीजिए। One, one, two।', 'Kuch bhi mile, toh 3 kaam kijiye. Room, band kijiye. Us cheez ko, touch mat kijiye. Aur manager, aur police ko, call kijiye. 112.', 1.4),
 harpreet_1('p1', 'ऋतु जी, आपने, उसे touch किया?', 'Ritu ji, aapne, use touch kiya?', 1.1),
 ritu_2('i3', 'नहीं, sir।', 'Nahi, sir.', 0.6),
 harpreet_1('p2', 'बहुत सही किया। Police, आ रही है।', 'Bahut sahi kiya. Police, aa rahi hai.', 0.8),
 narrator_3('e2', 'Trial room में, किसी woman को छुपकर देखना, या record करना, crime है। Section seventy-seven, Bharatiya Nyaya Sanhita। पहली बार में ही, one से three years की jail, और fine।', 'Trial room mein, kisi woman ko chhupkar dekhna, ya record karna, crime hai. Section 77, Bharatiya Nyaya Sanhita. Pehli baar mein hi, 1 se 3 years ki jail, aur fine.', 1.4),
 narrator_3('e3', 'इसलिए, हर room को, opening पर, और दिन में कई बार, check कीजिए। Curtain में gap। Extra hook। दीवार में hole। और कोई भी device।', 'Isliye, har room ko, opening par, aur din mein kai baar, check kijiye. Curtain mein gap. Extra hook. Deewar mein hole. Aur koi bhi device.', 1.0),
 narrator_3('e4', 'Trial rooms के पास, phone भी नहीं। आपका भी नहीं।', 'Trial rooms ke paas, phone bhi nahi. Aapka bhi nahi.', 0.9),
 narrator_4('e4b', 'देव, सिर्फ़, घर का message पढ़ रहा था। पर अंदर, customer को यह, कैसे पता?', 'Dev, sirf, ghar ka message padh raha tha. Par andar, customer ko yeh, kaise pata?', 0.6),
 narrator_3('e5', 'और curtain, ख़ुद कभी मत हटाइए। पहले knock कीजिए, और जवाब का wait कीजिए।', 'Aur curtain, khud kabhi mat hataaiye. Pehle knock kijiye, aur jawaab ka wait kijiye.', 0.9),
 narrator_3('g1', 'आज, supervisor के साथ, एक trial room का, पूरा check कीजिए। और hooks count करके, sheet पर लिखिए।', 'Aaj, supervisor ke saath, ek trial room ka, poora check kijiye. Aur hooks count karke, sheet par likhiye.', 1.5),
 narrator_4('h1', 'स्नेहा को, आज तक नहीं पता, कि उस दिन, ऋतु ने उसे, किस चीज़ से बचाया।', 'Sneha ko, aaj tak nahi pata, ki us din, Ritu ne use, kis cheez se bachaya.', 1.7),
 sneha_2('s3', 'अगली बार, please, सारे rooms, खुले रखिए।', 'Agli baar, please, saare rooms, khule rakhiye.', 1.0),
 ritu_3('i4', "जी, ma'am।", "Ji, ma'am.", 1.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'sneha': 'xccfcojYYGnqTTxwZEDU', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'harpreet': 'jY0hmAM0C7rB85PzKWFO'}
TAG = {'a1': '[calm] ', 'a2': '[serious] ', 'b1': '[calm] ', 'b2': '[calm] ', 'b3': '[warmly] ', 's1': '[calm] ', 'b4': '[calm] ', 'b5': '[serious] ', 'i1': '[warmly] ', 's2': '[calm] ', 'i2': '[calm] ', 'e1': '[confident] ', 'p1': '[calm] ', 'i3': '[calm] ', 'p2': '[warmly] ', 'e2': '[serious] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e4b': '[calm] ', 'e5': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 's3': '[calm] ', 'i4': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Private Means Private", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Sneha": "Kanika", "Ritu": "Shivani", "Harpreet": "Harpreet", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
