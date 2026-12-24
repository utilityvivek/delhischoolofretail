#!/usr/bin/env python3
# Beauty: Match, Don't Push, lesson 4: "Clean Testers, Clean Hands"
# The store closes, the lights go off, and on the glass of the door a small hand is glowing. In the morning Vikram had put harmless training powder on the cap of one lipstick tester; in blue light the store shows the whole day. Ritu saw a customer use the tester straight on her lips and said nothing: saying no felt rude.
# The small hand is Pihu's. She never saw a tester. Ritu had only given her a toffee. A week later: "Store band hua. Lights off huin. Aur kuch nahi chamka."
# python3 lessons/bea4.py [order]
from lessonkit import *
SLUG = 'clean-testers-clean-hands'
narrator_1 = V('narrator', None, 'narrator')
ritu_1 = V('ritu', 'Ritu', 'ritu')
vikram_1 = V('vikram', 'Vikram', 'vikram')
narrator_2 = V('narrator', None, 'narrator2')
pihu_1 = V('pihu', 'Pihu', 'pihu')
vikram_2 = V('vikram', 'Vikram', 'vikram2')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
lines = [
 narrator_1('a1', 'Store बंद हुआ। Lights off हुईं। और दरवाज़े के glass पर, एक छोटा हाथ, चमक रहा था।', 'Store band hua. Lights off huin. Aur darwaze ke glass par, ek chhota haath, chamak raha tha.', 0.9),
 ritu_1('r1', 'Sir, यह, किसका हाथ है?', 'Sir, yeh, kiska haath hai?', 1.0),
 vikram_1('v1', 'सुबह, मैंने, एक lipstick tester की cap पर, training powder लगाया था। Harmless powder, जो सिर्फ़, blue light में दिखता है।', 'Subah, maine, ek lipstick tester ki cap par, training powder lagaya tha. Harmless powder, jo sirf, blue light mein dikhta hai.', 0.9),
 narrator_1('b1', 'Blue light में, store ने, पूरा दिन, दिखा दिया।', 'Blue light mein, store ne, poora din, dikha diya.', 1.3),
 narrator_1('b2', 'सुबह, एक customer ने, वही tester, सीधा अपने lips पर लगाया था।', 'Subah, ek customer ne, wahi tester, seedha apne lips par lagaya tha.', 1.0),
 ritu_1('r5', 'Sir, मैंने देखा था। पर customer को रोकना, मुझे, rude लगा।', 'Sir, maine dekha tha. Par customer ko rokna, mujhe, rude laga.', 0.9),
 narrator_1('b3', 'Powder, cap से, ऋतु के हाथ पर आया। हाथ से, billing counter पर। और वहाँ से, उसके चाय के cup पर।', 'Powder, cap se, Ritu ke haath par aaya. Haath se, billing counter par. Aur wahan se, uske chai ke cup par.', 1.0),
 ritu_1('r2', 'पर Sir, इतना छोटा हाथ?', 'Par sir, itna chhota haath?', 1.2),
 narrator_2('b4', 'दोपहर को, पीहू, अपनी Mumma के साथ आई थी। उसने, कोई tester, देखा भी नहीं था।', 'Dopahar ko, Pihu, apni Mumma ke saath aayi thi. Usne, koi tester, dekha bhi nahi tha.', 1.3),
 narrator_2('b5', 'ऋतु ने उसे, सिर्फ़, एक toffee दी थी।', 'Ritu ne use, sirf, ek toffee di thi.', 0.9),
 pihu_1('p1', 'Thank you, ऋतु दीदी!', 'Thank you, Ritu didi!', 0.8),
 vikram_2('v2', 'यह, powder था, ऋतु। हर बार, powder नहीं होता।', 'Yeh, powder tha, Ritu. Har baar, powder nahi hota.', 2.4),
 narrator_2('b6', 'और lipstick का रास्ता, इससे भी छोटा है। एक customer से, सीधे next customer तक।', 'Aur lipstick ka raasta, isse bhi chhota hai. Ek customer se, seedhe next customer tak.', 0.9),
 ritu_2('r3', 'पर Sir, मैं, customer को, मना कैसे करूँ?', 'Par sir, main, customer ko, mana kaise karun?', 1.0),
 vikram_2('v3', 'मना मत कीजिए। कुछ बेहतर, offer कीजिए।', 'Mana mat kijiye. Kuch behtar, offer kijiye.', 0.8),
 ritu_3('r4', "Ma'am, मैं आपके लिए, fresh applicator लाती हूँ।", "Ma'am, main aapke liye, fresh applicator laati hoon.", 1.3),
 narrator_3('e1', 'First। हर customer से पहले, अपने hands clean कीजिए।', 'First. Har customer se pehle, apne hands clean kijiye.', 1.2),
 narrator_3('e2', 'Second। हर customer को, fresh applicator दीजिए। Lipstick, कभी सीधे lips पर नहीं। Eye product, कभी सीधे eyes पर नहीं।', 'Second. Har customer ko, fresh applicator dijiye. Lipstick, kabhi seedhe lips par nahi. Eye product, kabhi seedhe eyes par nahi.', 0.8),
 narrator_3('e3', 'Third। No double dipping। Used applicator, tester को, दोबारा touch नहीं करता।', 'Third. No double dipping. Used applicator, tester ko, dobara touch nahi karta.', 0.8),
 narrator_3('e4', 'Fourth। जिस दिन tester open हो, उसी दिन, उस पर, opening date लिखिए।', 'Fourth. Jis din tester open ho, usi din, us par, opening date likhiye.', 0.8),
 narrator_3('e5', 'किसी ने, tester, सीधा skin पर लगाया हो, तो उसे, तुरंत stand से हटा दीजिए।', 'Kisi ne, tester, seedha skin par lagaya ho, toh use, turant stand se hata dijiye.', 0.8),
 narrator_3('g1', 'आज, एक tester stand, clean कीजिए। और हर tester पर, opening date लिखिए।', 'Aaj, ek tester stand, clean kijiye. Aur har tester par, opening date likhiye.', 1.3),
 narrator_4('j0', 'उस दिन से, ऋतु ने, हर customer को, fresh applicator offer किया। किसी ने, बुरा नहीं माना।', 'Us din se, Ritu ne, har customer ko, fresh applicator offer kiya. Kisi ne, bura nahi maana.', 1.6),
 narrator_4('j1', 'One week बाद, विक्रम ने, वही powder, फिर लगाया। किसी को, बताए बिना।', '1 week baad, Vikram ne, wahi powder, phir lagaya. Kisi ko, bataye bina.', 1.1),
 narrator_4('j2', 'Store बंद हुआ। Lights off हुईं।', 'Store band hua. Lights off huin.', 1.2),
 narrator_4('j3', 'और, कुछ नहीं चमका।', 'Aur, kuch nahi chamka.', 2.4),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'vikram': 'qDuRKMlYmrm8trt5QyBn', 'pihu': 'nUX4UWK0Tf1qh5zvFZWR'}
TAG = {'a1': '[calm] ', 'r1': '[serious] ', 'v1': '[calm] ', 'b1': '[calm] ', 'b2': '[calm] ', 'r5': '[serious] ', 'b3': '[calm] ', 'r2': '[serious] ', 'b4': '[warmly] ', 'b5': '[warmly] ', 'p1': '[warmly] ', 'v2': '[calm] ', 'b6': '[calm] ', 'r3': '[serious] ', 'v3': '[warmly] ', 'r4': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'e5': '[confident] ', 'g1': '[confident] ', 'j0': '[warmly] ', 'j1': '[warmly] ', 'j2': '[calm] ', 'j3': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Clean Testers, Clean Hands", "course": "Beauty", "lessonLabel": "Beauty: Match, Don't Push", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Vikram": "Vikram", "Pihu": "Mini", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
