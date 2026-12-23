#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 2: "Specs into Benefits"
# Rohit says eight specifications without one mistake, everybody says "bahut achha", and the phone is not sold. His mother, who came to see him at work, says it too.
# "Maa, aapko samajh aaya?" "Nahi, beta." "Toh aapne achha kyun kaha?" "Kyunki, aap bol rahe the." Then RAM becomes the burners of her stove.
# python3 lessons/eis2.py [order]
from lessonkit import *
SLUG = 'specs-into-benefits'
narrator_1 = V('narrator', None, 'narrator')
rohit_1 = V('rohit', 'Rohit', 'rohit')
sharmaji_1 = V('sharmaji', 'Sharma ji', 'sharmaji')
maa_1 = V('maa', 'Maa', 'maa')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
narrator_2 = V('narrator', None, 'narrator2')
maa_2 = V('maa', 'Maa', 'maa2')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
narrator_3 = V('narrator', None, 'narrator3')
rohit_4 = V('rohit', 'Rohit', 'rohit4')
sunita_1 = V('sunita', 'Sunita ji', 'sunita')
maa_3 = V('maa', 'Maa', 'maa3')
lines = [
 narrator_1('a1', 'रोहित ने, एक phone की, सारी specifications बताईं। एक भी mistake नहीं की।', 'Rohit ne, ek phone ki, saari specifications batayin. Ek bhi mistake nahi ki.', 0.9),
 narrator_1('a2', 'सबने कहा, बहुत अच्छा।', 'Sabne kaha, bahut achha.', 0.6),
 narrator_1('a3', 'और phone, नहीं बिका।', 'Aur phone, nahi bika.', 0.9),
 narrator_1('b1', 'उस दिन, रोहित की माँ, पहली बार, उसके store में आई थीं। अपने बेटे को, काम करते हुए देखने।', 'Us din, Rohit ki Maa, pehli baar, uske store mein aayi thin. Apne bete ko, kaam karte hue dekhne.', 1.3),
 rohit_1('r1', 'Sir, इसमें eight GB RAM है। Two fifty-six GB storage। Hundred and twenty hertz refresh rate। और five thousand mAh battery!', 'Sir, isme 8 GB RAM hai. 256 GB storage. 120 hertz refresh rate. Aur 5000 mAh battery!', 0.8),
 sharmaji_1('s1', 'अच्छा। बहुत अच्छा। मैं, सोचकर बताऊँगा।', 'Achha. Bahut achha. Main, soch kar bataunga.', 0.8),
 narrator_1('b2', 'शर्मा जी चले गए। पर माँ, बहुत ख़ुश थीं।', 'Sharma ji chale gaye. Par Maa, bahut khush thin.', 0.9),
 maa_1('m1', 'बहुत अच्छा बोला, बेटा!', 'Bahut achha bola, beta!', 0.6),
 rohit_2('r2', 'Thank you, माँ। आपको, समझ आया?', 'Thank you, Maa. Aapko, samajh aaya?', 0.7),
 maa_1('m2', 'नहीं, बेटा।', 'Nahi, beta.', 1.2),
 rohit_2('r3', 'तो आपने, अच्छा क्यों कहा?', 'Toh aapne, achha kyun kaha?', 1.3),
 maa_1('m3', 'क्योंकि, आप बोल रहे थे।', 'Kyunki, aap bol rahe the.', 1.0),
 narrator_2('c1', 'रोहित को, शर्मा जी याद आए। उन्होंने भी, यही कहा था। बहुत अच्छा।', 'Rohit ko, Sharma ji yaad aaye. Unhone bhi, yahi kaha tha. Bahut achha.', 2.2),
 narrator_2('c2', 'Customer, यह नहीं कहते, कि समझ नहीं आया। वह, अच्छा कहते हैं। और चले जाते हैं।', 'Customer, yeh nahi kehte, ki samajh nahi aaya. Woh, achha kehte hain. Aur chale jaate hain.', 0.8),
 maa_2('m4', 'बेटा, यह RAM, क्या होता है?', 'Beta, yeh RAM, kya hota hai?', 1.2),
 rohit_3('r4', 'माँ, RAM मतलब, random access memory।', 'Maa, RAM matlab, random access memory.', 0.7),
 maa_2('m5', 'ऐसे नहीं, बेटा। मुझे, मेरे kitchen से समझाइए।', 'Aise nahi, beta. Mujhe, mere kitchen se samjhaiye.', 0.8),
 rohit_3('r5', 'माँ, आपके stove पर, चार burner हैं। तो चार चीज़ें, एक साथ बन सकती हैं। RAM भी, यही करता है। Phone में, ज़्यादा काम, एक साथ, बिना रुके।', 'Maa, aapke stove par, 4 burner hain. Toh 4 cheezein, ek saath ban sakti hain. RAM bhi, yahi karta hai. Phone mein, zyada kaam, ek saath, bina ruke.', 1.4),
 maa_2('m6', 'तो पहले ही, ऐसे बोलिए ना, बेटा।', 'Toh pehle hi, aise boliye na, beta.', 0.8),
 narrator_3('e1', 'हर specification को, एक simple line में बताइए।', 'Har specification ko, ek simple line mein bataiye.', 1.2),
 narrator_3('e2', 'RAM। कितने काम, एक साथ। Storage। कितनी photos और videos। Refresh rate। Screen, कितनी smooth। Battery। एक charge में, कितनी देर।', 'RAM. Kitne kaam, ek saath. Storage. Kitni photos aur videos. Refresh rate. Screen, kitni smooth. Battery. Ek charge mein, kitni der.', 0.6),
 narrator_3('e3', 'AC में, टन। कितना बड़ा room, cool होगा। Fridge में, litre। कितने लोगों का खाना। Mixer में, watt। कितनी power। और energy stars। Same size में, ज़्यादा stars, मतलब, कम बिजली।', 'AC mein, ton. Kitna bada room, cool hoga. Fridge mein, litre. Kitne logon ka khaana. Mixer mein, watt. Kitni power. Aur energy stars. Same size mein, zyada stars, matlab, kam bijli.', 0.7),
 narrator_3('e4', 'और जिससे customer की life में, कुछ change नहीं होता, उसे skip कीजिए। जैसे, processor का number।', 'Aur jisse customer ki life mein, kuch change nahi hota, use skip kijiye. Jaise, processor ka number.', 0.8),
 rohit_4('r6', "Ma'am, इसमें आप, हज़ारों photos रख सकती हैं। और एक charge में, यह, पूरा दिन चलता है।", "Ma'am, isme aap, hazaaron photos rakh sakti hain. Aur ek charge mein, yeh, poora din chalta hai.", 1.4),
 sunita_1('u1', 'बस? इतना simple?', 'Bas? Itna simple?', 0.8),
 rohit_4('r7', "जी, ma'am। इतना simple।", "Ji, ma'am. Itna simple.", 0.6),
 narrator_3('g1', 'आज, eight specifications लिखिए। और हर एक के लिए, सिर्फ़ एक line का, benefit।', 'Aaj, 8 specifications likhiye. Aur har ek ke liye, sirf ek line ka, benefit.', 1.6),
 narrator_3('h1', 'शाम को, store close हुआ। माँ, अभी भी, वहीं बैठी थीं।', 'Shaam ko, store close hua. Maa, abhi bhi, wahin baithi thin.', 1.7),
 rohit_4('r8', 'माँ, आज, सच में समझ आया?', 'Maa, aaj, sach mein samajh aaya?', 0.9),
 maa_3('m7', 'हाँ, बेटा। आपका RAM, full हो गया है। अब घर चलिए, और खाना खाइए।', 'Haan, beta. Aapka RAM, full ho gaya hai. Ab ghar chaliye, aur khaana khaaiye.', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'sharmaji': 'PboFIQ6kckfADmG3UQYF', 'maa': '0ZjDCKQAZkSKq2ixUh7h', 'sunita': 'JSZ6mrlwqYAjKBo9OVaS'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'a3': '[calm] ', 'b1': '[warmly] ', 'r1': '[confident] ', 's1': '[warmly] ', 'b2': '[warmly] ', 'm1': '[warmly] ', 'r2': '[warmly] ', 'm2': '[calm] ', 'r3': '[calm] ', 'm3': '[warmly] ', 'c1': '[calm] ', 'c2': '[calm] ', 'm4': '[warmly] ', 'r4': '[calm] ', 'm5': '[warmly] ', 'r5': '[warmly] ', 'm6': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'r6': '[warmly] ', 'u1': '[warmly] ', 'r7': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'r8': '[warmly] ', 'm7': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Specs into Benefits", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Sharma ji": "Sanjay", "Maa": "Usha", "Sunita ji": "AB", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
