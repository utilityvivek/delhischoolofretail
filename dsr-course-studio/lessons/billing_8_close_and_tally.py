#!/usr/bin/env python3
# Billing Without Losses, lesson 8: Close and Tally
# python3 lessons/billing_8_close_and_tally.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'close-and-tally'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
R1,R2=V('ritu','Ritu','ritu'),V('ritu','Ritu','ritu2');H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2')
lines=[
 N1('a1','छब्बीस दिन तक, इस ड्रॉअर का कैश बिल्कुल match हुआ।','26 din tak, is drawer ka cash bilkul match hua.',.9),
 N1('a2','एक रुपया भी कम नहीं। एक रुपया भी ज़्यादा नहीं।','Ek rupaya bhi kam nahi. Ek rupaya bhi zyada nahi.',.6),
 N1('a3','और इसी बात से, हरप्रीत सर को doubt हुआ।','Aur isi baat se, Harpreet sir ko doubt hua.',.8),
 N1('b1','यह काउंटर, रितु का था। पहले दिन closing में, दो सौ रुपये कम निकले।','Yeh counter, Ritu ka tha. Pehle din closing mein, 200 rupaye kam nikle.',1.3),
 N1('b2','रितु डर गई। उसने अपने पर्स से दो सौ रुपये, ड्रॉअर में रख दिए।','Ritu dar gayi. Usne apne purse se 200 rupaye, drawer mein rakh diye.',.7),
 N1('b3','फिर डेढ़ सौ। फिर तीन सौ पचास। हर बार, पैसे उसकी salary से गए।','Phir 150. Phir 350. Har baar, paise uski salary se gaye.',.8),
 N1('b4','उस महीने रितु ने, अपना lunch लाना भी बंद कर दिया था।','Us mahine Ritu ne, apna lunch laana bhi band kar diya tha.',1.0),
 H1('h1','रितु, कोई भी काउंटर, हर दिन perfect नहीं होता। सच बताइए, क्या हुआ है?','Ritu, koi bhi counter, har din perfect nahi hota. Sach bataiye, kya hua hai?',1.6),
 R1('r1','सर, मुझे डर था, कि सब मुझ पर doubt करेंगे।','Sir, mujhe dar tha, ki sab mujh par doubt karenge.',1.3),
 N2('c1','उस रात, हरप्रीत सर ने पूरे महीने की reports चेक कीं। कैश, UPI और card, तीनों अलग-अलग।','Us raat, Harpreet sir ne poore mahine ki reports check kin. Cash, UPI aur card, teenon alag-alag.',1.5),
 N2('c2','कैश match था। Card भी match था। पर UPI में, तीन हज़ार चार सौ रुपये extra थे।','Cash match tha. Card bhi match tha. Par UPI mein, 3,400 rupaye extra the.',.7),
 R1('r2','सर, मैंने भी, कुल तीन हज़ार चार सौ ही रखे थे।','Sir, maine bhi, kul 3,400 hi rakhe the.',1.2),
 N2('c3','पैसे कभी कम हुए ही नहीं थे। कुछ UPI payments, POS में ग़लती से cash mode में enter हुए थे।','Paise kabhi kam hue hi nahi the. Kuch UPI payments, POS mein galti se cash mode mein enter hue the.',1.3),
 N2('c4','जो पैसे कभी गुम ही नहीं हुए, रितु वो अपनी salary से भर रही थी।','Jo paise kabhi gum hi nahi hue, Ritu woh apni salary se bhar rahi thi.',1.0),
 H1('h2','अगर आप पहले दिन ही बता देतीं, तो यह mistake उसी दिन मिल जाती।','Agar aap pehle din hi bata detin, toh yeh mistake usi din mil jaati.',1.4),
 N3('d1','Closing के चार rules याद रखिए। Rule number one. पहले कैश count कीजिए। POS का expected अमाउंट, उसके बाद देखिए।','Closing ke 4 rules yaad rakhiye. Rule number one. Pehle cash count kijiye. POS ka expected amount, uske baad dekhiye.',1.6),
 N3('d2','Rule number two. कैश, UPI और card को, POS से अलग-अलग match कीजिए। अगर कैश कम है, और UPI उतना ही ज़्यादा, तो payment mode चेक कीजिए।','Rule number two. Cash, UPI aur card ko, POS se alag-alag match kijiye. Agar cash kam hai, aur UPI utna hi zyada, toh payment mode check kijiye.',1.0),
 N3('d3','Rule number three. जो भी difference हो, उसी दिन लिखिए, और supervisor को बताइए।','Rule number three. Jo bhi difference ho, usi din likhiye, aur supervisor ko bataiye.',1.0),
 N3('d4','Rule number four. अपने पैसों से, difference कभी पूरा मत कीजिए।','Rule number four. Apne paison se, difference kabhi poora mat kijiye.',1.0),
 N4('e1','Approval के बाद, हरप्रीत सर ने रितु को, उसके तीन हज़ार चार सौ रुपये वापस दिए।','Approval ke baad, Harpreet sir ne Ritu ko, uske 3,400 rupaye wapas diye.',1.6),
 N4('e2','और अगली रात, ड्रॉअर में सौ रुपये कम निकले।','Aur agli raat, drawer mein 100 rupaye kam nikle.',2.3),
 R2('r3','सर, आज सौ रुपये कम हैं। मैंने sheet में लिख दिया है।','Sir, aaj 100 rupaye kam hain. Maine sheet mein likh diya hai.',.9),
 H2('h3','बहुत अच्छा, रितु। यह इस महीने की, सबसे सही closing है।','Bahut achha, Ritu. Yeh is mahine ki, sabse sahi closing hai.',1.0),
 N4('f1','अपनी अगली शिफ़्ट पर, supervisor के साथ एक काउंटर close कीजिए। और एक difference, उन्हें समझाइए।','Apni agli shift par, supervisor ke saath ek counter close kijiye. Aur ek difference, unhe samjhaiye.',2.6),
 N4('f2','Billing without losses का मतलब, हर दिन perfect होना नहीं है।','Billing without losses ka matlab, har din perfect hona nahi hai.',1.2),
 N4('f3','इसका मतलब है, हर difference को, सच के साथ लिखना।','Iska matlab hai, har difference ko, sach ke saath likhna.',.7),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','a3':'[serious] ','b1':'[calm] ','b2':'[calm] ','b4':'[serious] ','c1':'[calm] ','c2':'[serious] ','c3':'[calm] ','c4':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','e1':'[warmly] ','e2':'[calm] ','f1':'[confident] ','f2':'[calm] ','f3':'[warmly] ','h1':'[calm] ','h2':'[warmly] ','h3':'[warmly] ','r1':'[calm] ','r2':'[calm] ','r3':'[confident] '}
