#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 2: "The Three-Minute Consultation"
# Three minutes, and Kajal has spoken 500 words. The customer has not said one: she cannot. Shruti ji is a singer, her doctor has ordered ten days without speaking, and she writes on a pad: "Almond allergy". Kajal is holding the almond cream.
# So four questions go on a card, and Kajal learns to listen without a voice. When the voice comes back, it is Shruti ji who says 500 words, and Kajal holds up the pad: "Main sun rahi hoon."
# python3 lessons/bea2.py [order]
from lessonkit import *
SLUG = 'three-minute-consultation'
narrator_1 = V('narrator', None, 'narrator')
kajal_1 = V('kajal', 'Kajal', 'kajal')
kajal_2 = V('kajal', 'Kajal', 'kajal2')
narrator_2 = V('narrator', None, 'narrator2')
kajal_3 = V('kajal', 'Kajal', 'kajal3')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
shruti_1 = V('shruti', 'Shruti ji', 'shruti')
lines = [
 narrator_1('a1', 'Three minutes। काजल ने, five hundred words बोले। Customer ने, एक भी नहीं।', '3 minutes. Kajal ne, 500 words bole. Customer ne, ek bhi nahi.', 0.9),
 kajal_1('k1', "Ma'am, यह cream देखिए, इसमें almond oil है! और यह serum, यह mask, यह face wash! सब, best-seller हैं!", "Ma'am, yeh cream dekhiye, ismein almond oil hai! Aur yeh serum, yeh mask, yeh face wash! Sab, best-seller hain!", 0.7),
 narrator_1('a2', 'काजल को, customer की silence से, डर लगता था। इसलिए वह, हर silence को, words से भर देती थी।', 'Kajal ko, customer ki silence se, dar lagta tha. Isliye woh, har silence ko, words se bhar deti thi.', 0.9),
 narrator_1('b1', 'फिर customer ने, अपने bag से, एक notepad निकाला। और लिखा।', 'Phir customer ne, apne bag se, ek notepad nikaala. Aur likha.', 1.4),
 narrator_1('b2', 'मैं, बोल नहीं सकती।', 'Main, bol nahi sakti.', 1.3),
 narrator_1('b3', 'श्रुति जी, classical singer हैं। Ten दिन बाद, उनका show है। Doctor ने, तब तक, बोलने से मना किया है।', 'Shruti ji, classical singer hain. 10 din baad, unka show hai. Doctor ne, tab tak, bolne se mana kiya hai.', 1.4),
 narrator_1('b4', 'फिर उन्होंने, two words और लिखे। Almond allergy।', 'Phir unhone, 2 words aur likhe. Almond allergy.', 1.1),
 narrator_1('b5', 'और काजल के हाथ में, almond वाली cream थी।', 'Aur Kajal ke haath mein, almond wali cream thi.', 1.4),
 kajal_2('k2', "Ma'am, मैंने, आपको इतना कुछ बताया। पर आपसे, कुछ पूछा ही नहीं।", "Ma'am, maine, aapko itna kuch bataya. Par aapse, kuch poocha hi nahi.", 2.2),
 narrator_2('e1', 'एक अच्छी consultation में, सिर्फ़ four questions, और three minutes चाहिए।', 'Ek achhi consultation mein, sirf 4 questions, aur 3 minutes chahiye.', 1.6),
 kajal_3('k3', "Concern। Ma'am, आप अपनी skin में, क्या बेहतर करना चाहती हैं?", "Concern. Ma'am, aap apni skin mein, kya behtar karna chahti hain?", 0.8),
 kajal_3('k4', 'Routine। आप अभी, कौन से products use करती हैं?', 'Routine. Aap abhi, kaunse products use karti hain?', 0.8),
 kajal_3('k5', 'Allergies। क्या आपको, किसी चीज़ से allergy है?', 'Allergies. Kya aapko, kisi cheez se allergy hai?', 0.8),
 kajal_3('k6', 'और budget। आप, कितना spend करना चाहती हैं?', 'Aur budget. Aap, kitna spend karna chahti hain?', 0.8),
 narrator_2('e2', 'हर question के बाद, रुकिए। पूरा answer सुनिए। जितना आप बोलते हैं, उससे ज़्यादा सुनिए।', 'Har question ke baad, rukiye. Poora answer suniye. Jitna aap bolte hain, usse zyada suniye.', 1.0),
 narrator_2('e3', 'Answers, note करने से पहले, permission लीजिए।', 'Answers, note karne se pehle, permission lijiye.', 0.8),
 kajal_3('k7', "Ma'am, क्या मैं यह, card पर लिख सकती हूँ? ताकि next time, आपको, दोबारा न बताना पड़े।", "Ma'am, kya main yeh, card par likh sakti hoon? Taaki next time, aapko, dobara na batana pade.", 0.6),
 narrator_3('c1', 'श्रुति जी ने, लिखकर answers दिए। Stage की lights से, skin dry हो जाती है। Budget, six hundred rupees।', 'Shruti ji ne, likhkar answers diye. Stage ki lights se, skin dry ho jaati hai. Budget, 600 rupees.', 1.1),
 narrator_3('c2', 'काजल ने, label पर, सारे ingredients पढ़े। और वह cream दी, जिसमें almond नहीं था।', 'Kajal ne, label par, saare ingredients padhe. Aur woh cream di, jismein almond nahi tha.', 0.8),
 narrator_3('c3', 'उस दिन, काजल ने, बिना आवाज़ के भी, सुनना सीखा।', 'Us din, Kajal ne, bina awaaz ke bhi, sunna seekha.', 0.9),
 narrator_2('g1', 'आज, question card के साथ, एक consultation कीजिए। Concern, routine, allergies, budget। सिर्फ़ three minutes।', 'Aaj, question card ke saath, ek consultation kijiye. Concern, routine, allergies, budget. Sirf 3 minutes.', 1.4),
 narrator_4('j1', 'Show के बाद, श्रुति जी, फिर आईं। अपनी आवाज़ के साथ।', 'Show ke baad, Shruti ji, phir aayin. Apni awaaz ke saath.', 1.8),
 shruti_1('s1', 'काजल! मेरे पास, ten दिन की बातें जमा हैं! पहले, show की बात सुनाती हूँ। फिर, rehearsal की। फिर, उस cream की!', 'Kajal! Mere paas, 10 din ki baatein jama hain! Pehle, show ki baat sunaati hoon. Phir, rehearsal ki. Phir, us cream ki!', 0.8),
 narrator_4('j2', 'Three minutes। श्रुति जी ने, five hundred words बोले। काजल ने, एक भी नहीं।', '3 minutes. Shruti ji ne, 500 words bole. Kajal ne, ek bhi nahi.', 1.0),
 shruti_1('s2', 'काजल, आप, कुछ बोल क्यों नहीं रही हैं?', 'Kajal, aap, kuch bol kyun nahi rahi hain?', 1.0),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'kajal': 'TXb68m09B5U6BTh8UMd5', 'shruti': 'ZthnDvLLxYzM9qeFVSJe'}
