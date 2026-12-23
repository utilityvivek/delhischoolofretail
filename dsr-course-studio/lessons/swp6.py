#!/usr/bin/env python3
# Selling Without Pressure, lesson 6: "Helping Customers Who Are Comparing"
# All his childhood Nikhil was compared with "Sharma ji ka beta". So a lower online price hurts him like a school report, and he talks badly about other stores.
# The customer's daughter works in the store opposite. She had sent her mother to him, for a true reason he never mentions.
# python3 lessons/swp6.py [order]
from lessonkit import *
SLUG = 'customers-who-compare'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2 = V('nikhil', 'Nikhil', 'nikhil'), V('nikhil', 'Nikhil', 'nikhil2')
S1 = V('sunita', 'Sunita ji', 'sunita')
X1 = V('sharmaji', 'Sharma ji', 'sharmaji')
Y1, Y2 = V('sbeta', 'Customer', 'sbeta'), V('sbeta', 'Customer', 'sbeta2')
lines = [
 N1('a1', 'बचपन से, निखिल को, एक ही person से compare किया गया।', 'Bachpan se, Nikhil ko, ek hi person se compare kiya gaya.', .9),
 N1('a2', 'शर्मा जी के बेटे से।', 'Sharma ji ke bete se.', .75),
 N1('a3', 'Exam हो, या cricket match, घर पर, एक ही बात होती थी। शर्मा जी का बेटा, फिर से first आया है।', 'Exam ho, ya cricket match, ghar par, ek hi baat hoti thi. Sharma ji ka beta, phir se first aaya hai.', .7),
 N1('b1', 'आज निखिल, electronics store में काम करता है। पर जब भी कोई customer कहता है, online price कम है, निखिल को, वही feeling आती है।', 'Aaj Nikhil, electronics store mein kaam karta hai. Par jab bhi koi customer kehta hai, online price kam hai, Nikhil ko, wahi feeling aati hai.', 1.5),
 N1('b2', 'जैसे किसी ने, फिर से कह दिया हो, कि वो कम है।', 'Jaise kisi ne, phir se keh diya ho, ki woh kam hai.', .45),
 N1('b3', 'फिर वो, अपने store को defend करने के लिए, दूसरे stores को, ग़लत बताने लगता है।', 'Phir woh, apne store ko defend karne ke liye, doosre stores ko, galat bataane lagta hai.', .7),
 N1('c1', 'उस दिन, सुनीता जी को, यह speaker पसंद आया।', 'Us din, Sunita ji ko, yeh speaker pasand aaya.', 1.4),
 S1('s1', 'Beta, यही speaker, online, पाँच सौ रुपये कम में मिल रहा है।', 'Beta, yahi speaker, online, 500 rupaye kam mein mil raha hai.', .6),
 K1('k1', 'Ma\'am, online पर, अक्सर duplicate product मिलता है।', 'Ma\'am, online par, aksar duplicate product milta hai.', .5),
 S1('s2', 'सामने वाले store में भी, price कम है।', 'Saamne wale store mein bhi, price kam hai.', .6),
 K1('k2', 'Ma\'am, वहाँ के staff को, products की knowledge ही नहीं है।', 'Ma\'am, wahan ke staff ko, products ki knowledge hi nahi hai.', .45),
 S1('s3', 'मेरी बेटी, उसी store में काम करती है।', 'Meri beti, usi store mein kaam karti hai.', 1.4),
 S1('s4', 'और उसी ने मुझे, यहाँ भेजा है।', 'Aur usi ne mujhe, yahan bheja hai.', 2.9),
 K1('k3', 'उन्होंने, आपको यहाँ क्यों भेजा?', 'Unhone, aapko yahan kyun bheja?', 1.9),
 S1('s5', 'उसने कहा, हमारे पास, demo speaker नहीं है। आप वहाँ, sound सुनकर, decide कीजिए।', 'Usne kaha, hamare paas, demo speaker nahi hai. Aap wahan, sound sunkar, decide kijiye.', .6),
 N2('d1', 'जो reason, निखिल को बताना चाहिए था, वो reason, दूसरे store ने बता दिया।', 'Jo reason, Nikhil ko bataana chahiye tha, woh reason, doosre store ne bata diya.', 1.3),
 K1('k4', 'Sorry, ma\'am. मुझे, ऐसा नहीं कहना चाहिए था।', 'Sorry, ma\'am. Mujhe, aisa nahi kehna chahiye tha.', 1.1),
 N3('e1', 'याद रखिए। Customer, price को compare करता है। आपको नहीं।', 'Yaad rakhiye. Customer, price ko compare karta hai. Aapko nahi.', 4.6),
 N3('e2', 'इसलिए, दूसरे store को, ग़लत मत बताइए। अगर वहाँ price कम है, तो सच बोलिए।', 'Isliye, doosre store ko, galat mat bataiye. Agar wahan price kam hai, toh sach boliye.', .8),
 N3('e3', 'फिर बताइए, कि customer को यहाँ, ऐसा क्या मिलेगा, जो वहाँ नहीं मिलेगा।', 'Phir bataiye, ki customer ko yahan, aisa kya milega, jo wahan nahi milega.', .7),
 N3('f1', 'निखिल ने, अपने store से ख़रीदने के, तीन true reasons लिखे।', 'Nikhil ne, apne store se khareedne ke, 3 true reasons likhe.', 1.3),
 N3('f2', 'पहला, customer यहाँ, product को try कर सकते हैं।', 'Pehla, customer yahan, product ko try kar sakte hain.', .7),
 N3('f3', 'दूसरा, product को, आज ही घर ले जा सकते हैं।', 'Doosra, product ko, aaj hi ghar le jaa sakte hain.', .8),
 N3('f4', 'और तीसरा reason, निखिल ने, अपने regular customer से पूछा।', 'Aur teesra reason, Nikhil ne, apne regular customer se poocha.', .9),
 K2('k5', 'शर्मा जी, आप हमेशा, यहाँ क्यों आते हैं?', 'Sharma ji, aap hamesha, yahan kyun aate hain?', .6),
 X1('x1', 'Beta, online price, कम हो सकता है। पर यहाँ, कोई मेरी बात सुनता है।', 'Beta, online price, kam ho sakta hai. Par yahan, koi meri baat sunta hai.', .8),
 N4('g1', 'अगले हफ़्ते, store में, एक नए customer आए।', 'Agle hafte, store mein, ek naye customer aaye.', 2.2),
 Y1('y1', 'यही speaker, online, पाँच सौ रुपये कम में मिल रहा है।', 'Yahi speaker, online, 500 rupaye kam mein mil raha hai.', .6),
 K2('k6', 'आप सही कह रहे हैं, sir. Online price कम है। पर यहाँ आप, sound सुनकर देखिए। Speaker, आज ही घर ले जाइए। और कोई problem हो, तो मैं, आपकी help करूँगा।', 'Aap sahi keh rahe hain, sir. Online price kam hai. Par yahan aap, sound sunkar dekhiye. Speaker, aaj hi ghar le jaiye. Aur koi problem ho, toh main, aapki help karunga.', .6),
 K2('k7', 'आप compare कीजिए। जो option सही लगे, वही choose कीजिए।', 'Aap compare kijiye. Jo option sahi lage, wahi choose kijiye.', .7),
 N4('h1', 'आज, अपने store से ख़रीदने के, तीन true reasons लिखिए। फिर, अपने supervisor से पूछिए, क्या यह तीनों reasons, हमारे store में, सच हैं?', 'Aaj, apne store se khareedne ke, 3 true reasons likhiye. Phir, apne supervisor se poochhiye, kya yeh teeno reasons, hamare store mein, sach hain?', 1.9),
 Y2('y2', 'तो आप हैं, निखिल।', 'Toh aap hain, Nikhil.', 2.1),
 K2('k8', 'जी sir. आप, मुझे जानते हैं?', 'Ji sir. Aap, mujhe jaante hain?', .6),
 Y2('y3', 'मैं, शर्मा जी का बेटा हूँ।', 'Main, Sharma ji ka beta hoon.', .8),
 Y2('y4', 'पापा मुझे, रोज़, आपसे compare करते हैं।', 'Papa mujhe, roz, aapse compare karte hain.', 1.9),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "nikhil": "sd5bV3QomAJtiGe812sZ", "sunita": "JSZ6mrlwqYAjKBo9OVaS", "sharmaji": "PboFIQ6kckfADmG3UQYF", "sbeta": "H9oourY5nVeVuzarh4D5"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=C, b1=C, b2=Z, b3=C, c1=W_, s1=C, k1=F_, s2=C, k2=F_, s3=C, s4=C, k3=C, s5=W_, d1=Z, k4=Z, e1=F_, e2=F_, e3=F_, f1=W_, f2=F_, f3=F_, f4=C, k5=W_, x1=W_, g1=C, y1=C, k6=W_, k7=W_, h1=F_, y2=W_, k8=C, y3=C, y4=W_)
record(SLUG, lines, VO, TAG)
SHOTS = []
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Helping Customers Who Are Comparing", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Sunita ji": "AB", "Sharma ji": "Sanjay", "Customer": "Neeraj", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
