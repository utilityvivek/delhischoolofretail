#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 6: "Warranty and Protection Plans"
# Rohit tells his oldest friend "Sab kuch covered hai". Arjun reads no paper. But Veer remembers the sentence, and plays cricket in the drawing room.
# "Ball aapki thi. Par galat sentence, mera tha." Last line: "Toh chaliye. Bahar khelte hain."
# python3 lessons/eis6.py [order]
from lessonkit import *
SLUG = 'warranty-and-plans'
narrator_1 = V('narrator', None, 'narrator')
veer_1 = V('veer', 'Veer', 'veer')
arjun_1 = V('arjun', 'Arjun', 'arjun')
rohit_1 = V('rohit', 'Rohit', 'rohit')
narrator_4 = V('narrator', None, 'narrator4')
arjun_2 = V('arjun', 'Arjun', 'arjun2')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
narrator_2 = V('narrator', None, 'narrator2')
veer_2 = V('veer', 'Veer', 'veer2')
narrator_3 = V('narrator', None, 'narrator3')
rohit_3 = V('rohit', 'Rohit', 'rohit3')
meera_1 = V('meera', 'Meera', 'meera')
veer_3 = V('veer', 'Veer', 'veer3')
rohit_4 = V('rohit', 'Rohit', 'rohit4')
lines = [
 narrator_1('a1', 'अर्जुन के, नए TV की screen, टूट गई।', 'Arjun ke, naye TV ki screen, toot gayi.', 0.9),
 narrator_1('a2', 'पूरे घर में, silence था। सिर्फ़ वीर, tension में नहीं था।', 'Poore ghar mein, silence tha. Sirf Veer, tension mein nahi tha.', 0.8),
 veer_1('v1', 'भैया, कोई problem नहीं। TV तो, covered है!', 'Bhaiya, koi problem nahi. TV toh, covered hai!', 0.9),
 narrator_1('b1', 'एक month पहले। अर्जुन, नए घर के लिए, अपना पहला TV ले रहा था। अपने सबसे पुराने friend से।', '1 month pehle. Arjun, naye ghar ke liye, apna pehla TV le raha tha. Apne sabse purane friend se.', 1.4),
 arjun_1('j1', 'रोहित, इस protection plan में, क्या-क्या covered है?', 'Rohit, is protection plan mein, kya-kya covered hai?', 0.8),
 rohit_1('r1', 'अरे अर्जुन, tension मत लीजिए। सब कुछ covered है!', 'Arey Arjun, tension mat lijiye. Sab kuch covered hai!', 0.6),
 narrator_1('b2', 'Friend ने कहा था। इसलिए अर्जुन ने, plan के papers, पढ़े ही नहीं।', 'Friend ne kaha tha. Isliye Arjun ne, plan ke papers, padhe hi nahi.', 0.9),
 narrator_1('b3', 'पर वीर ने, वह sentence, याद रखा। और Sunday को, drawing room में, cricket खेला।', 'Par Veer ne, woh sentence, yaad rakha. Aur Sunday ko, drawing room mein, cricket khela.', 0.9),
 narrator_4('b4', 'पहला shot, sofa पर। दूसरा shot, सीधा, TV पर।', 'Pehla shot, sofa par. Doosra shot, seedha, TV par.', 0.7),
 arjun_2('j2', 'रोहित, service center कह रहा है, ball से टूटी screen, covered नहीं है।', 'Rohit, service center keh raha hai, ball se tooti screen, covered nahi hai.', 1.6),
 rohit_2('r2', 'हाँ, अर्जुन। Plan में, सिर्फ़, manufacturing defect covered है।', 'Haan, Arjun. Plan mein, sirf, manufacturing defect covered hai.', 1.0),
 arjun_2('j3', 'पर आपने तो, सब कुछ, कहा था।', 'Par aapne toh, sab kuch, kaha tha.', 1.1),
 narrator_2('c1', 'Repair का bill, अर्जुन ने दिया। और वीर, अपनी गुल्लक ले आया।', 'Repair ka bill, Arjun ne diya. Aur Veer, apni gullak le aaya.', 2.4),
 veer_2('v2', 'भैया, ball तो, मेरी थी।', 'Bhaiya, ball toh, meri thi.', 1.0),
 rohit_2('r3', 'नहीं, वीर। Ball आपकी थी। पर ग़लत sentence, मेरा था।', 'Nahi, Veer. Ball aapki thi. Par galat sentence, mera tha.', 1.6),
 narrator_3('e1', 'Warranty में, हमेशा, four चीज़ें बताइए।', 'Warranty mein, hamesha, 4 cheezein bataiye.', 2.0),
 narrator_3('e2', 'One। Brand warranty में, क्या covered है। Two। कितने time के लिए। Three। Extra plan, क्या add करता है। और four। क्या, covered नहीं है।', 'One. Brand warranty mein, kya covered hai. Two. Kitne time ke liye. Three. Extra plan, kya add karta hai. Aur four. Kya, covered nahi hai.', 0.6),
 narrator_3('e3', 'और यह कभी मत कहिए, कि सब कुछ covered है। Plan का paper खोलिए, और customer को, वह line दिखाइए।', 'Aur yeh kabhi mat kahiye, ki sab kuch covered hai. Plan ka paper kholiye, aur customer ko, woh line dikhaiye.', 0.8),
 narrator_4('e3b', 'Covered नहीं है, यह सुनकर, trust कम नहीं होता। बाद में पता चले, तब कम होता है।', 'Covered nahi hai, yeh sunkar, trust kam nahi hota. Baad mein pata chale, tab kam hota hai.', 0.8),
 rohit_3('r4', "Ma'am, brand warranty, one year की है। इस plan से, two years और मिलते हैं। पर टूटी हुई screen, और पानी से damage, covered नहीं है।", "Ma'am, brand warranty, 1 year ki hai. Is plan se, 2 years aur milte hain. Par tooti hui screen, aur paani se damage, covered nahi hai.", 1.5),
 meera_1('m1', 'अच्छा हुआ, आपने, पहले ही बता दिया।', 'Achha hua, aapne, pehle hi bata diya.', 0.8),
 narrator_3('g1', 'आज, एक plan, किसी colleague को समझाइए। और two चीज़ें बताइए, जो उसमें covered नहीं हैं।', 'Aaj, ek plan, kisi colleague ko samjhaiye. Aur 2 cheezein bataiye, jo usmein covered nahi hain.', 1.6),
 narrator_3('h1', 'अगले Sunday, नई screen लग गई। और रोहित, अर्जुन के घर आया।', 'Agle Sunday, nayi screen lag gayi. Aur Rohit, Arjun ke ghar aaya.', 1.7),
 veer_3('v3', 'रोहित भैया, एक बात बताइए। Cricket ball, covered है?', 'Rohit bhaiya, ek baat bataiye. Cricket ball, covered hai?', 0.9),
 rohit_4('r5', 'नहीं, वीर। Cricket ball, covered नहीं है।', 'Nahi, Veer. Cricket ball, covered nahi hai.', 0.8),
 veer_3('v4', 'तो चलिए! बाहर खेलते हैं!', 'Toh chaliye! Bahar khelte hain!', 0.9),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'veer': 'bA58y3FqVI6b6gTNh0oT', 'arjun': 'hC0z6DOwpu8grDLQlXgI', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'meera': 'eBGZ6ogyEfEpTLS0qE9E'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'v1': '[warmly] ', 'b1': '[warmly] ', 'j1': '[warmly] ', 'r1': '[confident] ', 'b2': '[calm] ', 'b3': '[calm] ', 'b4': '[warmly] ', 'j2': '[calm] ', 'r2': '[calm] ', 'j3': '[calm] ', 'c1': '[calm] ', 'v2': '[calm] ', 'r3': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[serious] ', 'e3b': '[confident] ', 'r4': '[warmly] ', 'm1': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'v3': '[warmly] ', 'r5': '[warmly] ', 'v4': '[warmly] '}
record(SLUG, lines, VO, TAG)
RO, AJ, VE, ME = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('rohit', 'arjun', 'veerh', 'meera')]
SHOTS = [
 # the TV is broken, and Veer is calm
 shot({'at': 'a1'}, 'liv', (1, 1.05), '40% 40%'),
 shot(A('a1', 'screen', -.30), 'crk', (1, 1.05), '50% 45%'),
 shot(A('a2', pad=-.35), 'arjh', (1, 1.03), '50% 40%', [AJ((far('a2'), 'worry'))]),
 shot(A('a2', 'सिर्फ़', -.25), 'veeh', (1, 1.03), '40% 45%', [VE((far('a2'), 'warm'))]),
 shot(A('v1', pad=-.40), 'veeh', (1.04, 1.07), '36% 45%', [VE((far('v1'), 'warm'), (A('v1', 'covered', -.1), 'smile'))]),
 # one month before
 shot(A('b1', pad=-.75), 'saleA', (1, 1.04), '50% 42%', [RO((far('b1'), 'warm')), AJ((far('b1'), 'warm'))], fade=True),
 shot(A('b1', 'सबसे', -.45), 'rohe', (1, 1.03), '50% 40%', [RO((far('b1'), 'smile'))]),
 shot(A('j1', pad=-.40), 'arjc', (1, 1.04), '50% 40%', [AJ((far('j1'), 'calm'))]),
 shot(A('r1', pad=-.35), 'rohe', (1.02, 1.05), '50% 40%', [RO((far('r1'), 'smile'))]),
 shot(A('b2', pad=-.45), 'saleA', (1.03, 1.06), '55% 42%', [RO((far('b2'), 'smile')), AJ((far('b2'), 'smile'))]),
 shot(A('b2', 'plan', -.30), 'ppr', (1, 1.05), '50% 45%'),
 shot(A('b3', pad=-.45), 'veeh', (1, 1.03), '40% 45%', [VE((far('b3'), 'calm'))]),
 shot(A('b3', 'drawing', -.60), 'liv', (1, 1.05), '55% 50%', [st('n', far('b3'), A('b4', 'sofa', .05)), st('s', A('b4', 'sofa', .05))]),
 shot(A('b4', 'TV', -.10), 'crk', (1.04, 1.06), '50% 45%'),
 # not covered
 shot(A('j2', pad=-.70), 'arjc', (1, 1.03), '50% 40%', [AJ((far('j2'), 'worry'))], fade=True),
 shot(A('j2', 'ball', -.25), 'svc', (1, 1.05), '50% 50%'),
 shot(A('r2', pad=-.50), 'rohs', (1, 1.03), '50% 40%', [RO((far('r2'), 'calm'), (A('r2', 'Plan', .0), 'worry'))]),
 shot(A('r2', 'manufacturing', -.35), 'ppr', (1.02, 1.08), '66% 45%', [st('x', A('r2', 'covered', .0))]),
 shot(A('j3', pad=-.55), 'arjc', (1.04, 1.09), '50% 40%', [AJ((far('j3'), 'calm'), (A('j3', 'सब', .0), 'worry'))]),
 shot(A('c1', pad=-1.50), 'rohs', (1.04, 1.09), '50% 40%', [RO((far('c1'), 'sad'))]),
 shot(A('c1', 'वीर', -.30), 'gul', (1, 1.05), '40% 50%', fade=True),
 shot(A('v2', pad=-.50), 'homR', (1.02, 1.06), '58% 55%', [RO((far('v2'), 'calm')), VE((far('v2'), 'sad'))]),
 shot(A('r3', pad=-.70), 'rohh', (1, 1.05), '50% 40%', [RO((far('r3'), 'calm'), (A('r3', 'पर', .0), 'sad'))]),
 shot(A('r3', 'मेरा', -.55), 'homR', (1.06, 1.10), '45% 45%', [RO((far('r3'), 'calm'), (A('r3', E, .1), 'warm')), VE((far('r3'), 'calm'), (A('r3', E, .2), 'warm'))]),
 # four things
 shot(A('e1', pad=-.75), 'rohe', (1, 1.03), '50% 40%', [RO((far('e1'), 'warm'))], fade=True),
 shot(A('e2', pad=-.35), 'w6', (1, 1.03), '50% 55%', [st('a', A('e2', 'One', -.05), A('e2', 'Two', -.05)), st('b', A('e2', 'Two', -.05), A('e2', 'Three', -.05)), st('c', A('e2', 'Three', -.05), A('e2', 'four', -.05)), st('d', A('e2', 'four', -.05))]),
 shot(A('e3', pad=-.45), 'rohe', (1.02, 1.05), '50% 40%', [RO((far('e3'), 'calm'))]),
 shot(A('e3', 'Plan', -.25), 'ppr', (1, 1.07), '64% 45%', [st('x', A('e3', 'line', -.15))]),
 shot(A('e3b', pad=-.45), 'saleM', (1, 1.03), '55% 42%', [RO((far('e3b'), 'warm')), ME((far('e3b'), 'warm'))]),
 shot(A('e3b', 'बाद', -.25), 'arjc', (1.03, 1.06), '50% 40%', [AJ((far('e3b'), 'worry'))], tone='flash'),
 # said completely
 shot(A('r4', pad=-.75), 'saleM', (1, 1.03), '45% 42%', [RO((far('r4'), 'warm')), ME((far('r4'), 'calm'))], fade=True),
 shot(A('r4', 'one', -.35), 'tim', (1, 1.03), '50% 55%', [st('b', A('r4', 'two', -.05))]),
 shot(A('r4', 'और', -.25), 'rohe', (1, 1.03), '50% 40%', [RO((far('r4'), 'warm'), (A('r4', 'पर', .0), 'calm'))]),
 shot(A('r4', 'screen', -.35), 'nob', (1, 1.03), '50% 55%', [st('a', far('r4'), A('r4', 'पानी', -.05)), st('b', A('r4', 'पानी', -.05))]),
 shot(A('m1', pad=-.45), 'saleM', (1.03, 1.06), '58% 42%', [RO((far('m1'), 'smile')), ME((far('m1'), 'warm'), (A('m1', E, -.4), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'समझाइए', .0), A('g1', 'covered', .0)), st('p2', A('g1', 'covered', .0))], fade=True),
 # next Sunday
 shot(A('h1', pad=-.80), 'liv', (1, 1.04), '45% 45%', [st('n', far('h1'))], fade=True),
 shot(A('h1', 'और', -.25), 'homR', (1, 1.03), '50% 48%', [RO((far('h1'), 'smile')), VE((far('h1'), 'smile'))]),
 shot(A('v3', pad=-.45), 'veen', (1, 1.04), '40% 45%', [VE((far('v3'), 'warm'), (A('v3', 'Cricket', .0), 'smile'))]),
 shot(A('r5', pad=-.45), 'rohh', (1, 1.04), '50% 40%', [RO((far('r5'), 'calm'), (A('r5', 'covered', .0), 'warm'))]),
 shot(A('v4', pad=-.45), 'homR', (1.03, 1.06), '58% 52%', [RO((far('v4'), 'smile')), VE((far('v4'), 'smile'))]),
 shot(A('v4', E, .35), 'park', (1, 1.06), '50% 55%', fade=True),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Warranty and Protection Plans", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Veer": "Kavya", "Arjun": "Yash M", "Rohit": "Niraj", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