TAG = {'a1': '[calm] ', 'k1': '[warmly] ', 'a2': '[calm] ', 'b1': '[calm] ', 'b2': '[calm] ', 'b3': '[warmly] ', 'b4': '[calm] ', 'b5': '[calm] ', 'k2': '[serious] ', 'e1': '[confident] ', 'k3': '[warmly] ', 'k4': '[warmly] ', 'k5': '[warmly] ', 'k6': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'k7': '[warmly] ', 'c1': '[warmly] ', 'c2': '[warmly] ', 'c3': '[warmly] ', 'g1': '[confident] ', 'j1': '[warmly] ', 's1': '[warmly] ', 'j2': '[warmly] ', 's2': '[warmly] '}
record(SLUG, lines, VO, TAG)
KA, SR, SRS = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('kajal', 'shruti', 'shruti')]
seq = lambda n, *keys: dict(k='seq', n=n, layer=True, keys=list(keys)); PAD, ANS = pen_rows(SLUG, 'padh'), pen_rows(SLUG, 'ans')
SHOTS = [
 # three minutes: 500 words from her, 0 from the customer
 shot({'at': 'a1'}, 'talk2', (1, 1.05), '50% 30%', [KA((far('a1'), 'smile'), (A('a1', 'Customer', -.1), 'calm')), SR((far('a1'), 'calm'), (A('a1', 'Customer', -.1), 'worry')), st('w', A('a1', 'five', -.12), A('a1', 'एक', -.10)), st('wz', A('a1', 'एक', -.12))]),
 shot(A('k1', pad=-.40), 'kajc', (1, 1.04), '50% 40%', [KA((far('k1'), 'smile'))]),
 shot(A('k1', 'इसमें', -.25), 'crm', (1, 1.05), '50% 50%'),
 shot(A('k1', 'और', -.25), 'talk2', (1.06, 1.12), '45% 45%', [KA((far('k1'), 'smile')), SR((far('k1'), 'worry')), st('wz', far('k1'))]),
 shot(A('k1', 'सब', -.30), 'kajc', (1.05, 1.09), '50% 40%', [KA((far('k1'), 'smile'))]),
 # she is afraid of the customer's silence
 shot(A('a2', pad=-.45), 'shrc', (1, 1.05), '50% 40%', [SR((far('a2'), 'calm'), (A('a2', 'silence', -.1), 'worry'))]),
 shot(A('a2', 'डर', -.45), 'kajc', (1.02, 1.08), '50% 40%', [KA((far('a2'), 'worry'), (A('a2', 'words', -.1), 'smile'))]),
 # the customer writes: I cannot speak
 shot(A('b1', pad=-.85), 'shrc', (1.05, 1.10), '50% 40%', [SR((far('b1'), 'calm'), (A('b1', 'notepad', -.3), 'warm'))]),
 shot(A('b1', 'notepad', -.10), 'padh', (1, 1.05), '40% 30%', PAD([(A('b2', 'मैं', -.12), 'a1', .60), (A('b2', 'नहीं', -.12), 'a2', .80)], first=A('b1', 'लिखा', -.10), away=A('b2', E, .30))),
 shot(A('b3', pad=-.60), 'stg', (1, 1.07), '50% 45%', [SR((far('b3'), 'calm'), (A('b3', 'classical', -.1), 'warm'), (A('b3', 'show', -.1), 'smile'))], fade=True),
 shot(A('b3', 'Doctor', -.35), 'shrc', (1.02, 1.07), '50% 40%', [SR((far('b3'), 'calm'), (A('b3', 'मना', -.1), 'worry'))], fade=True),
 shot(A('b4', pad=-.55), 'padh', (1, 1.06), '40% 60%', [st('a', far('b4')), *PAD([(A('b4', 'Almond', -.12), 'b1', .62), (A('b4', 'allergy', -.10), 'b2', .62)], first=A('b4', 'two', -.35), away=A('b4', E, .40))]),
 # and in Kajal's hand is the almond cream
 shot(A('b5', pad=-.50), 'crm', (1, 1.14), '50% 50%'),
 shot(A('b5', E, .75), 'kajs', (1, 1.03), '50% 40%', [KA((far('b5'), 'sad'))]),
 shot(A('k2', pad=-.35), 'kajs', (1.03, 1.08), '50% 40%', [KA((far('k2'), 'sad'), (A('k2', 'पर', -.1), 'worry'))]),
 shot(A('k2', E, .15), 'shrc', (1.04, 1.07), '50% 40%', [SR((far('k2'), 'calm'), (A('k2', E, .45), 'warm'))]),
 # four questions, three minutes
 shot(A('e1', pad=-.75), 'tmr', (1, 1.05), '50% 50%', [seq('turn', A('e1', 'three', -.55, to=1, dur=1.5))], [chip(A('e1', 'four', -.05), '4 questions')], fade=True),
 shot(A('k3', pad=-.35), 'crd', (1, 1.03), '30% 50%', [st('a', A('k3', 'Concern', -.12))]),
 shot(A('k3', "Ma'am", -.30), 'kajs', (1, 1.04), '50% 40%', [KA((far('k3'), 'ask'), (A('k3', 'बेहतर', -.1), 'warm'))]),
 shot(A('k4', pad=-.35), 'crd', (1.02, 1.05), '40% 50%', [st('a', far('k4'), A('k4', 'Routine', -.12)), st('b', A('k4', 'Routine', -.12))]),
 shot(A('k4', 'आप', -.30), 'kajs', (1.03, 1.06), '50% 40%', [KA((far('k4'), 'ask'))]),
 shot(A('k5', pad=-.35), 'crd', (1.03, 1.06), '60% 50%', [st('b', far('k5'), A('k5', 'Allergies', -.12)), st('c', A('k5', 'Allergies', -.12))]),
 shot(A('k5', 'क्या', -.30), 'kajs', (1.05, 1.09), '50% 40%', [KA((far('k5'), 'ask'), (A('k5', 'allergy', -.1), 'warm'))]),
 shot(A('k6', pad=-.35), 'crd', (1.04, 1.07), '70% 50%', [st('c', far('k6'), A('k6', 'budget', -.12)), st('d', A('k6', 'budget', -.12))]),
 shot(A('k6', 'आप', -.30), 'kajs', (1.03, 1.06), '50% 40%', [KA((far('k6'), 'ask'), (A('k6', 'spend', -.1), 'smile'))]),
 # wait after every question, listen more than you speak
 shot(A('e2', pad=-.50), 'lst', (1, 1.06), '50% 45%', [KA((far('e2'), 'calm'), (A('e2', 'सुनिए', -.1), 'warm')), SR((far('e2'), 'calm'), (A('e2', 'सुनिए', -.1), 'warm'), (A('e2', 'ज़्यादा', -.1), 'smile'))], [chip(A('e2', 'जितना', -.05), 'Bolna kam, sunna zyada')]),
 # permission first, then the note
 shot(A('e3', pad=-.45), 'rec', (1, 1.04), '50% 45%'),
 shot(A('k7', pad=-.35), 'kajs', (1.03, 1.07), '50% 40%', [KA((far('k7'), 'ask'), (A('k7', 'सकती', -.1), 'warm'))]),
 shot(A('k7', 'ताकि', -.20), 'rec', (1.03, 1.08), '50% 50%', [st('a', A('k7', 'ताकि', .05), A('k7', 'आपको', -.12)), st('b', A('k7', 'आपको', -.12), A('k7', 'बताना', -.12)), st('c', A('k7', 'बताना', -.12))]),
 # she writes her answers
 shot(A('c1', pad=-.65), 'ans', (1, 1.05), '40% 40%', ANS([(A('c1', 'Stage', -.05), 'a1', .95), (A('c1', 'skin', -.10), 'a2', .95), (A('c1', 'Budget', .0), 'b1', 1.25)], first=A('c1', 'लिखकर', -.10), away=A('c1', E, .20)), fade=True),
 # every ingredient on the label, and a cream without almond
 shot(A('c2', pad=-.50), 'ing', (1, 1.05), '50% 50%', [st('a', A('c2', 'label', .10)), st('b', A('c2', 'सारे', .05)), st('c', A('c2', 'पढ़े', -.05)), st('d', A('c2', 'जिसमें', -.05))]),
 shot(A('c3', pad=-.45), 'give', (1, 1.06), '50% 45%', [KA((far('c3'), 'calm'), (A('c3', 'बिना', -.1), 'warm'), (A('c3', 'सुनना', -.1), 'smile')), SR((far('c3'), 'calm'), (A('c3', 'बिना', .0), 'warm'), (A('c3', 'सुनना', .1), 'smile'))]),
 # today's practice
 shot(A('g1', pad=-.75), 'prac', (1, 1.05), '50% 50%', [st(n, A('g1', w, -.10), A('g1', x, -.10)) for n, w, x in (('a', 'Concern', 'routine'), ('b', 'routine', 'allergies'), ('c', 'allergies', 'budget'))] + [st('d', A('g1', 'budget', -.10))], fade=True),
 # she comes back, with her voice
 shot(A('j1', pad=-1.05), 'talk3', (1.12, 1.06), '60% 50%', [KA((far('j1'), 'smile')), SRS((far('j1'), 'smile'), (A('j1', 'आवाज़', -.1), 'warm'))], fade=True),
 shot(A('s1', pad=-.35), 'shrt', (1, 1.05), '50% 40%', [SRS((far('s1'), 'smile'), (A('s1', 'दिन', -.1), 'warm'), (A('s1', 'जमा', -.1), 'smile'))]),
 shot(A('s1', 'पहले', -.25), 'talk3', (1.04, 1.09), '50% 45%', [KA((far('s1'), 'calm'), (A('s1', 'फिर', -.1), 'warm')), SRS((far('s1'), 'smile'), (A('s1', 'सुनाती', -.1), 'warm'))]),
 shot(A('s1', 'फिर', -.25), 'shrt', (1.05, 1.10), '50% 40%', [SRS((far('s1'), 'warm'), (A('s1', 'फिर', -.1, n=2), 'smile'))]),
 # three minutes: 500 words from the customer, 0 from her
 shot(A('j2', pad=-.45), 'talk3', (1, 1.05), '50% 30%', [KA((far('j2'), 'warm'), (A('j2', E, -.3), 'smile')), SRS((far('j2'), 'smile'), (A('j2', E, .1), 'ask')), st('w', A('j2', 'five', -.12), A('j2', 'एक', -.10)), st('wz', A('j2', 'एक', -.12))]),
 shot(A('s2', pad=-.35), 'shrt', (1.02, 1.05), '50% 40%', [SRS((far('s2'), 'ask'))]),
 shot(A('s2', E, .12), 'kajp', (1, 1.05), '50% 50%', [KA((far('s2'), 'calm'), (A('s2', E, .7), 'warm'), (A('s2', E, 1.3), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "The Three-Minute Consultation", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kajal": "Rhea", "Shruti ji": "Kahani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
