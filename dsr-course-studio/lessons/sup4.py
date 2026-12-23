#!/usr/bin/env python3
# First-Time Supervisor, lesson 4: Rosters That Are Fair
# python3 lessons/sup4.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'fair-roster'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
R=V('rohit','Rohit','rohit');P=V('priya','Priya','priya');K=V('nikhil','Nikhil','nikhil');I=V('ritu','Ritu','ritu');MA=V('maa','Maa','maa')
lines=[
 N1('a1','हर Sunday, रितु की माँ, table पर दो plates रखती थीं।','Har Sunday, Ritu ki Maa, table par 2 plates rakhti thin.',.9),
 N1('a2','और छह Sundays से, एक plate ख़ाली रहती थी।','Aur 6 Sundays se, ek plate khaali rehti thi.',.8),
 N1('a3','इसका reason, घर पर नहीं था। एक roster पर लिखा था।','Iska reason, ghar par nahi tha. Ek roster par likha tha.',1.0),
 N1('b1','हर हफ़्ते, नेहा नया roster बनाती थी। और हर हफ़्ते, एक ही सवाल आता था। Sunday को duty पर कौन रहेगा?','Har hafte, Neha naya roster banati thi. Aur har hafte, ek hi sawaal aata tha. Sunday ko duty par kaun rahega?',1.4),
 R('r1','Sunday को, मेरा match है।','Sunday ko, mera match hai.',.7),
 P('p1','मेरे घर पर, एक function है।','Mere ghar par, ek function hai.',.35),
 K('k1','और मेरा, exam है।','Aur mera, exam hai.',.35),
 N1('b2','और हर बार, रितु यही बोलती थी।','Aur har baar, Ritu yahi bolti thi.',.8),
 I('i1','कोई बात नहीं। Sunday को, मैं duty पर रहूँगी।','Koi baat nahi. Sunday ko, main duty par rahungi.',.6),
 N1('b3','नेहा को लगा, रितु को कोई problem नहीं है। इसलिए हर बार, वही नाम लिखा गया।','Neha ko laga, Ritu ko koi problem nahi hai. Isliye har baar, wahi naam likha gaya.',.9),
 N2('c1','सातवें Sunday को, रितु की माँ, ख़ुद store पर आईं।','Saatve Sunday ko, Ritu ki Maa, khud store par aayin.',1.5),
 MA('m1','बेटा, घर पर रितु की plate, हर Sunday ख़ाली रहती है। इसलिए आज, मैं दोनों plates यहीं ले आई।','Beta, ghar par Ritu ki plate, har Sunday khaali rehti hai. Isliye aaj, main dono plates yahin le aayi.',.9),
 N2('c2','उस शाम नेहा ने, पिछले सात rosters, एक साथ रखे।','Us shaam Neha ne, pichhle 7 rosters, ek saath rakhe.',2.6),
 N2('c3','सातों Sundays पर, एक ही नाम था। और पिछले हफ़्ते, रितु ने पूरे छप्पन घंटे काम किया था।','Saaton Sundays par, ek hi naam tha. Aur pichhle hafte, Ritu ne poore 56 ghante kaam kiya tha.',.8),
 N2('c4','रितु ने कभी शिकायत नहीं की थी। पर नेहा ने, कभी पूछा भी नहीं था।','Ritu ne kabhi complaint nahi ki thi. Par Neha ne, kabhi poocha bhi nahi tha.',1.0),
 N3('d1','Fair roster के चार steps हैं। Step one. POS report में देखिए, customers किस time पर सबसे ज़्यादा आते हैं। उसी time पर, सबसे ज़्यादा staff रखिए।','Fair roster ke 4 steps hain. Step one. POS report mein dekhiye, customers kis time par sabse zyada aate hain. Usi time par, sabse zyada staff rakhiye.',1.6),
 N3('d2','Step two. Sunday, closing, और weekly off, पूरी team में rotate कीजिए। और हर shift swap, roster पर लिखिए।','Step two. Sunday, closing, aur weekly off, poori team mein rotate kijiye. Aur har shift swap, roster par likhiye.',.9),
 N3('d3','Step three. एक दिन में आठ घंटे, और एक हफ़्ते में अड़तालीस घंटे। इससे ज़्यादा काम, overtime है। और central rules में, overtime का rate, double है।','Step three. Ek din mein 8 ghante, aur ek hafte mein 48 ghante. Isse zyada kaam, overtime hai. Aur central rules mein, overtime ka rate, double hai.',.9),
 N3('d4','Step four. Women staff की night shift के लिए, उनकी written consent, और safe transport, दोनों ज़रूरी हैं।','Step four. Women staff ki night shift ke liye, unki written consent, aur safe transport, dono zaroori hain.',.9),
 N3('d5','हर state के rules अलग हो सकते हैं। इसलिए roster final करने से पहले, HR से ज़रूर check कीजिए।','Har state ke rules alag ho sakte hain. Isliye roster final karne se pehle, HR se zaroor check kijiye.',.9),
 N4('e1','नया roster, team को एक हफ़्ता पहले मिल गया।','Naya roster, team ko ek hafta pehle mil gaya.',1.4),
 N4('e2','इस Sunday, रितु के नाम के सामने लिखा था, weekly off.','Is Sunday, Ritu ke naam ke saamne likha tha, weekly off.',.7),
 N4('e3','और Sunday की duty पर, नेहा ने, अपना नाम लिखा था।','Aur Sunday ki duty par, Neha ne, apna naam likha tha.',.9),
 N5('g1','आज अपने store का, पिछला roster देखिए। और एक ऐसा नाम ढूँढिए, जो हर Sunday पर लिखा है।','Aaj apne store ka, pichhla roster dekhiye. Aur ek aisa naam dhoondhiye, jo har Sunday par likha hai.',2.8),
 N5('g2','हो सकता है, उनके घर पर भी, एक plate ख़ाली हो।','Ho sakta hai, unke ghar par bhi, ek plate khaali ho.',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","rohit":"e7ZLhtmSbbkWc2nP51X6","priya":"FFmp1h1BMl0iVHA0JxrI","nikhil":"sd5bV3QomAJtiGe812sZ","maa":"0ZjDCKQAZkSKq2ixUh7h"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[calm] ','c2':'[calm] ','c3':'[serious] ','c4':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[calm] ','e1':'[warmly] ','e2':'[warmly] ','e3':'[calm] ','g1':'[confident] ','g2':'[warmly] ','r1':'[confident] ','p1':'[confident] ','k1':'[calm] ','i1':'[calm] ','m1':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO=lambda *m,**k: who_('rohit',*m,**k); RI=lambda *m,**k: who_('ritu',*m,**k); MM=lambda *m,**k: who_('maa',*m,**k); RH=lambda *m,**k: who_('rituhome',*m,**k)
ASK=lambda r,p,k,i: [RO(r),RI(i),PR(p),NK(k)] # from back to front, as they stand
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # two plates
 shot({'at':'a1'},'tabl',(1,1.06),'50% 50%'),
 shot(A('a1','रितु',-.15),'homepair',(1,1.04),'50% 42%',[MM((far('a1'),'warm'))]),
 shot(A('a2',pad=-.45),'tabl',(1.04,1.12),'62% 55%',[st('one',far('a2'))]),
 shot(A('a2','ख़ाली',-.25),'homepair',(1.06,1.10),'40% 40%',[MM((far('a2'),'sad'))]),
 shot(A('a3',pad=-.45),'tabl',(1.16,1.22),'72% 58%',[st('one',far('a3'))]),
 shot(A('a3','एक',-.25),'sheet4',(1,1.06),'50% 45%',[st('ro1',far('a3'))]),
 # who is on duty on Sunday
 shot(A('b1',pad=-.75),'speech',(1,1.03),'50% 42%',[NE((far('b1'),'calm'))],fade=True),
 shot(A('b1','roster',-.30),'sheet4',(1,1.05),'45% 48%',[st('ro0',far('b1')),pen(A('b1','roster',-.30,x=60,y=-20,dur=.7),A('b1','एक',-.1,x=860,y=420,dur=.8))]),
 shot(A('b1','Sunday',-.20),'askteam',(1,1.04),'50% 42%',ASK((far('b1'),'calm'),(far('b1'),'calm'),(far('b1'),'calm'),(far('b1'),'calm'))),
 shot(A('r1',pad=-.30),'askteam',(1.30,1.33),'36% 30%',ASK((far('r1'),'smile'),(far('r1'),'calm'),(far('r1'),'calm'),(far('r1'),'calm'))),
 shot(A('p1',pad=-.15),'askteam',(1.30,1.33),'8% 34%',ASK((far('p1'),'calm'),(far('p1'),'smile'),(far('p1'),'calm'),(far('p1'),'calm'))),
 shot(A('k1',pad=-.15),'askteam',(1.30,1.33),'94% 34%',ASK((far('k1'),'calm'),(far('k1'),'calm'),(far('k1'),'smile'),(far('k1'),'calm'))),
 shot(A('b2',pad=-.40),'askteam',(1,1.05),'62% 42%',ASK((far('b2'),'smile'),(far('b2'),'smile'),(far('b2'),'smile'),(far('b2'),'calm'))),
 shot(A('i1',pad=-.35),'askteam',(1.32,1.38),'64% 30%',ASK((far('i1'),'smile'),(far('i1'),'smile'),(far('i1'),'smile'),(far('i1'),'calm'))),
 shot(A('b3',pad=-.50),'speech',(1.03,1.06),'50% 42%',[NE((far('b3'),'smile'))]),
 shot(A('b3','इसलिए',-.25),'sheet4',(1.03,1.10),'78% 72%',[st('ro0',far('b3'),A('b3','नाम',-.1)),st('ro1',A('b3','नाम',-.1))]),
 # the plates come to the store
 shot(A('c1',pad=-.85),'maastore',(1,1.04),'40% 42%',[MM((far('c1'),'warm'))],[chip(A('c1','सातवें',.0),'7th Sunday')],fade=True),
 shot(A('m1',pad=-.45),'maastore',(1.04,1.08),'34% 40%',[MM((far('m1'),'warm')),NE((far('m1'),'calm'))]),
 shot(A('m1','इसलिए',-.25),'tabl',(1,1.05),'50% 50%',[st('both',far('m1'))]),
 shot(A('m1','दोनों',-.05),'maastore',(1.10,1.14),'28% 36%',[MM((far('m1'),'warm')),NE((far('m1'),'worry'))]),
 shot(A('m1',E,.20),'maastore',(1.12,1.18),'82% 36%',[MM((far('m1'),'calm')),NE((far('m1'),'sad'))]),
 shot(A('c2',pad=-.65),'seven4',(1,1.05),'50% 50%',fade=True),
 shot(A('c3',pad=-.45),'seven4',(1.05,1.10),'50% 50%',[st('red',A('c3','एक',-.05))]),
 shot(A('c3','रितु',-.25),'askteam',(1.34,1.40),'64% 30%',ASK((far('c3'),'calm'),(far('c3'),'calm'),(far('c3'),'calm'),(far('c3'),'sad')),[chip(A('c3','छप्पन',.0),'56 ghante')]),
 shot(A('c4',pad=-.55),'askteam',(1.28,1.32),'64% 30%',ASK((far('c4'),'calm'),(far('c4'),'calm'),(far('c4'),'calm'),(far('c4'),'calm'))),
 shot(A('c4','पर',-.20),'nehab',(1,1.06),'50% 40%',[NE((far('c4'),'sad'))]),
 # four steps
 shot(A('d1',pad=-.80),'speech',(1,1.03),'50% 42%',[NE((far('d1'),'calm'))],[chip(A('d1','चार',.0),'4 steps')],fade=True),
 shot(A('d1','POS',-.35),'sheet4',(1,1.05),'50% 48%',[st('ft0',far('d1'),A('d1','सबसे',-.05)),st('ft1',A('d1','सबसे',-.05))],[chip(far('d1'),'1. Peak time')]),
 shot(A('d1','उसी',-.25),'askteam',(1,1.04),'50% 42%',ASK((far('d1'),'smile'),(far('d1'),'smile'),(far('d1'),'smile'),(far('d1'),'smile')),[chip(far('d1'),'1. Peak time')]),
 shot(A('d2',pad=-.50),'sheet4',(1,1.05),'50% 48%',[st('rt1',far('d2'),A('d2','closing',-.05)),st('rt2',A('d2','closing',-.05),A('d2','weekly',-.05)),st('rt3',A('d2','weekly',-.05),A('d2','पूरी',-.05)),st('rt4',A('d2','पूरी',-.05))],[chip(A('d2','Sunday',-.1),'2. Rotate')]),
 shot(A('d2','हर',-.25),'sheet4',(1.05,1.10),'45% 60%',[st('ro0',far('d2')),pen(A('d2','हर',-.2,x=40,y=30,dur=.7))],[chip(far('d2'),'2. Rotate')]),
 shot(A('d3',pad=-.50),'sheet4',(1,1.03),'50% 40%',[st('hr1',A('d3','आठ',-.05),A('d3','अड़तालीस',-.05)),st('hr0',far('d3'),A('d3','आठ',-.05)),st('hr2',A('d3','अड़तालीस',-.05))],[chip(A('d3','एक',-.1),'3. Hours')]),
 shot(A('d3','इससे',-.25),'askteam',(1.30,1.34),'64% 30%',ASK((far('d3'),'calm'),(far('d3'),'calm'),(far('d3'),'calm'),(far('d3'),'calm')),[chip(far('d3'),'3. Hours')]),
 shot(A('d3','central',-.25),'sheet4',(1.04,1.09),'50% 80%',[st('hr2',far('d3'),A('d3','double',-.05)),st('hr3',A('d3','double',-.05))],[chip(far('d3'),'3. Hours')]),
 shot(A('d4',pad=-.50),'cab4',(1,1.04),'50% 45%',[RI((far('d4'),'calm')),PR((far('d4'),'smile'))],[chip(A('d4','Women',-.1),'4. Night shift')]),
 shot(A('d4','written',-.40),'sheet4',(1,1.04),'50% 45%',[st('ng0',far('d4'),A('d4','written',-.05)),st('ng1',A('d4','written',-.05),A('d4','safe',-.05)),st('ng2',A('d4','safe',-.05))],[chip(far('d4'),'4. Night shift')]),
 shot(A('d5',pad=-.50),'speech',(1.02,1.05),'50% 42%',[NE((far('d5'),'calm'),seqs=[G('g','d5','state',-.2,A('d5','इसलिए',-.4))])]),
 shot(A('d5','roster',-.30),'sheet4',(1,1.05),'50% 55%',[st('hrc',far('d5'))]),
 # whose name is there now
 shot(A('e1',pad=-.75),'askteam',(1,1.04),'50% 42%',ASK((far('e1'),'smile'),(far('e1'),'smile'),(far('e1'),'smile'),(far('e1'),'smile')),[chip(A('e1','एक',.0),'1 week pehle')],fade=True),
 shot(A('e2',pad=-.45),'sheet4',(1,1.05),'70% 60%',[st('nr0',far('e2'),A('e2','weekly',-.05)),st('nr1',A('e2','weekly',-.05))]),
 shot(A('e3',pad=-.50),'sheet4',(1.05,1.12),'78% 88%',[st('nr1',far('e3'),A('e3','नेहा',-.05)),st('nr2',A('e3','नेहा',-.05))]),
 shot(A('e3','अपना',-.15),'speech',(1.04,1.08),'50% 40%',[NE((far('e3'),'smile'))]),
 shot(A('e3',E,.45),'homepair',(1,1.05),'50% 45%',[st('both',far('e3')),MM((far('e3'),'smile')),RH((far('e3'),'smile'))],fade=True),
 # yours
 shot(A('g1',pad=-.60),'sheet4',(1,1.05),'50% 48%',[st('ro0',far('g1'))],fade=True),
 shot(A('g1','एक',-.25),'seven4',(1.04,1.10),'50% 50%',[st('red',A('g1','हर',-.05))]),
 shot(A('g2',pad=-.65),'tabl',(1,1.05),'62% 55%',[st('one',far('g2'))],fade=True),
 shot(A('g2',E,.35),'homepair',(1.03,1.07),'50% 45%',[st('both',far('g2')),MM((far('g2'),'smile')),RH((far('g2'),'smile'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Rosters That Are Fair","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Ritu":"Shivani","Rohit":"Niraj","Priya":"Tarini","Nikhil":"Dishant","Maa":"Usha","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
