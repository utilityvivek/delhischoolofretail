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
 narrator_1('b1', 'जोशी जी, thirty-five years, postman रहे। सबको, letters देते रहे। और अब पहली बार, एक letter, उनके name पर आया।', 'Joshi ji, 35 years, postman rahe. Sabko, letters dete rahe. Aur ab pehli baar, ek letter, unke name par aaya.', 1.3),
 narrator_1('b2', 'Post office के function में, उन्हें, stage पर बुलाया गया था।', 'Post office ke function mein, unhe, stage par bulaya gaya tha.', 0.7),
 joshi_1('j1', 'बेटा, यह coat, कल शाम तक, मिल जाएगा?', 'Beta, yeh coat, kal shaam tak, mil jaayega?', 0.9),
 dev_1('d1', 'Sure, sir। कल, five बजे। पक्का!', 'Sure, sir. Kal, 5 baje. Pakka!', 0.6),
 narrator_1('b3', 'देव ने, sleeve पर pin लगाई। और slip पर, सिर्फ़ इतना लिखा। Sleeve, one inch short।', 'Dev ne, sleeve par pin lagayi. Aur slip par, sirf itna likha. Sleeve, 1 inch short.', 0.9),
 narrator_1('b4', 'अगले दिन, five बजे, coat ready था। देव ने, उसे check नहीं किया।', 'Agle din, 5 baje, coat ready tha. Dev ne, use check nahi kiya.', 1.2),
 joshi_2('j2', 'बेटा, left sleeve तो ठीक है। पर right sleeve, छोटी हो गई।', 'Beta, left sleeve toh theek hai. Par right sleeve, chhoti ho gayi.', 1.0),
 master_1('m1', 'Slip पर, side नहीं लिखी थी। मैंने, दोनों sleeves, कर दीं।', 'Slip par, side nahi likhi thi. Maine, donon sleeves, kar din.', 1.0),
 joshi_2('j3', 'मेरा left shoulder, थोड़ा नीचे है, बेटा। Thirty-five years, letters का bag, इसी पर था।', 'Mera left shoulder, thoda neeche hai, beta. 35 years, letters ka bag, isi par tha.', 1.3),
 narrator_2('c1', 'Function में, सिर्फ़ one hour था। और कपड़ा, एक बार cut हो जाए, तो वापस नहीं आता।', 'Function mein, sirf 1 hour tha. Aur kapda, ek baar cut ho jaaye, toh wapas nahi aata.', 1.6),
 master_2('m2', 'मैंने, cut नहीं किया था, बेटा। सिर्फ़, अंदर fold किया था। Ten minute, दीजिए।', 'Maine, cut nahi kiya tha, beta. Sirf, andar fold kiya tha. 10 minute, dijiye.', 1.8),
 narrator_3('e1', 'Alteration में, पहले pin लगाइए, और measure कीजिए। फिर, customer के सामने, repeat कीजिए।', 'Alteration mein, pehle pin lagaiye, aur measure kijiye. Phir, customer ke saamne, repeat kijiye.', 1.3),
 dev_2('d2', 'Sir, सिर्फ़ left sleeve, one inch छोटी होगी। Right sleeve, same रहेगी। सही है?', 'Sir, sirf left sleeve, 1 inch chhoti hogi. Right sleeve, same rahegi. Sahi hai?', 0.8),
 narrator_3('e2', 'फिर, slip पूरी लिखिए। Name, phone number, garment, कौन सी side, कितने inch, और date।', 'Phir, slip poori likhiye. Name, phone number, garment, kaun si side, kitne inch, aur date.', 0.9),
 narrator_3('e3', 'Date वही दीजिए, जो आप keep कर सकें। पहले tailor से पूछिए। फिर, promise कीजिए।', 'Date wahi dijiye, jo aap keep kar sakein. Pehle tailor se poochiye. Phir, promise kijiye.', 0.8),
 narrator_3('e4', 'और customer के आने से पहले, एक person, slip से, garment को check करे। और अपना name लिखे।', 'Aur customer ke aane se pehle, ek person, slip se, garment ko check kare. Aur apna name likhe.', 0.8),
 narrator_3('g1', 'आज, एक alteration slip, पूरी fill कीजिए। एक भी detail, missing नहीं होनी चाहिए।', 'Aaj, ek alteration slip, poori fill kijiye. Ek bhi detail, missing nahi honi chahiye.', 1.5),
 narrator_4('h1', 'उस शाम, stage पर, जोशी जी के coat की, दोनों sleeves, बिल्कुल सही थीं।', 'Us shaam, stage par, Joshi ji ke coat ki, donon sleeves, bilkul sahi thin.', 1.7),
 narrator_4('h2', 'और अब देव, हर promise से पहले, master जी से पूछता है।', 'Aur ab Dev, har promise se pehle, Master ji se poochta hai.', 1.4),
 dev_3('d3', 'Master जी, यह, कल तक, हो जाएगा?', 'Master ji, yeh, kal tak, ho jaayega?', 0.8),
 master_3('m3', 'परसों, बेटा। आज मैं, time पर, घर जा रहा हूँ।', 'Parson, beta. Aaj main, time par, ghar jaa raha hoon.', 1.1),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'joshi': 'iBRcUZbbi4hxPMzDCm71', 'dev': 'ejEbxInt9RlLEamjv6DW', 'master': 'zT03pEAEi0VHKciJODfn'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'b2': '[warmly] ', 'j1': '[warmly] ', 'd1': '[warmly] ', 'b3': '[calm] ', 'b4': '[calm] ', 'j2': '[calm] ', 'm1': '[calm] ', 'j3': '[warmly] ', 'c1': '[calm] ', 'm2': '[warmly] ', 'e1': '[confident] ', 'd2': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'h2': '[warmly] ', 'd3': '[warmly] ', 'm3': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Alterations and Promises", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Joshi ji": "Joshi", "Dev": "Dev", "Master ji": "Raju", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
