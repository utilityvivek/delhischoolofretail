#!/usr/bin/env python3
# First-Time Supervisor, lesson 8: Read Three Numbers, Do One Thing
# python3 lessons/sup8.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'three-numbers'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2,E3=[V('neha','Neha','neha'+s) for s in ('','2','3')];A1,A2=V('manager','Area manager','manager'),V('manager','Area manager','manager2')
lines=[
 N1('a1','Area manager ने phone पर, नेहा से, तीन numbers पूछे।','Area manager ne phone par, Neha se, 3 numbers pooche.',.9),
 A1('m1','नेहा, कल का conversion, average bill, और items per bill, क्या था?','Neha, kal ka conversion, average bill, aur items per bill, kya tha?',.6,radio=True),
 E1('n1','जी Ma\'am. मैं अभी check करके बताती हूँ।','Ji Ma\'am. Main abhi check karke batati hoon.',.8),
 N1('a2','सच यह था, कि नेहा को, इनमें से एक भी number समझ नहीं आता था।','Sach yeh tha, ki Neha ko, inme se ek bhi number samajh nahi aata tha.',1.0),
 N1('a3','और यह बात, उसने किसी को बताई भी नहीं थी।','Aur yeh baat, usne kisi ko batayi bhi nahi thi.',.7),
 N2('b1','उसी शाम, वो रोहित के पापा से मिलने, hospital गई।','Usi shaam, woh Rohit ke Papa se milne, hospital gayi.',1.4),
 N2('b2','वहाँ doctor ने, तीन numbers देखे। Pulse. Blood pressure. और temperature.','Wahan doctor ne, 3 numbers dekhe. Pulse. Blood pressure. Aur temperature.',.8),
 N2('b3','दो numbers ठीक थे। एक ठीक नहीं था। और doctor ने, सिर्फ़ उसी एक की medicine दी।','2 numbers theek the. Ek theek nahi tha. Aur doctor ne, sirf usi ek ki medicine di.',.8),
 E1('n2','हमारा store भी, ऐसा ही है।','Hamara store bhi, aisa hi hai.',1.6),
 N3('c1','Number one. Conversion. सौ लोग store में आए। उनमें से कितनों ने, कुछ ख़रीदा?','Number one. Conversion. 100 log store mein aaye. Unme se kitnon ne, kuch khareeda?',1.3),
 N3('c2','Conversion कम है, तो लोग आ रहे हैं, पर ख़ाली हाथ जा रहे हैं। Action. हर customer को, एक minute के अंदर, help offer कीजिए।','Conversion kam hai, toh log aa rahe hain, par khaali haath jaa rahe hain. Action. Har customer ko, ek minute ke andar, help offer kijiye.',.8),
 N3('c3','Number two. Average bill. एक bill, average कितने रुपये का है? कम है, तो customer को, एक better option भी दिखाइए।','Number two. Average bill. Ek bill, average kitne rupaye ka hai? Kam hai, toh customer ko, ek better option bhi dikhaiye.',.9),
 N3('c4','Number three. Items per bill. एक bill में, average कितने products हैं? कम हैं, तो एक matching product, suggest कीजिए।','Number three. Items per bill. Ek bill mein, average kitne products hain? Kam hain, toh ek matching product, suggest kijiye.',.9),
 N4('d1','नेहा ने, कल के numbers लिखे। चार सौ लोग आए। अड़तालीस bills बने। Conversion, बारह percent. पिछले हफ़्ते, पंद्रह था।','Neha ne, kal ke numbers likhe. 400 log aaye. 48 bills bane. Conversion, 12 percent. Pichhle hafte, 15 tha.',1.3),
 N4('d2','बाकी दोनों numbers, ठीक थे। तो action भी, सिर्फ़ एक था।','Baaki dono numbers, theek the. Toh action bhi, sirf ek tha.',.8),
 E2('n3','आज, सिर्फ़ एक काम। Trial room के बाहर, कोई customer, अकेले wait नहीं करेगा।','Aaj, sirf ek kaam. Trial room ke baahar, koi customer, akele wait nahi karega.',.8),
 N4('e1','अगले Saturday, फिर चार सौ लोग आए। पर इस बार, चौंसठ bills बने।','Agle Saturday, phir 400 log aaye. Par is baar, 64 bills bane.',1.3),
 N4('e2','सोलह bills ज़्यादा। बत्तीस हज़ार रुपये की, extra sale. और customers, उतने ही थे।','16 bills zyada. 32,000 rupaye ki, extra sale. Aur customers, utne hi the.',.8),
 N5('g1','आज अपने store का, एक number चुनिए। और उसका एक action, board पर लिखिए।','Aaj apne store ka, ek number chuniye. Aur uska ek action, board par likhiye.',1.6),
 A2('m2','बहुत अच्छा, नेहा। यह सब, आपने कहाँ सीखा?','Bahut achha, Neha. Yeh sab, aapne kahan seekha?',1.6,radio=True),
 E3('n4','Hospital में, Ma\'am.','Hospital mein, Ma\'am.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","manager":"EPxOXSi3HI8SSCmHimu3"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[confident] ','c2':'[confident] ','c3':'[confident] ','c4':'[confident] ','d1':'[calm] ','d2':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','m1':'[confident] ','m2':'[warmly] ','n1':'[calm] ','n2':'[calm] ','n3':'[confident] ','n4':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO=lambda *m,**k: who_('rohit',*m,**k); AN=lambda *m,**k: who_('anjali',*m,**k); MM=lambda *m,**k: who_('meera',*m,**k); PP=lambda *m,**k: who_('papa',*m,**k); DR=lambda *m,**k: who_('doctor',*m,**k)
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
HP=lambda l,p='calm',n='calm',d='calm': [PP((far(l),p)),NE((far(l),n)),DR((far(l),d))]
SHOTS=[
 # a call
 shot({'at':'a1'},'call8',(1,1.03),'50% 42%',[NE((far('a1'),'calm'))]),
 shot(A('m1',pad=-.40),'call8',(1.03,1.07),'50% 40%',[NE((far('m1'),'calm'),(A('m1','average',.0),'worry'))],[chip(A('m1','conversion',.0),'Conversion',A('m1','average',-.1)),chip(A('m1','average',.0),'Average bill',A('m1','items',-.1)),chip(A('m1','items',.0),'Items per bill')]),
 shot(A('n1',pad=-.35),'call8',(1.06,1.09),'50% 38%',[NE((far('n1'),'worry'),(A('n1','अभी',.0),'calm'))]),
 shot(A('a2',pad=-.55),'card8',(1,1.05),'50% 48%',[st('qq',far('a2'))]),
 shot(A('a3',pad=-.45),'call8',(1.05,1.09),'50% 38%',[NE((far('a3'),'worry'))]),
 # three other numbers
 shot(A('b1',pad=-.75),'hosp8',(1,1.04),'50% 45%',HP('b1','calm','warm'),fade=True),
 shot(A('b2',pad=-.50),'moni8',(1,1.05),'50% 50%',[st('mo1',A('b2','Pulse',-.05),A('b2','Blood',-.05)),st('mo2',A('b2','Blood',-.05),A('b2','और',-.05)),st('mo3',A('b2','और',-.05))]),
 shot(A('b3',pad=-.45),'moni8',(1.05,1.09),'50% 60%',[st('mo4',far('b3'))]),
 shot(A('b3','doctor',-.30),'hosp8',(1.06,1.10),'60% 35%',HP('b3')),
 shot(A('n2',pad=-.85),'hosp8',(1.14,1.19),'56% 32%',HP('n2','smile','calm','smile')),
 # what each number says
 shot(A('c1',pad=-.70),'card8',(1,1.05),'50% 48%',[st('cn0',far('c1'),A('c1','कितनों',-.10)),st('cn1',A('c1','कितनों',-.10))],fade=True),
 shot(A('c2',pad=-.45),'card8',(1.02,1.05),'50% 40%',[st('ac1',far('c2'),A('c2','Action',-.10)),st('ac2',A('c2','Action',-.10))]),
 shot(A('c2','हर',-.25),'serve8',(1,1.05),'50% 42%',[PR((far('c2'),'smile')),AN((far('c2'),'calm'),(A('c2','help',.0),'smile'))],[chip(A('c2','एक',.0),'1 minute mein help')]),
 shot(A('c3',pad=-.50),'card8',(1,1.05),'50% 40%',[st('ab1',far('c3'))]),
 shot(A('c3','कम',-.25),'serve8',(1,1.05),'50% 55%',[st('better',A('c3','better',-.10)),PR((far('c3'),'warm')),AN((far('c3'),'calm'),(A('c3','दिखाइए',.0),'smile'))],[chip(A('c3','better',.0),'Better option')]),
 shot(A('c4',pad=-.50),'card8',(1.02,1.05),'50% 40%',[st('ib1',far('c4'))]),
 shot(A('c4','कम',-.25),'serve8',(1,1.05),'55% 55%',[st('better',far('c4'),A('c4','matching',-.10)),st('match',A('c4','matching',-.10)),PR((far('c4'),'smile')),AN((far('c4'),'calm'),(A('c4','suggest',.0),'smile'))],[chip(A('c4','matching',.0),'Matching product')]),
 # yesterday
 shot(A('d1',pad=-.70),'card8',(1,1.04),'50% 40%',[st('dk0',far('d1'),A('d1','चार',-.05)),st('dk1',A('d1','चार',-.05),A('d1','अड़तालीस',-.05)),st('dk2',A('d1','अड़तालीस',-.05)),pen(A('d1','नेहा',-.1,x=60,y=-60,dur=.7),A('d1','अड़तालीस',-.2,x=40,y=60,dur=.5))],fade=True),
 shot(A('d1','Conversion',-.30),'card8',(1.06,1.12),'50% 78%',[st('dk2',far('d1'),A('d1','Conversion',-.05)),st('dk3',A('d1','Conversion',-.05),A('d1','पिछले',-.05)),st('dk4',A('d1','पिछले',-.05))]),
 shot(A('d2',pad=-.45),'card8',(1,1.05),'50% 45%',[st('th1',far('d2'))]),
 shot(A('n3',pad=-.50),'bord8',(1,1.03),'50% 42%',[st('bd1',far('n3'),A('n3','Trial',-.10)),st('bd2',A('n3','Trial',-.10)),NE((far('n3'),'calm'))]),
 shot(A('n3','कोई',-.15),'trial8',(1,1.04),'50% 42%',[RO((far('n3'),'calm'),(A('n3','अकेले',.0),'smile')),MM((far('n3'),'worry'),(A('n3','wait',.0),'smile'))]),
 # the same four hundred
 shot(A('e1',pad=-.70),'trial8',(1.04,1.07),'50% 40%',[RO((far('e1'),'smile')),MM((far('e1'),'smile'))],[chip(A('e1','Saturday',.0),'Saturday')],fade=True),
 shot(A('e1','फिर',-.25),'card8',(1,1.05),'50% 45%',[st('sa0',far('e1'),A('e1','चार',-.05)),st('sa1',A('e1','चार',-.05),A('e1','चौंसठ',-.05)),st('sa2',A('e1','चौंसठ',-.05))]),
 shot(A('e2',pad=-.40),'card8',(1.06,1.10),'50% 80%',[st('sa2',far('e2'),A('e2','सोलह',-.05)),st('sa3',A('e2','सोलह',-.05),A('e2','बत्तीस',-.05)),st('sa4',A('e2','बत्तीस',-.05))]),
 shot(A('e2','और',-.25),'serve8',(1,1.05),'50% 42%',[st('match',far('e2')),PR((far('e2'),'smile')),AN((far('e2'),'smile'))]),
 # yours
 shot(A('g1',pad=-.75),'bord8',(1,1.05),'54% 42%',[st('bd1',A('g1','number',-.05),A('g1','action',-.05)),st('bd2',A('g1','action',-.05)),NE((far('g1'),'warm'))],fade=True),
 shot(A('m2',pad=-.75),'call8',(1,1.04),'50% 42%',[NE((far('m2'),'calm'),(A('m2','बहुत',.1),'warm'))]),
 shot(A('m2',E,.15),'call8',(1.08,1.13),'50% 36%',[NE((far('m2'),'warm'),(A('n4',pad=-.1),'smile'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card8','qq')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Read Three Numbers, Do One Thing","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Area manager":"Kavita","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