record(SLUG, lines, VO, TAG)
far=lambda at: A(at,pad=-3); RI=lambda *m,**k: who_('ritu',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
SHOTS=[
 # 26 perfect days
 shot({'at':'a1'},'cal8',(1.07,1.12),'50% 0%',[st('c7',A('a1','छब्बीस',.0)),st('c14',A('a1','छब्बीस',.65)),st('c21',A('a1','छब्बीस',1.30)),st('c26',A('a1','छब्बीस',1.95))]),
 shot(A('a2',pad=-.35),'drawer8',(1,1.05),'50% 48%'),
 shot(A('a3',pad=-.40),'harsolo',(1,1.05),'48% 42%',[HA((far('a3'),'calm'))]),
 shot(A('a3','doubt',-.25),'cal8',(1.12,1.16),'50% 0%',[st('c26',far('a3'))]),
 # the first evening
 shot(A('b1',pad=-.80),'night8',(1,1.04),'50% 38%',[RI((far('b1'),'calm'))],fade=True),
 shot(A('b1','पहले',-.20),'kam',(1.02,1.07),'25% 40%',[st('one',A('b1','दो',-.10))]),
 shot(A('b2',pad=-.40),'ritu',(1,1.05),'50% 42%',[RI((far('b2'),'worry'))]),
 shot(A('b2','उसने',-.20),'purse',(1,1.05),'50% 50%',[thing('take',14,10,[A('b2','दो',-.1,x=1250,y=-60,dur=.9)],still=True,d=.6)]),
 shot(A('b2','ड्रॉअर',-.35),'drawer8',(1,1.04),'60% 50%',[thing('add',1000,-40,[A('b2','ड्रॉअर',-.30,x=12,y=0,dur=.8)],d=.6)]),
 shot(A('b3',pad=-.45),'kam',(1,1.04),'50% 48%',[st('one',far('b3')),st('two',A('b3','डेढ़',-.05)),st('three',A('b3','तीन',-.05))]),
 shot(A('b3','हर',-.20),'purse',(1.04,1.10),'50% 45%'),
 shot(A('b4',pad=-.55),'tiffin',(1,1.08),'50% 48%',[st('full',far('b4'),A('b4','बंद',-.05))]),
 # the question
 shot(A('h1',pad=-.80),'duohr',(1,1.04),'48% 42%',[HA((far('h1'),'calm')),RI((far('h1'),'calm'),(A('h1','perfect',.0),'worry'))],fade=True),
 shot(A('h1','सच',-.20),'harsolo',(1.02,1.06),'48% 42%',[HA((far('h1'),'warm'))]),
 shot(A('r1',pad=-.75),'ritu',(1.02,1.09),'50% 42%',[RI((far('r1'),'sad'))]),
 shot(A('c1',pad=-.65),'harsolo',(1,1.03),'48% 42%',[HA((far('c1'),'calm'))],[chip(A('c1',pad=-.4),'Usi raat')],fade=True),
 shot(A('c1','पूरे',-.20),'reports',(1,1.05),'50% 50%'),
 shot(A('c2',pad=-.35),'reports',(1.05,1.10),'50% 52%',[st('K',A('c2','match',-.10)),st('C',A('c2','match',-.10,n=2)),st('U',A('c2','तीन',-.05))]),
 shot(A('r2',pad=-.60),'ritu',(1.04,1.10),'50% 42%',[RI((far('r2'),'worry'),(A('r2','तीन',.1),'sad'))]),
 shot(A('c3',pad=-.55),'drawer8',(1.03,1.07),'50% 48%'),
 shot(A('c3','कुछ',-.20),'modes',(1,1.05),'50% 45%',[st('x',A('c3','cash',-.05)),thing('finger',420,520,[A('c3','ग़लती',-.35,x=0,y=0,dur=.7),A('c3','cash',.45,x=420,y=560,dur=.7)],d=.6)]),
 shot(A('c4',pad=-.50),'tiffin',(1.05,1.12),'50% 48%'),
 shot(A('c4','रितु',-.20),'ritu',(1,1.05),'50% 42%',[RI((far('c4'),'sad'))]),
 shot(A('h2',pad=-.55),'duohr',(1.02,1.07),'48% 42%',[HA((far('h2'),'warm')),RI((far('h2'),'sad'),(A('h2','उसी',.1),'calm'))]),
 # four rules
 shot(A('d1',pad=-.80),'sheet8',(1,1.05),'50% 45%',[st('s1',A('d1','count',.15)),st('s2',A('d1','expected',.0)),thing('pen',760,420,[A('d1','पहले',-.35,x=40,y=-190,dur=.8),A('d1','count',.7,x=860,y=300,dur=.8)],d=.6)],[chip(A('d1','Rule',.05),'Rule 1: Pehle count')],fade=True),
 shot(A('d2',pad=-.60),'reports',(1,1.05),'50% 50%',[st('K',A('d2','कैश',-.05)),st('U',A('d2','UPI',-.05)),st('C',A('d2','card',-.05))],[chip(A('d2','Rule',.05),'Rule 2: Alag-alag match')]),
 shot(A('d2','अगर',-.20),'modes',(1,1.06),'50% 45%',[st('x',far('d2'),A('d2','mode',.0)),st('ok',A('d2','mode',.0))]),
 shot(A('d3',pad=-.60),'sheet8',(1,1.06),'50% 52%',[st('s2',far('d3')),st('s3',A('d3','difference',-.05)),st('s4',A('d3','बताइए',-.05)),thing('pen2',760,420,[A('d3','supervisor',-.25,x=30,y=20,dur=.8)],d=.6)],[chip(A('d3','Rule',.05),'Rule 3: Usi din likhiye')]),
 shot(A('d4',pad=-.60),'purse',(1,1.08),'50% 45%',over=[chip(A('d4','Rule',.05),'Rule 4: Apne paise nahi')]),
 # honest
 shot(A('e1',pad=-.85),'duohr',(1,1.04),'50% 42%',[HA((far('e1'),'warm')),RI((far('e1'),'calm'))],fade=True),
 shot(A('e1','रितु',-.25),'give8',(1,1.05),'50% 50%',[thing('env',-950,60,[A('e1','रितु',-.25,x=0,y=0,dur=.9)])]),
 shot(A('e1',E,.10),'ritu',(1,1.05),'50% 42%',[RI((far('e1'),'warm'))]),
 shot(A('e2',pad=-.55),'night8',(1,1.03),'50% 38%',[RI((far('e2'),'calm'))],[chip(A('e2',pad=-.3),'Agli raat')],fade=True),
 shot(A('e2','ड्रॉअर',-.20),'sheet8',(1.03,1.09),'50% 45%',[st('s2',far('e2')),st('s3',A('e2','सौ',-.05))]),
 shot(A('r3',pad=-.45),'night8',(1.03,1.08),'50% 36%',[RI((far('r3'),'calm'),(A('r3','मैंने',.0),'warm'),seqs=[G('g','r3','मैंने',-.15)])]),
 shot(A('h3',pad=-.50),'duohr',(1,1.05),'48% 42%',[HA((far('h3'),'smile')),RI((far('h3'),'warm'),(A('h3','सबसे',.2),'smile'))]),
 shot(A('h3',E,.15),'cal8',(1.95,2.15),'78% 90%',[st('c26',far('h3')),st('x',A('h3',E,.35))]),
 # your counter
 shot(A('f1',pad=-.50),'sheet8',(1,1.05),'50% 50%',[st('s4',far('f1'))]),
 shot(A('f1','और',-.20),'duohr',(1,1.04),'50% 42%',[HA((far('f1'),'warm')),RI((far('f1'),'warm'))]),
 # everyone who made a mistake
 shot(A('f2',pad=-.55),'rohit',(1,1.03),'50% 42%',[who_('rohit',(far('f2'),'calm'))]),
 shot(A('f2',pad=.45),'neha',(1,1.03),'48% 42%',[who_('neha',(far('f2'),'warm'))]),
 shot(A('f2',pad=1.40),'nik',(1,1.03),'48% 42%',[who_('nikhilstaff',(far('f2'),'warm'))]),
 shot(A('f2',pad=2.35),'priya',(1,1.03),'52% 42%',[who_('priya',(far('f2'),'smile'))]),
 shot(A('f3',pad=-.45),'cal8',(2.15,2.35),'78% 90%',[st('x',far('f3'))]),
 shot(A('f3','सच',-.25),'night8',(1,1.10),'50% 37%',[RI((far('f3'),'warm'),(A('f3',E,.0),'smile'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"Close and Tally","course":"Operations","lessonLabel":"Billing Without Losses","tail":3.2,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Ritu":"Shivani","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
