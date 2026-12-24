#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 8: "Weddings and Families"
# Four people, four tastes, one necklace, and nothing decided for two hours, because nobody asked one question. The bride keeps asking for something simple and old-fashioned, and looks at her mother after every piece. Tara asks: "Yeh necklace, pehnega kaun?" "Meri Maa."
# 25 years ago the mother sold her own necklace for the first two cows of the dairy. The father says nothing and takes all the bags from her. At the wedding: "Itne mein toh, 3 cows aa jaatin."
# python3 lessons/jew8.py [order]
from lessonkit import *
SLUG = 'weddings-and-families'
narrator_1 = V('narrator', None, 'narrator')
bua_1 = V('bua', 'Bua ji', 'bua')
nandini_1 = V('nandini', 'Nandini', 'nandini')
gopal_1 = V('gopal', 'Gopal ji', 'gopal')
meenal_1 = V('meenal', 'Meenal', 'meenal')
rohit_1 = V('rohit', 'Rohit', 'rohit')
narrator_2 = V('narrator', None, 'narrator2')
tara_1 = V('tara', 'Tara', 'tara')
meenal_2 = V('meenal', 'Meenal', 'meenal2')
savitri_1 = V('savitri', 'Savitri ji', 'savitri')
narrator_3 = V('narrator', None, 'narrator3')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
narrator_4 = V('narrator', None, 'narrator4')
meenal_3 = V('meenal', 'Meenal', 'meenal3')
savitri_2 = V('savitri', 'Savitri ji', 'savitri2')
lines = [
 narrator_1('a1', 'चार लोग। चार पसंद। और सिर्फ़, एक necklace।', '4 log. 4 pasand. Aur sirf, ek necklace.', 0.9),
 narrator_1('a2', 'Two hours से, कुछ final नहीं हुआ। क्योंकि एक question, किसी ने पूछा ही नहीं।', '2 hours se, kuch final nahi hua. Kyunki ek question, kisi ne poocha hi nahi.', 0.8),
 bua_1('k1', 'भारी वाला दिखाइए! आख़िर, शादी है!', 'Bhaari waala dikhaiye! Aakhir, shaadi hai!', 1.1),
 nandini_1('k2', 'बुआ जी, आजकल, light design, trend में है।', 'Bua ji, aajkal, light design, trend mein hai.', 0.7),
 gopal_1('k3', 'बेटा, जो सबसे अच्छा है, वही दिखाइए।', 'Beta, jo sabse achha hai, wahi dikhaiye.', 0.7),
 meenal_1('k4', 'कुछ simple दिखाइए। थोड़ा, पुराने design का।', 'Kuch simple dikhaiye. Thoda, purane design ka.', 0.8),
 narrator_1('b1', 'रोहित को, अजीब लगा। Bride को, पुराना design चाहिए?', 'Rohit ko, ajeeb laga. Bride ko, purana design chahiye?', 0.9),
 rohit_1('r1', "Ma'am, bride के लिए, यह बहुत simple है।", "Ma'am, bride ke liye, yeh bahut simple hai.", 0.8),
 narrator_1('b2', 'और वह, tray के बाद tray, दिखाता गया। सब, थक गए।', 'Aur woh, tray ke baad tray, dikhata gaya. Sab, thak gaye.', 0.8),
 narrator_2('b3', 'एक chair पर, सावित्री जी बैठी थीं। सबके bags लेकर। उनसे, किसी ने, कुछ नहीं पूछा था।', 'Ek chair par, Savitri ji baithi thin. Sabke bags lekar. Unse, kisi ne, kuch nahi poocha tha.', 1.4),
 narrator_2('b4', 'तारा ने देखा, मीनल, हर necklace देखकर, एक बार, Maa को देखती है।', 'Tara ne dekha, Meenal, har necklace dekhkar, ek baar, Maa ko dekhti hai.', 1.1),
 tara_1('t1', 'मीनल जी, यह necklace, पहनेगा कौन?', 'Meenal ji, yeh necklace, pehnega kaun?', 1.3),
 meenal_2('k5', 'मेरी Maa।', 'Meri Maa.', 1.6),
 savitri_1('k6', 'मैं? नहीं, बेटा। मेरे पास, सब कुछ है।', 'Main? Nahi, beta. Mere paas, sab kuch hai.', 1.1),
 meenal_2('k7', 'Twenty-five years पहले, Maa ने, अपना हार बेचकर, two cows ली थीं। Papa की dairy, वहीं से शुरू हुई।', '25 saal pehle, Maa ne, apna haar bechkar, 2 cows li thin. Papa ki dairy, wahin se shuru hui.', 1.2),
 narrator_2('b5', 'गोपाल जी ने, कुछ नहीं कहा। उन्होंने, सारे bags, अपने हाथ में ले लिए।', 'Gopal ji ne, kuch nahi kaha. Unhone, saare bags, apne haath mein le liye.', 2.4),
 narrator_3('e1', 'Family के साथ, पहली tray से पहले, three questions पूछिए। कौन पहनेगा? किस date को पहनेगा? और budget, कितना है?', 'Family ke saath, pehli tray se pehle, 3 questions poochiye. Kaun pehnega? Kis date ko pehnega? Aur budget, kitna hai?', 1.6),
 narrator_3('e2', 'सबकी पसंद सुनिए। पर सबसे पहले, उनकी, जो पहनेंगे।', 'Sabki pasand suniye. Par sabse pehle, unki, jo pehnenge.', 0.8),
 narrator_3('e3', 'फिर, time दीजिए। Written estimate दीजिए। Pressure, मत दीजिए।', 'Phir, time dijiye. Written estimate dijiye. Pressure, mat dijiye.', 0.8),
 narrator_3('b6', 'Three दिन बाद, रोहित ने, phone किया। पर यह नहीं पूछा, कि क्या decide किया।', '3 din baad, Rohit ne, phone kiya. Par yeh nahi poocha, ki kya decide kiya.', 1.3),
 rohit_2('r2', 'Sir, शादी में, twelve दिन हैं। Necklace की length set करने में, two दिन लगते हैं। आप, आराम से आइए।', 'Sir, shaadi mein, 12 din hain. Necklace ki length set karne mein, 2 din lagte hain. Aap, aaram se aaiye.', 0.9),
 narrator_3('e4', 'यही, kind follow-up है। Pressure नहीं। एक useful information।', 'Yahi, kind follow-up hai. Pressure nahi. Ek useful information.', 0.9),
 narrator_3('g1', 'आज, four colleagues के साथ, एक family का role play कीजिए। हर person की पसंद, अलग रखिए।', 'Aaj, 4 colleagues ke saath, ek family ka role play kijiye. Har person ki pasand, alag rakhiye.', 1.2),
 narrator_4('h1', 'शादी के दिन, सबने, bride से पहले, Maa को देखा।', 'Shaadi ke din, sabne, bride se pehle, Maa ko dekha.', 1.8),
 meenal_3('k8', 'Maa, आज, सबसे सुंदर, आप लग रही हैं।', 'Maa, aaj, sabse sundar, aap lag rahi hain.', 1.0),
 savitri_2('k9', 'इतने में तो, three cows आ जातीं।', 'Itne mein toh, 3 cows aa jaatin.', 1.7),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'bua': 'wSMP2ehaozb5I36yi8vg', 'nandini': 'mg9npuuaf8WJphS6E0Rt', 'gopal': 'uCVuFBGRrzqvWHmnQmVG', 'meenal': 'ghpi8FRVUypa36itVJTW', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'tara': 'KYiVPerWcenyBTIvWbfY', 'savitri': 'q1RcEXDXpiVKpD9oeCVh'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'k1': '[confident] ', 'k2': '[warmly] ', 'k3': '[confident] ', 'k4': '[warmly] ', 'b1': '[calm] ', 'r1': '[warmly] ', 'b2': '[calm] ', 'b3': '[warmly] ', 'b4': '[calm] ', 't1': '[warmly] ', 'k5': '[warmly] ', 'k6': '[calm] ', 'k7': '[calm] ', 'b5': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'b6': '[warmly] ', 'r2': '[warmly] ', 'e4': '[calm] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k8': '[warmly] ', 'k9': '[warmly] '}
