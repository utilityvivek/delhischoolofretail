#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 1: "Gold in Plain Words"
# At a family function Bua ji reads the new bride's ring through her glasses: "750? Gold toh 916 hota hai. Yeh kam waala hai." The ring was a gift of the bride's father. In the store she had asked what 750 means,
# and Dev was ashamed to say that he did not know. Next day Bua ji comes herself, with a box of 24 laddoos, and Dev explains karat with it. On Sunday she puts the ring back on Nandini's finger and explains the laddoos to everybody.
# python3 lessons/jew1.py [order]
from lessonkit import *
SLUG = 'gold-in-plain-words'
narrator_1 = V('narrator', None, 'narrator')
bua_1 = V('bua', 'Bua ji', 'bua')
nandini_1 = V('nandini', 'Nandini', 'nandini')
dev_1 = V('dev', 'Dev', 'dev')
narrator_2 = V('narrator', None, 'narrator2')
bua_2 = V('bua', 'Bua ji', 'bua2')
dev_2 = V('dev', 'Dev', 'dev2')
narrator_3 = V('narrator', None, 'narrator3')
dev_3 = V('dev', 'Dev', 'dev3')
bua_3 = V('bua', 'Bua ji', 'bua3')
narrator_4 = V('narrator', None, 'narrator4')
bua_4 = V('bua', 'Bua ji', 'bua4')
lines = [
 narrator_1('a1', 'नई bride की ring को, बुआ जी ने, चश्मा लगाकर पढ़ा।', 'Nayi bride ki ring ko, Bua ji ne, chashma lagakar padha.', 0.9),
 narrator_1('a2', 'और जो number उन्होंने पढ़ा, उससे, पूरा घर चुप हो गया।', 'Aur jo number unhone padha, usse, poora ghar chup ho gaya.', 0.7),
 bua_1('k1', 'Seven fifty? बेटा, gold तो, nine one six होता है। यह तो, कम वाला है।', '750? Beta, gold toh, 916 hota hai. Yeh toh, kam waala hai.', 0.8),
 narrator_1('b1', 'यह ring, नंदिनी को, उसके papa ने दी थी।', 'Yeh ring, Nandini ko, uske papa ne di thi.', 1.2),
 narrator_1('b2', 'और यही question, उसने, store में भी पूछा था।', 'Aur yahi question, usne, store mein bhi poocha tha.', 0.8),
 nandini_1('n1', 'यह seven fifty, क्या होता है?', 'Yeh 750, kya hota hai?', 0.8),
 dev_1('d1', "कुछ नहीं, ma'am। सिर्फ़, एक number है।", "Kuch nahi, ma'am. Sirf, ek number hai.", 0.8),
 narrator_1('b3', 'Dev को, सच में पता नहीं था। और customer के सामने, यह कहने में, उसे शर्म आई।', 'Dev ko, sach mein pata nahi tha. Aur customer ke saamne, yeh kehne mein, use sharm aayi.', 1.0),
 narrator_2('b4', 'उस शाम, papa ने phone पर पूछा, ring कैसी लगी? नंदिनी ने कहा, बहुत अच्छी।', 'Us shaam, papa ne phone par poocha, ring kaisi lagi? Nandini ne kaha, bahut achhi.', 1.3),
 narrator_2('b5', 'और ring का box, बंद कर दिया।', 'Aur ring ka box, band kar diya.', 0.8),
 narrator_2('c1', 'अगले दिन, store में, नंदिनी नहीं आई। बुआ जी आईं। लड्डू के box के साथ।', 'Agle din, store mein, Nandini nahi aayi. Bua ji aayin. Laddoo ke box ke saath.', 2.0),
 bua_2('k2', 'बेटा, हमारी बहू को, कम वाला gold, किसने दिया?', 'Beta, hamari bahu ko, kam waala gold, kisne diya?', 0.8),
 dev_2('d2', 'मैंने, बुआ जी। उस दिन, मुझे इस number का मतलब, नहीं पता था। और यह बात, मैंने बताई नहीं।', 'Maine, Bua ji. Us din, mujhe is number ka matlab, nahi pata tha. Aur yeh baat, maine batayi nahi.', 1.1),
 dev_2('d3', 'आज, मुझे पता है। क्या मैं, आपका लड्डू का box, use कर सकता हूँ?', 'Aaj, mujhe pata hai. Kya main, aapka laddoo ka box, use kar sakta hoon?', 0.8),
 dev_2('d4', 'इसमें, twenty-four लड्डू हैं। मान लीजिए, सब pure gold हैं। तो यह, twenty-four karat है।', 'Ismein, 24 laddoo hain. Maan lijiye, sab pure gold hain. Toh yeh, 24 karat hai.', 1.2, off=True),
 dev_2('d5', 'अब, twenty-two gold के, और two, दूसरे metal के। यह, twenty-two karat है।', 'Ab, 22 gold ke, aur 2, doosre metal ke. Yeh, 22 karat hai.', 0.8, off=True),
 narrator_3('e1', 'इसीलिए, twenty-two karat पर, nine one six लिखा होता है। मतलब, हर one thousand parts में, nine hundred sixteen parts, gold।', 'Isiliye, 22 karat par, 916 likha hota hai. Matlab, har 1000 parts mein, 916 parts, gold.', 0.8),
 dev_3('d6', 'और eighteen gold के, six दूसरे metal के। यह, eighteen karat है। Number, seven fifty।', 'Aur 18 gold ke, 6 doosre metal ke. Yeh, 18 karat hai. Number, 750.', 0.8, off=True),
 bua_2('k3', 'तो six लड्डू, कम क्यों कर दिए?', 'Toh 6 laddoo, kam kyun kar diye?', 0.9),
 dev_3('d7', 'क्योंकि gold, जितना pure, उतना soft। इस ring में, diamond है। और diamond के लिए, strong gold चाहिए।', 'Kyunki gold, jitna pure, utna soft. Is ring mein, diamond hai. Aur diamond ke liye, strong gold chahiye.', 0.8, off=True),
 bua_3('k4', 'मतलब, यह कम वाली, नहीं है?', 'Matlab, yeh kam waali, nahi hai?', 1.0),
 dev_3('d8', 'नहीं, बुआ जी। यह, सही वाली है।', 'Nahi, Bua ji. Yeh, sahi waali hai.', 0.9),
 narrator_3('e2', 'Twenty-four karat, nine ninety-five। सबसे pure, और सबसे soft। Coins और bars के लिए।', '24 karat, 995. Sabse pure, aur sabse soft. Coins aur bars ke liye.', 1.4),
 narrator_3('e3', 'Twenty-three, nine fifty-eight। और twenty-two, nine one six। Plain bangles और necklace के लिए।', '23, 958. Aur 22, 916. Plain bangles aur necklace ke liye.', 0.7),
 narrator_3('e4', 'Twenty, eight thirty-three। और eighteen, seven fifty। Diamond वाली jewellery के लिए।', '20, 833. Aur 18, 750. Diamond waali jewellery ke liye.', 0.7),
 narrator_3('e5', 'और fourteen, five eighty-five। Light weight, और रोज़ पहनने के लिए।', 'Aur 14, 585. Light weight, aur roz pehanne ke liye.', 0.7),
 narrator_3('e6', "और अगर answer नहीं पता, तो कहिए। Ma'am, मैं अभी पूछकर, आपको बताता हूँ।", "Aur agar answer nahi pata, toh kahiye. Ma'am, main abhi poochkar, aapko batata hoon.", 1.0),
 narrator_3('g1', 'आज, एक colleague को, twenty-two karat और eighteen karat समझाइए। हर एक, twenty seconds में।', 'Aaj, ek colleague ko, 22 karat aur 18 karat samjhaiye. Har ek, 20 seconds mein.', 1.3),
 narrator_4('h1', 'Sunday को, बुआ जी ने, वही ring, पूरे घर के सामने, नंदिनी को पहनाई।', 'Sunday ko, Bua ji ne, wahi ring, poore ghar ke saamne, Nandini ko pehnaayi.', 1.7),
 bua_4('k5', 'Ring में, कुछ कम नहीं था, बेटा। मुझे ही, कम पता था।', 'Ring mein, kuch kam nahi tha, beta. Mujhe hi, kam pata tha.', 1.0),
 bua_4('k6', 'और अब, सब लोग, यहाँ देखिए! इस box में, twenty-four लड्डू हैं।', 'Aur ab, sab log, yahan dekhiye! Is box mein, 24 laddoo hain.', 1.3),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'bua': 'wSMP2ehaozb5I36yi8vg', 'nandini': 'mg9npuuaf8WJphS6E0Rt', 'dev': 'ejEbxInt9RlLEamjv6DW'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'k1': '[confident] ', 'b1': '[calm] ', 'b2': '[calm] ', 'n1': '[warmly] ', 'd1': '[calm] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'c1': '[calm] ', 'k2': '[confident] ', 'd2': '[calm] ', 'd3': '[warmly] ', 'd4': '[confident] ', 'd5': '[confident] ', 'e1': '[confident] ', 'd6': '[confident] ', 'k3': '[calm] ', 'd7': '[warmly] ', 'k4': '[calm] ', 'd8': '[warmly] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'e6': '[calm] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k5': '[warmly] ', 'k6': '[confident] '}
