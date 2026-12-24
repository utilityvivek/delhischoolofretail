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
KJ, KH, KO, DR = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('kajal', 'khushi', 'khushio', 'doctor')]
seq = lambda n, *keys: dict(k='seq', n=n, layer=True, keys=list(keys))
loop = lambda name, line, word, pad, secs, d: seq(name, *[A(line, word, pad + d * i, to=(i + 1) % 2, dur=d) for i in range(int(secs / d))])   # steps, or hands that clap
PT = json.loads((ROOT / f'videos/shots/{SLUG}/cal/shot.json').read_text()).get('pts', {})
def crosses(*when, away):   # the red marker makes one cross after the other: two strokes, and the cross stands under the pen
    K, S_ = [], []
    for n, (line, word, pad) in zip(('p5', 'p6', 'p7'), when):
        x, y = [(PT[n][i] - PT['tip'][i]) * 1920 for i in (0, 1)]
        K += [A(line, word, pad - .34, x=x - 78, y=y - 58, dur=.32), A(line, word, pad, x=x + 78, y=y + 58, dur=.20), A(line, word, pad + .21, x=x + 78, y=y - 58, dur=.12), A(line, word, pad + .34, x=x - 78, y=y + 58, dur=.20)]; S_.append(st('abc'[len(S_)], A(line, word, pad + .40)))
    return S_ + [thing('hand', 900, 620, K + [{**away, 'x': 1100, 'y': 760, 'dur': .7}])]
