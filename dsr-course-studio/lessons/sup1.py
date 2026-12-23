#!/usr/bin/env python3
# First-Time Supervisor, lesson 1: From Friend to Supervisor
# python3 lessons/sup1.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'friend-to-supervisor'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
E1,E2,E3=V('neha','Neha','neha'),V('neha','Neha','neha2'),V('neha','Neha','neha3');P1,P2=V('priya','Priya','priya'),V('priya','Priya','priya2');K=V('nikhil','Nikhil','nikhil');H=V('harpreet','Harpreet','harpreet')
lines=[
 N1('a1','Break room में, सब हँस रहे थे। नेहा अंदर आई, और सब चुप हो गए।','Break room mein, sab hans rahe the. Neha andar aayi, aur sab chup ho gaye.',.9),
 N1('a2','कल तक, सबसे ज़्यादा वही हँसती थी।','Kal tak, sabse zyada wahi hansti thi.',1.2),
 N1('a3','फ़र्क़ सिर्फ़ इतना था, कि आज सुबह, नेहा उनकी supervisor बन गई थी।','Farq sirf itna tha, ki aaj subah, Neha unki supervisor ban gayi thi.',.9),
 N1('b1','नेहा और प्रिया ने, तीन साल पहले एक ही दिन join किया था। रोज़ शाम पाँच बजे, दोनों साथ में चाय पीती थीं।','Neha aur Priya ne, 3 saal pehle ek hi din join kiya tha. Roz shaam 5 baje, dono saath mein chai peeti thin.',1.3),
 N1('b2','पहले दिन, प्रिया पच्चीस मिनट late आई। नेहा ने कुछ नहीं कहा। प्रिया का काम भी, उसने ख़ुद कर दिया।','Pehle din, Priya 25 minute late aayi. Neha ne kuch nahi kaha. Priya ka kaam bhi, usne khud kar diya.',.9),
 N1('b3','दूसरे दिन भी यही हुआ। और तीसरे दिन भी।','Doosre din bhi yahi hua. Aur teesre din bhi.',.7),
 N1('b4','चौथे दिन, निखिल दस मिनट late आया।','Chauthe din, Nikhil 10 minute late aaya.',1.0),
 E1('n1','निखिल, आप late हैं। आपका नाम, register में लिखा जाएगा।','Nikhil, aap late hain. Aapka naam, register mein likha jaayega.',.8),
 K('k1','मैडम, क्या यह register, सबके लिए है?','Madam, kya yeh register, sabke liye hai?',1.0),
 N2('c1','उस शाम पाँच बजे, नेहा ने दो कप चाय बनाई। पर प्रिया नहीं आई।','Us shaam 5 baje, Neha ne 2 cup chai banayi. Par Priya nahi aayi.',2.4),
 N2('c2','वो locker room में, अकेली बैठी थी।','Woh locker room mein, akeli baithi thi.',.9),
 P1('p1','नेहा, तीन दिन से कोई मुझसे बात नहीं कर रहा। सबको लगता है, कि मुझे special treatment मिल रहा है।','Neha, 3 din se koi mujhse baat nahi kar raha. Sabko lagta hai, ki mujhe special treatment mil raha hai.',1.0),
 P1('p2','आप मेरी help नहीं कर रहीं। आप मुझे, team से अलग कर रही हैं।','Aap meri help nahi kar rahin. Aap mujhe, team se alag kar rahi hain.',1.0),
 H('h1','नेहा, supervisor बनने से, friendship ख़त्म नहीं होती। पर duty पर, rule सबसे पहले आता है।','Neha, supervisor banne se, friendship khatm nahi hoti. Par duty par, rule sabse pehle aata hai.',2.2),
 N3('d1','Supervisor बनते ही, तीन चीज़ें बंद कर दीजिए।','Supervisor bante hi, 3 cheezein band kar dijiye.',1.4),
 N3('d2','Number one. Friends के लिए, rule बदलना।','Number one. Friends ke liye, rule badalna.',.8),
 N3('d3','Number two. Team का सारा काम, ख़ुद करते रहना। अब आपका role है, team को काम सिखाना।','Number two. Team ka saara kaam, khud karte rehna. Ab aapka role hai, team ko kaam sikhana.',.9),
 N3('d4','Number three. Team की gossip में शामिल होना। अब आपकी हर बात, supervisor की बात मानी जाती है।','Number three. Team ki gossip mein shaamil hona. Ab aapki har baat, supervisor ki baat maani jaati hai.',.9),
 N3('e1','अगली सुबह, नेहा ने team से, सिर्फ़ पाँच lines कहीं।','Agli subah, Neha ne team se, sirf 5 lines kahin.',1.5),
 E2('m1','आप सबने मुझे बहुत कुछ सिखाया है। Thank you.','Aap sabne mujhe bahut kuch sikhaya hai. Thank you.',.9),
 E2('m2','आज से, इस shift की responsibility मेरी है।','Aaj se, is shift ki responsibility meri hai.',.7),
 E2('m3','Rules, सबके लिए same रहेंगे। मेरे लिए भी।','Rules, sabke liye same rahenge. Mere liye bhi.',.7),
 E2('m4','कोई भी problem हो, तो सबसे पहले मुझे बताइए।','Koi bhi problem ho, toh sabse pehle mujhe bataiye.',.7),
 E2('m5','और अगर मैं ग़लत हूँ, तो मुझे private में ज़रूर बताइए।','Aur agar main galat hoon, toh mujhe private mein zaroor bataiye.',.7),
 N4('f1','फिर नेहा ने, प्रिया से अकेले में बात की।','Phir Neha ne, Priya se akele mein baat ki.',1.9),
 E3('n2','प्रिया, कल से दस बजे का मतलब, दस बजे है। आपके लिए भी।','Priya, kal se 10 baje ka matlab, 10 baje hai. Aapke liye bhi.',.8),
 P2('p3','मुझे पता है। मैं इसी बात का wait कर रही थी।','Mujhe pata hai. Main isi baat ka wait kar rahi thi.',1.0),
 N4('f2','अगले दिन, प्रिया नौ बजकर पचपन मिनट पर आई। उसके हाथ में, दो कप चाय थी।','Agle din, Priya 9:55 par aayi. Uske haath mein, 2 cup chai thi.',2.1),
 N4('g1','अपनी team के लिए, आज ही पाँच lines लिखिए। Thank you, responsibility, same rules, help, और feedback.','Apni team ke liye, aaj hi 5 lines likhiye. Thank you, responsibility, same rules, help, aur feedback.',2.4),
 N4('g2','चाय के time पर, friend. Duty के time पर, supervisor.','Chai ke time par, friend. Duty ke time par, supervisor.',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","priya":"FFmp1h1BMl0iVHA0JxrI","nikhil":"sd5bV3QomAJtiGe812sZ","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','a3':'[calm] ','b1':'[warmly] ','b2':'[calm] ','b4':'[serious] ','c1':'[calm] ','c2':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','e1':'[calm] ','f1':'[calm] ','f2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','n1':'[serious] ','n2':'[calm] ','m1':'[warmly] ','m2':'[confident] ','m3':'[confident] ','m4':'[warmly] ','m5':'[calm] ','k1':'[calm] ','p1':'[serious] ','p2':'[calm] ','p3':'[warmly] ','h1':'[warmly] '}
record(SLUG, lines, VO, TAG)
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
ALL=lambda *m: [who_(n,*m) for n in ('rohit','ritu','priya','nikhilstaff')]
SHOTS=[
 # the room goes quiet
 shot({'at':'a1'},'broom',(1,1.04),'50% 45%',ALL((far('a1'),'smile'))),
 shot(A('a1','नेहा',-.15),'nehab',(1,1.04),'50% 40%',[NE((far('a1'),'smile'))]),
 shot(A('a1','सब',-.10,n=2),'broom',(1.06,1.10),'50% 40%',ALL((far('a1'),'smile'),(A('a1','चुप',-.15),'calm'))),
 shot(A('a2',pad=-.45),'nehab',(1.04,1.09),'50% 40%',[NE((far('a2'),'calm'),(A('a2','वही',.0),'sad'))]),
 shot(A('a3',pad=-.45),'badge',(1,1.06),'50% 40%',[st('sup',A('a3','supervisor',-.05))]),
 # two friends
 shot(A('b1',pad=-.75),'two1',(1,1.04),'50% 42%',[NE((far('b1'),'smile')),PR((far('b1'),'smile'))],[chip(A('b1','तीन',.0),'3 saal pehle')],fade=True),
 shot(A('b1','रोज़',-.20),'chai',(1,1.06),'52% 45%'),
 shot(A('b2',pad=-.45),'regis',(1,1.06),'45% 62%'),
 shot(A('b2','नेहा',-.15),'nehab',(1.02,1.06),'50% 40%',[NE((far('b2'),'worry'))]),
 shot(A('b2','प्रिया',-.20,n=2),'work',(1,1.05),'60% 50%',[thing('put',620,60,[A('b2','काम',-.35,x=0,y=0,dur=.8)],d=.6)]),
 shot(A('b3',pad=-.40),'regis',(1.02,1.06),'45% 62%',[st('d2',far('b3'),A('b3','तीसरे',-.05)),st('d3',A('b3','तीसरे',-.05))]),
 shot(A('b4',pad=-.60),'regis',(1.06,1.11),'45% 70%',[st('d4',far('b4'))]),
 # the same rule, for one of them
 shot(A('n1',pad=-.40),'scold',(1,1.04),'50% 42%',[NE((far('n1'),'stern')),NK((far('n1'),'calm'))]),
 shot(A('n1','आपका',-.20),'regis',(1.02,1.07),'45% 70%',[st('d4',far('n1'),A('n1','लिखा',.0)),st('d4x',A('n1','लिखा',.0)),thing('pen',700,420,[A('n1','आपका',-.05,x=60,y=20,dur=.7),A('n1','लिखा',.35,x=800,y=420,dur=.8)],d=.6)]),
 shot(A('k1',pad=-.55),'scold',(1.08,1.12),'78% 36%',[NE((far('k1'),'calm')),NK((far('k1'),'sad'))]),
 shot(A('k1','सबके',-.20),'regis',(1.04,1.08),'45% 62%',[st('d3',far('k1'))]),
 shot(A('k1',E,.10),'nehab',(1.06,1.10),'50% 40%',[NE((far('k1'),'worry'))]),
 # five o'clock
 shot(A('c1',pad=-.80),'chai',(1,1.05),'52% 45%',fade=True),
 shot(A('c1','पर',-.20),'nehab',(1,1.05),'50% 40%',[NE((far('c1'),'calm'),(A('c1','नहीं',.1),'sad'))]),
 shot(A('c2',pad=-.45),'locker',(1,1.05),'50% 42%',[PR((far('c2'),'sad'))]),
 shot(A('p1',pad=-.50),'two1',(1,1.04),'50% 42%',[NE((far('p1'),'worry')),PR((far('p1'),'sad'))]),
 shot(A('p1','सबको',-.20),'locker',(1.03,1.08),'50% 42%',[PR((far('p1'),'worry'))]),
 shot(A('p2',pad=-.50),'two1',(1.05,1.08),'60% 40%',[NE((far('p2'),'worry')),PR((far('p2'),'sad'))]),
 shot(A('p2','आप',-.20,n=2),'locker',(1.08,1.14),'50% 42%',[PR((far('p2'),'sad'))]),
 shot(A('p2',E,.25),'nehab',(1.05,1.10),'50% 38%',[NE((far('p2'),'sad'))]),
 shot(A('h1',pad=-.70),'harsolo',(1,1.05),'48% 42%',[HA((far('h1'),'warm'))],fade=True),
 shot(A('h1','पर',-.20),'harsolo',(1.07,1.11),'48% 40%',[HA((far('h1'),'calm'))]),
 # three things to stop
 shot(A('d1',pad=-.80),'badge',(1.02,1.07),'50% 40%',[st('sup',far('d1'))],[chip(A('d1','तीन',.0),'3 cheezein band')],fade=True),
 shot(A('d2',pad=-.45),'regis',(1,1.05),'45% 62%',[st('d3',far('d2'))],[chip(A('d2','Friends',.0),'1. Rule badalna')]),
 shot(A('d3',pad=-.50),'work',(1.02,1.07),'60% 50%',[thing('put',620,60,[A('d3','Team',.0,x=0,y=0,dur=.8)],d=.6)],[chip(A('d3','Team',.0),'2. Sabka kaam khud karna')]),
 shot(A('d3','अब',-.20),'speech',(1,1.05),'50% 42%',[NE((far('d3'),'warm'),seqs=[G('g','d3','team',-.2,A('d3',E,-.1))])]),
 shot(A('d4',pad=-.50),'broom',(1,1.05),'50% 45%',ALL((far('d4'),'smile')),[chip(A('d4','gossip',-.1),'3. Gossip')]),
 shot(A('d4','अब',-.20),'nehab',(1,1.05),'50% 40%',[NE((far('d4'),'calm'))]),
 # five lines
 shot(A('e1',pad=-.80),'team',(1,1.04),'50% 42%',ALL((far('e1'),'calm')),fade=True),
 shot(A('e1','सिर्फ़',-.20),'speech',(1,1.03),'50% 42%',[NE((far('e1'),'calm'))]),
 shot(A('m1',pad=-.45),'speech',(1.03,1.07),'50% 40%',[NE((far('m1'),'warm'))],[chip(A('m1','Thank',.0),'1. Thank you')]),
 shot(A('m2',pad=-.35),'speech',(1.10,1.14),'50% 34%',[NE((far('m2'),'calm'))],[chip(A('m2','responsibility',.0),'2. Responsibility')]),
 shot(A('m3',pad=-.35),'team',(1.03,1.06),'50% 42%',ALL((far('m3'),'calm')),[chip(A('m3','same',.0),'3. Same rules')]),
 shot(A('m3','मेरे',-.20),'regis',(1,1.05),'45% 40%',[st('f0',far('m3')),st('f1',A('m3','मेरे',-.05))]),
 shot(A('m4',pad=-.35),'speech',(1,1.04),'50% 42%',[NE((far('m4'),'warm'),seqs=[G('g','m4','problem',-.2,A('m4',E,-.1))])],[chip(A('m4','सबसे',.0),'4. Help')]),
 shot(A('m5',pad=-.35),'speech',(1.10,1.14),'50% 34%',[NE((far('m5'),'calm'),(A('m5','ज़रूर',.0),'warm'))],[chip(A('m5','private',.0),'5. Feedback')]),
 shot(A('m5',E,.12),'team',(1.05,1.08),'50% 40%',ALL((far('m5'),'calm'),(A('m5',E,.25),'warm'))),
 # in private
 shot(A('f1',pad=-.70),'two1',(1,1.03),'50% 42%',[NE((far('f1'),'calm')),PR((far('f1'),'calm'))],fade=True),
 shot(A('n2',pad=-.35),'two1',(1.07,1.11),'34% 38%',[NE((far('n2'),'calm')),PR((far('n2'),'calm'))]),
 shot(A('p3',pad=-.60),'locker',(1,1.05),'50% 42%',[PR((far('p3'),'calm'),(A('p3','मैं',.0),'warm'))]),
 shot(A('p3',E,.12),'two1',(1.02,1.05),'50% 42%',[NE((far('p3'),'smile')),PR((far('p3'),'smile'))]),
 # two cups
 shot(A('f2',pad=-.75),'regis',(1,1.06),'45% 62%',[st('f2',far('f2'))],fade=True),
 shot(A('f2','उसके',-.20),'pchai',(1,1.06),'50% 50%',[PR((far('f2'),'smile'))]),
 shot(A('f2',E,.35),'nehab',(1.02,1.06),'50% 40%',[NE((far('f2'),'warm'),(A('f2',E,.55),'smile'))]),
 # yours
 shot(A('g1',pad=-.70),'msg',(1,1.05),'45% 48%',[st('l1',A('g1','Thank',.1)),st('l2',A('g1','responsibility',.1)),st('l3',A('g1','same',.1)),st('l4',A('g1','help',.0)),st('l5',A('g1','feedback',.1)),thing('pen',760,460,[A('g1','अपनी',-.1,x=60,y=-120,dur=.8),A('g1','responsibility',-.1,x=50,y=-70,dur=.4),A('g1','same',-.1,x=40,y=-10,dur=.4),A('g1','help',-.15,x=30,y=50,dur=.4),A('g1','feedback',-.15,x=20,y=110,dur=.4),A('g1',E,.15,x=860,y=520,dur=.8)],d=.6)],fade=True),
 shot(A('g2',pad=-.55),'two1',(1,1.03),'50% 42%',[NE((far('g2'),'smile')),PR((far('g2'),'smile'))],fade=True),
 shot(A('g2','Duty',-.20),'speech',(1,1.05),'50% 42%',[NE((far('g2'),'calm'),(A('g2','supervisor',.2),'smile'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"From Friend to Supervisor","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Priya":"Tarini","Nikhil":"Dishant","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
