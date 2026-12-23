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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "When It Stops Working", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Rohit": "Niraj", "Dev": "Dev", "Ritu": "Shivani", "Kavita": "Kavita", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
