#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 7: "Serial Numbers, Exchange and Handover"
# One button and one digit. Dev is about to reset Meera's old phone to save her two minutes. In it are 214 voice messages of her husband, who works on a ship; the only copy.
# Then one wrong digit of the IMEI on the bill. At night she counts: "Two hundred fifteen."
# python3 lessons/eis7.py [order]
from lessonkit import *
SLUG = 'serial-exchange-handover'
narrator_1 = V('narrator', None, 'narrator')
dev_1 = V('dev', 'Dev', 'dev')
meera_1 = V('meera', 'Meera', 'meera')
dev_2 = V('dev', 'Dev', 'dev2')
meera_2 = V('meera', 'Meera', 'meera2')
meera_5 = V('meera', 'Meera', 'meera5')
narrator_2 = V('narrator', None, 'narrator2')
narrator_4 = V('narrator', None, 'narrator4')
narrator_3 = V('narrator', None, 'narrator3')
dev_3 = V('dev', 'Dev', 'dev3')
meera_3 = V('meera', 'Meera', 'meera3')
dev_4 = V('dev', 'Dev', 'dev4')
meera_4 = V('meera', 'Meera', 'meera4')
lines = [
 narrator_1('a1', 'Exchange में, इस पुराने phone की price थी, three thousand rupees।', 'Exchange mein, is purane phone ki price thi, 3,000 rupees.', 0.9),
 narrator_1('a2', 'पर जो इसके अंदर था, उसकी, कोई price नहीं थी।', 'Par jo iske andar tha, uski, koi price nahi thi.', 0.8),
 narrator_1('b1', 'मीरा, नया phone लेने आई थीं। और देव, उनका time बचाना चाहता था।', 'Meera, naya phone lene aayi thin. Aur Dev, unka time bachana chahta tha.', 1.3),
 dev_1('d1', "Ma'am, पुराना phone मुझे दीजिए। मैं reset कर देता हूँ। सिर्फ़, two minute लगेंगे।", "Ma'am, purana phone mujhe dijiye. Main reset kar deta hoon. Sirf, 2 minute lagenge.", 0.7),
 meera_1('m1', 'जी, please।', 'Ji, please.', 0.6),
 narrator_1('b2', 'देव की finger, reset के button पर थी। तभी उसने, एक number देखा।', 'Dev ki finger, reset ke button par thi. Tabhi usne, ek number dekha.', 0.9),
 dev_2('d2', "Ma'am, इसमें, two hundred fourteen voice messages हैं।", "Ma'am, ismein, 214 voice messages hain.", 1.0),
 meera_2('m2', 'मेरे husband के हैं। वह, ship पर काम करते हैं।', 'Mere husband ke hain. Woh, ship par kaam karte hain.', 0.9),
 meera_2('m3', 'जहाँ network मिलता है, वहाँ से, एक message भेज देते हैं।', 'Jahan network milta hai, wahan se, ek message bhej dete hain.', 0.6),
 meera_5('m3b', 'रात को, जब घर में सब सो जाते हैं, तब मैं, यह messages सुनती हूँ।', 'Raat ko, jab ghar mein sab so jaate hain, tab main, yeh messages sunti hoon.', 0.6),
 dev_2('d3', "Ma'am, इनका backup है?", "Ma'am, inka backup hai?", 1.0),
 meera_2('m4', 'Backup? वह, क्या होता है?', 'Backup? Woh, kya hota hai?', 0.8),
 narrator_2('c1', 'एक button। और two years की आवाज़, हमेशा के लिए, चली जाती।', 'Ek button. Aur 2 years ki aawaaz, hamesha ke liye, chali jaati.', 2.2),
 narrator_4('c1b', 'देव ने, phone, धीरे से, मीरा को वापस दे दिया।', 'Dev ne, phone, dheere se, Meera ko wapas de diya.', 0.9),
 narrator_3('e1', 'Exchange में, पुराने phone का data, सिर्फ़ customer delete करता है। पहले backup, फिर check, और फिर reset।', 'Exchange mein, purane phone ka data, sirf customer delete karta hai. Pehle backup, phir check, aur phir reset.', 1.9),
 dev_3('d4', "Ma'am, अपने messages, नए phone में, देख लीजिए।", "Ma'am, apne messages, naye phone mein, dekh lijiye.", 0.9),
 meera_3('m5', 'सब हैं। पूरे, two hundred fourteen।', 'Sab hain. Poore, 214.', 1.0),
 dev_3('d5', 'अब, यह button, आप press कीजिए।', 'Ab, yeh button, aap press kijiye.', 0.9),
 narrator_3('e2', 'अब, नया phone। Box की seal, customer के सामने खोलिए। और वहीं, switch on कीजिए।', 'Ab, naya phone. Box ki seal, customer ke saamne kholiye. Aur wahin, switch on kijiye.', 1.2),
 narrator_4('e2b', 'ताकि customer ख़ुद देख ले, कि phone नया है, और ठीक चल रहा है।', 'Taaki customer khud dekh le, ki phone naya hai, aur theek chal raha hai.', 0.6),
 narrator_3('e3', 'Star, hash, zero, six, hash, dial कीजिए। यह, IMEI number है। Phone, box, और bill। Three जगह, same होना चाहिए।', 'Star, hash, zero, six, hash, dial kijiye. Yeh, IMEI number hai. Phone, box, aur bill. 3 jagah, same hona chahiye.', 0.7),
 dev_3('d6', "Ma'am, one minute। Bill में, last digit, ग़लत है।", "Ma'am, 1 minute. Bill mein, last digit, galat hai.", 1.0),
 meera_3('m6', 'सिर्फ़ एक digit से, क्या होता है?', 'Sirf ek digit se, kya hota hai?', 0.7),
 dev_3('d7', "Warranty, इसी number से मिलती है, ma'am। Number ग़लत, तो warranty में problem।", "Warranty, isi number se milti hai, ma'am. Number galat, toh warranty mein problem.", 0.7),
 dev_4('d8', 'मैं, सही number के साथ, नया bill, अभी बना देता हूँ।', 'Main, sahi number ke saath, naya bill, abhi bana deta hoon.', 0.7),
 narrator_3('g1', 'आज, एक पूरा handover, practice कीजिए। Seal, switch on, IMEI match, warranty card, और सही bill।', 'Aaj, ek poora handover, practice kijiye. Seal, switch on, IMEI match, warranty card, aur sahi bill.', 1.6),
 narrator_3('h1', 'उस रात, बहुत दूर, एक ship को, network मिला।', 'Us raat, bahut door, ek ship ko, network mila.', 1.8),
 narrator_3('h2', 'और मीरा के, नए phone पर, एक message आया।', 'Aur Meera ke, naye phone par, ek message aaya.', 1.0),
 meera_4('m7', 'Two hundred fifteen।', '215.', 2.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'dev': 'ejEbxInt9RlLEamjv6DW', 'meera': 'eBGZ6ogyEfEpTLS0qE9E'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'd1': '[warmly] ', 'm1': '[warmly] ', 'b2': '[calm] ', 'd2': '[calm] ', 'm2': '[warmly] ', 'm3': '[warmly] ', 'm3b': '[warmly] ', 'd3': '[calm] ', 'm4': '[calm] ', 'c1': '[calm] ', 'c1b': '[warmly] ', 'e1': '[confident] ', 'd4': '[warmly] ', 'm5': '[warmly] ', 'd5': '[warmly] ', 'e2': '[confident] ', 'e2b': '[confident] ', 'e3': '[confident] ', 'd6': '[calm] ', 'm6': '[calm] ', 'd7': '[warmly] ', 'd8': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'h2': '[warmly] ', 'm7': '[warmly] '}
record(SLUG, lines, VO, TAG)
DE, ME = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('dev', 'meera')]
SHOTS = [
 # 3,000 rupees, and something without a price
 shot({'at': 'a1'}, 'rst', (1, 1.05), '50% 45%', [], [chip(A('a1', 'three', -.05), '₹3,000', A('a2', pad=-.4))]),
 shot(A('a2', pad=-.35), 'meen', (1, 1.05), '50% 40%', [ME((far('a2'), 'sad'))]),
 # two minutes saved
 shot(A('b1', pad=-.75), 'saleX', (1, 1.04), '50% 42%', [DE((far('b1'), 'smile')), ME((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'देव', -.35), 'devc', (1, 1.03), '50% 40%', [DE((far('b1'), 'smile'))]),
 shot(A('d1', 'मैं', -.25), 'saleX', (1.03, 1.05), '45% 42%', [DE((far('d1'), 'smile')), ME((far('d1'), 'warm'))]),
 shot(A('m1', pad=-.35), 'meen', (1, 1.03), '50% 40%', [ME((far('m1'), 'warm'))]),
 shot(A('b2', pad=-.45), 'rst', (1.02, 1.10), '50% 62%', [st('x', A('b2', 'number', -.10))]),
 shot(A('d2', pad=-.50), 'devc', (1.02, 1.04), '50% 40%', [DE((far('d2'), 'calm'))]),
 shot(A('d2', 'two', -.20), 'vml', (1, 1.04), '50% 45%'),
 shot(A('m2', pad=-.45), 'meen', (1, 1.03), '50% 40%', [ME((far('m2'), 'warm'))]),
 shot(A('m2', 'ship', -.25), 'ship', (1, 1.05), '50% 50%', fade=True),
 shot(A('m3', 'एक', -.30), 'meen', (1.02, 1.05), '50% 40%', [ME((far('m3'), 'warm'))]),
 shot(A('m3b', 'तब', -.20), 'vml', (1.04, 1.09), '50% 45%'),
 shot(A('d3', pad=-.60), 'devc', (1.04, 1.06), '50% 40%', [DE((far('d3'), 'calm'))]),
 shot(A('m4', pad=-.45), 'meen', (1.03, 1.06), '50% 40%', [ME((far('m4'), 'ask'))]),
 shot(A('c1', pad=-1.40), 'rst', (1.12, 1.24), '50% 85%', [st('x', far('c1'))]),
 shot(A('c1', 'हमेशा', -.30), 'devc', (1.05, 1.08), '50% 40%', [DE((far('c1'), 'calm'))]),
 shot(A('c1b', pad=-.45), 'saleX', (1, 1.04), '55% 42%', [DE((far('c1b'), 'calm')), ME((far('c1b'), 'calm'), (A('c1b', 'मीरा', .0), 'warm'))]),
 # backup, check, reset
 shot(A('e1', pad=-.80), 'devc', (1, 1.03), '50% 40%', [DE((far('e1'), 'warm'))], fade=True),
 shot(A('e1', 'पहले', -.30), 'two7', (1, 1.03), '50% 50%', [st('n', A('e1', 'check', -.05))]),
 shot(A('d4', pad=-.45), 'saleX', (1, 1.03), '45% 42%', [DE((far('d4'), 'warm')), ME((far('d4'), 'calm'))]),
 shot(A('m5', pad=-.50), 'meen', (1, 1.05), '50% 40%', [ME((far('m5'), 'calm'), (A('m5', 'पूरे', .0), 'warm'))]),
 shot(A('d5', pad=-.45), 'devc', (1, 1.03), '50% 40%', [DE((far('d5'), 'warm'))]),
 shot(A('d5', E, .05), 'two7', (1.02, 1.06), '30% 50%', [st('n', far('d5'), A('d5', E, .55)), st('x', A('d5', E, .55))]),
 # the new phone
 shot(A('e2', 'Box', -.40), 'seal', (1, 1.04), '45% 50%', [st('o', A('e2', 'खोलिए', .05))]),
 shot(A('e2b', pad=-.35), 'saleX', (1.02, 1.05), '55% 42%', [DE((far('e2b'), 'smile')), ME((far('e2b'), 'smile'))]),
 shot(A('e3', pad=-.45), 'dia', (1, 1.05), '50% 40%', [st('i', A('e3', 'IMEI', -.20))]),
 shot(A('e3', 'Phone', -.25), 'im3', (1, 1.04), '50% 50%', [st('a', far('e3'), A('e3', 'box', -.05)), st('b', A('e3', 'box', -.05), A('e3', 'bill', -.05)), st('c', A('e3', 'bill', -.05))]),
 shot(A('d6', pad=-.50), 'devc', (1.02, 1.05), '50% 40%', [DE((far('d6'), 'calm'))]),
 shot(A('d6', 'last', -.25), 'im3', (1.12, 1.18), '86% 55%', [st('c', far('d6'))]),
 shot(A('m6', pad=-.45), 'meen', (1, 1.04), '50% 40%', [ME((far('m6'), 'ask'))]),
 shot(A('d7', pad=-.40), 'devc', (1, 1.03), '50% 40%', [DE((far('d7'), 'warm'))]),
 shot(A('d8', pad=-.45), 'saleX', (1, 1.03), '45% 42%', [DE((far('d8'), 'warm')), ME((far('d8'), 'warm'))]),
 shot(A('d8', 'नया', -.25), 'im3', (1, 1.05), '70% 52%', [st('c', far('d8'), A('d8', 'bill', .10)), st('y', A('d8', 'bill', .10))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'IMEI', -.10), A('g1', 'सही', .30)), st('p2', A('g1', 'सही', .30))], fade=True),
 # that night
 shot(A('h1', pad=-.90), 'ship', (1, 1.06), '45% 48%', fade=True),
 shot(A('h2', pad=-.45), 'mehn', (1, 1.03), '50% 40%', [ME((far('h2'), 'calm'))], fade=True),
 shot(A('h2', 'message', -.35), 'vmn', (1, 1.06), '50% 40%'),
 shot(A('m7', pad=-.75), 'mehn', (1.03, 1.09), '50% 40%', [ME((far('m7'), 'calm'), (A('m7', pad=.1), 'warm'), (A('m7', E, .3), 'smile'))]),
 shot(A('m7', E, 2.6), 'ship', (1.06, 1.12), '45% 48%', fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Serial Numbers, Exchange and Handover", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Dev": "Dev", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
