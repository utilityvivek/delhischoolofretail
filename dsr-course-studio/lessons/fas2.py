#!/usr/bin/env python3
# Fashion: Fitting Room to Billing, lesson 2: "Fit and Size Without Embarrassment"
# Kavita cuts the size label out of everything she buys. Rohit, who only wants to help, calls her size through the whole store. "Galti, mere size ki hai."
# Ritu measures her, says no number aloud, and brings three kurtas of three brands: M, L, XL. All three fit. At the billing counter the scissors are not needed this time.
# python3 lessons/fas2.py [order]
from lessonkit import *
SLUG = 'fit-and-size'
narrator_1 = V('narrator', None, 'narrator')
kavita_1 = V('kavita', 'Kavita', 'kavita')
rohit_1 = V('rohit', 'Rohit', 'rohit')
kavita_2 = V('kavita', 'Kavita', 'kavita2')
ritu_1 = V('ritu', 'Ritu', 'ritu')
narrator_2 = V('narrator', None, 'narrator2')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
kavita_3 = V('kavita', 'Kavita', 'kavita3')
rohit_2 = V('rohit', 'Rohit', 'rohit2')
kavita_4 = V('kavita', 'Kavita', 'kavita4')
lines = [
 narrator_1('a1', 'कविता, हर नए कपड़े का, size label, सबसे पहले काट देती हैं।', 'Kavita, har naye kapde ka, size label, sabse pehle kaat deti hain.', 0.9),
 narrator_1('a2', 'कभी किसी ने नहीं पूछा, क्यों।', 'Kabhi kisi ne nahi poocha, kyun.', 0.7),
 narrator_1('b1', 'उस दिन, trial room से, उनकी धीमी सी आवाज़ आई।', 'Us din, trial room se, unki dheemi si aawaaz aayi.', 1.3),
 kavita_1('k1', 'ऋतु, यह कुर्ता, मुझे fit नहीं हो रहा।', 'Ritu, yeh kurta, mujhe fit nahi ho raha.', 0.7),
 narrator_1('b2', 'रोहित, help करना चाहता था। इसलिए उसने, पूरे store के सामने कहा।', 'Rohit, help karna chahta tha. Isliye usne, poore store ke saamne kaha.', 0.8),
 rohit_1('r1', "ऋतु! Ma'am को, बड़ा size चाहिए! XL लाइए!", "Ritu! Ma'am ko, bada size chahiye! XL laaiye!", 0.6),
 narrator_1('b3', 'पूरा store, एक second के लिए, चुप हो गया।', 'Poora store, ek second ke liye, chup ho gaya.', 1.2),
 narrator_1('b3b', 'रोहित की intention, अच्छी थी। पर customer का size, सिर्फ़, customer की बात है।', 'Rohit ki intention, achhi thi. Par customer ka size, sirf, customer ki baat hai.', 0.6),
 kavita_2('k2', 'रहने दीजिए। फिर कभी।', 'Rehne dijiye. Phir kabhi.', 1.0),
 ritu_1('i1', "Ma'am, sorry। ग़लती, हमारी है।", "Ma'am, sorry. Galti, hamari hai.", 0.7),
 kavita_2('k3', 'नहीं, ऋतु। ग़लती, मेरे size की है।', 'Nahi, Ritu. Galti, mere size ki hai.', 0.9),
 narrator_2('c1', 'वह, सच में, यही मानती थीं। इसीलिए, हर label, काट देती थीं।', 'Woh, sach mein, yahi maanti thin. Isiliye, har label, kaat deti thin.', 2.2),
 ritu_2('i2', "Ma'am, क्या मैं, आपका measurement ले सकती हूँ? सिर्फ़, one minute।", "Ma'am, kya main, aapka measurement le sakti hoon? Sirf, 1 minute.", 1.2),
 narrator_3('e1', 'पहले, permission। फिर, tape को सीधा रखिए। न loose, न tight।', 'Pehle, permission. Phir, tape ko seedha rakhiye. Na loose, na tight.', 1.2),
 narrator_3('e2', 'Chest और hip, सबसे wide point पर। Waist, सबसे narrow point पर।', 'Chest aur hip, sabse wide point par. Waist, sabse narrow point par.', 0.7),
 narrator_3('e3', 'Inseam, मतलब pant की inner length। यह, customer की अच्छी fitting वाली pant को, table पर रखकर, measure कीजिए।', 'Inseam, matlab pant ki inner length. Yeh, customer ki achhi fitting waali pant ko, table par rakhkar, measure kijiye.', 0.7),
 narrator_4('b4', 'ऋतु ने, number, ज़ोर से नहीं बोला। सिर्फ़, लिख लिया। फिर वह, three kurte लाई।', 'Ritu ne, number, zor se nahi bola. Sirf, likh liya. Phir woh, 3 kurte laayi.', 1.0),
 ritu_3('i3', "Ma'am, यह three kurte, three अलग brands के हैं। और तीनों, आपको fit आएँगे।", "Ma'am, yeh 3 kurte, 3 alag brands ke hain. Aur teenon, aapko fit aayenge.", 0.8),
 kavita_3('k4', 'M? L? और XL? तीनों, मेरे?', 'M? L? Aur XL? Teenon, mere?', 0.9),
 ritu_3('i4', "जी, ma'am। आप, वही हैं। सिर्फ़ label, बदल जाता है।", "Ji, ma'am. Aap, wahi hain. Sirf label, badal jaata hai.", 1.0),
 narrator_3('e4', 'हर brand का size chart, अलग होता है। एक brand का M, दूसरे brand के XL जितना, हो सकता है। इसलिए, label से नहीं, measurement से चलिए।', 'Har brand ka size chart, alag hota hai. Ek brand ka M, doosre brand ke XL jitna, ho sakta hai. Isliye, label se nahi, measurement se chaliye.', 1.3),
 narrator_3('e5', 'और कभी मत कहिए, कि आपको, बड़ा size चाहिए। यह कहिए।', 'Aur kabhi mat kahiye, ki aapko, bada size chahiye. Yeh kahiye.', 0.7),
 rohit_2('r2', "Ma'am, चलिए, next fit try करते हैं।", "Ma'am, chaliye, next fit try karte hain.", 0.7),
 narrator_3('g1', 'आज, two colleagues का measurement लीजिए। फिर, three brands के size chart में, उनका size देखिए।', 'Aaj, 2 colleagues ka measurement lijiye. Phir, 3 brands ke size chart mein, unka size dekhiye.', 1.5),
 narrator_4('h1', 'Billing के time, ऋतु ने, scissors आगे रखी। कविता, हर बार, माँगती थीं।', 'Billing ke time, Ritu ne, scissors aage rakhi. Kavita, har baar, maangti thin.', 1.6),
 kavita_4('k5', 'नहीं, ऋतु। इस बार, रहने दीजिए।', 'Nahi, Ritu. Is baar, rehne dijiye.', 1.5),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kavita': 'EPxOXSi3HI8SSCmHimu3', 'rohit': 'e7ZLhtmSbbkWc2nP51X6', 'ritu': 'u85ZUJcrmMUUrog2JcvZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'k1': '[calm] ', 'b2': '[warmly] ', 'r1': '[confident] ', 'b3': '[calm] ', 'b3b': '[calm] ', 'k2': '[calm] ', 'i1': '[warmly] ', 'k3': '[serious] ', 'c1': '[calm] ', 'i2': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'b4': '[warmly] ', 'i3': '[warmly] ', 'k4': '[calm] ', 'i4': '[warmly] ', 'e4': '[confident] ', 'e5': '[confident] ', 'r2': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k5': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Fit and Size Without Embarrassment", "course": "Fashion", "lessonLabel": "Fashion: Fitting Room to Billing", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kavita": "Kavita", "Rohit": "Niraj", "Ritu": "Shivani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
