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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "The Three-Minute Consultation", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Kajal": "Rhea", "Shruti ji": "Kahani", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
