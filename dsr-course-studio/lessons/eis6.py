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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Warranty and Protection Plans", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Veer": "Kavya", "Arjun": "Yash M", "Rohit": "Niraj", "Meera": "Gauri", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
