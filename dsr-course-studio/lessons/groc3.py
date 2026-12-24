#!/usr/bin/env python3
# Grocery, lesson 3: Fresh Fruit and Vegetables
# python3 lessons/groc3.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'fresh-display'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
S1,S2=V('simran','Simran','simran'),V('simran','Simran','simran2');W1=V('vikram','Vikram','vikram')
lines=[
 N1('a1','हर रात, पालक ख़राब हो जाता था। सिर्फ़ पालक। बाक़ी सब, fresh रहता था।','Har raat, paalak kharaab ho jaata tha. Sirf paalak. Baaki sab, fresh rehta tha.',.9),
 N1('a2','और इसकी वजह, उसके ठीक बगल में रखी थी।','Aur iski vajah, uske theek bagal mein rakhi thi.',.9),
 N1('b1','सिमरन, fruit और vegetable section की, नई incharge थी। उसने, वजह ढूँढना शुरू किया।','Simran, fruit aur vegetable section ki, nayi incharge thi. Usne, vajah dhoondhna shuru kiya.',1.2),
 N1('b2','पहला doubt, गर्मी पर। उसने, AC तेज़ किया। अगली सुबह, पालक फिर ख़राब था।','Pehla doubt, garmi par. Usne, AC tez kiya. Agli subah, paalak phir kharaab tha.',.9),
 N1('b3','दूसरा doubt, supplier पर। उसने, supplier बदला। पालक, फिर ख़राब था।','Doosra doubt, supplier par. Usne, supplier badla. Paalak, phir kharaab tha.',.8),
 S1('s1','Sir, छह दिन में, चौवन kilo पालक, waste हो गया।','Sir, 6 din mein, 54 kilo paalak, waste ho gaya.',1.0),
 W1('w1','आपने, सब कुछ check किया। पर क्या आपने, पालक का neighbour check किया?','Aapne, sab kuch check kiya. Par kya aapne, paalak ka neighbour check kiya?',1.2),
 N2('c1','पालक के बगल में, bananas रखे थे। और apples.','Paalak ke bagal mein, bananas rakhe the. Aur apples.',1.8),
 N2('c2','पके हुए fruits, जैसे banana और apple, Ethylene बनाते हैं। यह, किसी को दिखता नहीं है। पर इससे, पत्ते वाली सब्ज़ियाँ, जल्दी ख़राब होती हैं।','Pake hue fruits, jaise banana aur apple, Ethylene banate hain. Yeh, kisi ko dikhta nahi hai. Par isse, patte waali sabziyan, jaldi kharaab hoti hain.',1.1),
 N2('c3','उसी रात, सिमरन ने, bananas और apples को, पालक से दूर रखा। बस।','Usi raat, Simran ne, bananas aur apples ko, paalak se door rakha. Bas.',1.0),
 N2('c4','सुबह, पालक fresh था।','Subah, paalak fresh tha.',1.8),
 N3('d1','तो display बनाने के, चार steps याद रखिए। Step one. Sort कीजिए। ख़राब पीस, तुरंत अलग कीजिए। एक ख़राब टमाटर, पूरी tray ख़राब कर सकता है।','Toh display banane ke, 4 steps yaad rakhiye. Step one. Sort kijiye. Kharaab piece, turant alag kijiye. Ek kharaab tamatar, poori tray kharaab kar sakta hai.',1.3),
 N3('d2','Step two. Trim कीजिए। सूखे पत्ते, और ख़राब डंठल, साफ़ कीजिए।','Step two. Trim kijiye. Sookhe patte, aur kharaab danthal, saaf kijiye.',.9),
 N3('d3','Step three. Rotate कीजिए। पुराना stock आगे, और नया stock पीछे।','Step three. Rotate kijiye. Puraana stock aage, aur naya stock peeche.',.9),
 N3('d5','और display में, भारी चीज़ें नीचे रखिए। नाज़ुक चीज़ें, ऊपर।','Aur display mein, bhaari cheezein neeche rakhiye. Naazuk cheezein, oopar.',.7),
 N3('d4','और step four. Record कीजिए। क्या फेंका, कितना फेंका, और क्यों।','Aur step four. Record kijiye. Kya phenka, kitna phenka, aur kyun.',.9),
 N4('e1','सिमरन के record ने, एक और बात बताई। सबसे ज़्यादा waste, Monday को होता था।','Simran ke record ne, ek aur baat batayi. Sabse zyada waste, Monday ko hota tha.',1.4),
 S2('s2','तो Monday को, हम, कम पालक order करेंगे।','Toh Monday ko, hum, kam paalak order karenge.',.8),
 N4('e2','एक हफ़्ते बाद, waste, चौवन kilo से, नौ kilo रह गया।','Ek hafte baad, waste, 54 kilo se, 9 kilo reh gaya.',1.2),
 N5('g1','कल, store खुलने से पहले, एक fresh display तैयार कीजिए। Sort, trim, rotate, record.','Kal, store khulne se pehle, ek fresh display taiyaar kijiye. Sort, trim, rotate, record.',1.8),
 N5('g2','और अगर कोई product, बार-बार ख़राब हो रहा है, तो सिर्फ़ उसे मत देखिए। उसके neighbour को भी देखिए।','Aur agar koi product, baar-baar kharaab ho raha hai, toh sirf use mat dekhiye. Uske neighbour ko bhi dekhiye.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","simran":"ZI6I4a3UGgs1DXxqWjBV","vikram":"qDuRKMlYmrm8trt5QyBn"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[serious] ','c2':'[confident] ','c3':'[calm] ','c4':'[warmly] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','s1':'[calm] ','s2':'[confident] ','w1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
V3=lambda l,s,v: [SM((far(l),s)),VK((far(l),v))]
FA=lambda l: st('far',far(l))
OL=lambda l: st('old',far(l))
SHOTS=[
 # only the spinach
 shot({'at':'a1'},'spi3',(1.06,1.14),'50% 48%',[st('old',A('a1','ख़राब',-.10))]),
 shot(A('a1','बाक़ी',-.20),'veg3',(1,1.04),'40% 42%',[SM((far('a1'),'worry'))]),
 shot(A('a2',pad=-.60),'spi3',(1.12,1.0),'50% 48%',[OL('a2')]),
 shot(A('b1',pad=-.75),'veg3',(1,1.04),'34% 42%',[SM((far('b1'),'calm'))],fade=True),
 shot(A('b1','उसने',-.20),'card3',(1,1.03),'50% 40%',[st('db0',far('b1'))]),
 shot(A('b2',pad=-.55),'card3',(1.02,1.06),'50% 32%',[st('db0',far('b2'),A('b2','गर्मी',-.10)),st('dq1',A('b2','गर्मी',-.10),A('b2','अगली',-.05)),st('db1',A('b2','अगली',-.05))]),
 shot(A('b2','पालक',-.20),'spi3',(1.10,1.16),'50% 48%',[OL('b2')]),
 shot(A('b3',pad=-.45),'card3',(1.03,1.07),'50% 52%',[st('db1',far('b3'),A('b3','supplier',-.10)),st('dq2',A('b3','supplier',-.10),A('b3','पालक',-.30)),st('db2',A('b3','पालक',-.30))]),
 shot(A('b3','पालक',.35),'veg3',(1.05,1.09),'26% 38%',[SM((far('b3'),'sad'))]),
 shot(A('s1',pad=-.35),'veg3',(1,1.04),'44% 42%',V3('s1','sad','calm'),[chip(A('s1','चौवन',.0),'54 kilo')]),
 shot(A('w1',pad=-.50),'veg3',(1.04,1.06),'74% 38%',V3('w1','worry','calm')),
 shot(A('w1','पर',-.20),'veg3',(1,1.04),'56% 42%',[SM((far('w1'),'worry'),(A('w1',E,-.4),'calm')),VK((far('w1'),'warm'))]),
 # the neighbour
 shot(A('c1',pad=-.75),'spi3',(1.14,1.20),'16% 52%'),
 shot(A('c1','और',-.20),'spi3',(1.18,1.24),'86% 52%'),
 shot(A('c2',pad=-.50),'spi3',(1,1.05),'50% 48%',[],[term(A('c2','Ethylene',.0),'Ethylene','Pake fruits se banta hai',A('c2','यह',-.25))]),
 shot(A('c2','यह',-.20),'veg3',(1.05,1.08),'74% 38%',[VK((far('c2'),'calm'))]),
 shot(A('c2','पर',-.20),'spi3',(1.10,1.20),'50% 46%',[OL('c2')]),
 shot(A('c3',pad=-.55),'veg3',(1,1.04),'42% 42%',[SM((far('c3'),'calm'))],fade=True),
 shot(A('c3','पालक',-.10),'spi3',(1,1.05),'50% 48%',[st('far',A('c3','दूर',-.05))]),
 shot(A('c4',pad=-.70),'veg3',(1.02,1.06),'40% 42%',[FA('c4'),SM((far('c4'),'smile'))]),
 # four steps
 shot(A('d1',pad=-.65),'veg3',(1,1.03),'50% 42%',[FA('d1'),*V3('d1','calm','warm')]),
 shot(A('d1','Step',-.25),'card3',(1,1.05),'50% 32%',[st('fs0',far('d1'),A('d1','Sort',-.05)),st('fs1',A('d1','Sort',-.05))]),
 shot(A('d1','एक',-.20),'tom3',(1.04,1.18),'50% 46%'),
 shot(A('d2',pad=-.50),'card3',(1.02,1.05),'50% 45%',[st('fs1',far('d2'),A('d2','Trim',-.05)),st('fs2',A('d2','Trim',-.05))]),
 shot(A('d2','सूखे',-.20),'spi3',(1.24,1.34),'44% 56%',[OL('d2')]),
 shot(A('d3',pad=-.45),'card3',(1.03,1.07),'50% 66%',[st('fs2',far('d3'),A('d3','Rotate',-.05)),st('fs3',A('d3','Rotate',-.05))]),
 shot(A('d5',pad=-.45),'card3',(1,1.05),'50% 50%',[st('hv0',far('d5'),A('d5','नाज़ुक',-.10)),st('hv1',A('d5','नाज़ुक',-.10))]),
 shot(A('d4',pad=-.45),'card3',(1.04,1.08),'50% 88%',[st('fs3',far('d4'),A('d4','Record',-.05)),st('fs4',A('d4','Record',-.05))]),
 shot(A('d4','कितना',-.20),'tom3',(1,1.05),'50% 48%'),
 # what the record knew
 shot(A('e1',pad=-.65),'veg3',(1.03,1.06),'30% 40%',[FA('e1'),SM((far('e1'),'calm'))],fade=True),
 shot(A('e1','सबसे',-.20),'card3',(1,1.05),'38% 55%',[st('wk1',far('e1'),A('e1','Monday',-.10)),st('wk2',A('e1','Monday',-.10))]),
 shot(A('s2',pad=-.45),'veg3',(1.02,1.05),'34% 40%',[FA('s2'),*V3('s2','smile','warm')]),
 shot(A('e2',pad=-.55),'card3',(1,1.05),'50% 52%',[st('ww0',far('e2'),A('e2','नौ',-.10)),st('ww1',A('e2','नौ',-.10))]),
 # yours
 shot(A('g1',pad=-.85),'veg3',(1,1.04),'50% 42%',[FA('g1'),*V3('g1','smile','smile')],fade=True),
 shot(A('g1','Sort',-.25),'card3',(1,1.04),'50% 48%',[st('fs0',far('g1'),A('g1','Sort',-.05)),st('fs1',A('g1','Sort',-.05),A('g1','trim',-.05)),st('fs2',A('g1','trim',-.05),A('g1','rotate',-.05)),st('fs3',A('g1','rotate',-.05),A('g1','record',-.05)),st('fs4',A('g1','record',-.05))]),
 shot(A('g2',pad=-.50),'spi3',(1.22,1.28),'50% 46%',[OL('g2')]),
 shot(A('g2','उसके',-.20),'spi3',(1.12,1.0),'50% 48%',[OL('g2')]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card3','db0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Fresh Fruit and Vegetables","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Simran":"Riya","Vikram":"Taksh","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
