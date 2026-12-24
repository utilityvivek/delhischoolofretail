#!/usr/bin/env python3
# Jewellery: Sell With Trust, lesson 7: "Show It Safely"
# In the evening the guard comes into the store with the store's own diamond ring in his pocket. In the morning Nikhil had put two trays in front of Mohan ji without a count ("aap toh apne hain") and turned round to bring him a glass of water. All day he then suspected every stranger, and never the one he trusts.
# It was a drill with Harpreet's permission. Counting is not doubt: it protects everybody from doubt. Next day: "Pehle, tray lock. Phir, paani."
# python3 lessons/jew7.py [order]
from lessonkit import *
SLUG = 'show-it-safely'
narrator_1 = V('narrator', None, 'narrator')
mohan_1 = V('mohan', 'Mohan ji', 'mohan')
nikhil_1 = V('nikhil', 'Nikhil', 'nikhil')
narrator_2 = V('narrator', None, 'narrator2')
nikhil_2 = V('nikhil', 'Nikhil', 'nikhil2')
mohan_2 = V('mohan', 'Mohan ji', 'mohan2')
narrator_3 = V('narrator', None, 'narrator3')
narrator_4 = V('narrator', None, 'narrator4')
nikhil_3 = V('nikhil', 'Nikhil', 'nikhil3')
mohan_3 = V('mohan', 'Mohan ji', 'mohan3')
lines = [
 narrator_1('a1', 'शाम को, store में, एक security guard आया।', 'Shaam ko, store mein, ek security guard aaya.', 0.9),
 narrator_1('a2', 'और उसकी जेब में, हमारी ही, diamond ring थी।', 'Aur uski jeb mein, hamari hi, diamond ring thi.', 0.8),
 mohan_1('m1', 'निखिल बेटा, यह ring, सुबह eleven बजे से, मेरी जेब में है।', 'Nikhil beta, yeh ring, subah 11 baje se, meri jeb mein hai.', 1.0),
 narrator_1('b1', 'सुबह, मोहन जी, अपनी बेटी के लिए, ring देखने आए थे। निखिल, उन्हें रोज़, good morning कहता है।', 'Subah, Mohan ji, apni beti ke liye, ring dekhne aaye the. Nikhil, unhe roz, good morning kehta hai.', 1.7),
 nikhil_1('n1', 'मोहन जी, आप तो, अपने हैं। आराम से देखिए।', 'Mohan ji, aap toh, apne hain. Aaram se dekhiye.', 0.9),
 narrator_1('b2', 'उसने, two trays, एक साथ रख दीं। और count, नहीं किया। अपनों के सामने, count क्यों करना?', 'Usne, 2 trays, ek saath rakh di. Aur count, nahi kiya. Apnon ke saamne, count kyun karna?', 0.9),
 mohan_1('m2', 'बेटा, एक glass पानी मिलेगा?', 'Beta, ek glass paani milega?', 1.0),
 narrator_2('b3', 'निखिल, पानी लेने के लिए मुड़ा। सिर्फ़, five seconds के लिए।', 'Nikhil, paani lene ke liye muda. Sirf, 5 seconds ke liye.', 0.9),
 narrator_2('b4', 'शाम को, tray में, एक ring कम थी।', 'Shaam ko, tray mein, ek ring kam thi.', 1.6),
 narrator_2('b5', 'निखिल ने, पूरे दिन के customers को, याद किया। और एक-एक पर, doubt किया।', 'Nikhil ne, poore din ke customers ko, yaad kiya. Aur ek-ek par, doubt kiya.', 1.6),
 narrator_2('b6', 'सिर्फ़ एक नाम, उसने, नहीं सोचा।', 'Sirf ek naam, usne, nahi socha.', 1.0),
 nikhil_2('n2', 'मोहन जी, आपने?', 'Mohan ji, aapne?', 1.7),
 mohan_2('m3', 'Harpreet सर की permission से, बेटा। यह, एक drill थी।', 'Harpreet sir ki permission se, beta. Yeh, ek drill thi.', 1.1),
 mohan_2('m4', 'मैंने, कुछ नहीं किया। मैंने सिर्फ़, एक glass पानी माँगा।', 'Maine, kuch nahi kiya. Maine sirf, ek glass paani maanga.', 1.0),
 mohan_2('m5', 'आज आपने, कितने innocent लोगों पर doubt किया? सुबह count करते, तो किसी पर, नहीं करना पड़ता।', 'Aaj aapne, kitne innocent logon par doubt kiya? Subah count karte, toh kisi par, nahi karna padta.', 1.4),
 narrator_3('b7', 'Count, doubt नहीं है। Count, सबको, doubt से बचाता है।', 'Count, doubt nahi hai. Count, sabko, doubt se bachata hai.', 1.6),
 narrator_3('e1', 'Rule one। एक time पर, सिर्फ़ एक tray।', 'Rule 1. Ek time par, sirf ek tray.', 1.3),
 narrator_3('e2', 'Rule two। Three pieces दिखाए, तो बोलिए, three। वापस आए, तो फिर गिनिए। One, two, three।', 'Rule 2. 3 pieces dikhaye, toh boliye, 3. Wapas aaye, toh phir giniye. 1, 2, 3.', 0.8),
 narrator_3('e3', 'Rule three। Tray को, हर बार lock कीजिए। Tray open है, तो मुड़िए मत।', 'Rule 3. Tray ko, har baar lock kijiye. Tray open hai, toh mudiye mat.', 0.8),
 narrator_3('e4', 'Rule four। High-value set के लिए, two people। एक दिखाए, और एक count करे।', 'Rule 4. High-value set ke liye, 2 people. Ek dikhaye, aur ek count kare.', 0.8),
 narrator_3('g1', 'आज, एक colleague को, three pieces दिखाइए। पूरे count के साथ।', 'Aaj, ek colleague ko, 3 pieces dikhaiye. Poore count ke saath.', 1.2),
 narrator_4('h1', 'अगले दिन, मोहन जी, फिर आए।', 'Agle din, Mohan ji, phir aaye.', 1.7),
 nikhil_3('n3', 'मोहन जी, three rings। One, two, three।', 'Mohan ji, 3 rings. 1, 2, 3.', 0.9),
 mohan_3('m6', 'बेटा, एक glass पानी मिलेगा?', 'Beta, ek glass paani milega?', 1.3),
 nikhil_3('n4', 'ज़रूर, मोहन जी। पहले, tray lock। फिर, पानी।', 'Zaroor, Mohan ji. Pehle, tray lock. Phir, paani.', 1.2),
 mohan_3('m7', 'शाबाश, बेटा। अब, सच में, Anjali के लिए, ring दिखाइए।', 'Shabash, beta. Ab, sach mein, Anjali ke liye, ring dikhaiye.', 1.8),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'mohan': 'xZp4zaaBzoWhWxxrcAij', 'nikhil': 'sd5bV3QomAJtiGe812sZ'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'm1': '[calm] ', 'b1': '[warmly] ', 'n1': '[warmly] ', 'b2': '[calm] ', 'm2': '[warmly] ', 'b3': '[calm] ', 'b4': '[calm] ', 'b5': '[calm] ', 'b6': '[calm] ', 'n2': '[calm] ', 'm3': '[calm] ', 'm4': '[calm] ', 'm5': '[warmly] ', 'b7': '[calm] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[confident] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'n3': '[confident] ', 'm6': '[warmly] ', 'n4': '[warmly] ', 'm7': '[warmly] '}
record(SLUG, lines, VO, TAG)
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "Show It Safely", "course": "Jewellery", "lessonLabel": "Jewellery: Sell With Trust", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Mohan ji": "Danish", "Nikhil": "Dishant", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
