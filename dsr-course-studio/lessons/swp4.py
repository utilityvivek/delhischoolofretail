#!/usr/bin/env python3
# Selling Without Pressure, lesson 4: Upselling Without Pushing
# Rohit thinks that showing the lower-price option insults a customer. So he hides it, with one warm line. That evening somebody in another store says the same line to his mother.
# python3 lessons/swp4.py [order]
from lessonkit import *
SLUG = 'upselling-without-pushing'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
R1, R2 = V('rohit', 'Rohit', 'rohit'), V('rohit', 'Rohit', 'rohit2')
SU, MA, ME = V('sunita', 'Sunita ji', 'sunita'), V('maa', 'Maa', 'maa'), V('meera', 'Meera', 'meera')
lines = [
 N1('a1', 'सुबह, रोहित ने एक customer से, एक line कही।', 'Subah, Rohit ne ek customer se, ek line kahi.', .9),
 N1('a2', 'शाम को वही line, रोहित ने अपने phone पर सुनी।', 'Shaam ko wahi line, Rohit ne apne phone par suni.', .6),
 N1('a3', 'और वो, कोई जवाब नहीं दे पाया।', 'Aur woh, koi jawab nahi de paaya.', .7),
 N1('b1', 'सुबह, सुनीता जी store में आईं। उन्हें एक mixer grinder चाहिए था। और अपने grandson के लिए, यह tiffin box।', 'Subah, Sunita ji store mein aayin. Unhe ek mixer grinder chahiye tha. Aur apne grandson ke liye, yeh tiffin box.', 1.6),
 SU('s1', 'यह mixer तो अच्छा है। क्या इसमें, कोई simple model भी आता है?', 'Yeh mixer toh achha hai. Kya ismein, koi simple model bhi aata hai?', .6),
 N1('b2', 'Simple model, उसी shelf पर था। पर रोहित को लगा, कि कम price वाला option दिखाने से, customer को बुरा लगेगा।', 'Simple model, usi shelf par tha. Par Rohit ko laga, ki kam price wala option dikhane se, customer ko bura lagega.', .7),
 R1('r1', 'Ma\'am, आपके लिए, यही best है।', 'Ma\'am, aapke liye, yahi best hai.', .7),
 N1('b3', 'सुनीता जी ने, price tag देखा। फिर उन्होंने mixer ख़रीद लिया। और वो tiffin box, वापस shelf पर रख दिया।', 'Sunita ji ne, price tag dekha. Phir unhone mixer khareed liya. Aur woh tiffin box, wapas shelf par rakh diya.', 1.1),
 N1('b4', 'रोहित ने सोचा, शायद उन्हें, tiffin box पसंद नहीं आया।', 'Rohit ne socha, shayad unhe, tiffin box pasand nahi aaya.', .9),
 N2('c1', 'शाम को, रोहित की माँ का phone आया। वो दूसरे शहर में, अकेली रहती हैं।', 'Shaam ko, Rohit ki Maa ka phone aaya. Woh doosre shehar mein, akeli rehti hain.', 2.4),
 MA('m1', 'बेटा, मैं mixer ख़रीदने आई हूँ। मुझे तो रोज़, सिर्फ़ एक छोटी कटोरी chutney बनानी होती है।', 'Beta, main mixer khareedne aayi hoon. Mujhe toh roz, sirf ek chhoti katori chutney banani hoti hai.', .8),
 MA('m2', 'पर यह कह रहे हैं। Ma\'am, आपके लिए, यही best है।', 'Par yeh keh rahe hain. Ma\'am, aapke liye, yahi best hai.', .7),
 MA('m3', 'बेटा, क्या मेरे लिए, कोई simple model नहीं आता?', 'Beta, kya mere liye, koi simple model nahi aata?', 1.8),
 N2('c2', 'रोहित को, वो tiffin box याद आया।', 'Rohit ko, woh tiffin box yaad aaya.', 2.6),
 R1('r2', 'आता है, माँ। आप उनसे कहिए, कि दोनों models दिखाइए। फिर आप ख़ुद choose कीजिए।', 'Aata hai, Maa. Aap unse kahiye, ki dono models dikhaiye. Phir aap khud choose kijiye.', 1.5),
 N3('d1', 'उस रात, रोहित ने अपनी diary में, तीन rules लिखे।', 'Us raat, Rohit ne apni diary mein, 3 rules likhe.', 1.8),
 N3('d2', 'पहला rule. Customer को, दोनों options दिखाइए। कम price वाला option, कभी मत छुपाइए।', 'Pehla rule. Customer ko, dono options dikhaiye. Kam price wala option, kabhi mat chhupaiye.', .8),
 N3('d3', 'दूसरा rule. दोनों का difference, simple words में बताइए।', 'Doosra rule. Dono ka difference, simple words mein bataiye.', .8),
 N3('d4', 'तीसरा rule. Customer को, ख़ुद choose करने दीजिए।', 'Teesra rule. Customer ko, khud choose karne dijiye.', .8),
 N3('e1', 'अगले दिन, मीरा mixer देखने आईं। इस बार, रोहित ने दोनों models, उनके सामने रखे।', 'Agle din, Meera mixer dekhne aayin. Is baar, Rohit ne dono models, unke saamne rakhe.', 1.6),
 R2('r3', 'Ma\'am, यह five hundred watt का model है। यह छोटी family, और रोज़ की chutney के लिए सही है।', 'Ma\'am, yeh 500 watt ka model hai. Yeh chhoti family, aur roz ki chutney ke liye sahi hai.', .6),
 R2('r4', 'और यह, seven hundred fifty watt का model है। इसका price ज़्यादा है। यह बड़ी family, और रोज़ के ज़्यादा काम के लिए है।', 'Aur yeh, 750 watt ka model hai. Iska price zyada hai. Yeh badi family, aur roz ke zyada kaam ke liye hai.', .4),
 R2('r5', 'आप अपनी family के हिसाब से, choose कीजिए।', 'Aap apni family ke hisaab se, choose kijiye.', .4),
 ME('v1', 'हमारे घर में, छह लोग हैं। हमारे लिए, seven hundred fifty watt वाला model सही रहेगा।', 'Hamare ghar mein, 6 log hain. Hamare liye, 750 watt wala model sahi rahega.', .8),
 N4('e2', 'इस बार, better model, customer ने ख़ुद choose किया।', 'Is baar, better model, customer ne khud choose kiya.', .8),
 N4('e3', 'और supervisor की approval से, सुनीता जी का mixer भी exchange हुआ। इस बार, वो tiffin box भी, उनके साथ घर गया।', 'Aur supervisor ki approval se, Sunita ji ka mixer bhi exchange hua. Is baar, woh tiffin box bhi, unke saath ghar gaya.', 1.0),
 N4('f1', 'आज, अपने store का एक product चुनिए। फिर अपने colleague को, उसका good option, और better option, तीस seconds में explain कीजिए।', 'Aaj, apne store ka ek product chuniye. Phir apne colleague ko, uska good option, aur better option, 30 seconds mein explain kijiye.', 1.5),
 N4('g1', 'रात को, माँ का phone, फिर से आया।', 'Raat ko, Maa ka phone, phir se aaya.', 1.8),
 MA('m4', 'बेटा, मेरी chutney बन गई। अब बताइए, आप घर कब आ रहे हैं?', 'Beta, meri chutney ban gayi. Ab bataiye, aap ghar kab aa rahe hain?', 2.4),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "rohit": "e7ZLhtmSbbkWc2nP51X6", "sunita": "JSZ6mrlwqYAjKBo9OVaS", "maa": "0ZjDCKQAZkSKq2ixUh7h", "meera": "eBGZ6ogyEfEpTLS0qE9E"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=C, a3=Z, b1=C, s1=W_, b2=C, r1=F_, b3=C, b4=C, c1=C, m1=W_, m2=C, m3=C, c2=Z, r2=C, d1=C, d2=F_, d3=F_, d4=F_, e1=C, r3=W_, r4=W_, r5=W_, v1=W_, e2=W_, e3=W_, f1=F_, g1=W_, m4=W_)
