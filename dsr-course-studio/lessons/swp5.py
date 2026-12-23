#!/usr/bin/env python3
# Selling Without Pressure, lesson 5: "It's Too Expensive"
# Everybody says the same sentence: "yeh bahut expensive hai". A boy has the full amount and says it too, because he wants to know why.
# One customer never tells her reason. Ritu never learns it. Only the viewer does, in the last seconds.
# python3 lessons/swp5.py [order]
from lessonkit import *
SLUG = 'its-too-expensive'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
R1, R2 = V('ritu', 'Ritu', 'ritu'), V('ritu', 'Ritu', 'ritu2')
S1, S2 = V('sneha', 'Sneha', 'sneha'), V('sneha', 'Sneha', 'sneha2')
B1, B2 = V('veer', 'Veer', 'veer'), V('veer', 'Veer', 'veer2')
AR = V('arjun', 'Arjun', 'arjun')
lines = [
 N1('a1', 'इस बच्चे के पास, पूरा amount था।', 'Is bachche ke paas, poora amount tha.', .9),
 N1('a2', 'फिर भी उसने कहा, यह flask बहुत expensive है।', 'Phir bhi usne kaha, yeh flask bahut expensive hai.', .5),
 N1('a3', 'और ऋतु ने, इसका reason, ग़लत समझा।', 'Aur Ritu ne, iska reason, galat samjha.', .6),
 N1('b1', 'ऋतु नहीं चाहती थी, कि किसी customer को, price की वजह से, embarrassment हो।', 'Ritu nahi chahti thi, ki kisi customer ko, price ki wajah se, embarrassment ho.', 1.5),
 N1('b2', 'इसलिए, जब भी कोई customer कहता, यह expensive है, वो तुरंत, कम price वाला option दिखा देती थी।', 'Isliye, jab bhi koi customer kehta, yeh expensive hai, woh turant, kam price wala option dikha deti thi.', .5),
 N1('c1', 'उस दिन सुबह, स्नेहा ने, यह flask देखा।', 'Us din subah, Sneha ne, yeh flask dekha.', 1.3),
 S1('s1', 'Flask तो अच्छा है। पर यह, बहुत expensive है।', 'Flask toh achha hai. Par yeh, bahut expensive hai.', .6),
 R1('r1', 'Ma\'am, यह steel bottle देखिए। इसका price, सिर्फ़ तीन सौ निन्यानवे रुपये है।', 'Ma\'am, yeh steel bottle dekhiye. Iska price, sirf 399 rupaye hai.', .5),
 S1('s2', 'नहीं, thank you.', 'Nahi, thank you.', .7),
 N1('c2', 'ऋतु को लगा, शायद स्नेहा का budget, इससे भी कम है।', 'Ritu ko laga, shayad Sneha ka budget, isse bhi kam hai.', 1.0),
 N2('d1', 'शाम को, counter पर एक गुल्लक दिखी। और उसके साथ, नौ साल का वीर।', 'Shaam ko, counter par ek gullak dikhi. Aur uske saath, 9 saal ka Veer.', 2.0),
 B1('v1', 'Ma\'am, यह flask, मुझे अपनी दीदी के लिए चाहिए। पर यह तो, बहुत expensive है।', 'Ma\'am, yeh flask, mujhe apni Didi ke liye chahiye. Par yeh toh, bahut expensive hai.', .8),
 N2('d2', 'ऋतु ने गुल्लक देखी। और तुरंत, वही steel bottle दिखा दी।', 'Ritu ne gullak dekhi. Aur turant, wahi steel bottle dikha di.', .8),
 B1('v2', 'Ma\'am, पैसे तो पूरे हैं।', 'Ma\'am, paise toh poore hain.', 1.0),
 B1('v3', 'पर यह दोनों, एक जैसे दिखते हैं। फिर यह flask, इतना expensive क्यों है?', 'Par yeh dono, ek jaise dikhte hain. Phir yeh flask, itna expensive kyun hai?', 1.3),
 N2('d3', 'पहली बार, ऋतु ने दोनों products को, customer की नज़र से देखा।', 'Pehli baar, Ritu ne dono products ko, customer ki nazar se dekha.', 2.4),
 R1('r2', 'Beta, इस bottle में, एक wall है। और इस flask में, दो walls हैं। इसलिए इसमें चाय, कई घंटों तक, गरम रहती है।', 'Beta, is bottle mein, ek wall hai. Aur is flask mein, do walls hain. Isliye ismein chai, kai ghanton tak, garam rehti hai.', 1.1),
 B2('v4', 'तो दीदी को, hospital की duty पर, रात को भी, गरम चाय मिलेगी?', 'Toh Didi ko, hospital ki duty par, raat ko bhi, garam chai milegi?', .7),
 R1('r3', 'हाँ, beta.', 'Haan, beta.', .5),
 B2('v5', 'फिर तो यह flask, expensive नहीं है।', 'Phir toh yeh flask, expensive nahi hai.', .9),
 N3('e1', 'वीर ने, अपना reason बता दिया था। पर कई customers, अपना reason नहीं बताते।', 'Veer ne, apna reason bata diya tha. Par kai customers, apna reason nahi bataate.', 1.7),
 N3('e2', 'इसलिए, कोई option दिखाने से पहले, politely पूछिए।', 'Isliye, koi option dikhane se pehle, politely poochhiye.', .5),
 R2('r4', 'Ma\'am, क्या मैं जान सकती हूँ, यह आपको expensive क्यों लग रहा है?', 'Ma\'am, kya main jaan sakti hoon, yeh aapko expensive kyun lag raha hai?', .5),
 N3('e3', 'अगर reason budget है, तो उसी budget में, अच्छा option दिखाइए।', 'Agar reason budget hai, toh usi budget mein, achha option dikhaiye.', 1.0),
 N3('e4', 'अगर reason value है, तो बताइए, कि इस price में, customer को क्या मिलेगा।', 'Agar reason value hai, toh bataiye, ki is price mein, customer ko kya milega.', .7),
 N3('e5', 'और अगर reason comparison है, तो दोनों products को, साथ में compare कीजिए। और जो सच है, वही बताइए।', 'Aur agar reason comparison hai, toh dono products ko, saath mein compare kijiye. Aur jo sach hai, wahi bataiye.', .7),
 N3('g1', 'अगले दिन, अर्जुन store में आए।', 'Agle din, Arjun store mein aaye.', 1.5),
 AR('x1', 'यह तो, बहुत expensive है।', 'Yeh toh, bahut expensive hai.', .6),
 R2('r5', 'Sir, क्या मैं जान सकती हूँ, क्यों?', 'Sir, kya main jaan sakti hoon, kyun?', .5),
 AR('x2', 'Online, ऐसा ही flask, सात सौ निन्यानवे रुपये का है।', 'Online, aisa hi flask, 799 rupaye ka hai.', .5),
 R2('r6', 'जी sir, वहाँ price कम है। पर वो flask, five hundred ml का है। और यह, one litre का। आपके लिए, कौनसा सही रहेगा?', 'Ji sir, wahan price kam hai. Par woh flask, 500 ml ka hai. Aur yeh, 1 litre ka. Aapke liye, kaunsa sahi rahega?', .6),
 N3('g2', 'इस बार, customer को, अपने question का, honest answer मिला।', 'Is baar, customer ko, apne question ka, honest answer mila.', .9),
 N4('h1', 'आज, अपने colleague के साथ, practice कीजिए। Colleague customer बनेंगे, और कहेंगे, यह expensive है। आप पहले reason पूछिए। फिर budget, value, और comparison, तीनों पर, honest answer दीजिए।', 'Aaj, apne colleague ke saath, practice kijiye. Colleague customer banenge, aur kahenge, yeh expensive hai. Aap pehle reason poochhiye. Phir budget, value, aur comparison, teeno par, honest answer dijiye.', 1.5),
 N4('i1', 'और स्नेहा का reason? वो ऋतु को, कभी पता नहीं चला।', 'Aur Sneha ka reason? Woh Ritu ko, kabhi pata nahi chala.', 2.0),
 N4('i2', 'उसी रात, hospital जाने से पहले, स्नेहा को अपने bag में, यही flask मिला।', 'Usi raat, hospital jaane se pehle, Sneha ko apne bag mein, yahi flask mila.', 1.1),
 S2('s3', 'वीर, यह तो, बहुत expensive है।', 'Veer, yeh toh, bahut expensive hai.', 1.1),
 B2('v6', 'दीदी, मेरी cycle ख़रीदते time, आपने price नहीं देखा था।', 'Didi, meri cycle khareedte time, aapne price nahi dekha tha.', 1.0),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "ritu": "u85ZUJcrmMUUrog2JcvZ", "sneha": "xccfcojYYGnqTTxwZEDU", "veer": "bA58y3FqVI6b6gTNh0oT", "arjun": "hC0z6DOwpu8grDLQlXgI"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=Z, b1=W_, b2=C, c1=C, s1=C, r1=W_, s2=C, c2=C, d1=W_, v1=C, d2=C, v2=C, v3=C, d3=Z, r2=W_, v4=C, r3=W_, v5=W_, e1=C, e2=F_, r4=W_, e3=F_, e4=F_, e5=F_, g1=C, x1=C, r5=W_, x2=C, r6=W_, g2=W_, h1=F_, i1=Z, i2=C, s3=W_, v6=W_)
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'veep', (1, 1.05), '50% 45%')]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "It's Too Expensive", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 3.8, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Sneha": "Kanika", "Veer": "Kavya (a boy)", "Arjun": "Yash M", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
