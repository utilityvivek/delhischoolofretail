#!/usr/bin/env python3
# Selling Without Pressure, lesson 3: Add-ons and Cross-selling That Help
# Nikhil pushed three add-ons in the morning and lost a customer. So in the evening he stays silent about the one that mattered, and a mother cannot record her daughter's first dance.
# python3 lessons/swp3.py [order]
from lessonkit import *
SLUG = 'add-ons-that-help'
N1, N2, N3, N4 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3', '4')]
K1, K2 = V('nikhil', 'Nikhil', 'nikhil'), V('nikhil', 'Nikhil', 'nikhil2')
KV, AR, SN, PH = V('kavita', 'Kavita', 'kavita'), V('arjun', 'Arjun', 'arjun'), V('sneha', 'Sneha', 'sneha'), V('pihu', 'Pihu', 'pihu')
lines = [
 N1('a1', 'कविता ने यह camera, सिर्फ़ एक dance के लिए ख़रीदा था।', 'Kavita ne yeh camera, sirf ek dance ke liye khareeda tha.', .9),
 N1('a2', 'उनकी बेटी का, पहला stage performance।', 'Unki beti ka, pehla stage performance.', .6),
 N1('a3', 'पर उस दिन, इस camera में, एक भी photo save नहीं हुई।', 'Par us din, is camera mein, ek bhi photo save nahi hui.', .7),
 N1('b1', 'Performance से एक दिन पहले, कविता store में आईं।', 'Performance se ek din pehle, Kavita store mein aayin.', 1.6),
 KV('k1', 'कल मेरी बेटी, पहली बार stage पर dance करेगी। मुझे, एक अच्छा camera चाहिए।', 'Kal meri beti, pehli baar stage par dance karegi. Mujhe, ek achha camera chahiye.', .6),
 K1('n1', 'Ma\'am, यह camera देखिए। इसका video, बहुत clear होता है।', 'Ma\'am, yeh camera dekhiye. Iska video, bahut clear hota hai.', .6),
 N1('b2', 'कविता को camera पसंद आया। Billing के time, निखिल एक second के लिए रुका। फिर उसने, smile करके thank you कहा।', 'Kavita ko camera pasand aaya. Billing ke time, Nikhil ek second ke liye ruka. Phir usne, smile karke thank you kaha.', .7),
 N2('c1', 'अगले दिन, पीहू stage पर आई। कविता ने, record button press किया।', 'Agle din, Pihu stage par aayi. Kavita ne, record button press kiya.', 2.2),
 N2('c2', 'Screen पर लिखा था। No memory card.', 'Screen par likha tha. No memory card.', .9),
 N2('c3', 'पीहू dance कर रही थी। और कविता, कभी camera check कर रही थीं, कभी bag में अपना phone ढूँढ रही थीं।', 'Pihu dance kar rahi thi. Aur Kavita, kabhi camera check kar rahi thin, kabhi bag mein apna phone dhoondh rahi thin.', 1.0),
 N2('c4', 'जब उन्होंने stage की तरफ़ देखा, performance ख़त्म हो चुका था।', 'Jab unhone stage ki taraf dekha, performance khatm ho chuka tha.', 1.2),
 N2('d1', 'अगले दिन कविता store में आईं। उन्होंने, सिर्फ़ एक question पूछा।', 'Agle din Kavita store mein aayin. Unhone, sirf ek question poocha.', 2.6),
 KV('k2', 'क्या आपको पता था, कि इस camera के साथ, memory card नहीं आता?', 'Kya aapko pata tha, ki is camera ke saath, memory card nahi aata?', .8),
 K1('n2', 'जी, ma\'am। मुझे पता था।', 'Ji, ma\'am. Mujhe pata tha.', 1.5),
 N3('e1', 'निखिल ने यह बात, कविता को क्यों नहीं बताई? क्योंकि उस दिन, सुबह store में, अर्जुन आए थे।', 'Nikhil ne yeh baat, Kavita ko kyun nahi batayi? Kyunki us din, subah store mein, Arjun aaye the.', 2.0),
 K1('n3', 'सर, camera के साथ, यह bag भी ले लीजिए। यह tripod भी। और यह cleaning kit भी।', 'Sir, camera ke saath, yeh bag bhi le lijiye. Yeh tripod bhi. Aur yeh cleaning kit bhi.', .7),
 AR('r1', 'नहीं। मुझे, सिर्फ़ camera चाहिए।', 'Nahi. Mujhe, sirf camera chahiye.', .5),
 K1('n4', 'सर, एक बार, यह bag देख लीजिए।', 'Sir, ek baar, yeh bag dekh lijiye.', .5),
 N3('e2', 'अर्जुन, camera ख़रीदे बिना चले गए।', 'Arjun, camera khareede bina chale gaye.', 1.1),
 N3('e3', 'निखिल ने decide किया, कि अब वो किसी customer को, कोई add-on suggest नहीं करेगा।', 'Nikhil ne decide kiya, ki ab woh kisi customer ko, koi add-on suggest nahi karega.', .8),
 N3('e4', 'सुबह उसने, ज़रूरत से ज़्यादा कहा। और शाम को, ज़रूरी बात भी नहीं कही।', 'Subah usne, zaroorat se zyada kaha. Aur shaam ko, zaroori baat bhi nahi kahi.', 1.0),
 K1('n5', 'I am sorry, ma\'am। मुझे, आपको बताना चाहिए था।', 'I am sorry, ma\'am. Mujhe, aapko batana chahiye tha.', 1.4),
 N4('f1', 'Add-on suggest करने से पहले, ख़ुद से एक question पूछिए। क्या यह add-on, पहले product को बेहतर बनाता है?', 'Add-on suggest karne se pehle, khud se ek question poochiye. Kya yeh add-on, pehle product ko behtar banata hai?', 1.8),
 N4('f2', 'Memory card के बिना, यह camera photo save नहीं करता। इसलिए memory card, सही add-on है।', 'Memory card ke bina, yeh camera photo save nahi karta. Isliye memory card, sahi add-on hai.', .8),
 N4('f3', 'फिर सिर्फ़ एक add-on offer कीजिए, और उसका reason बताइए।', 'Phir sirf ek add-on offer kijiye, aur uska reason bataiye.', .9),
 N4('f4', 'और सिर्फ़, एक बार offer कीजिए। Customer मना करें, तो smile कीजिए, और billing complete कीजिए।', 'Aur sirf, ek baar offer kijiye. Customer mana karein, toh smile kijiye, aur billing complete kijiye.', .8),
 N4('g1', 'कुछ दिन बाद, स्नेहा ने एक torch पसंद की।', 'Kuch din baad, Sneha ne ek torch pasand ki.', 1.6),
 K2('n6', 'Ma\'am, इस torch के साथ, batteries नहीं आतीं। क्या मैं, एक pack bill में add कर दूँ?', 'Ma\'am, is torch ke saath, batteries nahi aatin. Kya main, ek pack bill mein add kar doon?', .6),
 SN('s1', 'नहीं, thank you। Batteries, मेरे घर पर हैं।', 'Nahi, thank you. Batteries, mere ghar par hain.', .5),
 K2('n7', 'ज़रूर, ma\'am।', 'Zaroor, ma\'am.', .5),
 N4('g2', 'निखिल ने, दोबारा नहीं पूछा। और स्नेहा, smile करके गईं।', 'Nikhil ne, dobara nahi poocha. Aur Sneha, smile karke gayin.', .6),
 N4('h1', 'अपने store के, पाँच best sellers की list बनाइए। हर product के साथ, सिर्फ़ एक add-on लिखिए, जो उस product को बेहतर बनाए।', 'Apne store ke, 5 best sellers ki list banaiye. Har product ke saath, sirf ek add-on likhiye, jo us product ko behtar banaye.', 1.4),
 N4('i1', 'और कविता के घर पर, पीहू ने, फिर से dance किया।', 'Aur Kavita ke ghar par, Pihu ne, phir se dance kiya.', 1.8),
 KV('k3', 'इस बार, record हो रहा है।', 'Is baar, record ho raha hai.', 1.0),
 PH('p1', 'मम्मा, आज camera मत देखिए। मुझे देखिए।', 'Mumma, aaj camera mat dekhiye. Mujhe dekhiye.', 1.1),
]
VO = {"narrator": "FmBhnvP58BK0vz65OOj7", "nikhil": "sd5bV3QomAJtiGe812sZ", "kavita": "EPxOXSi3HI8SSCmHimu3", "arjun": "hC0z6DOwpu8grDLQlXgI", "sneha": "xccfcojYYGnqTTxwZEDU", "pihu": "nUX4UWK0Tf1qh5zvFZWR"}
C, W_, F_, Z = '[calm] ', '[warmly] ', '[confident] ', '[serious] '
TAG = dict(a1=C, a2=W_, a3=Z, b1=C, k1=W_, n1=W_, b2=C, c1=C, c2=Z, c3=C, c4=Z, d1=C, k2=C, n2=Z, e1=C, n3=F_, r1=C, n4=W_, e2=Z, e3=C, e4=Z, n5=Z, f1=F_, f2=F_, f3=F_, f4=F_, g1=C, n6=W_, s1=W_, n7=W_, g2=W_, h1=F_, i1=W_, k3=W_, p1=W_)
record(SLUG, lines, VO, TAG)
NI = lambda *m, **k: who_('nikhilstaff', *m, **k); KA = lambda *m, **k: who_('kavita', *m, **k); AJ = lambda *m, **k: who_('arjun', *m, **k); SH = lambda *m, **k: who_('sneha', *m, **k); PI = lambda *m, **k: who_('pihu', *m, **k)
SHOTS = [
 # a camera without a photo
 shot({'at': 'a1'}, 'camh', (1, 1.05), '30% 55%'),
 shot(A('a2', pad=-.35), 'stagec', (1, 1.04), '50% 40%', [PI((far('a2'), 'smile'))]),
 shot(A('a3', pad=-.45), 'camh', (1.10, 1.17), '78% 45%'),
 # the day before
 shot(A('b1', pad=-.80), 'saleK', (1, 1.04), '50% 45%', [NI((far('b1'), 'warm')), KA((far('b1'), 'warm'))], [chip(A('b1', pad=-.5), 'Ek din pehle')], fade=True),
 shot(A('k1', pad=-.30), 'kavs', (1, 1.05), '50% 42%', [KA((far('k1'), 'warm'), (A('k1', 'dance', .2), 'smile'))]),
 shot(A('k1', 'मुझे', -.25), 'saleK', (1.05, 1.08), '60% 42%', [NI((far('k1'), 'warm')), KA((far('k1'), 'warm'))]),
 shot(A('n1', pad=-.30), 'nik', (1, 1.04), '50% 42%', [NI((far('n1'), 'warm'))]),
 shot(A('b2', pad=-.40), 'saleK', (1.02, 1.05), '55% 42%', [NI((far('b2'), 'smile')), KA((far('b2'), 'smile'))]),
 shot(A('b2', 'Billing', -.20), 'rackm', (1, 1.08), '50% 55%'),
 shot(A('b2', 'फिर', -.25), 'saleK', (1.06, 1.10), '35% 42%', [NI((far('b2'), 'worry'), (A('b2', 'smile', -.1), 'smile')), KA((far('b2'), 'smile'))]),
 # the stage
 shot(A('c1', pad=-1.75), 'stagew', (1, 1.05), '50% 55%', [PI((far('c1'), 'smile'), seqs=[G('d', 'c1', None, -.9, A('c1', 'आई', .35), .9), G('d', 'c1', 'आई', 1.4, None, .9)])], [chip(A('c1', pad=-1.4), 'Agle din')], fade=True),
 shot(A('c1', 'कविता', -.25), 'camb', (1, 1.04), '50% 45%', [st('rec', A('c1', 'button', -.05))]),
 shot(A('c2', pad=-.45), 'camb', (1.06, 1.14), '50% 48%', [st('no', A('c2', pad=-.35))]),
 shot(A('c3', pad=-.60), 'stagec', (1, 1.03), '50% 40%', [PI((far('c3'), 'smile'), seqs=[G('d', 'c3', None, -.4, A('c3', None, 1.0), .8)])]),
 shot(A('c3', 'कविता', -.35), 'kava', (1, 1.04), '50% 42%', [KA((far('c3'), 'worry'))]),
 shot(A('c3', 'check', -.40), 'camb', (1.12, 1.16), '50% 48%', [st('no', far('c3'))]),
 shot(A('c3', 'bag', -.45), 'kava', (1.05, 1.10), '48% 42%', [KA((far('c3'), 'worry'))]),
 shot(A('c4', pad=-.60), 'stagew', (1.10, 1.14), '50% 60%', [PI((far('c4'), 'warm'), seqs=[G('d', 'c4', None, -.5, A('c4', None, .3), .8), G('n', 'c4', 'stage', .0, None, .8)])]),
 shot(A('c4', 'performance', -.20), 'kava', (1.06, 1.15), '50% 42%', [KA((far('c4'), 'worry'), (A('c4', 'ख़त्म', .1), 'sad'))]),
 # one question
 shot(A('d1', pad=-.75), 'saleK', (1, 1.03), '50% 45%', [NI((far('d1'), 'warm'), (A('d1', 'आईं', .1), 'calm')), KA((far('d1'), 'calm'))], fade=True),
 shot(A('k2', pad=-.45), 'kavs', (1.03, 1.09), '50% 42%', [KA((far('k2'), 'calm'), (A('k2', 'memory', .0), 'sad'))]),
 shot(A('n2', pad=-1.10), 'niks', (1.03, 1.12), '50% 42%', [NI((far('n2'), 'worry'), (A('n2', 'मुझे', .0), 'sad'))]),
 # why he said nothing
 shot(A('e1', pad=-.75), 'rackm', (1.04, 1.10), '50% 55%', fade=True),
 shot(A('e1', 'क्योंकि', -.25), 'saleA', (1, 1.04), '50% 45%', [NI((far('e1'), 'warm')), AJ((far('e1'), 'warm'))], [chip(A('e1', 'सुबह', -.1), 'Usi din, subah')]),
 shot(A('n3', pad=-.35), 'saleA', (1.05, 1.10), '45% 48%', [st('b1', A('n3', 'bag', -.1), A('n3', 'tripod', -.1)), st('b2', A('n3', 'tripod', -.1), A('n3', 'cleaning', -.1)), st('b3', A('n3', 'cleaning', -.1)), NI((far('n3'), 'smile')), AJ((far('n3'), 'warm'), (A('n3', 'tripod', .1), 'calm'), (A('n3', 'cleaning', .1), 'worry'))]),
 shot(A('r1', pad=-.25), 'arjc', (1, 1.04), '50% 42%', [AJ((far('r1'), 'calm'))]),
 shot(A('n4', pad=-.25), 'saleA', (1.08, 1.11), '40% 45%', [st('b3', far('n4')), NI((far('n4'), 'warm')), AJ((far('n4'), 'worry'))]),
 shot(A('e2', pad=-.75), 'arjc', (1.04, 1.09), '50% 42%', [AJ((far('e2'), 'worry'))]),
 shot(A('e3', pad=-.40), 'nik', (1, 1.06), '50% 42%', [NI((far('e3'), 'calm'), (A('e3', 'अब', .0), 'worry'))]),
 shot(A('e4', pad=-.50), 'saleA', (1.02, 1.05), '50% 48%', [st('b3', far('e4')), NI((far('e4'), 'smile')), AJ((far('e4'), 'worry'))]),
 shot(A('e4', 'और', -.25), 'rackm', (1.08, 1.15), '50% 55%'),
 shot(A('n5', pad=-.60), 'niks', (1.05, 1.11), '50% 42%', [NI((far('n5'), 'sad'))]),
 shot(A('n5', E, .15), 'kavs', (1.04, 1.07), '50% 42%', [KA((far('n5'), 'calm'), (A('n5', E, .5), 'warm'))]),
 # one add-on, one reason, one time
 shot(A('f1', pad=-.55), 'ques', (1, 1.05), '50% 45%', [st('q1', A('f1', 'क्या', -.05))], fade=True),
 shot(A('f2', pad=-.45), 'camb', (1.05, 1.08), '50% 48%', [st('no', far('f2'))]),
 shot(A('f2', 'इसलिए', -.30), 'pick', (1, 1.04), '55% 55%', [thing('pk', 1100, 0, [A('f2', 'इसलिए', -.10, x=0, y=0, dur=.8)]), st('ok', A('f2', 'सही', -.05))]),
 shot(A('f3', pad=-.45), 'offer', (1, 1.04), '50% 45%', [st('o1', A('f3', 'एक', -.05), A('f3', 'reason', -.05)), st('o2', A('f3', 'reason', -.05))]),
 shot(A('f4', pad=-.45), 'offer', (1.04, 1.07), '50% 60%', [st('o2', far('f4'), A('f4', 'एक', -.05)), st('o3', A('f4', 'एक', -.05))]),
 shot(A('f4', 'Customer', -.25), 'nik', (1, 1.05), '50% 42%', [NI((far('f4'), 'calm'), (A('f4', 'smile', -.1), 'warm'))]),
 # a no is fine
 shot(A('g1', pad=-.75), 'saleS', (1, 1.04), '50% 45%', [NI((far('g1'), 'warm')), SH((far('g1'), 'warm'))], [chip(A('g1', pad=-.5), 'Kuch din baad')], fade=True),
 shot(A('n6', pad=-.30), 'nik', (1, 1.03), '50% 42%', [NI((far('n6'), 'warm'))]),
 shot(A('n6', 'batteries', -.25), 'torchc', (1, 1.05), '55% 55%'),
 shot(A('n6', 'क्या', -.25), 'saleS', (1.05, 1.08), '40% 42%', [NI((far('n6'), 'warm')), SH((far('n6'), 'calm'))]),
 shot(A('s1', pad=-.25), 'snec', (1, 1.04), '50% 42%', [SH((far('s1'), 'warm'))]),
 shot(A('n7', pad=-.25), 'saleS', (1.02, 1.08), '50% 42%', [NI((far('n7'), 'smile')), SH((far('n7'), 'warm'), (A('g2', 'smile', -.2), 'smile'))]),
 # your store
 shot(A('h1', pad=-.70), 'list5', (1, 1.04), '50% 48%', [st('l1', A('h1', 'list', .0), A('h1', 'product', .0)), st('l2', A('h1', 'product', .0), A('h1', 'add', .0)), st('l3', A('h1', 'add', .0), A('h1', 'product', .0, n=2)), st('l4', A('h1', 'product', .0, n=2), A('h1', 'बेहतर', .0)), st('l5', A('h1', 'बेहतर', .0)),
   thing('pen', 900, 300, [A('h1', 'list', -.9, x=0, y=0, dur=.7), A('h1', 'product', -.35, x=0, y=105, dur=.35), A('h1', 'add', -.35, x=0, y=215, dur=.35), A('h1', 'product', -.35, n=2, x=0, y=330, dur=.35), A('h1', 'बेहतर', -.35, x=30, y=450, dur=.35), A('h1', E, -.1, x=1100, y=560, dur=.8)])], [chip(A('h1', 'पाँच', -.1), '5 best sellers', A('h1', 'list', -.7))], fade=True),
 # she dances again
 shot(A('i1', pad=-.95), 'homew', (1, 1.05), '45% 50%', [KA((far('i1'), 'smile')), PI((far('i1'), 'smile'), seqs=[G('d', 'i1', None, -.3, A('i1', 'पीहू', .4), .9), G('d', 'i1', 'dance', .2, None, .9)])], fade=True),
 shot(A('k3', pad=-.70), 'camrec', (1, 1.05), '50% 48%', [st('r1', A('k3', pad=.0))]),
 shot(A('k3', 'record', -.35), 'homek', (1, 1.04), '50% 42%', [KA((far('k3'), 'warm'))]),
 shot(A('p1', pad=-.50), 'homep', (1, 1.06), '50% 45%', [PI((far('p1'), 'warm'), (A('p1', 'मुझे', .0), 'smile'))]),
 shot(A('p1', E, .25), 'homek', (1.04, 1.09), '50% 42%', [KA((far('p1'), 'warm'), (A('p1', E, .7), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Add-ons and Cross-selling That Help", "course": "Sales", "lessonLabel": "Selling Without Pressure", "tail": 3.6, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Kavita": "Kavita", "Arjun": "Yash M", "Sneha": "Kanika", "Pihu": "Mini", "ids": VO, "model": "eleven_v4, one take each"}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
