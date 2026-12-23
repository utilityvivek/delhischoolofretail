#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 8: "When It Stops Working"
# Kavita calls four times. Nikhil, Rohit and Dev give the right answer, and her new TV stays dark for five days.
# Ritu is the first one who asks: "Company ne, kya kaha?" They want the serial number. It is behind the TV on the wall, and in the store's own computer. Last line: Nikhil, "Ma'am, line par rahiye. Main, karwa deta hoon."
# python3 lessons/eis8.py [order]
from lessonkit import *
SLUG = 'when-it-stops-working'
narrator_1 = V('narrator', None, 'narrator')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
rohit_1 = V('rohit', 'Rohit', 'rohit')
dev_1 = V('dev', 'Dev', 'dev')
ritu_1 = V('ritu', 'Ritu', 'ritu')
kavita_1 = V('kavita', 'Kavita', 'kavita')
kavita_3 = V('kavita', 'Kavita', 'kavita3')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_2 = V('narrator', None, 'narrator2')
narrator_4 = V('narrator', None, 'narrator4')
narrator_3 = V('narrator', None, 'narrator3')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
kavita_2 = V('kavita', 'Kavita', 'kavita2')
ritu_4 = V('ritu', 'Ritu', 'ritu4')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
lines = [
 narrator_1('a1', 'कविता ने, store को, four बार call किया।', 'Kavita ne, store ko, 4 baar call kiya.', 0.9),
 narrator_1('a2', 'Four बार, उन्हें, सही answer मिला।', '4 baar, unhein, sahi answer mila.', 0.7),
 narrator_1('a3', 'और उनका नया TV, five दिन से, बंद था।', 'Aur unka naya TV, 5 din se, band tha.', 0.8),
 narrator_1('b1', 'पहला call, निखिल ने उठाया।', 'Pehla call, Nikhil ne uthaya.', 1.3),
 nikhil_1('n1', "Ma'am, TV warranty में है। आप, company को call कीजिए।", "Ma'am, TV warranty mein hai. Aap, company ko call kijiye.", 0.6),
 narrator_1('b2', 'दूसरा, रोहित ने।', 'Doosra, Rohit ne.', 0.7),
 rohit_1('r1', "Ma'am, helpline का number, warranty card पर है।", "Ma'am, helpline ka number, warranty card par hai.", 0.5),
 narrator_1('b3', 'तीसरा, देव ने।', 'Teesra, Dev ne.', 0.7),
 dev_1('d1', "Ma'am, यह तो, service center वाले ही देखेंगे।", "Ma'am, yeh toh, service center wale hi dekhenge.", 0.5),
 narrator_1('b4', 'किसी ने, कुछ ग़लत नहीं कहा। और किसी ने, कुछ किया भी नहीं।', 'Kisi ne, kuch galat nahi kaha. Aur kisi ne, kuch kiya bhi nahi.', 0.9),
 narrator_1('b5', 'चौथा call, ऋतु ने उठाया। और उसने, पहली बार, एक question पूछा।', 'Chautha call, Ritu ne uthaya. Aur usne, pehli baar, ek question poocha.', 1.1),
 ritu_1('t1', "Ma'am, company ने, क्या कहा?", "Ma'am, company ne, kya kaha?", 0.8),
 kavita_1('k1', 'वह, serial number माँग रहे हैं। वह TV के पीछे लिखा है। और TV, wall पर लगा है।', 'Woh, serial number maang rahe hain. Woh TV ke peeche likha hai. Aur TV, wall par laga hai.', 0.9),
 kavita_1('k2', 'Five दिन से, मैं, वही number पढ़ने की कोशिश कर रही हूँ।', '5 din se, main, wahi number padhne ki koshish kar rahi hoon.', 0.8),
 kavita_3('k2b', 'मेरी बेटी, रोज़ पूछती है, Mumma, TV कब चलेगा?', 'Meri beti, roz poochti hai, Mumma, TV kab chalega?', 0.7),
 ritu_2('t2', "Ma'am, आपका serial number, हमारे bill में है।", "Ma'am, aapka serial number, hamare bill mein hai.", 1.9),
 narrator_2('c1', 'Five दिन। Four calls। और answer, पूरे time, store के computer में था।', '5 din. 4 calls. Aur answer, poore time, store ke computer mein tha.', 2.0),
 narrator_4('c1b', 'सही answer देना, और help करना, same चीज़ नहीं है।', 'Sahi answer dena, aur help karna, same cheez nahi hai.', 1.2),
 narrator_3('e1', 'Product बंद हो जाए, तो कभी मत कहिए, कि यह हमारा problem नहीं है।', 'Product band ho jaaye, toh kabhi mat kahiye, ki yeh hamara problem nahi hai.', 1.9),
 narrator_3('e2', 'One। Bill और serial number, check कीजिए। Two। Brand की service process, simple words में समझाइए। Three। Service request, book करवाने में help कीजिए। और four। Follow up कीजिए।', 'One. Bill aur serial number, check kijiye. Two. Brand ki service process, simple words mein samjhaiye. Three. Service request, book karwane mein help kijiye. Aur four. Follow up kijiye.', 0.7),
 narrator_4('e2b', 'सिर्फ़ helpline number मत दीजिए। Next step, customer के साथ, पूरा कीजिए।', 'Sirf helpline number mat dijiye. Next step, customer ke saath, poora kijiye.', 0.7),
 ritu_3('t3', "Ma'am, आप line पर रहिए। मैं, request अभी book करवा देती हूँ।", "Ma'am, aap line par rahiye. Main, request abhi book karwa deti hoon.", 1.4),
 ritu_3('t4', 'Engineer, कल eleven बजे आएँगे। और twelve बजे, मैं, आपको call करूँगी।', 'Engineer, kal 11 baje aayenge. Aur 12 baje, main, aapko call karungi.', 0.8),
 kavita_2('k3', 'आप, मुझे call करेंगी?', 'Aap, mujhe call karengi?', 1.0),
 ritu_4('t4b', "जी, ma'am। TV चलने तक, यह मेरा काम है।", "Ji, ma'am. TV chalne tak, yeh mera kaam hai.", 0.9),
 narrator_3('h1', 'अगले दिन। Twelve बजे।', 'Agle din. 12 baje.', 1.6),
 ritu_3('t5', "Ma'am, TV चल गया?", "Ma'am, TV chal gaya?", 1.4),
 kavita_2('k4', 'चल गया, ऋतु जी। और आपकी call भी आ गई।', 'Chal gaya, Ritu ji. Aur aapki call bhi aa gayi.', 0.9),
 narrator_3('g1', 'आज, role play कीजिए। Customer का नया TV, बंद हो गया है। Four steps, पूरे कीजिए।', 'Aaj, role play kijiye. Customer ka naya TV, band ho gaya hai. 4 steps, poore kijiye.', 1.6),
 narrator_3('h2', 'अब store में, phone के पास, एक छोटा सा card रखा है। उस पर, सिर्फ़ एक line है।', 'Ab store mein, phone ke paas, ek chhota sa card rakha hai. Us par, sirf ek line hai.', 1.7),
 nikhil_2('n2', "Ma'am, line पर रहिए। मैं, करवा देता हूँ।", "Ma'am, line par rahiye. Main, karwa deta hoon.", 1.6),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'nikhil': 'sd5bV3QomAJtiGe812sZ', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'dev': 'ejEbxInt9RlLEamjv6DW', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'kavita': 'EPxOXSi3HI8SSCmHimu3'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'a3': '[calm] ', 'b1': '[calm] ', 'n1': '[warmly] ', 'b2': '[calm] ', 'r1': '[warmly] ', 'b3': '[calm] ', 'd1': '[warmly] ', 'b4': '[calm] ', 'b5': '[warmly] ', 't1': '[warmly] ', 'k1': '[calm] ', 'k2': '[calm] ', 'k2b': '[calm] ', 't2': '[calm] ', 'c1': '[calm] ', 'c1b': '[calm] ', 'e1': '[serious] ', 'e2': '[confident] ', 'e2b': '[confident] ', 't3': '[warmly] ', 't4': '[warmly] ', 'k3': '[warmly] ', 't4b': '[warmly] ', 'h1': '[warmly] ', 't5': '[warmly] ', 'k4': '[warmly] ', 'g1': '[confident] ', 'h2': '[warmly] ', 'n2': '[warmly] '}