record(SLUG, lines, VO, TAG)
RO = lambda *m, **k: who_('rohit', *m, **k); SJ = lambda *m, **k: who_('sunita', *m, **k); MM = lambda *m, **k: who_('maa', *m, **k); MR = lambda *m, **k: who_('meera', *m, **k)
SHOTS = [
 # one line, heard twice
 shot({'at': 'a1'}, 'saleU', (1, 1.05), '45% 45%', [RO((far('a1'), 'warm')), SJ((far('a1'), 'warm'))]),
 shot(A('a2', pad=-.35), 'phn', (1, 1.05), '50% 45%', [st('talk', A('a2', 'phone', -.05))]),
 shot(A('a3', pad=-.45), 'rohp', (1, 1.05), '50% 42%', [RO((far('a3'), 'worry'), (A('a3', 'जवाब', .0), 'sad'))]),
 # the morning
 shot(A('b1', pad=-.80), 'saleU', (1, 1.04), '50% 45%', [RO((far('b1'), 'smile')), SJ((far('b1'), 'warm'))], [chip(A('b1', pad=-.5), 'Subah')], fade=True),
 shot(A('b1', 'mixer', -.25), 'shelf2', (1, 1.05), '30% 50%'),
 shot(A('b1', 'grandson', -.35), 'tifs', (1, 1.07), '50% 60%', [st('on', far('b1'))]),
 shot(A('s1', pad=-.35), 'sunc', (1, 1.05), '50% 42%', [SJ((far('s1'), 'warm'), (A('s1', 'क्या', .0), 'calm'))]),
 shot(A('b2', pad=-.35), 'shelf2', (1.12, 1.24), '88% 70%'),
 shot(A('b2', 'पर', -.25, n=2), 'saleU', (1.04, 1.08), '35% 42%', [RO((far('b2'), 'calm')), SJ((far('b2'), 'calm'))]),
 shot(A('r1', pad=-.30), 'rohc', (1, 1.05), '50% 42%', [RO((far('r1'), 'warm'))]),
 shot(A('b3', pad=-.55), 'shelf2', (1.16, 1.26), '18% 82%'),
 shot(A('b3', 'फिर', -.25), 'saleU', (1.05, 1.08), '60% 42%', [RO((far('b3'), 'smile')), SJ((far('b3'), 'calm'))]),
 shot(A('b3', 'और', -.25), 'tifs', (1, 1.05), '50% 55%', [thing('put', 1100, -60, [A('b3', 'tiffin', -.15, x=0, y=0, dur=1.0)])]),
 shot(A('b4', pad=-.35), 'rohc', (1.03, 1.08), '50% 42%', [RO((far('b4'), 'calm'))]),
 # the evening
 shot(A('c1', pad=-1.70), 'phn', (1, 1.06), '50% 45%', [st('talk', A('c1', 'phone', .35))], [chip(A('c1', pad=-1.4), 'Usi shaam')], fade=True),
 shot(A('c1', 'वो', -.30), 'rohp', (1, 1.04), '50% 42%', [RO((far('c1'), 'smile'))]),
 shot(A('m1', pad=-.35), 'maas', (1, 1.05), '50% 42%', [MM((far('m1'), 'warm'))], [chip(A('m1', pad=-.1), 'Doosre shehar ka store', A('m1', 'रोज़', .0))]),
 shot(A('m2', pad=-.30), 'maas', (1.06, 1.08), '50% 42%', [MM((far('m2'), 'calm'))]),
 shot(A('m2', 'आपके', -.35), 'rohp', (1.05, 1.12), '50% 42%', [RO((far('m2'), 'calm'), (A('m2', 'यही', .0), 'worry'))]),
 shot(A('m3', pad=-.75), 'maas', (1.08, 1.14), '50% 42%', [MM((far('m3'), 'calm'), (A('m3', 'simple', .0), 'worry'))]),
 shot(A('m3', E, .45), 'rohp', (1.12, 1.16), '50% 42%', [RO((far('m3'), 'sad'))]),
 shot(A('c2', pad=-.45), 'tifs', (1.04, 1.14), '50% 60%', [st('on', far('c2'))]),
 shot(A('r2', pad=-.65), 'rohp', (1.02, 1.07), '50% 42%', [RO((far('r2'), 'calm'), (A('r2', 'फिर', .0), 'warm'))]),
 shot(A('r2', E, .15), 'maas', (1.02, 1.05), '50% 42%', [MM((far('r2'), 'calm'), (A('r2', E, .45), 'warm'))]),
 # three rules in his diary
 shot(A('d1', pad=-.65), 'diary', (1, 1.03), '50% 45%', [thing('pen', 900, 200, [A('d1', 'diary', -.5, x=0, y=0, dur=.8)])], [chip(A('d1', pad=-.4), 'Usi raat', A('d1', E, .2))], fade=True),
 shot(A('d2', pad=-.40), 'diary', (1.03, 1.05), '50% 45%', [st('d1', A('d2', 'दोनों', -.05)), thing('pen', 0, 0, [A('d2', 'दोनों', -.1, x=60, y=20, dur=.5)])]),
 shot(A('d2', 'कम', -.30), 'shelf2', (1.10, 1.18), '85% 65%'),
 shot(A('d3', pad=-.45), 'diary', (1.0, 1.03), '50% 50%', [st('d1', far('d3'), A('d3', 'difference', -.05)), st('d2', A('d3', 'difference', -.05)), thing('pen', 60, 20, [A('d3', pad=-.25, x=0, y=315, dur=.5), A('d3', 'difference', -.1, x=70, y=335, dur=.5)])]),
 shot(A('d4', pad=-.45), 'diary', (1.03, 1.06), '50% 55%', [st('d2', far('d4'), A('d4', 'ख़ुद', -.05)), st('d3', A('d4', 'ख़ुद', -.05)), thing('pen', 70, 335, [A('d4', pad=-.25, x=30, y=630, dur=.5), A('d4', 'ख़ुद', -.05, x=230, y=650, dur=.5), A('d4', E, .1, x=1100, y=640, dur=.8)])]),
 # both models
 shot(A('e1', pad=-.75), 'saleM', (1, 1.04), '50% 45%', [RO((far('e1'), 'smile')), MR((far('e1'), 'warm'))], [chip(A('e1', pad=-.5), 'Agle din')], fade=True),
 shot(A('e1', 'दोनों', -.30), 'bothm', (1, 1.04), '50% 50%'),
 shot(A('r3', pad=-.30), 'saleM', (1.05, 1.08), '40% 42%', [RO((far('r3'), 'warm')), MR((far('r3'), 'calm'))]),
 shot(A('r3', 'छोटी', -.45), 'bothm', (1.08, 1.13), '15% 60%', [st('c5', A('r3', 'छोटी', -.05))]),
 shot(A('r4', pad=-.25), 'bothm', (1.08, 1.13), '85% 60%', [st('c5', far('r4')), st('c7', A('r4', 'seven', -.05))]),
 shot(A('r4', 'बड़ी', -.35), 'rohc', (1, 1.04), '50% 42%', [RO((far('r4'), 'warm'))]),
 shot(A('r5', pad=-.25), 'saleM', (1.02, 1.05), '50% 42%', [RO((far('r5'), 'warm')), MR((far('r5'), 'calm'), (A('r5', 'choose', .0), 'warm'))]),
 shot(A('v1', pad=-.40), 'meec', (1, 1.06), '50% 42%', [MR((far('v1'), 'warm'))]),
 shot(A('e2', pad=-.45), 'saleM', (1.05, 1.09), '50% 42%', [RO((far('e2'), 'smile')), MR((far('e2'), 'smile'))]),
 # the tiffin box goes home
 shot(A('e3', pad=-.55), 'exch', (1, 1.07), '50% 55%', [st('tf', A('e3', 'tiffin', -.05))]),
 shot(A('e3', 'उनके', -.25), 'sunc', (1, 1.05), '50% 42%', [SJ((far('e3'), 'warm'))]),
 # the practice
 shot(A('f1', pad=-.75), 'plan', (1, 1.05), '50% 48%', [st('p1', A('f1', 'product', -.05), A('f1', 'good', -.05)), st('p2', A('f1', 'good', -.05), A('f1', 'better', -.05)), st('p3', A('f1', 'better', -.05), A('f1', 'तीस', -.05)), st('p4', A('f1', 'तीस', -.05))], fade=True),
 # Maa calls again
 shot(A('g1', pad=-1.10), 'phn', (1, 1.05), '50% 45%', [st('talk', A('g1', 'फिर', .1))], fade=True),
 shot(A('g1', E, .05), 'chutc', (1, 1.04), '50% 60%'),
 shot(A('m4', pad=-.25), 'maah', (1, 1.06), '50% 40%', [MM((far('m4'), 'smile'), (A('m4', 'अब', .0), 'warm'))]),
 shot(A('m4', E, .25), 'rohp', (1.03, 1.09), '50% 42%', [RO((far('m4'), 'warm'), (A('m4', E, .8), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Upselling Without Pushing", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 3.6, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Rohit": "Niraj", "Sunita ji": "AB", "Maa": "Usha", "Meera": "Gauri", "ids": VO, "model": "eleven_v4, one take each"}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
