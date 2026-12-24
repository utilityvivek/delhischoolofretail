#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 6: "Alterations and Promises"
# At midnight one sewing machine is running, because by day somebody promised "kal mil jaayega". The slip said "Sleeve, 1 inch short" and not which one; Master ji shortened both. Joshi ji's left shoulder is lower: the letter bag hung there for 35 years.
# The old tailor had only folded the cloth, not cut it. From then on Dev asks him before he promises, and Master ji goes home on time.
# python3 lessons/fas6.py [order]
from lessonkit import *
SLUG = 'alterations-and-promises'
narrator_1 = V('narrator', None, 'narrator')
joshi_1 = V('joshi', 'Joshi ji', 'joshi')
dev_1 = V('dev', 'Dev', 'dev')
joshi_2 = V('joshi', 'Joshi ji', 'joshi2')
master_1 = V('master', 'Master ji', 'master')
narrator_2 = V('narrator', None, 'narrator2')
master_2 = V('master', 'Master ji', 'master2')
narrator_3 = V('narrator', None, 'narrator3')
dev_2 = V('dev', 'Dev', 'dev2')
narrator_4 = V('narrator', None, 'narrator4')
dev_3 = V('dev', 'Dev', 'dev3')
master_3 = V('master', 'Master ji', 'master3')
lines = [
 narrator_1('a1', 'रात के twelve बजे, इस mall में, सिर्फ़ एक machine चल रही थी।', 'Raat ke 12 baje, is mall mein, sirf ek machine chal rahi thi.', 0.9),
 narrator_1('a2', 'क्योंकि दिन में, किसी ने, एक customer से कहा था, कल मिल जाएगा।', 'Kyunki din mein, kisi ne, ek customer se kaha tha, kal mil jaayega.', 0.7),
 narrator_1('b1', 'जोशी जी, thirty-five years, postman रहे। सबको, letters देते रहे। और अब पहली बार, एक letter, उनके name पर आया।', 'Joshi ji, 35 years, postman rahe. Sabko, letters dete rahe. Aur ab pehli baar, ek letter, unke name par aaya.', 1.6),
 narrator_1('b2', 'Post office के function में, उन्हें, stage पर बुलाया गया था।', 'Post office ke function mein, unhe, stage par bulaya gaya tha.', 0.7),
 joshi_1('j1', 'बेटा, यह coat, कल शाम तक, मिल जाएगा?', 'Beta, yeh coat, kal shaam tak, mil jaayega?', 0.9),
 dev_1('d1', 'Sure, sir। कल, five बजे। पक्का!', 'Sure, sir. Kal, 5 baje. Pakka!', 0.6),
 narrator_1('b3', 'देव ने, sleeve पर pin लगाई। और slip पर, सिर्फ़ इतना लिखा। Sleeve, one inch short।', 'Dev ne, sleeve par pin lagayi. Aur slip par, sirf itna likha. Sleeve, 1 inch short.', 0.9),
 narrator_1('b4', 'अगले दिन, five बजे, coat ready था। देव ने, उसे check नहीं किया।', 'Agle din, 5 baje, coat ready tha. Dev ne, use check nahi kiya.', 1.2),
 joshi_2('j2', 'बेटा, left sleeve तो ठीक है। पर right sleeve, छोटी हो गई।', 'Beta, left sleeve toh theek hai. Par right sleeve, chhoti ho gayi.', 1.0),
 master_1('m1', 'Slip पर, side नहीं लिखी थी। मैंने, दोनों sleeves, कर दीं।', 'Slip par, side nahi likhi thi. Maine, donon sleeves, kar din.', 1.0),
 joshi_2('j3', 'मेरा left shoulder, थोड़ा नीचे है, बेटा। Thirty-five years, letters का bag, इसी पर था।', 'Mera left shoulder, thoda neeche hai, beta. 35 years, letters ka bag, isi par tha.', 2.2),
 narrator_2('c1', 'Function में, सिर्फ़ one hour था। और कपड़ा, एक बार cut हो जाए, तो वापस नहीं आता।', 'Function mein, sirf 1 hour tha. Aur kapda, ek baar cut ho jaaye, toh wapas nahi aata.', 2.8),
 master_2('m2', 'मैंने, cut नहीं किया था, बेटा। सिर्फ़, अंदर fold किया था। Ten minute, दीजिए।', 'Maine, cut nahi kiya tha, beta. Sirf, andar fold kiya tha. 10 minute, dijiye.', 1.8),
 narrator_3('e1', 'Alteration में, पहले pin लगाइए, और measure कीजिए। फिर, customer के सामने, repeat कीजिए।', 'Alteration mein, pehle pin lagaiye, aur measure kijiye. Phir, customer ke saamne, repeat kijiye.', 3.0),
 dev_2('d2', 'Sir, सिर्फ़ left sleeve, one inch छोटी होगी। Right sleeve, same रहेगी। सही है?', 'Sir, sirf left sleeve, 1 inch chhoti hogi. Right sleeve, same rahegi. Sahi hai?', 0.8),
 narrator_3('e2', 'फिर, slip पूरी लिखिए। Name, phone number, garment, कौन सी side, कितने inch, और date।', 'Phir, slip poori likhiye. Name, phone number, garment, kaun si side, kitne inch, aur date.', 0.9),
 narrator_3('e3', 'Date वही दीजिए, जो आप keep कर सकें। पहले tailor से पूछिए। फिर, promise कीजिए।', 'Date wahi dijiye, jo aap keep kar sakein. Pehle tailor se poochiye. Phir, promise kijiye.', 0.8),
 narrator_3('e4', 'और customer के आने से पहले, एक person, slip से, garment को check करे। और अपना name लिखे।', 'Aur customer ke aane se pehle, ek person, slip se, garment ko check kare. Aur apna name likhe.', 0.8),
 narrator_3('g1', 'आज, एक alteration slip, पूरी fill कीजिए। एक भी detail, missing नहीं होनी चाहिए।', 'Aaj, ek alteration slip, poori fill kijiye. Ek bhi detail, missing nahi honi chahiye.', 1.5),
 narrator_4('h1', 'उस शाम, stage पर, जोशी जी के coat की, दोनों sleeves, बिल्कुल सही थीं।', 'Us shaam, stage par, Joshi ji ke coat ki, donon sleeves, bilkul sahi thin.', 2.0),
 narrator_4('h2', 'और अब देव, हर promise से पहले, master जी से पूछता है।', 'Aur ab Dev, har promise se pehle, Master ji se poochta hai.', 1.4),
 dev_3('d3', 'Master जी, यह, कल तक, हो जाएगा?', 'Master ji, yeh, kal tak, ho jaayega?', 0.8),
 master_3('m3', 'परसों, बेटा। आज मैं, time पर, घर जा रहा हूँ।', 'Parson, beta. Aaj main, time par, ghar jaa raha hoon.', 1.1),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'joshi': 'iBRcUZbbi4hxPMzDCm71', 'dev': 'ejEbxInt9RlLEamjv6DW', 'master': 'zT03pEAEi0VHKciJODfn'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'b2': '[warmly] ', 'j1': '[warmly] ', 'd1': '[warmly] ', 'b3': '[calm] ', 'b4': '[calm] ', 'j2': '[calm] ', 'm1': '[calm] ', 'j3': '[warmly] ', 'c1': '[calm] ', 'm2': '[warmly] ', 'e1': '[confident] ', 'd2': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'h2': '[warmly] ', 'd3': '[warmly] ', 'm3': '[warmly] '}
