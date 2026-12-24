#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 5: "Complete the Look"
# Nine white shirts and one red, one green sock. Rohit describes ever more colours to his old friend Arjun, who sees red and green alike and has worn only white since the whole class laughed; Rohit laughed the most.
# So today he does not describe, he shows: light and dark. At the end both friends wear one red and one green sock.
# python3 lessons/fas5.py [order]
from lessonkit import *
SLUG = 'complete-the-look'
narrator_1 = V('narrator', None, 'narrator')
rohit_1 = V('rohit', 'Rohit', 'rohit')
arjun_1 = V('arjun', 'Arjun', 'arjun')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
arjun_2 = V('arjun', 'Arjun', 'arjun2')
arjun_3 = V('arjun', 'Arjun', 'arjun3')
narrator_2 = V('narrator', None, 'narrator2')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
narrator_3 = V('narrator', None, 'narrator3')
arjun_4 = V('arjun', 'Arjun', 'arjun4')
rohit_4 = V('rohit', 'Rohit', 'rohit4')
narrator_4 = V('narrator', None, 'narrator4')
sneha_1 = V('sneha', 'Sneha', 'sneha')
arjun_5 = V('arjun', 'Arjun', 'arjun5')
rohit_5 = V('rohit', 'Rohit', 'rohit5')
lines = [
 narrator_1('a1', 'अर्जुन के पास, nine shirts हैं। और सारी, white।', 'Arjun ke paas, 9 shirts hain. Aur saari, white.', 0.9),
 narrator_1('a2', 'उसके पुराने friend, रोहित को लगता है, कि अर्जुन boring है। पर reason, कुछ और था।', 'Uske purane friend, Rohit ko lagta hai, ki Arjun boring hai. Par reason, kuch aur tha.', 0.7),
 narrator_1('b1', 'कल, स्नेहा को, hospital में, best nurse का award मिलेगा। और अर्जुन को, अच्छा दिखना है।', 'Kal, Sneha ko, hospital mein, Best Nurse ka award milega. Aur Arjun ko, achha dikhna hai.', 1.3),
 rohit_1('r1', 'अर्जुन, इस बार, white नहीं! Olive jacket, rust sweater, और maroon muffler। Superb लगेगा!', 'Arjun, is baar, white nahi! Olive jacket, rust sweater, aur maroon muffler. Superb lagega!', 0.7),
 arjun_1('j1', 'नहीं, रोहित। बस, एक white shirt, दे दीजिए।', 'Nahi, Rohit. Bas, ek white shirt, de dijiye.', 0.8),
 narrator_1('b2', 'रोहित ने, फिर समझाया। इस बार, और भी ज़्यादा colours के name लेकर।', 'Rohit ne, phir samjhaya. Is baar, aur bhi zyada colours ke name lekar.', 0.9),
 narrator_1('b3', 'तभी, उसने, अर्जुन के socks देखे।', 'Tabhi, usne, Arjun ke socks dekhe.', 1.0),
 rohit_2('r2', 'अर्जुन, आपके socks! एक red है, और एक green।', 'Arjun, aapke socks! Ek red hai, aur ek green.', 0.6),
 arjun_2('j2', 'कौन सा, red है?', 'Kaun sa, red hai?', 1.3),
 arjun_2('j3', 'मुझे, red और green, एक जैसे दिखते हैं। बचपन से।', 'Mujhe, red aur green, ek jaise dikhte hain. Bachpan se.', 2.0),
 arjun_3('j4', 'College में भी, यही हुआ था। पूरी class, हँसी थी। तब से, मैं, सिर्फ़ white पहनता हूँ।', 'College mein bhi, yahi hua tha. Poori class, hansi thi. Tab se, main, sirf white pehenta hoon.', 0.8),
 narrator_2('c1', 'रोहित को, वह दिन याद था। उस दिन, सबसे ज़्यादा, वही हँसा था। पर उसने, कभी नहीं पूछा, कि सिर्फ़ white, क्यों।', 'Rohit ko, woh din yaad tha. Us din, sabse zyada, wahi hansa tha. Par usne, kabhi nahi poocha, ki sirf white, kyun.', 2.0),
 rohit_3('r3', 'अर्जुन, आज मैं, बताऊँगा नहीं। दिखाऊँगा।', 'Arjun, aaj main, bataunga nahi. Dikhaunga.', 1.8),
 narrator_3('e1', 'Complete look का मतलब, बहुत सारी चीज़ें नहीं। सिर्फ़ एक piece, जो outfit को पूरा कर दे।', 'Complete look ka matlab, bahut saari cheezein nahi. Sirf ek piece, jo outfit ko poora kar de.', 1.2),
 narrator_3('e2', 'Three चीज़ें, match कीजिए। Colour। Light shirt के साथ, dark jacket।', '3 cheezein, match kijiye. Colour. Light shirt ke saath, dark jacket.', 0.8),
 narrator_3('e2b', 'Occasion। Award function है, तो jacket। Hoodie नहीं। और season। December की शाम है, तो कुछ warm।', 'Occasion. Award function hai, toh jacket. Hoodie nahi. Aur season. December ki shaam hai, toh kuch warm.', 0.5),
 narrator_3('e3', 'फिर, describe मत कीजिए। दिखाइए। Shirt के ऊपर, jacket रखिए। और customer को, mirror के सामने लाइए।', 'Phir, describe mat kijiye. Dikhaiye. Shirt ke upar, jacket rakhiye. Aur customer ko, mirror ke saamne laaiye.', 0.9),
 arjun_4('j5', 'Light के साथ, dark। यह तो, मुझे भी, दिखता है।', 'Light ke saath, dark. Yeh toh, mujhe bhi, dikhta hai.', 1.1),
 rohit_4('r4', 'बस, यही एक piece, चाहिए था।', 'Bas, yahi ek piece, chahiye tha.', 0.7),
 narrator_3('g1', 'आज के stock से, three looks बनाइए। Office, wedding, और travel। और एक colleague को, बिना कुछ कहे, दिखाइए।', 'Aaj ke stock se, 3 looks banaiye. Office, wedding, aur travel. Aur ek colleague ko, bina kuch kahe, dikhaiye.', 1.5),
 narrator_4('h1', 'अगले दिन, award के बाद।', 'Agle din, award ke baad.', 1.6),
 sneha_1('s1', 'अर्जुन, यह jacket, बहुत अच्छी है। पर यह socks?', 'Arjun, yeh jacket, bahut achhi hai. Par yeh socks?', 0.8),
 arjun_5('j6', 'यह, मैंने, जानकर पहने हैं।', 'Yeh, maine, jaankar pehne hain.', 0.8),
 sneha_1('s2', 'और रोहित, आपने भी?', 'Aur Rohit, aapne bhi?', 1.1),
 rohit_5('r5', 'यह, complete look है।', 'Yeh, complete look hai.', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'arjun': 'hC0z6DOwpu8grDLQlXgI', 'sneha': 'xccfcojYYGnqTTxwZEDU'}
TAG = {'a1': '[warmly] ', 'a2': '[warmly] ', 'b1': '[warmly] ', 'r1': '[confident] ', 'j1': '[calm] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'r2': '[warmly] ', 'j2': '[calm] ', 'j3': '[calm] ', 'j4': '[calm] ', 'c1': '[calm] ', 'r3': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e2b': '[confident] ', 'e3': '[confident] ', 'j5': '[warmly] ', 'r4': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 's1': '[warmly] ', 'j6': '[warmly] ', 's2': '[warmly] ', 'r5': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Complete the Look", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Arjun": "Yash M", "Sneha": "Kanika", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
