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
RO, MA, SH, SU = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'maa', 'sharmaji', 'sunita')]
SHOTS = [
 # everything right, nothing sold
 shot({'at': 'a1'}, 'rohe', (1, 1.03), '50% 40%', [RO((far('a1'), 'smile'))]),
 shot(A('a1', 'saari' if False else 'specifications', -.35), 'phn', (1, 1.04), '55% 45%', [st('n1', A('a1', 'specifications', -.05), A('a1', 'बताईं', .0)), st('n2', A('a1', 'बताईं', .0), A('a1', 'एक', .1, 2)), st('n3', A('a1', 'एक', .1, 2), A('a1', 'mistake', .0)), st('n4', A('a1', 'mistake', .0))]),
 shot(A('a2', pad=-.35), 'sharma', (1, 1.03), '50% 40%', [SH((far('a2'), 'warm'))]),
 shot(A('a3', pad=-.45), 'phn', (1.10, 1.18), '22% 60%', [st('n4', far('a3'))]),
 # his mother comes to see him work
 shot(A('b1', pad=-.70), 'saleR', (1, 1.04), '50% 42%', [RO((far('b1'), 'warm')), MA((far('b1'), 'smile'))], fade=True),
 shot(A('b1', 'अपने', -.25), 'maas', (1, 1.04), '50% 40%', [MA((far('b1'), 'warm'))]),
 shot(A('r1', pad=-.40), 'rohe', (1, 1.03), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('r1', 'Two', -.25), 'phn', (1, 1.05), '55% 45%', [st('n2', far('r1'), A('r1', 'Hundred', -.10)), st('n3', A('r1', 'Hundred', -.10), A('r1', 'five', -.10)), st('n4', A('r1', 'five', -.10))]),
 shot(A('s1', pad=-.45), 'sharma', (1, 1.05), '50% 40%', [SH((far('s1'), 'warm'), (A('s1', 'मैं', -.1), 'calm'))]),
 shot(A('b2', pad=-.35), 'rohe', (1.02, 1.05), '50% 40%', [RO((far('b2'), 'worry'))]),
 shot(A('b2', 'पर', -.20), 'maas', (1, 1.03), '50% 40%', [MA((far('b2'), 'warm'))]),
 shot(A('r2', pad=-.30), 'saleR', (1.02, 1.05), '50% 42%', [RO((far('r2'), 'smile')), MA((far('r2'), 'smile'))]),
 shot(A('m2', pad=-.55), 'maas', (1.03, 1.05), '50% 40%', [MA((far('m2'), 'calm'))]),
 shot(A('r3', pad=-.60), 'rohe', (1.03, 1.07), '50% 40%', [RO((far('r3'), 'calm'), (A('r3', 'अच्छा', .0), 'worry'))]),
 shot(A('m3', pad=-.50), 'maas', (1.05, 1.11), '50% 40%', [MA((far('m3'), 'warm'))]),
 # what "achha" means
 shot(A('c1', pad=-1.0), 'rohe', (1.05, 1.09), '50% 40%', [RO((far('c1'), 'worry'))]),
 shot(A('c1', 'शर्मा', -.15), 'sharma', (1, 1.05), '50% 40%', [SH((far('c1'), 'calm'))], tone='flash'),
 shot(A('c2', pad=-.40), 'saleR', (1.05, 1.10), '45% 42%', [RO((far('c2'), 'worry')), MA((far('c2'), 'calm'))]),
 # "yeh RAM, kya hota hai?"
 shot(A('m4', pad=-.55), 'maas', (1, 1.03), '50% 40%', [MA((far('m4'), 'calm'), (A('m4', 'RAM', .0), 'warm'))]),
 shot(A('r4', pad=-.35), 'rohe', (1, 1.03), '50% 40%', [RO((far('r4'), 'calm'))]),
 shot(A('m5', pad=-.40), 'saleR', (1, 1.04), '55% 42%', [RO((far('m5'), 'calm')), MA((far('m5'), 'warm'))]),
 shot(A('r5', pad=-.70), 'stv', (1, 1.03), '40% 55%', [st('k1', A('r5', 'चार', .05, 2), A('r5', 'चार', .40, 2)), st('k2', A('r5', 'चार', .40, 2), A('r5', 'चार', .75, 2)), st('k3', A('r5', 'चार', .75, 2), A('r5', 'चार', 1.10, 2)), st('k4', A('r5', 'चार', 1.10, 2))], fade=True),
 shot(A('r5', 'RAM', -.25), 'rohe', (1, 1.02), '50% 40%', [RO((far('r5'), 'warm'))]),
 shot(A('r5', 'Phone', -.25), 'stv', (1.02, 1.06), '60% 50%', [st('a1', far('r5'), A('r5', 'ज़्यादा', .0)), st('a2', A('r5', 'ज़्यादा', .0), A('r5', 'एक', .0, 2)), st('a3', A('r5', 'एक', .0, 2), A('r5', 'बिना', .0)), st('a4', A('r5', 'बिना', .0))]),
 shot(A('m6', pad=-.40), 'maas', (1, 1.05), '50% 40%', [MA((far('m6'), 'warm'))]),
 # one simple line each
 shot(A('e1', pad=-.60), 'rohe', (1, 1.03), '50% 40%', [RO((far('e1'), 'smile'))], fade=True),
 shot(A('e2', pad=-.35), 'b4', (1, 1.03), '50% 50%', [st('a', A('e2', 'RAM', -.05), A('e2', 'Storage', -.10)), st('b', A('e2', 'Storage', -.10), A('e2', 'Refresh', -.10)), st('c', A('e2', 'Refresh', -.10), A('e2', 'Battery', -.10)), st('d', A('e2', 'Battery', -.10))]),
 shot(A('e3', pad=-.40), 'c4', (1, 1.03), '50% 50%', [st('a', A('e3', 'AC', -.05), A('e3', 'Fridge', -.10)), st('b', A('e3', 'Fridge', -.10), A('e3', 'Mixer', -.10)), st('c', A('e3', 'Mixer', -.10), A('e3', 'energy', -.10)), st('d', A('e3', 'energy', -.10))]),
 shot(A('e4', pad=-.45), 'skp', (1, 1.04), '55% 50%', [st('x', A('e4', 'skip', -.05))]),
 # the next customer
 shot(A('r6', pad=-.75), 'saleU', (1, 1.03), '45% 42%', [RO((far('r6'), 'warm')), SU((far('r6'), 'calm'))], fade=True),
 shot(A('r6', 'हज़ारों', -.45), 'ben', (1, 1.04), '55% 50%', [st('a', A('r6', 'हज़ारों', -.05), A('r6', 'पूरा', -.10)), st('b', A('r6', 'पूरा', -.10))]),
 shot(A('u1', pad=-.40), 'saleU', (1.03, 1.06), '55% 42%', [RO((far('u1'), 'smile')), SU((far('u1'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'eight', .20), A('g1', 'और', .0)), st('p2', A('g1', 'और', .0), A('g1', 'एक', .3, 2)), st('p3', A('g1', 'एक', .3, 2))], fade=True),
 # and in the evening
 shot(A('h1', pad=-.75), 'maas', (1, 1.04), '50% 40%', [MA((far('h1'), 'warm'))], fade=True, tone='dim'),
 shot(A('r8', pad=-.45), 'rohe', (1, 1.03), '50% 40%', [RO((far('r8'), 'warm'))], tone='dim'),
 shot(A('m7', pad=-.50), 'maas', (1.02, 1.05), '50% 40%', [MA((far('m7'), 'warm'))], tone='dim'),
 shot(A('m7', 'अब', -.25), 'saleR', (1, 1.05), '50% 42%', [RO((far('m7'), 'warm'), (A('m7', 'खाना', .0), 'smile')), MA((far('m7'), 'smile'))], tone='dim'),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Specs into Benefits", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Sharma ji": "Sanjay", "Maa": "Usha", "Sunita ji": "AB", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
