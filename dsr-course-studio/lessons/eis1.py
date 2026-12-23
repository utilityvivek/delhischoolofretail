#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 1: "Ask Before You Explain"
# Meera measures something inside a fridge with her hand. Nikhil sees it and does not ask; he explains 15 minutes, perfectly. Three days later, at night, she stands
# in the store with a wedding cake of three layers that does not fit. "Aapne bataya nahi." "Aapne, poocha nahi."
# python3 lessons/eis1.py [order]
from lessonkit import *
SLUG = 'ask-before-you-explain'
N1, N2, N3 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3')]
K1, K2, K3 = [V('nikhil', 'Nikhil', 'nikhil' + s) for s in ('', '2', '3')]
M1, M2, M3 = [V('meera', 'Meera', 'meera' + s) for s in ('', '2', '3')]
S1 = V('sunita', 'Sunita ji', 'sunita')
lines = [
 N1('a1', 'एक customer ने, fridge खोला। और अंदर, अपने हाथ से, कुछ नापा।', 'Ek customer ne, fridge khola. Aur andar, apne haath se, kuch naapa.', .9),
 N1('a2', 'निखिल ने देखा। पर कुछ पूछा नहीं।', 'Nikhil ne dekha. Par kuch poocha nahi.', .7),
 N1('a3', 'तीन दिन बाद, रात के नौ बजे, उन्हें समझ आया, कि वह क्या नाप रही थीं।', '3 din baad, raat ke 9 baje, unhe samajh aaya, ki woh kya naap rahi thin.', .7),
 N1('b1', 'यह मीरा हैं। Regular customer। निखिल को पता था, कि उनके घर में, छह लोग हैं। बस, इतना काफ़ी लगा।', 'Yeh Meera hain. Regular customer. Nikhil ko pata tha, ki unke ghar mein, 6 log hain. Bas, itna kaafi laga.', 1.2),
 K1('n1', "Ma'am, family के लिए, यह best है। Three hundred forty litre। Double door। Inverter compressor। और convertible भी!", "Ma'am, family ke liye, yeh best hai. 340 litre. Double door. Inverter compressor. Aur convertible bhi!", .7),
 N1('b2', 'पंद्रह minute तक, निखिल ने, हर feature explain किया। बहुत अच्छे से।', '15 minute tak, Nikhil ne, har feature explain kiya. Bahut achhe se.', .7),
 M1('m1', 'आप इतना सब जानते हैं। तो, सही ही होगा।', 'Aap itna sab jaante hain. Toh, sahi hi hoga.', .8),
 N1('c1', 'तीन दिन बाद। रात के नौ बजे। Store, close होने वाला था।', '3 din baad. Raat ke 9 baje. Store, close hone wala tha.', 1.5),
 M2('m2', 'निखिल, यह, fridge में नहीं आ रहा है।', 'Nikhil, yeh, fridge mein nahi aa raha hai.', 1.0),
 N2('c2', 'एक wedding cake। Three layers। और delivery, कल सुबह।', 'Ek wedding cake. 3 layers. Aur delivery, kal subah.', 1.1),
 M2('m3', 'यह मेरा, पहला wedding order है।', 'Yeh mera, pehla wedding order hai.', .8),
 K2('n2', "Ma'am, आपने बताया नहीं, कि fridge, cake के लिए चाहिए।", "Ma'am, aapne bataya nahi, ki fridge, cake ke liye chahiye.", 1.0),
 M2('m4', 'आपने, पूछा नहीं।', 'Aapne, poocha nahi.', 1.2),
 N2('d1', 'उस दिन, मीरा अपने हाथ से, cake की height नाप रही थीं।', 'Us din, Meera apne haath se, cake ki height naap rahi thin.', 2.4),
 N2('d2', 'Fridge, family के लिए था ही नहीं। उनके नए business के लिए था।', 'Fridge, family ke liye tha hi nahi. Unke naye business ke liye tha.', .7),
 N2('d3', 'Manager से permission लेकर, निखिल ने, सबसे बड़े display fridge के, सारे shelves निकाल दिए।', 'Manager se permission lekar, Nikhil ne, sabse bade display fridge ke, saare shelves nikaal diye.', 1.1),
 N2('d4', 'और उस रात, store में, एक wedding cake रुका।', 'Aur us raat, store mein, ek wedding cake ruka.', .8),
 N3('e1', 'इसलिए, explain करने से पहले, four questions पूछिए।', 'Isliye, explain karne se pehle, 4 questions poochiye.', 1.3),
 N3('e2', 'इसे कौन use करेगा? किस काम के लिए? कहाँ रखेंगे? और budget, कितना है?', 'Ise kaun use karega? Kis kaam ke liye? Kahan rakhenge? Aur budget, kitna hai?', .6),
 N3('e3', 'AC के लिए, room का size पूछिए। Fridge के लिए, family का size। और वह काम, जो सिर्फ़ customer जानते हैं।', 'AC ke liye, room ka size poochiye. Fridge ke liye, family ka size. Aur woh kaam, jo sirf customer jaante hain.', .8),
 K3('n3', "Ma'am, AC, किस room के लिए चाहिए?", "Ma'am, AC, kis room ke liye chahiye?", 1.3),
 S1('s1', 'दस by बारह feet का room है। पर बेटा, top floor पर है। दोपहर में, बहुत गरम हो जाता है।', '10 by 12 feet ka room hai. Par beta, top floor par hai. Dopahar mein, bahut garam ho jaata hai.', .7),
 K3('n4', "Thank you, ma'am। Top floor के room को, थोड़ी ज़्यादा cooling चाहिए। अब मैं, सही AC दिखा सकता हूँ।", "Thank you, ma'am. Top floor ke room ko, thodi zyada cooling chahiye. Ab main, sahi AC dikha sakta hoon.", .7),
 N3('g1', 'आज, three customers से, यह four questions पूछिए। और explain, उसके बाद कीजिए।', 'Aaj, 3 customers se, yeh 4 questions poochiye. Aur explain, uske baad kijiye.', 1.6),
 N3('h1', 'Wedding cake, time पर पहुँचा। और कुछ दिन बाद, निखिल ने, मीरा को call किया।', 'Wedding cake, time par pahuncha. Aur kuch din baad, Nikhil ne, Meera ko call kiya.', 1.7),
 K3('n5', "Ma'am, मुझे, एक cake order करना है।", "Ma'am, mujhe, ek cake order karna hai.", .9),
 M3('m5', 'ज़रूर, निखिल। पर पहले, four questions।', 'Zaroor, Nikhil. Par pehle, 4 questions.', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'nikhil': 'sd5bV3QomAJtiGe812sZ', 'meera': 'eBGZ6ogyEfEpTLS0qE9E', 'sunita': 'JSZ6mrlwqYAjKBo9OVaS'}
C, W_, F_ = '[calm] ', '[warmly] ', '[confident] '
TAG = dict(a1=C, a2=C, a3=C, b1=W_, n1=F_, b2=W_, m1=W_, c1=C, m2=C, c2=C, m3=C, n2=C, m4=C, d1=C, d2=C, d3=C, d4=W_, e1=F_, e2=F_, e3=F_, n3=W_, s1=W_, n4=W_, g1=F_, h1=W_, n5=W_, m5=W_)
record(SLUG, lines, VO, TAG)
NI, ME, SU = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('nikhilstaff', 'meera', 'sunita')]
SHOTS = [
 # a hand in a fridge
 shot({'at': 'a1'}, 'saleM', (1, 1.03), '55% 45%', [NI((far('a1'), 'warm')), ME((far('a1'), 'calm'))]),
 shot(A('a1', 'अंदर', -.30), 'frh', (1, 1.05), '55% 45%'),
 shot(A('a2', pad=-.40), 'nik', (1, 1.04), '50% 40%', [NI((far('a2'), 'calm'), (A('a2', 'पर', .1), 'warm'))]),
 shot(A('a3', pad=-.40), 'frh', (1.06, 1.14), '50% 40%'),
 # he explains everything
 shot(A('b1', pad=-.65), 'meec', (1, 1.03), '50% 40%', [ME((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'निखिल', -.25), 'saleM', (1, 1.03), '45% 42%', [NI((far('b1'), 'warm')), ME((far('b1'), 'warm'))]),
 shot(A('n1', pad=-.35), 'nik', (1.02, 1.05), '50% 40%', [NI((far('n1'), 'smile'))]),
 shot(A('n1', 'Three', -.20), 'frf', (1, 1.05), '55% 45%', [st('n1', far('n1'), A('n1', 'Double', -.10)), st('n2', A('n1', 'Double', -.10), A('n1', 'Inverter', -.10)), st('n3', A('n1', 'Inverter', -.10), A('n1', 'convertible', -.10)), st('n4', A('n1', 'convertible', -.10))]),
 shot(A('b2', pad=-.40), 'saleM', (1.03, 1.07), '45% 42%', [NI((far('b2'), 'smile')), ME((far('b2'), 'calm'))]),
 shot(A('m1', pad=-.45), 'meec', (1.02, 1.06), '50% 40%', [ME((far('m1'), 'warm'), (A('m1', 'सही', -.1), 'smile'))]),
 # nine o'clock
 shot(A('c1', pad=-.70), 'frd', (1, 1.05), '55% 45%', fade=True, tone='dim'),
 shot(A('m2', pad=-.45), 'nite', (1, 1.03), '55% 42%', [NI((far('m2'), 'worry')), ME((far('m2'), 'worry'))], tone='dim'),
 shot(A('m2', E, .30), 'frx', (1, 1.05), '45% 50%', tone='dim'),
 shot(A('c2', 'Three', -.30), 'cak', (1, 1.05), '50% 55%', tone='dim'),
 shot(A('m3', pad=-.40), 'meen', (1, 1.04), '50% 40%', [ME((far('m3'), 'sad'))], tone='dim'),
 shot(A('n2', pad=-.40), 'niks', (1, 1.04), '50% 40%', [NI((far('n2'), 'worry'))], tone='dim'),
 shot(A('m4', pad=-.45), 'meen', (1.05, 1.10), '50% 40%', [ME((far('m4'), 'calm'))], tone='dim'),
 shot(A('m4', E, .60), 'niks', (1.05, 1.11), '50% 40%', [NI((far('m4'), 'worry'), (A('m4', E, 1.3), 'sad'))], tone='dim'),
 # that day, seen again
 shot(A('d1', pad=-.35), 'frh', (1, 1.08), '50% 45%', [st('k', A('d1', 'cake', -.12))], tone='flash'),
 shot(A('d2', pad=-.40), 'nite', (1.05, 1.09), '60% 45%', [NI((far('d2'), 'sad')), ME((far('d2'), 'calm'))], tone='dim'),
 shot(A('d3', pad=-.45), 'frd', (1, 1.05), '55% 45%', [st('o', A('d3', 'shelves', .10))], tone='dim'),
 shot(A('d4', pad=-.45), 'frd', (1.05, 1.13), '46% 55%', [st('k', far('d4'))]),
 # four questions
 shot(A('e1', pad=-.60), 'nik', (1, 1.03), '50% 40%', [NI((far('e1'), 'warm'))], fade=True),
 shot(A('e2', pad=-.40), 'q4', (1, 1.03), '50% 50%', [st('a', A('e2', 'कौन', -.12), A('e2', 'किस', -.10)), st('b', A('e2', 'किस', -.10), A('e2', 'कहाँ', -.10)), st('c', A('e2', 'कहाँ', -.10), A('e2', 'budget', -.12)), st('d', A('e2', 'budget', -.12))]),
 shot(A('e3', pad=-.40), 'siz', (1, 1.05), '50% 50%', [st('b', A('e3', 'Fridge', -.10))]),
 shot(A('e3', 'और', -.25), 'cak', (1.02, 1.08), '35% 50%'),
 # an AC for the top floor
 shot(A('n3', pad=-.60), 'saleS', (1, 1.02), '50% 42%', [NI((far('n3'), 'warm')), SU((far('n3'), 'calm'))], fade=True),
 shot(A('s1', pad=-.35), 'sunc', (1, 1.03), '50% 40%', [SU((far('s1'), 'warm'))]),
 shot(A('s1', 'top', -.35), 'act', (1, 1.05), '55% 50%', [st('a', far('s1'), A('s1', 'top', -.05)), st('b', A('s1', 'top', -.05))]),
 shot(A('s1', 'दोपहर', -.20), 'sunc', (1.03, 1.06), '50% 40%', [SU((far('s1'), 'worry'))]),
 shot(A('n4', pad=-.35), 'nik', (1, 1.03), '50% 40%', [NI((far('n4'), 'smile'))]),
 shot(A('n4', 'Top', -.15), 'act', (1.03, 1.08), '60% 55%', [st('b', far('n4'), A('n4', 'cooling', -.35)), st('c', A('n4', 'cooling', -.35))]),
 shot(A('n4', 'अब', -.25), 'saleS', (1.03, 1.06), '50% 42%', [NI((far('n4'), 'smile')), SU((far('n4'), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.60), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'four', -.15), A('g1', 'questions', .05)), st('p2', A('g1', 'questions', .05), A('g1', 'पूछिए', .0)), st('p3', A('g1', 'पूछिए', .0))], fade=True),
 # she asks too
 shot(A('h1', pad=-.70), 'cak', (1, 1.05), '40% 50%', fade=True),
 shot(A('h1', 'और', -.25), 'nikp', (1, 1.03), '50% 40%', [NI((far('h1'), 'warm'))]),
 shot(A('m5', pad=-.45), 'mehd', (1, 1.03), '50% 40%', [ME((far('m5'), 'warm'), (A('m5', 'four', .2), 'smile'))]),
 shot(A('m5', E, .70), 'nikp', (1.03, 1.10), '50% 40%', [NI((far('m5'), 'warm'), (A('m5', E, 1.1), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}, "lesson": {"title": "Ask Before You Explain", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Nikhil": "Dishant", "Meera": "Gauri", "Sunita ji": "AB", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
