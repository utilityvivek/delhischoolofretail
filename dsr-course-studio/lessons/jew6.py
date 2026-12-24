#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 6: "Large Purchases"
# A milk can stands on a jewellery counter, and there is no milk in it: 3 lakh rupees, saved over years by a dairy owner for his daughter's wedding. 25 years ago a jeweller had asked him "Paise hain?", so today he brought all of it along. Dev cannot say no and offers two bills.
# "Dev, yeh help, nahi hai." "Matlab, mera paisa, galat hai?" "Rule, aapke paise par nahi hai. Rule, cash par hai." Two days later he writes the first cheque of his life, with his full name.
# python3 lessons/jew6.py [order]
from lessonkit import *
SLUG = 'large-purchases'
narrator_1 = V('narrator', None, 'narrator')
gopal_1 = V('gopal', 'Gopal ji', 'gopal')
dev_1 = V('dev', 'Dev', 'dev')
harpreet_1 = V('harpreet', 'Harpreet', 'harpreet')
narrator_2 = V('narrator', None, 'narrator2')
gopal_2 = V('gopal', 'Gopal ji', 'gopal2')
harpreet_2 = V('harpreet', 'Harpreet', 'harpreet2')
narrator_3 = V('narrator', None, 'narrator3')
dev_2 = V('dev', 'Dev', 'dev2')
narrator_4 = V('narrator', None, 'narrator4')
gopal_3 = V('gopal', 'Gopal ji', 'gopal3')
lines = [
 narrator_1('a1', 'यह, दूध का can है। पर आज, इसमें, दूध नहीं है।', 'Yeh, doodh ka can hai. Par aaj, ismein, doodh nahi hai.', 0.9),
 narrator_1('a2', 'इसमें, three lakh rupees हैं।', 'Ismein, 3 lakh rupees hain.', 0.9),
 narrator_1('b1', 'गोपाल जी की, dairy है। बेटी की शादी के लिए, उन्होंने, सालों तक, note जोड़े थे।', 'Gopal ji ki, dairy hai. Beti ki shaadi ke liye, unhone, saalon tak, note jode the.', 1.4),
 gopal_1('k1', 'बेटा, यह हार, pack कर दीजिए। पूरे पैसे, साथ लाया हूँ।', 'Beta, yeh haar, pack kar dijiye. Poore paise, saath laaya hoon.', 0.9),
 dev_1('d1', 'Sir, इतना सारा cash?', 'Sir, itna saara cash?', 0.8),
 gopal_1('k2', 'Twenty-five years पहले, एक jeweller ने, मुझसे पूछा था, पैसे हैं? इसलिए आज, सब साथ लाया हूँ।', '25 saal pehle, ek jeweller ne, mujhse poocha tha, paise hain? Isliye aaj, sab saath laaya hoon.', 0.9),
 narrator_1('b2', 'Dev, rule जानता था। पर वह, गोपाल जी को, मना नहीं कर पाया।', 'Dev, rule jaanta tha. Par woh, Gopal ji ko, mana nahi kar paaya.', 1.5),
 dev_1('d2', 'Sir, हम, two bill बना देते हैं। एक आज का, एक कल का।', 'Sir, hum, 2 bill bana dete hain. Ek aaj ka, ek kal ka.', 0.9),
 harpreet_1('h1', 'Dev, यह help, नहीं है।', 'Dev, yeh help, nahi hai.', 1.1),
 harpreet_1('h2', 'हार, एक है। Bill two हो जाएँ, तो भी, rule वही है।', 'Haar, ek hai. Bill 2 ho jaayein, toh bhi, rule wahi hai.', 0.9),
 narrator_2('b3', 'Rule यह है। एक customer से, two lakh या ज़्यादा cash, store ले नहीं सकता। न एक दिन में, न एक purchase के लिए, न एक occasion के लिए।', 'Rule yeh hai. Ek customer se, 2 lakh ya zyada cash, store le nahi sakta. Na ek din mein, na ek purchase ke liye, na ek occasion ke liye.', 1.1),
 narrator_2('b4', 'और अगर ले लिया, तो penalty, उतनी ही हो सकती है, जितना cash लिया।', 'Aur agar le liya, toh penalty, utni hi ho sakti hai, jitna cash liya.', 0.8),
 gopal_2('k3', 'मतलब, मेरा पैसा, ग़लत है?', 'Matlab, mera paisa, galat hai?', 1.7),
 harpreet_2('h3', 'नहीं, sir। आपका पैसा, मेहनत का है। Rule, आपके पैसे पर नहीं है। Rule, cash पर है।', 'Nahi, sir. Aapka paisa, mehnat ka hai. Rule, aapke paise par nahi hai. Rule, cash par hai.', 1.8),
 narrator_3('e1', 'कोई पूछे, क्या मैं, cash में pay कर सकता हूँ? तो यह कहिए।', 'Koi pooche, kya main, cash mein pay kar sakta hoon? Toh yeh kahiye.', 1.4),
 dev_2('d3', 'Sir, two lakh से कम हो, तो हाँ। Two lakh या ज़्यादा, हम cash नहीं ले सकते। आप, bank transfer, card, या account payee cheque से, pay कर सकते हैं।', 'Sir, 2 lakh se kam ho, toh haan. 2 lakh ya zyada, hum cash nahi le sakte. Aap, bank transfer, card, ya account payee cheque se, pay kar sakte hain.', 0.8),
 narrator_3('e2', 'Bill, two lakh से ऊपर है, तो PAN भी चाहिए। PAN नहीं है, तो manager, form में help करेंगे।', 'Bill, 2 lakh se upar hai, toh PAN bhi chahiye. PAN nahi hai, toh manager, form mein help karenge.', 1.0),
 narrator_3('e3', 'Manager को, तुरंत बुलाइए। जब cash, two lakh या ज़्यादा हो। जब PAN न हो। या जब कोई, bill को split करने के लिए कहे।', 'Manager ko, turant bulaiye. Jab cash, 2 lakh ya zyada ho. Jab PAN na ho. Ya jab koi, bill ko split karne ke liye kahe.', 0.9),
 narrator_3('g1', 'आज, एक colleague के साथ, practice कीजिए। Question यही है, क्या मैं, cash में pay कर सकता हूँ?', 'Aaj, ek colleague ke saath, practice kijiye. Question yahi hai, kya main, cash mein pay kar sakta hoon?', 1.2),
 narrator_4('j1', 'Two दिन बाद, गोपाल जी आए। Can के बिना।', '2 din baad, Gopal ji aaye. Can ke bina.', 1.7),
 narrator_4('j2', 'उन्होंने, अपना पहला cheque लिखा। धीरे-धीरे। अपना पूरा नाम।', 'Unhone, apna pehla cheque likha. Dheere-dheere. Apna poora naam.', 1.0),
 gopal_3('k4', 'Cash पर, मेरा नाम नहीं था, बेटा। इस पर, मेरा नाम है।', 'Cash par, mera naam nahi tha, beta. Is par, mera naam hai.', 1.9),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'gopal': 'uCVuFBGRrzqvWHmnQmVG', 'dev': 'ejEbxInt9RlLEamjv6DW', 'harpreet': 'jY0hmAM0C7rB85PzKWFO'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'k1': '[warmly] ', 'd1': '[calm] ', 'k2': '[calm] ', 'b2': '[calm] ', 'd2': '[warmly] ', 'h1': '[calm] ', 'h2': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'k3': '[serious] ', 'h3': '[warmly] ', 'e1': '[confident] ', 'd3': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'g1': '[confident] ', 'j1': '[warmly] ', 'j2': '[warmly] ', 'k4': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Large Purchases", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Gopal ji": "Aman", "Dev": "Dev", "Harpreet": "Harpreet", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
