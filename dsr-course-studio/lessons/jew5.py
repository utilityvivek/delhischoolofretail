#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 5: "Old Gold Exchange"
# A ring with a message in it will be melted in ten minutes. Vikram tests old gold behind a closed door, out of kindness: nobody should have to watch memories melt. Sunita ji's wedding bangles are gone when she asks for them: "Main, unhe, ek baar aur, dekhna chahti thi."
# Next day he does everything in front of Joshi ji, and so the 10x glass finds what the old postman never read in 35 years, because he never wore his wife's ring on duty: "Ghar, jaldi aaiye."
# python3 lessons/jew5.py [order]
from lessonkit import *
SLUG = 'old-gold-exchange'
narrator_1 = V('narrator', None, 'narrator')
vikram_1 = V('vikram', 'Vikram', 'vikram')
sunita_1 = V('sunita', 'Sunita ji', 'sunita')
narrator_2 = V('narrator', None, 'narrator2')
joshi_1 = V('joshi', 'Joshi ji', 'joshi')
vikram_2 = V('vikram', 'Vikram', 'vikram2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
vikram_3 = V('vikram', 'Vikram', 'vikram3')
joshi_2 = V('joshi', 'Joshi ji', 'joshi2')
lines = [
 narrator_1('a1', 'इस पुरानी ring के अंदर, एक message है।', 'Is purani ring ke andar, ek message hai.', 0.9),
 narrator_1('a2', 'और ten minutes बाद, यह ring, melt होने वाली है।', 'Aur 10 minute baad, yeh ring, melt hone waali hai.', 0.8),
 narrator_1('b1', 'विक्रम सर, पुराना gold, हमेशा, अंदर वाले room में test करते थे।', 'Vikram sir, purana gold, hamesha, andar waale room mein test karte the.', 1.5),
 narrator_1('b2', 'उन्हें लगता था, अपनी यादों को melt होते देखना, customer के लिए, मुश्किल होगा।', 'Unhe lagta tha, apni yaadon ko melt hote dekhna, customer ke liye, mushkil hoga.', 0.8),
 narrator_1('b3', 'कल, सुनीता जी, अपनी शादी के bangles लेकर आई थीं।', 'Kal, Sunita ji, apni shaadi ke bangles lekar aayi thin.', 1.1),
 vikram_1('v1', "Ma'am, weight, purity, value। सब, इस paper पर लिखा है।", "Ma'am, weight, purity, value. Sab, is paper par likha hai.", 0.8),
 sunita_1('s1', 'और मेरे bangles?', 'Aur mere bangles?', 0.9),
 vikram_1('v2', "Ma'am, वह, melt हो गए।", "Ma'am, woh, melt ho gaye.", 0.9),
 sunita_1('s2', 'हिसाब, सही होगा, बेटा। पर मैं, उन्हें, एक बार और, देखना चाहती थी।', 'Hisaab, sahi hoga, beta. Par main, unhe, ek baar aur, dekhna chahti thi.', 1.5),
 narrator_2('b4', 'Paper पर, सब सही था। पर सुनीता जी ने, कुछ देखा नहीं था।', 'Paper par, sab sahi tha. Par Sunita ji ne, kuch dekha nahi tha.', 2.0),
 narrator_2('c1', 'आज, जोशी जी आए। एक पुरानी chain, और एक ring लेकर।', 'Aaj, Joshi ji aaye. Ek purani chain, aur ek ring lekar.', 1.5),
 joshi_1('j1', 'घर में, अब इन्हें पहनने वाला, कोई नहीं है, बेटा।', 'Ghar mein, ab inhe pehanne waala, koi nahi hai, beta.', 0.8),
 vikram_2('v3', 'Sir, आज, सब कुछ, आपके सामने होगा।', 'Sir, aaj, sab kuch, aapke saamne hoga.', 1.0),
 narrator_3('e1', 'पहले, scale zero कीजिए। फिर weight, customer के सामने। और उसी time, लिख लीजिए।', 'Pehle, scale zero kijiye. Phir weight, customer ke saamne. Aur usi time, likh lijiye.', 1.2),
 narrator_3('e2', 'फिर, purity test। Machine की screen, customer की तरफ़ रखिए।', 'Phir, purity test. Machine ki screen, customer ki taraf rakhiye.', 0.8),
 narrator_3('e3', 'Stones और filling, gold नहीं हैं। इन्हें अलग कीजिए, weigh कीजिए, और sheet पर लिखिए।', 'Stones aur filling, gold nahi hain. Inhe alag kijiye, weigh kijiye, aur sheet par likhiye.', 0.8),
 narrator_3('e4', 'Melting, वापस नहीं हो सकती। इसलिए, पहले, customer से approval लीजिए।', 'Melting, wapas nahi ho sakti. Isliye, pehle, customer se approval lijiye.', 0.8),
 narrator_3('e5', 'Melting के बाद, फिर से weight। जितना कम हुआ, उसका reason समझाइए, और लिखिए।', 'Melting ke baad, phir se weight. Jitna kam hua, uska reason samjhaiye, aur likhiye.', 0.8),
 vikram_2('v4', 'Sir, chain हो गई। अब, यह ring।', 'Sir, chain ho gayi. Ab, yeh ring.', 1.4),
 narrator_4('b5', 'विक्रम सर ने, ring को, ten x glass से देखा। और रुक गए।', 'Vikram sir ne, ring ko, 10x glass se dekha. Aur ruk gaye.', 1.0),
 vikram_3('v5', 'Sir, इसके अंदर, कुछ लिखा है।', 'Sir, iske andar, kuch likha hai.', 1.4),
 joshi_1('j2', 'मेरी wife ने दी थी। मैंने, कभी पहनी ही नहीं। डर था, duty पर, कहीं गिर न जाए।', 'Meri wife ne di thi. Maine, kabhi pehni hi nahi. Darr tha, duty par, kahin gir na jaaye.', 1.0),
 vikram_3('v6', 'लिखा है, घर, जल्दी आइए।', 'Likha hai, ghar, jaldi aaiye.', 1.5),
 narrator_4('b6', 'Thirty-five years, जोशी जी ने, सबके messages deliver किए। अपना message, कभी पढ़ा ही नहीं।', '35 saal, Joshi ji ne, sabke messages deliver kiye. Apna message, kabhi padha hi nahi.', 2.6),
 joshi_2('j3', 'मैं, रोज़, देर से घर आता था, बेटा।', 'Main, roz, der se ghar aata tha, beta.', 1.2),
 narrator_4('b7', 'यही test, अंदर वाले room में होता, तो यह message भी, melt हो जाता।', 'Yahi test, andar waale room mein hota, toh yeh message bhi, melt ho jaata.', 1.6),
 narrator_3('g1', 'आज, एक old gold exchange, paper पर लिखिए। हर weight, और हर deduction का reason। एक colleague के साथ।', 'Aaj, ek old gold exchange, paper par likhiye. Har weight, aur har deduction ka reason. Ek colleague ke saath.', 1.3),
 narrator_4('h1', 'Chain, exchange हो गई। Ring, melt नहीं हुई।', 'Chain, exchange ho gayi. Ring, melt nahi hui.', 1.7),
 joshi_2('j4', 'थोड़ा late है, बेटा। पर message, deliver हो गया।', 'Thoda late hai, beta. Par message, deliver ho gaya.', 1.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'vikram': 'qDuRKMlYmrm8trt5QyBn', 'sunita': 'JSZ6mrlwqYAjKBo9OVaS', 'joshi': 'iBRcUZbbi4hxPMzDCm71'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'v1': '[calm] ', 's1': '[warmly] ', 'v2': '[calm] ', 's2': '[calm] ', 'b4': '[calm] ', 'c1': '[warmly] ', 'j1': '[calm] ', 'v3': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'v4': '[calm] ', 'b5': '[calm] ', 'v5': '[calm] ', 'j2': '[calm] ', 'v6': '[warmly] ', 'b6': '[calm] ', 'j3': '[calm] ', 'b7': '[calm] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'j4': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Old Gold Exchange", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Vikram": "Vikram", "Sunita ji": "AB", "Joshi ji": "Joshi", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
