#!/usr/bin/env python3
# Grocery, lesson 2: Cold Stays Cold
# python3 lessons/groc2.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'cold-stays-cold'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1,K2=V('nikhil','Nikhil','nikhil'),V('nikhil','Nikhil','nikhil2');P1=V('priya','Priya','priya');H1=V('harpreet','Harpreet','harpreet')
lines=[
 N1('a1','तीन लोगों ने, इस fridge को, हाथ लगाकर check किया। तीनों ने कहा, यह ठंडा है।','3 logon ne, is fridge ko, haath lagakar check kiya. Teeno ne kaha, yeh thanda hai.',.9),
 N1('a2','Thermometer ने कहा, ग्यारह degree.','Thermometer ne kaha, 11 degree.',.9),
 N1('b1','Sunday की सुबह थी। प्रिया ने, paneer और curd की पूरी wall, बहुत सुंदर सजाई थी। एक भी जगह, ख़ाली नहीं थी।','Sunday ki subah thi. Priya ne, paneer aur curd ki poori wall, bahut sundar sajaayi thi. Ek bhi jagah, khaali nahi thi.',1.2),
 P1('p1','देखिए, shelf कितनी full है!','Dekhiye, shelf kitni full hai!',.6),
 N1('b2','सिर्फ़ निखिल, temperature log भर रहा था। और वो, रुक गया।','Sirf Nikhil, temperature log bhar raha tha. Aur woh, ruk gaya.',1.0),
 K1('k1','प्रिया, यहाँ ग्यारह degree दिख रहा है।','Priya, yahan 11 degree dikh raha hai.',.7),
 P1('p2','पर हाथ लगाने पर तो, ठंडा लग रहा है।','Par haath lagaane par toh, thanda lag raha hai.',.6),
 N2('c1','और यहीं, सबसे ज़्यादा लोग, गलती करते हैं। हाथ, सिर्फ़ ठंडा बता सकता है। Safe है या नहीं, यह सिर्फ़ thermometer बताता है।','Aur yahin, sabse zyada log, galti karte hain. Haath, sirf thanda bata sakta hai. Safe hai ya nahi, yeh sirf thermometer batata hai.',1.4),
 N2('d1','दो numbers याद रखिए। Chilled food, पाँच degree, या उससे कम। Frozen food, minus अठारह degree, या उससे कम।','2 numbers yaad rakhiye. Chilled food, 5 degree, ya usse kam. Frozen food, minus 18 degree, ya usse kam.',1.0),
 N2('d2','इसलिए, हर shift में, temperature पढ़िए। और log में, वही number लिखिए, जो आपने देखा है।','Isliye, har shift mein, temperature padhiye. Aur log mein, wahi number likhiye, jo aapne dekha hai.',.9),
 N3('e1','अब निखिल के पास, सिर्फ़ दस minute थे।','Ab Nikhil ke paas, sirf 10 minute the.',1.4),
 N3('e2','Step one. Time और temperature लिखिए। Step two. Supervisor को, तुरंत call कीजिए।','Step one. Time aur temperature likhiye. Step two. Supervisor ko, turant call kijiye.',.9),
 N3('e3','Step three. Fridge का door बंद रखिए। Step four. Food को, दूसरे working fridge में shift कीजिए।','Step three. Fridge ka door band rakhiye. Step four. Food ko, doosre working fridge mein shift kijiye.',.8),
 N3('e4','और Step five. जब तक supervisor approve न करें, उस fridge से, कुछ भी मत बेचिए।','Aur step five. Jab tak supervisor approve na karen, us fridge se, kuch bhi mat bechiye.',.8),
 N4('f1','हरप्रीत सर आए। उन्होंने, fridge को ध्यान से देखा। और एक line पर, उँगली रखी।','Harpreet sir aaye. Unhone, fridge ko dhyaan se dekha. Aur ek line par, ungli rakhi.',1.3),
 H1('h1','Fridge ख़राब नहीं है, प्रिया। इसके अंदर, हवा ही नहीं जा रही।','Fridge kharaab nahi hai, Priya. Iske andar, hawa hi nahi jaa rahi.',.9),
 N4('f2','यह, load line है। Products, इस line से ऊपर हों, तो ठंडी हवा, रुक जाती है।','Yeh, load line hai. Products, is line se oopar hon, toh thandi hawa, ruk jaati hai.',1.2),
 N4('f3','सबसे full shelf ने ही, fridge को गरम कर दिया था।','Sabse full shelf ne hi, fridge ko garam kar diya tha.',1.0),
 N4('f4','उस दिन, पैंतीस packets, बेचे नहीं गए। पर कोई बीमार भी, नहीं हुआ।','Us din, 35 packets, beche nahi gaye. Par koi beemaar bhi, nahi hua.',1.4),
 K2('k2','चार degree. अब, ठीक है।','4 degree. Ab, theek hai.',1.3),
 N5('g1','आज की shift में, temperature log भरिए। और अपने section में, एक risk ढूँढिए।','Aaj ki shift mein, temperature log bhariye. Aur apne section mein, ek risk dhoondhiye.',1.8),
 N5('g2','और अगर कोई कहे, हाथ लगाकर देखा है, ठंडा है, तो उनसे, सिर्फ़ एक चीज़ पूछिए। Number क्या है?','Aur agar koi kahe, haath lagakar dekha hai, thanda hai, toh unse, sirf ek cheez poochiye. Number kya hai?',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","nikhil":"sd5bV3QomAJtiGe812sZ","priya":"FFmp1h1BMl0iVHA0JxrI","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','c1':'[serious] ','d1':'[confident] ','d2':'[confident] ','e1':'[serious] ','e2':'[confident] ','e3':'[confident] ','e4':'[serious] ','f1':'[calm] ','f2':'[confident] ','f3':'[calm] ','f4':'[calm] ','g1':'[confident] ','g2':'[warmly] ','k1':'[calm] ','k2':'[warmly] ','p1':'[warmly] ','p2':'[calm] ','h1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
T3=lambda l,m: [RT((far(l),m)),RO((far(l),m)),PR((far(l),m))]
F2=lambda l,n,p: [NK((far(l),n)),PR((far(l),p))]
H2=lambda l,h,p: [HA((far(l),h)),PR((far(l),p))]
T4=lambda l: st('t4',far(l))
SHOTS=[
 # three hands
 shot({'at':'a1'},'tri2',(1,1.04),'50% 42%',T3('a1','smile')),
 shot(A('a1','तीनों',-.20),'tri2',(1.07,1.11),'50% 36%',T3('a1','smile')),
 shot(A('a2',pad=-.55),'dis2',(1.20,1.42),'51% 12%'),
 shot(A('b1',pad=-.70),'fri2',(1,1.04),'64% 42%',[PR((far('b1'),'smile'))],fade=True),
 shot(A('b1','बहुत',-.20),'fri2',(1.06,1.10),'74% 38%',[PR((far('b1'),'smile'))]),
 shot(A('b1','एक',-.20),'dis2',(1,1.05),'50% 70%'),
 shot(A('p1',pad=-.45),'fri2',(1.04,1.07),'74% 38%',[PR((far('p1'),'smile'))]),
 shot(A('b2',pad=-.55),'card2',(1,1.05),'50% 60%',[st('lg2',far('b2'),A('b2','था',.0)),st('lg3',A('b2','था',.0))]),
 shot(A('b2','और',.05),'fri2',(1.05,1.09),'26% 38%',[NK((far('b2'),'worry'))]),
 shot(A('k1',pad=-.35),'fri2',(1,1.03),'44% 42%',F2('k1','worry','smile')),
 shot(A('p2',pad=-.35),'fri2',(1.04,1.07),'74% 38%',F2('p2','worry','calm')),
 # what a hand can tell
 shot(A('c1',pad=-.70),'fri2',(1,1.03),'50% 42%',F2('c1','worry','worry')),
 shot(A('c1','हाथ',-.20),'tri2',(1.05,1.10),'50% 66%',T3('c1','calm')),
 shot(A('c1','Safe',-.15),'dis2',(1.10,1.34),'51% 12%'),
 shot(A('d1',pad=-.60),'card2',(1,1.04),'50% 36%',[st('nm_0',far('d1'),A('d1','पाँच',-.10)),st('nm_1',A('d1','पाँच',-.10))]),
 shot(A('d1','Frozen',-.20),'card2',(1.03,1.08),'50% 78%',[st('nm_1',far('d1'),A('d1','अठारह',-.45)),st('nm_2',A('d1','अठारह',-.45))]),
 shot(A('d2',pad=-.45),'card2',(1,1.05),'50% 45%',[st('lg0',far('d2'),A('d2','temperature',-.05)),st('lg1',A('d2','temperature',-.05))]),
 shot(A('d2','और',-.20),'card2',(1.05,1.10),'50% 58%',[st('lg1',far('d2'),A('d2','वही',-.05)),st('lg2',A('d2','वही',-.05))]),
 # ten minutes
 shot(A('e1',pad=-.65),'fri2',(1,1.05),'44% 42%',F2('e1','worry','worry'),[chip(A('e1','दस',.0),'10 minute')],fade=True),
 shot(A('e2',pad=-.45),'card2',(1,1.05),'50% 30%',[st('tn0',far('e2'),A('e2','Time',-.05)),st('tn1',A('e2','Time',-.05))]),
 shot(A('e2','Step',-.20,n=2),'card2',(1.05,1.08),'50% 38%',[st('tn1',far('e2'),A('e2','Supervisor',-.05)),st('tn2',A('e2','Supervisor',-.05))]),
 shot(A('e3',pad=-.45),'card2',(1.03,1.07),'50% 55%',[st('tn2',far('e3'),A('e3','Fridge',-.05)),st('tn3',A('e3','Fridge',-.05))]),
 shot(A('e3','Step',-.20,n=2),'card2',(1.06,1.09),'50% 68%',[st('tn3',far('e3'),A('e3','Food',-.05)),st('tn4',A('e3','Food',-.05))]),
 shot(A('e4',pad=-.45),'card2',(1.04,1.09),'50% 88%',[st('tn4',far('e4'),A('e4','supervisor',-.25)),st('tn5',A('e4','supervisor',-.25))]),
 shot(A('e4','उस',-.20),'fri2',(1,1.03),'50% 42%',F2('e4','calm','worry')),
 # the line nobody saw
 shot(A('f1',pad=-.75),'har2',(1,1.04),'34% 42%',[HA((far('f1'),'calm'))],fade=True),
 shot(A('f1','और',-.20),'dis2',(1.04,1.12),'50% 52%'),
 shot(A('h1',pad=-.55),'har2',(1.02,1.05),'34% 40%',H2('h1','calm','worry')),
 shot(A('f2',pad=-.65),'dis2',(1.06,1.10),'50% 55%'),
 shot(A('f2','तो',-.20),'dis2',(1.16,1.24),'50% 55%'),
 shot(A('f3',pad=-.45),'har2',(1.05,1.09),'74% 38%',H2('f3','calm','sad')),
 shot(A('f4',pad=-.65),'har2',(1,1.03),'50% 42%',H2('f4','calm','sad'),[chip(A('f4','पैंतीस',.0),'35 packets')]),
 shot(A('f4','पर',-.20),'har2',(1.04,1.07),'34% 38%',H2('f4','warm','calm')),
 shot(A('k2',pad=-.70),'fri2',(1,1.04),'40% 42%',[T4('k2'),*F2('k2','smile','smile')]),
 shot(A('k2','अब',.35),'dis2',(1.05,1.20),'51% 14%',[st('ok',far('k2'))]),
 # yours
 shot(A('g1',pad=-.55),'card2',(1,1.04),'50% 40%',[st('lg0',far('g1'),A('g1','log',-.35)),st('lg1',A('g1','log',-.35),A('g1','भरिए',-.10)),st('lg2',A('g1','भरिए',-.10))]),
 shot(A('g1','और',-.20),'dis2',(1.02,1.10),'50% 58%'),
 shot(A('g2',pad=-.60),'tri2',(1,1.05),'50% 42%',T3('g2','smile')),
 shot(A('g2','उनसे',-.35),'fri2',(1.04,1.07),'26% 38%',[T4('g2'),NK((far('g2'),'smile'))]),
 shot(A('g2','Number',-.25),'dis2',(1.24,1.40),'51% 12%',[st('ok',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card2','nm_0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Cold Stays Cold","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Nikhil":"Dishant","Priya":"Tarini","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
