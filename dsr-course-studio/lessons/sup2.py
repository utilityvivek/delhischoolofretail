#!/usr/bin/env python3
# First-Time Supervisor, lesson 2: Run the Shift
# python3 lessons/sup2.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'run-the-shift'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2=V('neha','Neha','neha'),V('neha','Neha','neha2');M1,M2=V('meera','Meera','meera'),V('meera','Meera','meera2')
lines=[
 N1('a1','सुबह दस बजे, store बिल्कुल ready था। Lights on, shelves full, और door पर sign था, open.','Subah 10 baje, store bilkul ready tha. Lights on, shelves full, aur door par sign tha, Open.',.9),
 N1('a2','पर बारह बजे तक, एक भी customer नहीं आया।','Par 12 baje tak, ek bhi customer nahi aaya.',1.0),
 N1('a3','पूरी team, store के अंदर थी। और reason, store के बाहर था।','Poori team, store ke andar thi. Aur reason, store ke baahar tha.',.9),
 N1('b1','उस दिन हरप्रीत सर की छुट्टी थी। नेहा पहली बार, पूरी shift अकेले manage कर रही थी।','Us din Harpreet sir ki chhutti thi. Neha pehli baar, poori shift akele manage kar rahi thi.',1.4),
 E1('n1','आप सब अपना काम जानते हैं। चलिए, shift start करते हैं।','Aap sab apna kaam jaante hain. Chaliye, shift start karte hain.',.8),
 N1('b2','रोहित shelves पर, रितु billing counter पर, और निखिल stock room में। सब busy थे।','Rohit shelves par, Ritu billing counter par, aur Nikhil stock room mein. Sab busy the.',.9),
 N1('b3','पर ग्यारह बजे भी, store ख़ाली था। और साढ़े ग्यारह बजे भी।','Par 11 baje bhi, store khaali tha. Aur 11:30 baje bhi.',.9),
 N1('b4','फिर नेहा को, मीरा जी का call आया।','Phir Neha ko, Meera ji ka call aaya.',1.2),
 M1('m1','नेहा जी, क्या आज आपका store closed है?','Neha ji, kya aaj aapka store closed hai?',1.2,radio=True),
 E1('n2','नहीं मीरा जी। हम तो, दस बजे से open हैं।','Nahi Meera ji. Hum toh, 10 baje se open hain.',.8),
 M1('m2','पर मैं तो, आपके store के बाहर हूँ।','Par main toh, aapke store ke baahar hoon.',.9,radio=True),
 M1('m4','और door पर, closed लिखा है।','Aur door par, Closed likha hai.',.6),
 N2('c1','Sign के दो sides थे। अंदर की side पर open. और बाहर की side पर, closed.','Sign ke 2 sides the. Andar ki side par Open. Aur baahar ki side par, Closed.',3.6),
 N2('c2','पूरी team ने सुबह से, वही sign दस बार देखा था। पर किसी ने, customer की side से नहीं देखा।','Poori team ne subah se, wahi sign 10 baar dekha tha. Par kisi ne, customer ki side se nahi dekha.',1.0),
 N2('c3','और यह काम, नेहा ने किसी को assign ही नहीं किया था।','Aur yeh kaam, Neha ne kisi ko assign hi nahi kiya tha.',1.0),
 N5('c6','पर उस दिन की सबसे बड़ी mistake, door sign नहीं थी।','Par us din ki sabse badi mistake, door sign nahi thi.',1.3),
 N2('c4','उसी दिन, दोपहर तीन बजे, पूरी team free थी।','Usi din, dopahar 3 baje, poori team free thi.',1.4),
 N2('c5','और शाम सात बजे, store full था। पर रोहित और निखिल, दोनों break पर थे।','Aur shaam 7 baje, store full tha. Par Rohit aur Nikhil, dono break par the.',.8),
 N3('d1','उस रात नेहा ने, पूरी shift को चार parts में लिखा।','Us raat Neha ne, poori shift ko 4 parts mein likha.',2.4),
 N3('d2','Opening. हर काम के सामने, एक नाम लिखिए। Door sign के सामने भी।','Opening. Har kaam ke saamne, ek naam likhiye. Door sign ke saamne bhi.',.9),
 N3('d3','Slow hours. Stock refill, cleaning, training और breaks, इसी time पर रखिए।','Slow hours. Stock refill, cleaning, training aur breaks, isi time par rakhiye.',.9),
 N3('d4','Peak hours. इस time पर, कोई break नहीं। Entrance, trial room और billing, हर जगह के लिए, एक person fix कीजिए।','Peak hours. Is time par, koi break nahi. Entrance, trial room aur billing, har jagah ke liye, ek person fix kijiye.',.9),
 N3('d5','Closing. Cash tally, cleaning, और कल की preparation.','Closing. Cash tally, cleaning, aur kal ki preparation.',.9),
 N3('d6','और हर घंटे, main door से, पूरे store का एक round कीजिए। ख़ुद से सिर्फ़ एक question पूछिए।','Aur har ghante, main door se, poore store ka ek round kijiye. Khud se sirf ek question poochiye.',1.3),
 N3('d7','एक customer, अभी यहाँ क्या notice करेगा?','Ek customer, abhi yahan kya notice karega?',.8),
 N5('d8','Entrance पर। Shelves पर। Trial room पर। और billing queue में।','Entrance par. Shelves par. Trial room par. Aur billing queue mein.',.9),
 N4('e1','अगले दिन, चार बजे के round में, नेहा ने शर्मा जी को देखा। वो trial room के बाहर, बीस मिनट से wait कर रहे थे।','Agle din, 4 baje ke round mein, Neha ne Sharma ji ko dekha. Woh trial room ke baahar, 20 minute se wait kar rahe the.',1.6),
 N4('e2','उन्होंने कोई complaint नहीं की थी। पर वहाँ बैठने के लिए, एक chair भी नहीं थी।','Unhone koi complaint nahi ki thi. Par wahan baithne ke liye, ek chair bhi nahi thi.',.8),
 E2('n3','शर्मा जी, please यहाँ बैठिए। मैं आपके लिए, पानी लाती हूँ।','Sharma ji, please yahan baithiye. Main aapke liye, paani laati hoon.',1.0),
 N4('e3','शाम सात बजे, store फिर full था। पर इस बार, हर person अपनी जगह पर था।','Shaam 7 baje, store phir full tha. Par is baar, har person apni jagah par tha.',1.4),
 M2('m3','नेहा जी, क्या आज store open है?','Neha ji, kya aaj store open hai?',1.6),
 E2('n4','जी मीरा जी। आज सबसे पहले, मैंने यही check किया है।','Ji Meera ji. Aaj sabse pehle, maine yahi check kiya hai.',.8),
 N4('g1','अपनी अगली shift के लिए, hour by hour plan लिखिए। और हर काम के सामने, एक नाम।','Apni agli shift ke liye, hour by hour plan likhiye. Aur har kaam ke saamne, ek naam.',1.9),
 N4('g2','और कल सुबह, अपने store का door sign, एक बार बाहर से ज़रूर देखिए।','Aur kal subah, apne store ka door sign, ek baar baahar se zaroor dekhiye.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","meera":"eBGZ6ogyEfEpTLS0qE9E"}
TAG={'c6':'[serious] ','d8':'[confident] ','a1':'[calm] ','a2':'[serious] ','a3':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','b4':'[calm] ','c1':'[calm] ','c2':'[serious] ','c3':'[calm] ','c4':'[calm] ','c5':'[serious] ','d1':'[calm] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','d6':'[confident] ','d7':'[calm] ','e1':'[calm] ','e2':'[calm] ','e3':'[confident] ','g1':'[confident] ','g2':'[warmly] ','n1':'[confident] ','n2':'[calm] ','n3':'[warmly] ','n4':'[warmly] ','m1':'[calm] ','m2':'[calm] ','m4':'[calm] ','m3':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
ME=lambda *m,**k: who_('meera',*m,**k); SJ=lambda *m,**k: who_('sharmaji',*m,**k); RO=lambda *m,**k: who_('rohit',*m,**k); RI=lambda *m,**k: who_('ritu',*m,**k)
IDLE=lambda *m: [who_(n,*m) for n in ('rohit','ritu','nikhilstaff')]; CROWD=lambda *m: [who_(n,*m) for n in ('nikhil','arjun','meera','kavita','anjali')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # everything is ready
 shot({'at':'a1'},'inside',(1,1.05),'50% 45%',over=[]),
 shot(A('a1','shelves',-.20),'rohsh',(1,1.05),'50% 45%',[RO((far('a1'),'smile'))]),
 shot(A('a1','door',-.15),'isign',(1,1.07),'50% 45%'),
 shot(A('a2',pad=-.55),'inside',(1.03,1.08),'60% 35%',[st('t1200',A('a2','बारह',-.05))]),
 shot(A('a3',pad=-.50),'idle',(1,1.04),'50% 42%',[st('t1200',far('a3'))]+IDLE((far('a3'),'calm'))),
 shot(A('a3','reason',-.20),'inside',(1.16,1.26),'50% 45%',[st('t1200',far('a3'))]),
 # her first shift alone
 shot(A('b1',pad=-.75),'speech',(1,1.04),'50% 42%',[NE((far('b1'),'calm'),(A('b1','पहली',.0),'smile'))],fade=True),
 shot(A('n1',pad=-.45),'speech',(1.08,1.12),'50% 36%',[NE((far('n1'),'warm'),seqs=[G('g','n1','चलिए',-.25,A('n1',E,-.1))])]),
 shot(A('b2',pad=-.45),'rohsh',(1.02,1.05),'50% 45%',[RO((far('b2'),'calm'))]),
 shot(A('b2','रितु',-.15),'ritu',(1,1.03),'50% 42%',[RI((far('b2'),'calm'))]),
 shot(A('b2','निखिल',-.15),'nikst',(1,1.05),'50% 45%',[NK((far('b2'),'smile'))]),
 shot(A('b3',pad=-.45),'inside',(1,1.04),'58% 35%',[st('t1100',far('b3'),A('b3','साढ़े',-.05)),st('t1130',A('b3','साढ़े',-.05))]),
 shot(A('b4',pad=-.60),'nehaph',(1,1.05),'50% 42%',[NE((far('b4'),'worry'),(A('b4','मीरा',.0),'calm'))]),
 # the call
 shot(A('m1',pad=-.45),'nehaph',(1.08,1.13),'50% 36%',[NE((far('m1'),'calm'),(A('m1','closed',.2),'worry'))]),
 shot(A('n2',pad=-.40),'nehaph',(1.02,1.05),'50% 42%',[NE((far('n2'),'warm'))]),
 shot(A('m2',pad=-.40),'nehaph',(1.10,1.15),'50% 36%',[NE((far('m2'),'calm'),(A('m2','बाहर',.1),'worry'))]),
 shot(A('m4',pad=-.40),'meerao',(1,1.03),'50% 42%',[ME((far('m4'),'ask'))]),
 shot(A('m4',E,.10),'dsign',(1,1.05),'48% 45%'),
 shot(A('m4',E,1.35),'front',(1,1.05),'50% 45%'),
 # two sides
 shot(A('c1',pad=-.35),'dsign',(1,1.02),'48% 45%'),
 shot(A('c1','अंदर',-.15),'isign',(1.02,1.06),'50% 45%'),
 shot(A('c1','बाहर',-.15),'dsign',(1.02,1.07),'48% 45%'),
 shot(A('c2',pad=-.45),'inside',(1.10,1.18),'50% 45%',[st('t1200',far('c2'))]),
 shot(A('c2','किसी',-.20),'meet',(1.06,1.10),'30% 38%',[st('closed',far('c2')),NE((far('c2'),'worry'))]),
 shot(A('c3',pad=-.50),'meet',(1.22,1.28),'20% 26%',[st('closed',far('c3')),NE((far('c3'),'sad'))]),
 # the same day
 shot(A('c6',pad=-.55),'front',(1.04,1.09),'50% 45%'),
 shot(A('c6','door',-.20),'dsign',(1.05,1.10),'48% 45%'),
 shot(A('c4',pad=-.70),'idle',(1,1.05),'50% 42%',IDLE((far('c4'),'smile')),[chip(A('c4','तीन',.0),'3:00 PM')],fade=True),
 shot(A('c5',pad=-.50),'line',(1,1.05),'50% 45%',CROWD((far('c5'),'calm'),(A('c5','full',.0),'ask')),[chip(A('c5','सात',.0),'7:00 PM')]),
 shot(A('c5','रोहित',-.20),'brk',(1,1.05),'50% 42%',[RO((far('c5'),'smile')),NK((far('c5'),'smile'))]),
 shot(A('c5',E,.15),'speech',(1.06,1.10),'50% 38%',[NE((far('c5'),'worry'))]),
 # four parts
 shot(A('d1',pad=-.85),'sheet',(1,1.05),'45% 48%',[pen(A('d1','नेहा',-.2,x=40,y=-60,dur=.8))],fade=True),
 shot(A('d2',pad=-.55),'sheet',(1,1.04),'45% 40%',[st('pl1',A('d2','Opening',.05)),pen(A('d1',x=40,y=-60,dur=.1),A('d2','Opening',.45,x=860,y=300,dur=.7))]),
 shot(A('d2','सामने',-.25),'sheet',(1.02,1.07),'45% 55%',[st('ol3',far('d2'),A('d2','Door',.0)),st('ol4',A('d2','Door',.0)),pen(A('d2','एक',-.05,x=50,y=30,dur=.6),A('d2','सामने',.2,n=2,x=860,y=420,dur=.8))]),
 shot(A('d3',pad=-.55),'sheet',(1,1.03),'45% 45%',[st('pl2',far('d3'))]),
 shot(A('d3','Stock',-.15),'rohsh',(1,1.03),'50% 45%',[RO((far('d3'),'smile'))],[chip(A('d3','Stock',.0),'Slow hours')]),
 shot(A('d3','breaks',-.20),'brk',(1.02,1.06),'50% 42%',[st('t300',far('d3')),RO((far('d3'),'smile')),NK((far('d3'),'calm'))],[chip(far('d3'),'Slow hours')]),
 shot(A('d4',pad=-.55),'sheet',(1,1.03),'45% 60%',[st('pl3',far('d4'))]),
 shot(A('d4','Entrance',-.30),'sheet',(1,1.06),'45% 48%',[st('mp0',far('d4'),A('d4','Entrance',.05)),st('mp1',A('d4','Entrance',.05),A('d4','trial',.05)),st('mp2',A('d4','trial',.05),A('d4','billing',.05)),st('mp3',A('d4','billing',.05))]),
 shot(A('d5',pad=-.55),'sheet',(1,1.05),'45% 70%',[st('pl4',far('d5'))]),
 # as a customer
 shot(A('d6',pad=-.80),'walk',(1,1.),'50% 50%',[dict(k='seq',n='go',layer=True,keys=[A('d6','main',-.30,to=1,dur=3.0)])],[chip(A('d6','घंटे',.0),'Har ghante, 1 round')],fade=True),
 shot(A('d6','ख़ुद',-.20),'speech',(1,1.04),'50% 42%',[NE((far('d6'),'calm'),(A('d6','question',.0),'warm'))]),
 shot(A('d7',pad=-.50),'front',(1.02,1.10),'50% 45%',[st('open',far('d7'))],[dict(term(A('d7','notice',-.25),'Customer kya notice karega?','Har round ka ek question'),side='left')]),
 shot(A('d8',pad=-.40),'prient',(1,1.03),'50% 42%',[PR((far('d8'),'smile'))],[chip(A('d8','Entrance',.0),'1. Entrance')]),
 shot(A('d8','Shelves',-.15),'rohsh',(1,1.03),'50% 45%',[RO((far('d8'),'smile'))],[chip(A('d8','Shelves',.0),'2. Shelves')]),
 shot(A('d8','Trial',-.15),'trialr',(1.02,1.05),'30% 40%',[st('empty',far('d8'))],[chip(A('d8','Trial',.0),'3. Trial room')]),
 shot(A('d8','billing',-.25),'line',(1,1.04),'50% 45%',CROWD((far('d8'),'calm')),[chip(A('d8','billing',.0),'4. Billing queue')]),
 # nobody complained
 shot(A('e1',pad=-.80),'walk',(1,1.),'50% 50%',[dict(k='seq',n='go',layer=True,keys=[A('e1',pad=-.75,to=1,dur=2.9)])],[chip(A('e1','चार',.0),'4:00 PM')],fade=True),
 shot(A('e1','नेहा',-.15),'trialr',(1,1.04),'50% 45%',[SJ((far('e1'),'sad'))]),
 shot(A('e1','बीस',-.30),'trialr',(1.42,1.48),'46% 14%',[SJ((far('e1'),'sad'))]),
 shot(A('e2',pad=-.40),'trialr',(1.02,1.06),'60% 60%',[SJ((far('e2'),'calm'))]),
 shot(A('n3',pad=-.55),'trialr',(1.02,1.05),'60% 45%',[st('chair',far('n3')),SJ((far('n3'),'calm'),(A('n3','बैठिए',.1),'smile')),NE((far('n3'),'warm'))]),
 shot(A('n3','मैं',-.15),'trialr',(1.36,1.42),'88% 12%',[st('chair',far('n3')),SJ((far('n3'),'smile')),NE((far('n3'),'smile'))]),
 # seven o'clock again
 shot(A('e3',pad=-.70),'line',(1.02,1.05),'50% 45%',CROWD((far('e3'),'calm')),[chip(A('e3','सात',.0),'7:00 PM')],fade=True),
 shot(A('e3','पर',-.15),'prient',(1,1.03),'50% 42%',[PR((far('e3'),'smile'))]),
 shot(A('e3','अपनी',-.15),'ritu',(1,1.03),'50% 42%',[RI((far('e3'),'warm'))]),
 # is it open?
 shot(A('m3',pad=-.80),'meet',(1,1.03),'50% 42%',[NE((far('m3'),'warm')),ME((far('m3'),'smile'))],fade=True),
 shot(A('n4',pad=-.45),'meet',(1.05,1.10),'42% 40%',[NE((far('n4'),'smile')),ME((far('n4'),'smile'))]),
 # yours
 shot(A('g1',pad=-.80),'sheet',(1,1.05),'45% 48%',[st('hh0',far('g1'),A('g1','hour',.0)),st('hh1',A('g1','hour',.0),A('g1','plan',.0)),st('hh2',A('g1','plan',.0),A('g1','हर',.0)),st('hh3',A('g1','हर',.0),A('g1','सामने',.0)),st('hh4',A('g1','सामने',.0),A('g1','नाम',-.05)),st('hh5',A('g1','नाम',-.05)),pen(A('g1','अपनी',-.1,x=60,y=-120,dur=.7),A('g1','plan',-.1,x=50,y=-50,dur=.4),A('g1','हर',-.1,x=40,y=20,dur=.4),A('g1','सामने',-.1,x=30,y=80,dur=.4),A('g1',E,.15,x=860,y=500,dur=.8))],fade=True),
 shot(A('g2',pad=-.55),'dsign',(1,1.05),'48% 45%',[dict(k='seq',n='flip',keys=[A('g2','एक',-.20,to=1,dur=1.0)]),thing('hand',620,300,[A('g2','अपने',-.2,x=0,y=0,dur=.8),A('g2','एक',-.10,x=700,y=340,dur=.8)],d=.6)]),
 shot(A('g2','ज़रूर',.25),'front',(1,1.05),'50% 45%',[st('open',far('g2'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Run the Shift","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Meera":"Gauri","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