record(SLUG, lines, VO, TAG)
BU, NA, GO, ME, SV, RO, TA, MB, SW = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('bua', 'nandini', 'gopal', 'meenal', 'savitri', 'rohit', 'tara', 'meenalb', 'savitriw')]
SHOTS = [
 # four people, one necklace
 shot({'at': 'a1'}, 'fam4', (1, 1.09), '50% 78%', [BU((far('a1'), 'smile')), NA((far('a1'), 'smile')), GO((far('a1'), 'calm')), ME((far('a1'), 'calm'))]),
 shot(A('a2', pad=-.40), 'trs8', (1, 1.05), '50% 50%', [st('b', A('a2', 'hours', -.10), A('a2', 'कुछ', -.10)), st('c', A('a2', 'कुछ', -.10), A('a2', 'नहीं', -.10)), st('d', A('a2', 'नहीं', -.10))]),
 shot(A('a2', 'क्योंकि', -.25), 'fam4', (1.03, 1.07), '50% 42%', [BU((far('a2'), 'calm')), NA((far('a2'), 'calm')), GO((far('a2'), 'worry')), ME((far('a2'), 'calm'))]),
 # four wishes
 shot(A('k1', pad=-.55), 'buas', (1, 1.05), '50% 40%', [BU((far('k1'), 'smile'))]),
 shot(A('k2', pad=-.35), 'nans', (1, 1.04), '50% 40%', [NA((far('k2'), 'smile'))]),
 shot(A('k3', pad=-.35), 'gopc', (1, 1.04), '50% 40%', [GO((far('k3'), 'smile'))]),
 shot(A('k4', pad=-.40), 'meec', (1, 1.05), '50% 40%', [ME((far('k4'), 'calm'), (A('k4', 'थोड़ा', -.1), 'smile'))]),
 shot(A('b1', pad=-.45), 'rohc', (1, 1.05), '50% 40%', [RO((far('b1'), 'smile'), (A('b1', 'अजीब', -.1), 'worry'))]),
 shot(A('r1', pad=-.40), 'rohc', (1.05, 1.08), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('b2', pad=-.45), 'trs8', (1, 1.04), '50% 50%', [st('b', far('b2'), A('b2', 'के', -.10)), st('c', A('b2', 'के', -.10), A('b2', 'दिखाता', -.10)), st('d', A('b2', 'दिखाता', -.10))]),
 shot(A('b2', 'सब', -.25), 'fam4', (1.03, 1.06), '50% 42%', [BU((far('b2'), 'worry')), NA((far('b2'), 'worry')), GO((far('b2'), 'worry')), ME((far('b2'), 'worry'))]),
 # one of them was not asked
 shot(A('b3', pad=-.90), 'savc', (1, 1.09), '50% 45%', [SV((far('b3'), 'calm'), (A('b3', 'उनसे', -.1), 'smile'))], fade=True),
 shot(A('b4', pad=-.55), 'tarc', (1, 1.03), '50% 40%', [TA((far('b4'), 'calm'))]),
 shot(A('b4', 'मीनल', -.25), 'glan', (1, 1.06), '40% 45%', [ME((far('b4'), 'calm'), (A('b4', 'Maa', -.1), 'warm')), SV((far('b4'), 'calm'))]),
 shot(A('t1', pad=-.55), 'saleTM', (1, 1.05), '45% 45%', [TA((far('t1'), 'smile'), (A('t1', 'पहनेगा', -.1), 'ask')), ME((far('t1'), 'smile'), (A('t1', E, .1), 'calm'))]),
 shot(A('k5', pad=-1.00), 'meec', (1.04, 1.09), '50% 40%', [ME((far('k5'), 'calm'), (A('k5', pad=-.1), 'warm'))]),
 shot(A('k6', pad=-.60), 'savf', (1, 1.05), '50% 40%', [SV((far('k6'), 'ask'), (A('k6', 'मेरे', -.1), 'smile'))]),
 shot(A('k7', pad=-.65), 'meec', (1.05, 1.08), '50% 40%', [ME((far('k7'), 'calm'))]),
 shot(A('k7', 'Maa', -.30), 'oldp', (1, 1.10), '56% 55%'),
 shot(A('k7', 'two', -.30), 'cow2', (1, 1.05), '50% 48%'),
 shot(A('b5', pad=-2.00), 'gopc', (1.04, 1.10), '50% 40%', [GO((far('b5'), 'calm'), (A('b5', pad=-1.2), 'sad'))]),
 shot(A('b5', 'उन्होंने', -.40), 'gopb', (1, 1.05), '50% 55%', [GO((far('b5'), 'calm'), (A('b5', 'अपने', .0), 'warm')), SV((far('b5'), 'calm'), (A('b5', 'अपने', .3), 'warm'))]),
 # three questions before the first tray
 shot(A('e1', pad=-.80), 'tarc', (1, 1.05), '50% 40%', [TA((far('e1'), 'smile'))], fade=True),
 shot(A('e1', 'कौन', -.30), 'q3', (1, 1.05), '50% 50%', [st('a', far('e1')), st('b', A('e1', 'किस', -.12)), st('c', A('e1', 'budget', -.12))]),
 shot(A('e2', pad=-.45), 'fam5', (1, 1.12), '50% 45%', [NA((far('e2'), 'smile')), BU((far('e2'), 'smile')), SV((far('e2'), 'calm'), (A('e2', 'उनकी', -.1), 'smile')), GO((far('e2'), 'smile')), ME((far('e2'), 'smile'))]),
 shot(A('e3', pad=-.40), 't3', (1, 1.05), '50% 50%', [st('a', far('e3')), st('b', A('e3', 'Written', -.12)), st('c', A('e3', 'Pressure', -.12))]),
 # a kind follow-up
 shot(A('b6', pad=-.80), 'rohq', (1, 1.05), '50% 42%', [RO((far('b6'), 'smile'), (A('b6', 'पर', -.1), 'calm'))], fade=True),
 shot(A('r2', pad=-.35), 'rohq', (1.05, 1.06), '50% 42%', [RO((far('r2'), 'smile'))]),
 shot(A('r2', 'twelve', -.35), 'cal8', (1, 1.05), '45% 48%', [st('b', A('r2', 'two', -.12))]),
 shot(A('r2', 'आप', -.30), 'rohq', (1.04, 1.07), '50% 42%', [RO((far('r2'), 'warm'))]),
 shot(A('e4', pad=-.45), 'gopq', (1, 1.05), '50% 42%', [GO((far('e4'), 'calm'), (A('e4', 'Pressure', -.1), 'smile'), (A('e4', 'useful', -.1), 'warm'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('a', A('g1', 'four', -.10)), st('b', A('g1', 'family', -.10)), st('c', A('g1', 'हर', -.10)), st('d', A('g1', 'अलग', -.10))], fade=True),
 # everybody looks at the mother first
 shot(A('h1', pad=-1.10), 'wed8', (1, 1.09), '42% 48%', [NA((far('h1'), 'smile'), (A('h1', 'Maa', .0), 'warm')), SW((far('h1'), 'smile')), MB((far('h1'), 'smile'), (A('h1', 'Maa', .0), 'warm')), BU((far('h1'), 'smile'), (A('h1', 'Maa', .0), 'warm'))], fade=True),
 shot(A('k8', pad=-.50), 'meew', (1, 1.05), '50% 40%', [MB((far('k8'), 'smile'), (A('k8', 'सबसे', -.1), 'warm'))]),
 shot(A('k9', pad=-1.25), 'savw', (1, 1.05), '50% 42%', [SW((far('k9'), 'warm'), (A('k9', pad=-.4), 'calm'), (A('k9', 'three', -.1), 'smile'))]),
 shot(A('k9', E, .75), 'cow3', (1, 1.06), '50% 48%'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Weddings and Families", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Bua ji": "Dulari Didi", "Nandini": "Aisha", "Gopal ji": "Aman", "Meenal": "Geet M", "Rohit": "Niraj", "Tara": "Sia", "Savitri ji": "Savitri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