record(SLUG, lines, VO, TAG)
NI, RO, DE, RI, KA, PI = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('nikhilstaff', 'rohit', 'dev', 'ritu', 'kavita', 'pihu')]
SHOTS = [
 # four calls, four right answers
 shot({'at': 'a1'}, 'kavp', (1, 1.03), '50% 40%', [KA((far('a1'), 'calm'))]),
 shot(A('a1', 'four', -.25), 'tel', (1, 1.04), '30% 50%', [st('r', far('a1'))]),
 shot(A('a2', pad=-.35), 'nikp', (1, 1.03), '50% 40%', [NI((far('a2'), 'smile'))]),
 shot(A('a3', pad=-.40), 'tvd', (1, 1.05), '40% 40%'),
 shot(A('b1', pad=-.70), 'tel', (1.03, 1.06), '30% 50%', [st('r', far('b1'))], fade=True),
 shot(A('n1', pad=-.40), 'nikp', (1.02, 1.05), '50% 40%', [NI((far('n1'), 'warm'))]),
 shot(A('b2', pad=-.45), 'log8', (1, 1.03), '55% 45%', [st('a', far('b2'))]),
 shot(A('r1', pad=-.30), 'rohp', (1, 1.03), '50% 40%', [RO((far('r1'), 'warm'))]),
 shot(A('b3', pad=-.45), 'log8', (1.02, 1.05), '55% 45%', [st('b', far('b3'))]),
 shot(A('d1', pad=-.30), 'devp', (1, 1.03), '50% 40%', [DE((far('d1'), 'warm'))]),
 shot(A('b4', pad=-.45), 'log8', (1.03, 1.06), '55% 45%', [st('c', far('b4'))]),
 shot(A('b4', 'किसी', -.25, 2), 'kavp', (1.02, 1.05), '50% 40%', [KA((far('b4'), 'sad'))]),
 # the fourth
 shot(A('b5', pad=-.55), 'tel', (1.02, 1.05), '30% 50%', [st('r', far('b5'))]),
 shot(A('b5', 'ऋतु', -.35), 'ritp', (1, 1.03), '50% 40%', [RI((far('b5'), 'calm'))]),
 shot(A('t1', pad=-.45), 'ritp', (1.04, 1.07), '50% 40%', [RI((far('t1'), 'ask'))]),
 shot(A('k1', pad=-.45), 'kavp', (1, 1.03), '50% 40%', [KA((far('k1'), 'calm'))]),
 shot(A('k1', 'TV', -.35), 'tvb', (1, 1.06), '65% 55%'),
 shot(A('k1', 'TV', -.45, 2), 'tvd', (1.04, 1.08), '38% 35%'),
 shot(A('k2', pad=-.45), 'kavp', (1.02, 1.06), '50% 40%', [KA((far('k2'), 'sad'))]),
 shot(A('k2b', pad=-.40), 'homep', (1, 1.03), '50% 45%', [PI((far('k2b'), 'calm'))]),
 shot(A('k2b', 'Mumma', -.25), 'kavp', (1.05, 1.09), '50% 40%', [KA((far('k2b'), 'sad'))]),
 shot(A('t2', pad=-.90), 'ritp', (1, 1.05), '50% 40%', [RI((far('t2'), 'calm'))]),
 shot(A('t2', 'हमारे', -.25), 'mon8', (1, 1.04), '60% 60%', [st('h', A('t2', 'bill', .0))]),
 # it was here all the time
 shot(A('c1', pad=-1.30), 'mon8', (1.10, 1.20), '66% 78%', [st('h', far('c1'))]),
 shot(A('c1', 'Four', -.25), 'log8', (1, 1.03), '55% 45%', [st('c', far('c1'))]),
 shot(A('c1', 'answer', -.35), 'ritb', (1, 1.04), '50% 40%', [RI((far('c1'), 'worry'))]),
 shot(A('c1b', pad=-.60), 'log8', (1.02, 1.08), '70% 62%', [st('c', far('c1b'), A('c1b', 'help', .0)), st('d', A('c1b', 'help', .0))]),
 # four steps
 shot(A('e1', pad=-.80), 'ritb', (1, 1.04), '50% 40%', [RI((far('e1'), 'calm'))], fade=True),
 shot(A('e2', pad=-.35), 'w8', (1, 1.03), '50% 55%', [st('a', A('e2', 'One', -.05), A('e2', 'Two', -.05)), st('b', A('e2', 'Two', -.05), A('e2', 'Three', -.05)), st('c', A('e2', 'Three', -.05))]),
 shot(A('e2', 'book', -.10), 'mon8', (1.02, 1.06), '40% 40%', [st('b', far('e2'))]),
 shot(A('e2', 'और', -.20, 2), 'w8', (1.04, 1.07), '62% 55%', [st('c', far('e2'), A('e2', 'four', -.05)), st('d', A('e2', 'four', -.05))]),
 shot(A('e2b', pad=-.40), 'nikp', (1, 1.03), '50% 40%', [NI((far('e2b'), 'calm'))]),
 shot(A('e2b', 'Next', -.25), 'ritv', (1, 1.03), '50% 40%', [RI((far('e2b'), 'warm'))]),
 # on the line
 shot(A('t3', pad=-.70), 'ritp', (1, 1.04), '50% 40%', [RI((far('t3'), 'warm'))], fade=True),
 shot(A('t3', 'request', -.25), 'mon8', (1, 1.04), '45% 45%', [st('h', far('t3'), A('t4', pad=-.30)), st('b', A('t4', pad=-.30))]),
 shot(A('t4', 'twelve', -.35), 'ritp', (1.03, 1.06), '50% 40%', [RI((far('t4'), 'warm'), (A('t4', E, -.3), 'smile'))]),
 shot(A('k3', pad=-.50), 'kavp', (1.02, 1.06), '50% 40%', [KA((far('k3'), 'ask'), (A('k3', E, .1), 'warm'))]),
 shot(A('t4b', pad=-.45), 'ritp', (1.02, 1.05), '50% 40%', [RI((far('t4b'), 'warm'), (A('t4b', E, -.2), 'smile'))]),
 # twelve o'clock
 shot(A('h1', pad=-.80), 'clk', (1, 1.05), '55% 40%', fade=True),
 shot(A('t5', pad=-.60), 'ritp', (1, 1.03), '50% 40%', [RI((far('t5'), 'ask'))]),
 shot(A('k4', pad=-.45), 'tvd', (1, 1.03), '40% 40%', [st('n', far('k4'))]),
 shot(A('k4', 'ऋतु', -.15), 'kavp', (1, 1.05), '50% 40%', [KA((far('k4'), 'warm'), (A('k4', 'call', .0), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'Four', -.10), A('g1', 'पूरे', .30)), st('p2', A('g1', 'पूरे', .30))], fade=True),
 # one line beside the phone
 shot(A('h2', pad=-.80), 'tel', (1, 1.05), '55% 50%', [st('c', A('h2', 'card', -.10))], fade=True),
 shot(A('h2', E, .12), 'tel', (1.06, 1.08), '30% 50%', [st('d', far('h2'))]),
 shot(A('n2', pad=-.42), 'nikp', (1, 1.05), '50% 40%', [NI((far('n2'), 'warm'), (A('n2', E, .1), 'smile'))]),
 shot(A('n2', E, 2.0), 'tel', (1.02, 1.08), '62% 55%', [st('c', far('n2'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "When It Stops Working", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Rohit": "Niraj", "Dev": "Dev", "Ritu": "Shivani", "Kavita": "Kavita", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
