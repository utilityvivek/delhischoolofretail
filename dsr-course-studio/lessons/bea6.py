#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 6: "What You Can't Say"
# Seven crosses on a calendar: Khushi, 17, has not left the house for a week, because somebody had promised "Seven din mein, guaranteed!" Kajal had said it because there were tears in the girl's eyes. On the eighth day the pimples are still there, and Khushi is not angry. She asks: "Didi, maine, kya galat kiya?"
# Three claims become three honest lines. And the party? "Main, kaise jaaun?" "Waise hi, jaise aaj, yahan tak aayi hain."
# python3 lessons/bea6.py [order]
from lessonkit import *
SLUG = 'what-you-cant-say'
narrator_1 = V('narrator', None, 'narrator')
kajal_1 = V('kajal', 'Kajal', 'kajal')
khushi_1 = V('khushi', 'Khushi', 'khushi')
kajal_2 = V('kajal', 'Kajal', 'kajal2')
narrator_2 = V('narrator', None, 'narrator2')
kajal_3 = V('kajal', 'Kajal', 'kajal3')
kajal_4 = V('kajal', 'Kajal', 'kajal4')
narrator_3 = V('narrator', None, 'narrator3')
khushi_2 = V('khushi', 'Khushi', 'khushi2')
lines = [
 narrator_1('a1', 'इस calendar पर, seven crosses हैं। Seven दिन से, ख़ुशी, घर से बाहर नहीं निकली।', 'Is calendar par, 7 crosses hain. 7 din se, Khushi, ghar se bahar nahi nikli.', 0.9),
 narrator_1('a2', 'वह, eighth day का wait कर रही है। क्योंकि किसी ने, उससे promise किया था।', 'Woh, 8th day ka wait kar rahi hai. Kyunki kisi ne, usse promise kiya tha.', 0.8),
 kajal_1('k1', 'ख़ुशी, यह cream, pimples को cure कर देगी। Seven दिन में। Guaranteed!', 'Khushi, yeh cream, pimples ko cure kar degi. 7 din mein. Guaranteed!', 1.3),
 narrator_1('b1', 'उस दिन, ख़ुशी की आँखों में, tears थे। Next Saturday, उसकी best friend की birthday party थी। काजल, बस उसे, smile करते हुए देखना चाहती थी।', 'Us din, Khushi ki aankhon mein, tears the. Next Saturday, uski best friend ki birthday party thi. Kajal, bas use, smile karte hue dekhna chahti thi.', 1.0),
 narrator_1('b4', 'ख़ुशी ने, cream, रोज़ लगाई। एक भी दिन, miss नहीं किया।', 'Khushi ne, cream, roz lagayi. Ek bhi din, miss nahi kiya.', 1.0),
 narrator_1('b2', 'Eighth day। ख़ुशी ने, mirror देखा। Pimples, वहीं थे।', '8th day. Khushi ne, mirror dekha. Pimples, wahin the.', 1.5),
 narrator_1('b3', 'वह, store में आई। काजल को लगा, वह, ग़ुस्सा करेगी।', 'Woh, store mein aayi. Kajal ko laga, woh, gussa karegi.', 1.2),
 khushi_1('u1', 'दीदी, मैंने, क्या ग़लत किया?', 'Didi, maine, kya galat kiya?', 1.7),
 kajal_2('k2', 'आपने, सब सही किया, ख़ुशी। ग़लत, मेरा promise था। Cream, doctor नहीं है। और मैं भी नहीं।', 'Aapne, sab sahi kiya, Khushi. Galat, mera promise tha. Cream, doctor nahi hai. Aur main bhi nahi.', 2.4),
 narrator_2('e1', 'Rule clear है। Cosmetic, skin को clean करने, और अच्छा दिखाने के लिए है। Treatment के लिए नहीं।', 'Rule clear hai. Cosmetic, skin ko clean karne, aur achha dikhaane ke liye hai. Treatment ke liye nahi.', 1.5),
 narrator_2('e2', 'इसलिए, three claims, कभी मत कहिए। और उनकी जगह, यह honest lines कहिए।', 'Isliye, 3 claims, kabhi mat kahiye. Aur unki jagah, yeh honest lines kahiye.', 0.8),
 narrator_2('e3', 'First claim। यह cream, acne को cure करती है।', 'First claim. Yeh cream, acne ko cure karti hai.', 0.8),
 kajal_3('k3', 'यह, cosmetic है। Acne का treatment, doctor कर सकते हैं।', 'Yeh, cosmetic hai. Acne ka treatment, doctor kar sakte hain.', 0.7),
 narrator_2('e4', 'Second claim। Seven दिन में, guaranteed result।', 'Second claim. 7 din mein, guaranteed result.', 0.8),
 kajal_3('k4', 'हर skin, अलग होती है। इसलिए मैं, result की guarantee नहीं दे सकती।', 'Har skin, alag hoti hai. Isliye main, result ki guarantee nahi de sakti.', 0.7),
 narrator_2('e5', 'Third claim। यह cream, सबको suit करती है।', 'Third claim. Yeh cream, sabko suit karti hai.', 0.8),
 kajal_3('k5', 'पहले, patch test कीजिए। थोड़ी सी cream, skin के एक छोटे हिस्से पर, seven से ten दिन तक लगाइए। Reaction हो, तो use बंद कीजिए।', 'Pehle, patch test kijiye. Thodi si cream, skin ke ek chhote hisse par, 7 se 10 din tak lagaiye. Reaction ho, toh use band kijiye.', 0.7),
 narrator_2('e6', 'और skin problem हो, तो product नहीं, doctor suggest कीजिए।', 'Aur skin problem ho, toh product nahi, doctor suggest kijiye.', 0.9),
 narrator_2('g1', 'आज, three risky claims लिखिए। और हर claim को, एक honest line में बदलिए।', 'Aaj, 3 risky claims likhiye. Aur har claim ko, ek honest line mein badliye.', 1.3),
 khushi_1('u2', 'दीदी, party तो, आज ही है। मैं, कैसे जाऊँ?', 'Didi, party toh, aaj hi hai. Main, kaise jaaun?', 1.7),
 kajal_4('k6', 'वैसे ही, जैसे आज, यहाँ तक आई हैं।', 'Waise hi, jaise aaj, yahan tak aayi hain.', 1.0),
 narrator_3('j1', 'Seven दिन बाद, ख़ुशी, घर से बाहर थी। और उसे, पता भी नहीं चला।', '7 din baad, Khushi, ghar se bahar thi. Aur use, pata bhi nahi chala.', 1.2),
 narrator_3('j2', 'Monday को, वह, skin doctor से मिली। और फिर, काजल से।', 'Monday ko, woh, skin doctor se mili. Aur phir, Kajal se.', 1.6),
 khushi_2('u3', 'दीदी, party में, किसी ने, मेरे pimples नहीं देखे। सब लोग, cake देख रहे थे!', 'Didi, party mein, kisi ne, mere pimples nahi dekhe. Sab log, cake dekh rahe the!', 0.9),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kajal': 'TXb68m09B5U6BTh8UMd5', 'khushi': '2QngEjW15oh9oveUyLhm'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'k1': '[warmly] ', 'b1': '[warmly] ', 'b4': '[calm] ', 'b2': '[calm] ', 'b3': '[calm] ', 'u1': '[calm] ', 'k2': '[serious] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'k3': '[confident] ', 'e4': '[confident] ', 'k4': '[confident] ', 'e5': '[confident] ', 'k5': '[confident] ', 'e6': '[confident] ', 'g1': '[confident] ', 'u2': '[calm] ', 'k6': '[warmly] ', 'j1': '[warmly] ', 'j2': '[warmly] ', 'u3': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "What You Can't Say", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kajal": "Rhea", "Khushi": "Saavi", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