record(SLUG, lines, VO, TAG)
BU, NA, DE, GO, SV, ME = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('bua', 'nandini', 'dev', 'gopal', 'savitri', 'meenal')]
SHOTS = [
 # she reads the ring aloud, and nobody says a word
 shot({'at': 'a1'}, 'buar', (1, 1.06), '50% 42%', [BU((far('a1'), 'calm'), (A('a1', 'चश्मा', .1), 'ask'))]),
 shot(A('a1', E, .15), 'band', (1, 1.06), '50% 42%'),
 shot(A('a2', 'उससे', -.20), 'famh', (1, 1.05), '50% 45%', [GO((far('a2'), 'smile'), (A('a2', 'चुप', -.25), 'worry')), SV((far('a2'), 'smile'), (A('a2', 'चुप', -.10), 'worry')), ME((far('a2'), 'smile'), (A('a2', 'चुप', .05), 'calm')), NA((far('a2'), 'smile'), (A('a2', 'चुप', .20), 'sad'))]),
 shot(A('k1', pad=-.50), 'buar', (1.02, 1.08), '50% 42%', [BU((far('k1'), 'ask'), (A('k1', 'gold', -.1), 'stern'))]),
 shot(A('k1', E, .10), 'nanh', (1, 1.05), '50% 40%', [NA((far('k1'), 'calm'), (A('k1', E, .35), 'sad'))]),
 # it was her father's gift
 shot(A('b1', 'नंदिनी', -.20), 'gift', (1, 1.07), '45% 50%'),
 # the same question, in the store
 shot(A('b2', pad=-.55), 'saleN', (1, 1.05), '48% 45%', [DE((far('b2'), 'smile')), NA((far('b2'), 'smile'), (A('b2', E, -.3), 'ask'))], fade=True),
 shot(A('n1', pad=-.45), 'nans', (1, 1.04), '50% 40%', [NA((far('n1'), 'ask'))]),
 shot(A('d1', pad=-.45), 'devc', (1, 1.04), '50% 40%', [DE((far('d1'), 'calm'), (A('d1', 'सिर्फ़', -.1), 'smile'))]),
 shot(A('b3', pad=-.55), 'devc', (1.05, 1.10), '50% 40%', [DE((far('b3'), 'calm'), (A('b3', 'सच', -.1), 'worry'))]),
 shot(A('b3', 'और', -.20), 'saleN', (1.06, 1.12), '42% 42%', [DE((far('b3'), 'worry')), NA((far('b3'), 'ask'), (A('b3', 'कहने', .0), 'calm'))]),
 # what she told her father
 shot(A('b4', pad=-.75), 'nanp', (1, 1.06), '50% 42%', [NA((far('b4'), 'smile'), (A('b4', 'कहा', .1), 'warm'), (A('b4', E, .15), 'sad'))], fade=True),
 shot(A('b5', pad=-.45), 'boxn', (1, 1.05), '50% 50%', [dict(k='seq', n='lid', keys=[A('b5', 'बंद', -.55, to=1, dur=1.0)])]),
 # Bua ji comes to the store, with sweets
 shot(A('c1', pad=-1.10), 'devc', (1, 1.05), '50% 40%', [DE((far('c1'), 'smile'), (A('c1', 'नहीं', -.1), 'worry'))], fade=True),
 shot(A('c1', 'बुआ', -.25), 'saleB', (1, 1.06), '55% 45%', [DE((far('c1'), 'worry')), BU((far('c1'), 'stern'))]),
 shot(A('k2', pad=-.45), 'buas', (1, 1.05), '50% 40%', [BU((far('k2'), 'stern'), (A('k2', 'किसने', -.1), 'ask'))]),
 shot(A('d2', pad=-.65), 'devc', (1.02, 1.08), '50% 40%', [DE((far('d2'), 'worry'), (A('d2', 'और', -.1), 'sad'))]),
 shot(A('d3', pad=-.50), 'saleB', (1.02, 1.06), '45% 45%', [DE((far('d3'), 'calm'), (A('d3', 'क्या', -.1), 'warm')), BU((far('d3'), 'stern'), (A('d3', 'लड्डू', .1), 'ask'))]),
 # 24 laddoos
 shot(A('d4', pad=-.75), 'lad', (1, 1.02), '0% 45%', [st('g24', A('d4', 'pure', -.10))]),
 shot(A('d5', pad=-.40), 'lad', (1.02, 1.03), '0% 45%', [st('g24', far('d5'), A('d5', 'two', -.10)), st('g22', A('d5', 'two', -.10))]),
 shot(A('e1', pad=-.45), 'dots', (1, 1.05), '50% 45%', [st('b', A('e1', 'nine', -.10, n=2))]),
 shot(A('d6', pad=-.45), 'lad', (1.0, 1.02), '0% 45%', [st('g22', far('d6'), A('d6', 'six', -.10)), st('g18', A('d6', 'six', -.10))]),
 shot(A('k3', pad=-.45), 'buas', (1.02, 1.05), '50% 40%', [BU((far('k3'), 'ask'))]),
 # soft and strong
 shot(A('d7', pad=-.45), 'soft24', (1, 1.05), '50% 50%', [dict(k='seq', n='p', keys=[A('d7', 'उतना', -.10, to=1, dur=.8)]), st('h', A('d7', 'इस', -.35))]),
 shot(A('d7', 'diamond', -.35), 'ringd', (1, 1.07), '50% 45%'),
 shot(A('k4', pad=-.55), 'buas', (1.02, 1.07), '50% 40%', [BU((far('k4'), 'worry'))]),
 shot(A('d8', pad=-.45), 'devc', (1.03, 1.08), '50% 40%', [DE((far('d8'), 'calm'), (A('d8', 'यह', -.1), 'warm'))]),
 # the five numbers, and what each is for
 shot(A('e2', pad=-.70), 'k24', (1, 1.05), '50% 45%', fade=True),
 shot(A('e3', pad=-.40), 'k22', (1, 1.03), '0% 50%'),
 shot(A('e4', pad=-.40), 'k18', (1, 1.03), '0% 50%'),
 shot(A('e5', pad=-.40), 'k14', (1, 1.05), '50% 45%'),
 shot(A('e6', pad=-.50), 'say1', (1, 1.05), '50% 45%'),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('a', A('g1', 'eighteen', -.10)), st('b', A('g1', 'हर', -.10))], fade=True),
 # on Sunday
 shot(A('h1', pad=-.90), 'ringon', (1, 1.07), '55% 45%', fade=True),
 shot(A('k5', pad=-.50), 'buac', (1, 1.05), '50% 40%', [BU((far('k5'), 'calm'), (A('k5', 'मुझे', -.1), 'warm'))]),
 shot(A('k5', E, .10), 'nanh', (1, 1.04), '50% 40%', [NA((far('k5'), 'warm'), (A('k5', E, .45), 'smile'))]),
 shot(A('k6', pad=-.35), 'buak', (1, 1.05), '50% 45%', [BU((far('k6'), 'smile'), (A('k6', 'box', -.1), 'warm'))]),
 # and now there are 23
 shot(A('k6', E, .45), 'ladh', (1, 1.05), '50% 50%', [st('m', A('k6', E, 1.15))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Gold in Plain Words", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Bua ji": "Dulari Didi", "Nandini": "Aisha", "Dev": "Dev", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