record(SLUG, lines, VO, TAG)
DE, JO, MA = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('dev', 'joshif', 'master')]
RUN = lambda c0, n, step=.17: [st('d', {**c0, 'delay': round(c0.get('delay', 0) + step * 2 * i, 3)} if 'w' not in c0 else {**c0, 'pad': round(c0['pad'] + step * 2 * i, 3)}, {**c0, 'delay': round(c0.get('delay', 0) + step * (2 * i + 1), 3)} if 'w' not in c0 else {**c0, 'pad': round(c0['pad'] + step * (2 * i + 1), 3)}) for i in range(n)]   # the needle goes up and down
SHOTS = [
 # midnight, one machine
 shot({'at': 'a1'}, 'mch', (1, 1.07), '45% 50%', RUN(A('a1', pad=-.75), 14)),
 shot(A('a2', pad=-.45), 'masn', (1, 1.06), '50% 40%', [MA((far('a2'), 'calm'), (A('a2', 'कल', -.2), 'sad'))]),
 # letters for everybody, and now one for him
 shot(A('b1', pad=-1.05), 'post', (1, 1.05), '50% 42%', [who_('joshiu', (far('b1'), 'smile'))], fade=True),
 shot(A('b1', 'अब', -.35), 'josc', (1, 1.04), '50% 40%', [JO((far('b1'), 'calm'), (A('b1', 'letter', -.1), 'smile'))], fade=True),
 shot(A('b2', pad=-.45), 'inv', (1, 1.05), '50% 45%'),
 # tomorrow, five o'clock, promised
 shot(A('j1', pad=-.60), 'saleJ', (1, 1.04), '55% 42%', [DE((far('j1'), 'warm')), JO((far('j1'), 'warm'))]),
 shot(A('d1', pad=-.35), 'devc', (1, 1.04), '50% 40%', [DE((far('d1'), 'smile'))]),
 shot(A('b3', pad=-.55), 'cuf6', (1, 1.05), '55% 55%', [st('p', A('b3', 'pin', -.05))]),
 shot(A('b3', 'slip', -.30), 'bad', (1, 1.06), '50% 45%'),
 shot(A('b4', pad=-.80), 'clk', (1, 1.05), '45% 42%', fade=True),
 shot(A('b4', 'देव', -.25), 'devc', (1.02, 1.05), '50% 40%', [DE((far('b4'), 'smile'), (A('b4', 'नहीं', -.1), 'calm'))]),
 # both sleeves
 shot(A('j2', pad=-.60), 'josc', (1, 1.03), '50% 40%', [JO((far('j2'), 'calm'))]),
 shot(A('j2', 'पर', -.15), 'cot6', (1, 1.08), '38% 60%', [st('b', far('j2'), A('j2', 'छोटी', .1)), st('m', A('j2', 'छोटी', -.1))]),
 shot(A('m1', pad=-.55), 'masd', (1, 1.04), '50% 40%', [MA((far('m1'), 'worry'))]),
 shot(A('m1', 'मैंने', -.20), 'bad', (1.04, 1.10), '45% 58%', [st('h1', far('m1'))]),
 shot(A('m1', E, .10), 'devc', (1.03, 1.06), '50% 40%', [DE((far('m1'), 'worry'))]),
 shot(A('j3', pad=-.75), 'josc', (1, 1.06), '50% 40%', [JO((far('j3'), 'calm'), (A('j3', 'Thirty', -.3), 'warm'))]),
 shot(A('j3', 'Thirty', -.30), 'saleJ', (1.03, 1.07), '60% 42%', [DE((far('j3'), 'worry')), JO((far('j3'), 'warm'))]),
 shot(A('j3', E, -.05), 'post', (1.06, 1.14), '58% 45%', [who_('joshiu', (far('j3'), 'smile'))], fade=True),
 # cloth that is cut does not come back
 shot(A('c1', pad=-.95), 'clk', (1.04, 1.14), '40% 30%', fade=True),
 shot(A('c1', 'कपड़ा', -.30), 'cut6', (1, 1.08), '55% 55%'),
 shot(A('m2', pad=-1.00), 'masd', (1, 1.05), '50% 40%', [MA((far('m2'), 'calm'), (A('m2', 'बेटा', -.1), 'warm'))]),
 shot(A('m2', 'सिर्फ़', -.25), 'hem', (1, 1.05), '55% 50%', [st('u', A('m2', E, -1.0))]),
 shot(A('m2', E, .15), 'cot6', (1.02, 1.07), '42% 55%', [st('b', far('m2'), A('m2', E, .85)), st('f', A('m2', E, .70))]),
 # how it is done
 shot(A('e1', pad=-.75), 'cuf6', (1, 1.05), '55% 55%', [st('p', far('e1'), A('e1', 'measure', .10)), st('t', A('e1', 'measure', -.05))], fade=True),
 shot(A('e1', 'customer', -.30), 'saleJ', (1, 1.03), '45% 42%', [DE((far('e1'), 'warm')), JO((far('e1'), 'calm'))]),
 shot(A('d2', pad=-.45), 'devc', (1, 1.03), '50% 40%', [DE((far('d2'), 'warm'))]),
 shot(A('d2', 'Right', -.25), 'saleJ', (1.03, 1.06), '50% 42%', [DE((far('d2'), 'warm')), JO((far('d2'), 'warm'), (A('d2', E, -.2), 'smile'))]),
 shot(A('e2', pad=-.45), 'slp', (1, 1.05), '50% 45%', [st('s1', A('e2', 'Name', -.05), A('e2', 'phone', .0)), st('s2', A('e2', 'phone', -.05), A('e2', 'garment', .0)), st('s3', A('e2', 'garment', -.05), A('e2', 'side', -.05)), st('s4', A('e2', 'side', -.10), A('e2', 'inch', .0)), st('s5', A('e2', 'inch', -.05), A('e2', 'date', .0)), st('s6', A('e2', 'date', -.05))]),
 shot(A('e3', pad=-.45), 'devc', (1, 1.03), '50% 40%', [DE((far('e3'), 'calm'))]),
 shot(A('e3', 'पहले', -.25), 'saleD', (1, 1.05), '55% 42%', [DE((far('e3'), 'calm'), (A('e3', E, -.3), 'smile')), MA((far('e3'), 'calm'), (A('e3', 'promise', -.2), 'warm'))]),
 shot(A('e4', pad=-.45), 'cot6', (1, 1.04), '50% 50%', [st('g', far('e4'))]),
 shot(A('e4', 'अपना', -.35), 'slp', (1.03, 1.08), '50% 60%', [st('n', far('e4'), A('e4', 'name', .05)), st('s7', A('e4', 'name', -.05))]),
 # the practice
 shot(A('g1', pad=-.80), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'पूरी', -.1), A('g1', 'एक', .0, n=2)), st('p2', A('g1', 'एक', -.05, n=2))], fade=True),
 # that evening, on the stage
 shot(A('h1', pad=-1.20), 'stg', (1, 1.05), '50% 42%', [JO((far('h1'), 'smile'))], fade=True),
 shot(A('h1', 'दोनों', -.25), 'stgd', (1, 1.06), '50% 55%', [JO((far('h1'), 'smile'))]),
 shot(A('h2', pad=-.75), 'saleD', (1, 1.03), '50% 42%', [DE((far('h2'), 'calm')), MA((far('h2'), 'calm'))], fade=True),
 shot(A('d3', pad=-.45), 'devc', (1, 1.03), '50% 40%', [DE((far('d3'), 'calm'))]),
 shot(A('m3', pad=-.65), 'masd', (1, 1.05), '50% 40%', [MA((far('m3'), 'calm'), (A('m3', 'आज', -.1), 'smile'))]),
 shot(A('m3', E, .80), 'saleD', (1.02, 1.07), '55% 42%', [DE((far('m3'), 'smile')), MA((far('m3'), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Alterations and Promises", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Joshi ji": "Joshi", "Dev": "Dev", "Master ji": "Raju", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
