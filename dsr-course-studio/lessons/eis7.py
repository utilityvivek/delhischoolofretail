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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Serial Numbers, Exchange and Handover", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Dev": "Dev", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