SHOTS = [
 # seven crosses: for seven days she has not left the house
 shot({'at': 'a1'}, 'cal', (1, 1.04), '45% 55%', crosses(('a1', 'calendar', -.10), ('a1', 'seven', -.05), ('a1', 'crosses', .35), away=A('a1', 'Seven', -.10))),
 shot(A('a1', 'ख़ुशी', -.35), 'room', (1, 1.06), '60% 40%', [KH((far('a1'), 'sad'))], fade=True),
 shot(A('a2', pad=-.40), 'cal', (1.10, 1.22), '95% 78%', [st(q, far('a2')) for q in 'abc'] + [st('d', A('a2', 'eighth', -.10))]),
 shot(A('a2', 'क्योंकि', -.30), 'room', (1.22, 1.30), '66% 26%', [KH((far('a2'), 'worry'))]),
 # the promise
 shot(A('k1', pad=-.65), 'two1', (1, 1.05), '50% 45%', [KJ((far('k1'), 'warm'), (A('k1', 'cure', -.1), 'smile')), KH((far('k1'), 'sad'), (A('k1', 'cure', .1), 'calm'))], fade=True),
 shot(A('k1', 'Seven', -.25), 'kajc', (1, 1.06), '50% 40%', [KJ((far('k1'), 'warm'), (A('k1', 'Guaranteed', -.1), 'smile'))]),
 shot(A('b1', pad=-.55), 'khut', (1, 1.05), '50% 42%', [KH((far('b1'), 'sad'))]),
 shot(A('b1', 'Next', -.30), 'inv', (1, 1.05), '50% 50%'),
 shot(A('b1', 'काजल', -.30), 'two1', (1.05, 1.10), '45% 45%', [KJ((far('b1'), 'worry'), (A('b1', 'smile', -.1), 'warm')), KH((far('b1'), 'sad'), (A('b1', 'smile', .2), 'calm'))]),
 # every single day
 shot(A('b4', pad=-.45), 'jarl', (1, 1.05), '40% 55%', [st('a', A('b4', 'cream', -.05), A('b4', 'रोज़', -.05)), st('b', A('b4', 'रोज़', -.05), A('b4', 'miss', -.10)), st('c', A('b4', 'miss', -.10))]),
 shot(A('b2', pad=-.70), 'mir', (1, 1.06), '50% 42%', [KH((far('b2'), 'calm'), (A('b2', 'Pimples', -.15), 'sad')), thing('mframe', 0, 0, [])], fade=True),
 shot(A('b3', pad=-.60), 'ent', (1, 1.06), '50% 45%', [KJ((far('b3'), 'calm'), (A('b3', 'काजल', -.1), 'worry')), KH((far('b3'), 'sad'))], fade=True),
 shot(A('u1', pad=-.80), 'khuc', (1, 1.06), '50% 42%', [KH((far('u1'), 'worry'), (A('u1', 'क्या', -.1), 'sad'))]),
 shot(A('k2', pad=-1.25), 'kajs', (1, 1.06), '50% 42%', [KJ((far('k2'), 'sad'), (A('k2', 'Cream', -.1), 'calm'), (A('k2', 'मैं', -.1), 'warm'))]),
 # what a cosmetic is for
 shot(A('e1', pad=-.65), 'rul', (1, 1.05), '50% 50%', [st('a', A('e1', 'Cosmetic', -.12), A('e1', 'Treatment', -.12)), st('b', A('e1', 'Treatment', -.12))], fade=True),
 # three claims become three honest lines
 shot(A('e2', pad=-.40), 'clm', (1, 1.03), '50% 50%'),
 shot(A('e3', pad=-.35), 'clm', (1.02, 1.05), '50% 50%', [st('a', A('e3', 'यह', -.12))]),
 shot(A('k3', pad=-.35), 'kajc', (1, 1.04), '50% 40%', [KJ((far('k3'), 'calm'))]),
 shot(A('k3', 'Acne', -.25), 'clm', (1.02, 1.05), '50% 50%', [st('a', far('k3'), A('k3', 'treatment', -.10)), st('b', A('k3', 'treatment', -.10))]),
 shot(A('e4', pad=-.35), 'clm', (1.02, 1.05), '50% 50%', [st('c', A('e4', 'Seven', -.12))]),
 shot(A('k4', pad=-.35), 'kajc', (1, 1.04), '50% 40%', [KJ((far('k4'), 'calm'), (A('k4', 'अलग', -.1), 'warm'))]),
 shot(A('k4', 'इसलिए', -.25), 'clm', (1.02, 1.05), '50% 50%', [st('c', far('k4'), A('k4', 'result', -.10)), st('d', A('k4', 'result', -.10))]),
 shot(A('e5', pad=-.35), 'clm', (1.02, 1.05), '50% 50%', [st('e', A('e5', 'यह', -.12), A('k5', 'patch', -.10)), st('f', A('k5', 'patch', -.10))]),
 shot(A('k5', 'थोड़ी', -.30), 'pat', (1, 1.06), '50% 50%', [st('a', A('k5', 'हिस्से', -.10), A('k5', 'seven', -.10)), st('b', A('k5', 'seven', -.10), A('k5', 'ten', -.10)), st('c', A('k5', 'ten', -.10))]),
 shot(A('k5', 'Reaction', -.25), 'kajc', (1.02, 1.05), '50% 40%', [KJ((far('k5'), 'calm'), (A('k5', 'बंद', -.1), 'worry'))]),
 shot(A('e6', pad=-.40), 'doc', (1, 1.05), '50% 50%'),
 # today's practice
 shot(A('g1', pad=-.70), 'prac', (1, 1.05), '50% 50%', [st('a', A('g1', 'हर', -.10), A('g1', 'एक', -.05)), st('b', A('g1', 'एक', -.05), A('g1', 'line', -.10)), st('c', A('g1', 'line', -.10))], fade=True),
 # the party is today
 shot(A('u2', pad=-.85), 'khuc', (1, 1.05), '50% 42%', [KH((far('u2'), 'worry'), (A('u2', 'मैं', -.1), 'sad'))], fade=True),
 shot(A('k6', pad=-.45), 'kajs', (1.02, 1.07), '50% 42%', [KJ((far('k6'), 'calm'), (A('k6', 'यहाँ', -.1), 'warm'), (A('k6', E, .1), 'smile'))]),
 shot(A('j1', pad=-.70), 'out', (1, 1.10), '50% 45%', [loop('walk', 'j1', None, -.70, 6.4, .5)], fade=True),
 shot(A('j2', pad=-.75), 'doc2', (1, 1.05), '50% 45%', [DR((far('j2'), 'calm'), (A('j2', 'मिली', -.1), 'warm')), KO((far('j2'), 'calm'), (A('j2', 'मिली', -.1), 'warm'))], fade=True),
 shot(A('j2', 'और', -.25), 'two5', (1, 1.05), '50% 45%', [KJ((far('j2'), 'warm'), (A('j2', 'काजल', -.1), 'smile')), KO((far('j2'), 'warm'), (A('j2', 'काजल', -.1), 'smile'))]),
 shot(A('u3', pad=-.40), 'khul', (1, 1.05), '50% 42%', [KO((far('u3'), 'warm'), (A('u3', 'pimples', -.1), 'smile'))]),
 shot(A('u3', 'सब', -.30), 'party', (1, 1.08), '50% 45%', [loop('clap', 'u3', 'सब', -.30, 7.0, .26)]),
 shot(A('u3', E, 2.7), 'two5', (1.03, 1.08), '50% 45%', [KJ((far('u3'), 'smile')), KO((far('u3'), 'smile'))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "What You Can't Say", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kajal": "Rhea", "Khushi": "Saavi", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
