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
 narrator_1('b1', 'मतलब, यह jacket, नई नहीं थी। इसे, कोई, पहन चुका था।', 'Matlab, yeh jacket, nayi nahi thi. Ise, koi, pehen chuka tha.', 1.4),
 sharmaji_2('s2', 'बेटा, jacket की बात, बाद में। पहले इस बच्चे को, इसका letter, पहुँचाइए।', 'Beta, jacket ki baat, baad mein. Pehle is bachche ko, iska letter, pahunchaiye.', 1.3),
 narrator_1('b2', 'तारा को, याद आया। Two days पहले, यह jacket, return हुई थी। और उसने, सिर्फ़, price tag देखा था।', 'Tara ko, yaad aaya. 2 days pehle, yeh jacket, return hui thi. Aur usne, sirf, price tag dekha tha.', 1.0),
 narrator_1('b3', 'Cuff पर, चाय का stain था। वह, उसने, आज देखा।', 'Cuff par, chai ka stain tha. Woh, usne, aaj dekha.', 0.8),
 raghav_1('g0', "Thank you, ma'am। इसके बिना, कल, entry नहीं मिलती।", "Thank you, ma'am. Iske bina, kal, entry nahi milti.", 2.0),
 raghav_1('g2', 'Sorry। First interview में, मैंने, यही jacket पहनी थी।', 'Sorry. First interview mein, maine, yahi jacket pehni thi.', 1.4),
 raghav_1('g3', 'मुझे नहीं पता था, कि पहनी हुई jacket, return नहीं होती। किसी ने, बताया नहीं।', 'Mujhe nahi pata tha, ki pehni hui jacket, return nahi hoti. Kisi ne, bataya nahi.', 0.8),
 tara_1('t1', 'Bill पर, लिखा था। पर मैंने, आपको, बताया नहीं था।', 'Bill par, likha tha. Par maine, aapko, bataya nahi tha.', 1.7),
 narrator_2('c1', 'सिर्फ़ fifteen second की बात थी। तब शर्मा जी को, नई jacket मिलती। और राघव का letter, उसके पास होता।', 'Sirf 15 second ki baat thi. Tab Sharma ji ko, nayi jacket milti. Aur Raghav ka letter, uske paas hota.', 2.2),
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
TA, SM, RA, RJ, VI = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('tara', 'sharmaji', 'raghav', 'raghavj', 'vikram')]
SHOTS = [
 # a new jacket, and somebody else's letter
 shot({'at': 'a1'}, 'jkt', (1, 1.06), '50% 45%'),
 shot(A('a2', pad=-.35), 'jkt', (1.10, 1.30), '57% 35%', [st('l', A('a2', 'pocket', .10))]),
 shot(A('a2', 'किसी', -.25), 'pkt', (1, 1.07), '55% 38%'),
 shot(A('s1', pad=-.60), 'let', (1, 1.05), '50% 45%', [st('t', A('s1', 'कल', -.1))]),
 shot(A('s1', 'यह', -.30), 'shah', (1, 1.05), '50% 40%', [SM((far('s1'), 'worry'))]),
 shot(A('b1', pad=-.80), 'jkt', (1.04, 1.12), '50% 45%', [st('l', far('b1'))]),
 # first the boy, then the jacket
 shot(A('s2', pad=-.80), 'saleS', (1, 1.04), '55% 42%', [TA((far('s2'), 'worry')), SM((far('s2'), 'calm'))], fade=True),
 shot(A('s2', 'पहले', -.25), 'shac', (1, 1.05), '50% 40%', [SM((far('s2'), 'calm'), (A('s2', E, -.8), 'warm'))]),
 shot(A('b2', pad=-.60), 'tarc', (1, 1.04), '50% 40%', [TA((far('b2'), 'calm'), (A('b2', 'याद', .0), 'worry'))]),
 shot(A('b2', 'यह', -.25), 'saleR', (1, 1.03), '50% 42%', [TA((far('b2'), 'smile')), RA((far('b2'), 'calm'))], fade=True),
 shot(A('b2', 'सिर्फ़', -.35), 'tagp', (1, 1.10), '42% 52%'),
 shot(A('b3', pad=-.50), 'cuf', (1, 1.08), '45% 48%', [st('r', A('b3', 'stain', -.10))]),
 # the letter arrives in time
 shot(A('g0', pad=-1.30), 'saleR', (1, 1.04), '55% 42%', [TA((far('g0'), 'warm')), RA((far('g0'), 'warm'))], fade=True),
 shot(A('g0', 'इसके', -.25), 'ragc', (1, 1.03), '50% 40%', [RA((far('g0'), 'warm'))]),
 shot(A('g2', pad=-.70), 'ragc', (1.05, 1.09), '50% 40%', [RA((far('g2'), 'sad'))]),
 shot(A('g3', pad=-.45), 'saleR', (1.02, 1.05), '55% 42%', [TA((far('g3'), 'calm'), (A('g3', 'किसी', -.1), 'sad')), RA((far('g3'), 'sad'))]),
 shot(A('t1', pad=-1.10), 'bil7', (1, 1.05), '50% 55%', [st('b', A('t1', 'लिखा', .15))]),
 shot(A('t1', 'पर', -.20), 'tarc', (1, 1.07), '50% 40%', [TA((far('t1'), 'sad'))]),
 # fifteen seconds
 shot(A('c1', pad=-1.30), 'plan', (1, 1.05), '50% 45%', fade=True),
 shot(A('c1', 'तब', -.30), 'pair7', (1, 1.05), '50% 50%', [st('a', A('c1', 'शर्मा', -.10), A('c1', 'राघव', .10)), st('b', A('c1', 'राघव', -.10))]),
 # four things at the counter
 shot(A('e1', pad=-.75), 'saleS', (1.05, 1.09), '38% 42%', [TA((far('e1'), 'smile')), SM((far('e1'), 'calm'))], fade=True),
 shot(A('e1', 'Garment', -.35), 'c4a', (1, 1.05), '50% 48%', [st('a', A('e1', 'Garment', -.10), A('e1', 'एक', -.05)), st('b', A('e1', 'एक', -.10), A('e1', 'Exchange', -.05)), st('c', A('e1', 'Exchange', -.10), A('e1', 'bill', -.15)), st('d', A('e1', 'bill', -.20))]),
 shot(A('t2', pad=-.50), 'saleS', (1, 1.03), '45% 42%', [TA((far('t2'), 'smile')), SM((far('t2'), 'warm'))]),
 shot(A('t2', 'ठंडे', -.35), 't15', (1, 1.05), '50% 45%', [st('t1', A('t2', 'ठंडे', -.10), A('t2', 'Exchange', .05)), st('t2', A('t2', 'Exchange', -.05), A('t2', 'Bill', .05)), st('t3', A('t2', 'Bill', -.05), A('t2', 'कोई', .05)), st('t4', A('t2', 'कोई', -.05), A('t2', E, .0)), st('t5', A('t2', E, -.10))]),
 shot(A('e2', pad=-.55), 'law7', (1, 1.05), '50% 45%'),
 shot(A('e3', pad=-.45), 'tagp', (1.03, 1.10), '46% 50%'),
 shot(A('e3', 'Tag', -.35), 'c4b', (1, 1.05), '50% 48%', [st('a', A('e3', 'Tag', -.10), A('e3', 'Stains', -.05)), st('b', A('e3', 'Stains', -.10), A('e3', 'पहनने', -.05)), st('c', A('e3', 'पहनने', -.10), A('e3', 'हर', -.05)), st('d', A('e3', 'हर', -.10))]),
 # the old jacket
 shot(A('b5', pad=-.85), 'saleV', (1, 1.04), '50% 42%', [VI((far('b5'), 'smile')), SM((far('b5'), 'smile'))], fade=True),
 shot(A('b5', 'राघव', -.30), 'rago', (1, 1.05), '55% 42%', [RA((far('b5'), 'calm'), (A('b5', E, -.4), 'warm'))]),
 shot(A('g4', pad=-.55), 'ragc', (1, 1.05), '50% 40%', [RA((far('g4'), 'ask'))]),
 shot(A('s3', pad=-.50), 'shac', (1, 1.06), '50% 40%', [SM((far('s3'), 'warm'), (A('s3', E, -.3), 'smile'))]),
 # the practice
 shot(A('p1', pad=-.80), 'plan', (1, 1.05), '50% 45%', [st('p1', A('p1', 'fifteen', -.1), A('p1', 'time', -.05)), st('p2', A('p1', 'time', -.10))], fade=True),
 # this time
 shot(A('t3', pad=-1.10), 'saleJ', (1, 1.04), '50% 42%', [TA((far('t3'), 'warm'), (A('t3', 'इस', -.1), 'ask')), RJ((far('t3'), 'warm'))], fade=True),
 shot(A('g5', pad=-.80), 'ragj', (1, 1.05), '50% 40%', [RJ((far('g5'), 'warm'), (A('g5', 'इस', -.1), 'smile'))]),
 shot(A('g5', E, .35), 'snp7', (1, 1.07), '42% 55%', [st('c', A('g5', E, 1.15))]),
 shot(A('g5', E, 2.6), 'saleJ', (1.03, 1.08), '55% 42%', [TA((far('g5'), 'smile')), RJ((far('g5'), 'smile'))], fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Handover at Billing", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Sharma ji": "Sanjay", "Raghav": "Laksh", "Tara": "Sia", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
