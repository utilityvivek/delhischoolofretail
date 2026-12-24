#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 7: "Handover at Billing"
# A new jacket with somebody else's letter in its pocket. It had been worn to a first interview and returned; Tara had looked only at the price tag. Raghav had not known that worn clothes cannot be returned: it was printed on the bill, nobody had said it.
# He buys the jacket back. "Is baar, tag, main kaat doon?" (In lesson 2 the scissors stay unused, here they are used.)
# python3 lessons/fas7.py [order]
from lessonkit import *
SLUG = 'handover-at-billing'
narrator_1 = V('narrator', None, 'narrator')
sharmaji_1 = V('sharmaji', 'Sharma ji', 'sharmaji')
sharmaji_2 = V('sharmaji', 'Sharma ji', 'sharmaji2')
raghav_1 = V('raghav', 'Raghav', 'raghav')
tara_1 = V('tara', 'Tara', 'tara')
narrator_2 = V('narrator', None, 'narrator2')
narrator_3 = V('narrator', None, 'narrator3')
tara_2 = V('tara', 'Tara', 'tara2')
narrator_4 = V('narrator', None, 'narrator4')
raghav_2 = V('raghav', 'Raghav', 'raghav2')
sharmaji_3 = V('sharmaji', 'Sharma ji', 'sharmaji3')
tara_3 = V('tara', 'Tara', 'tara3')
raghav_3 = V('raghav', 'Raghav', 'raghav3')
lines = [
 narrator_1('a1', 'शर्मा जी ने, एक नई jacket, ख़रीदी।', 'Sharma ji ne, ek nayi jacket, khareedi.', 0.9),
 narrator_1('a2', 'घर पर, उसकी pocket में, उन्हें, किसी और का letter मिला।', 'Ghar par, uski pocket mein, unhe, kisi aur ka letter mila.', 0.7),
 sharmaji_1('s1', 'राघव। Final interview। कल सुबह, eleven बजे। यह letter, साथ लाइए।', 'Raghav. Final interview. Kal subah, 11 baje. Yeh letter, saath laaiye.', 1.0),
 narrator_1('b1', 'मतलब, यह jacket, नई नहीं थी। इसे, कोई, पहन चुका था।', 'Matlab, yeh jacket, nayi nahi thi. Ise, koi, pehen chuka tha.', 1.1),
 sharmaji_2('s2', 'बेटा, jacket की बात, बाद में। पहले इस बच्चे को, इसका letter, पहुँचाइए।', 'Beta, jacket ki baat, baad mein. Pehle is bachche ko, iska letter, pahunchaiye.', 1.3),
 narrator_1('b2', 'तारा को, याद आया। Two days पहले, यह jacket, return हुई थी। और उसने, सिर्फ़, price tag देखा था।', 'Tara ko, yaad aaya. 2 days pehle, yeh jacket, return hui thi. Aur usne, sirf, price tag dekha tha.', 1.0),
 narrator_1('b3', 'Cuff पर, चाय का stain था। वह, उसने, आज देखा।', 'Cuff par, chai ka stain tha. Woh, usne, aaj dekha.', 0.8),
 raghav_1('g0', "Thank you, ma'am। इसके बिना, कल, entry नहीं मिलती।", "Thank you, ma'am. Iske bina, kal, entry nahi milti.", 1.6),
 raghav_1('g2', 'Sorry। First interview में, मैंने, यही jacket पहनी थी।', 'Sorry. First interview mein, maine, yahi jacket pehni thi.', 1.4),
 raghav_1('g3', 'मुझे नहीं पता था, कि पहनी हुई jacket, return नहीं होती। किसी ने, बताया नहीं।', 'Mujhe nahi pata tha, ki pehni hui jacket, return nahi hoti. Kisi ne, bataya nahi.', 0.8),
 tara_1('t1', 'Bill पर, लिखा था। पर मैंने, आपको, बताया नहीं था।', 'Bill par, likha tha. Par maine, aapko, bataya nahi tha.', 1.2),
 narrator_2('c1', 'सिर्फ़ fifteen second की बात थी। तब शर्मा जी को, नई jacket मिलती। और राघव का letter, उसके पास होता।', 'Sirf 15 second ki baat thi. Tab Sharma ji ko, nayi jacket milti. Aur Raghav ka letter, uske paas hota.', 2.0),
 narrator_3('e1', 'Billing पर, four काम कीजिए। Garment को, care से fold कीजिए। एक care tip दीजिए। Exchange terms, बोलकर बताइए। और bill, customer को दीजिए।', 'Billing par, 4 kaam kijiye. Garment ko, care se fold kijiye. Ek care tip dijiye. Exchange terms, bolkar bataiye. Aur bill, customer ko dijiye.', 1.3),
 tara_2('t2', 'Sir, पहला wash, ठंडे पानी में। Exchange, fifteen days के अंदर। Bill और tag के साथ, और बिना पहने। कोई defect हो, तो तुरंत ले आइए।', 'Sir, pehla wash, thande paani mein. Exchange, 15 days ke andar. Bill aur tag ke saath, aur bina pehne. Koi defect ho, toh turant le aaiye.', 0.9),
 narrator_3('e2', 'Defective product, वापस लेने से, store मना नहीं कर सकता। यह, Consumer Protection Act में है।', 'Defective product, wapas lene se, store mana nahi kar sakta. Yeh, Consumer Protection Act mein hai.', 1.0),
 narrator_3('e3', 'और जब, garment वापस आए, तो check कीजिए। Tag। Stains। पहनने के signs। और हर pocket।', 'Aur jab, garment wapas aaye, toh check kijiye. Tag. Stains. Pehenne ke signs. Aur har pocket.', 0.9),
 narrator_4('b5', 'विक्रम sir की approval से, शर्मा जी को, नई jacket मिली। और राघव, पुरानी वाली को, देखता रहा।', 'Vikram sir ki approval se, Sharma ji ko, nayi jacket mili. Aur Raghav, purani waali ko, dekhta raha.', 1.4),
 raghav_2('g4', "Ma'am, क्या मैं, यह jacket, वापस ख़रीद सकता हूँ?", "Ma'am, kya main, yeh jacket, wapas khareed sakta hoon?", 1.0),
 sharmaji_3('s3', 'कल के लिए, all the best, बेटा।', 'Kal ke liye, all the best, beta.', 0.9),
 narrator_3('p1', 'आज, अपने store के exchange terms, fifteen second में, एक colleague को समझाइए। और time, note कीजिए।', 'Aaj, apne store ke exchange terms, 15 second mein, ek colleague ko samjhaiye. Aur time, note kijiye.', 1.5),
 tara_3('t3', 'Sir, इस बार, tag, मैं काट दूँ?', 'Sir, is baar, tag, main kaat doon?', 1.6),
 raghav_3('g5', 'जी। इस बार, काट दीजिए।', 'Ji. Is baar, kaat dijiye.', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'sharmaji': 'PboFIQ6kckfADmG3UQYF', 'raghav': 'X0Kc6dUd5Kws5uwEyOnL', 'tara': 'KYiVPerWcenyBTIvWbfY'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 's1': '[calm] ', 'b1': '[calm] ', 's2': '[warmly] ', 'b2': '[calm] ', 'b3': '[calm] ', 'g0': '[warmly] ', 'g2': '[calm] ', 'g3': '[calm] ', 't1': '[serious] ', 'c1': '[calm] ', 'e1': '[confident] ', 't2': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'b5': '[warmly] ', 'g4': '[warmly] ', 's3': '[warmly] ', 'p1': '[confident] ', 't3': '[warmly] ', 'g5': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Handover at Billing", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Sharma ji": "Sanjay", "Raghav": "Laksh", "Tara": "Sia", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
