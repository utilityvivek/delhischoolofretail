#!/usr/bin/env python3
# AI for Store Managers, lesson 3: Keep Data Safe
# python3 lessons/ai3.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'keep-data-safe'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1=V('neha','Neha','neha');K1=V('vikram','Vikram','vikram')
lines=[
 N1('a1','नेहा की screen पर, सिर्फ़ एक button बचा था। Send.','Neha ki screen par, sirf ek button bacha tha. Send.',.9),
 N1('a2','और उस एक button से, उनतीस लोगों की salary, phone number, और address, store से बाहर जाने वाले थे।','Aur us ek button se, 29 logon ki salary, phone number, aur address, store se baahar jaane waale the.',.9),
 N1('b1','काम simple था। उनतीस लोगों की छुट्टियों की, एक summary बनानी थी। नेहा ने, पूरी staff list copy की। और एक free AI app में, paste कर दी।','Kaam simple tha. 29 logon ki chhuttiyon ki, ek summary banaani thi. Neha ne, poori staff list copy ki. Aur ek free AI app mein, paste kar di.',1.3),
 N1('b2','और तभी, उसकी नज़र, चौदहवीं line पर रुक गई।','Aur tabhi, uski nazar, chaudahvin line par ruk gayi.',1.0),
 N1('b3','वो line, उसकी अपनी थी। उसका नाम। उसकी salary. और वो personal वजह, जिसके लिए, पिछले महीने उसने छुट्टी ली थी।','Woh line, uski apni thi. Uska naam. Uski salary. Aur woh personal wajah, jiske liye, pichhle mahine usne chhutti li thi.',1.3),
 E1('n1','यह बात, मैंने सिर्फ़ विक्रम सर को बताई थी।','Yeh baat, maine sirf Vikram sir ko batayi thi.',1.2),
 N2('c1','नेहा ने, list delete कर दी। क्योंकि एक बार भेजने के बाद, आप नहीं जानते, कि वो data कहाँ save होगा। और उसे, कौन पढ़ेगा।','Neha ne, list delete kar di. Kyonki ek baar bhejne ke baad, aap nahi jaante, ki woh data kahan save hoga. Aur use, kaun padhega.',1.6),
 K1('k1','नेहा, सिर्फ़ company का approved tool use कीजिए। और उसमें भी, private details, कभी paste मत कीजिए।','Neha, sirf company ka approved tool use kijiye. Aur usme bhi, private details, kabhi paste mat kijiye.',1.2),
 N3('d1','पाँच चीज़ें, never paste. नाम। Phone number. Staff records. Salary. और वो sales numbers, जो company ने, publish नहीं किए।','5 cheezein, never paste. Naam. Phone number. Staff records. Salary. Aur woh sales numbers, jo company ne, publish nahi kiye.',1.3),
 N3('d2','तो काम कैसे होगा? नाम की जगह लिखिए, Staff one, Staff two. Customer की जगह, Customer A. AI को, सिर्फ़ छुट्टियाँ count करनी हैं। उसके लिए, नाम ज़रूरी ही नहीं है।','Toh kaam kaise hoga? Naam ki jagah likhiye, Staff 1, Staff 2. Customer ki jagah, Customer A. AI ko, sirf chhuttiyan count karni hain. Uske liye, naam zaroori hi nahi hai.',1.0),
 N3('d3','Customer और staff का data, Digital Personal Data Protection Act से protected है। इसके ज़्यादातर rules, business पर, तेरह मई, दो हज़ार सत्ताईस से apply होंगे।','Customer aur staff ka data, Digital Personal Data Protection Act se protected hai. Iske zyadatar rules, business par, 13 May 2027 se apply honge.',1.0),
 N3('d4','पर trust के लिए, उस date का wait मत कीजिए।','Par trust ke liye, us date ka wait mat kijiye.',.8),
 N4('e1','नेहा ने, नई list बनाई। Staff one से, Staff twenty-nine. नाम नहीं। Number नहीं। Salary नहीं। Summary, दो minute में ready थी।','Neha ne, nayi list banayi. Staff 1 se, Staff 29. Naam nahi. Number nahi. Salary nahi. Summary, 2 minute mein ready thi.',1.6),
 N4('e2','और याद रखिए। जो आप भेजते हैं, उसकी responsibility, AI की नहीं होती। आपकी होती है।','Aur yaad rakhiye. Jo aap bhejte hain, uski responsibility, AI ki nahi hoti. Aapki hoti hai.',1.2),
 N5('g1','आज, एक sample report select कीजिए। और उसमें से, हर private detail हटाइए।','Aaj, ek sample report select kijiye. Aur usme se, har private detail hataiye.',1.8),
 N5('g2','और भेजने से पहले, ख़ुद से पूछिए। अगर इस list में, मेरा नाम होता?','Aur bhejne se pehle, khud se poochiye. Agar is list mein, mera naam hota?',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","vikram":"qDuRKMlYmrm8trt5QyBn"}
TAG={'a1':'[serious] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','n1':'[calm] ','c1':'[serious] ','k1':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','e1':'[calm] ','e2':'[serious] ','g1':'[confident] ','g2':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
SC=lambda n,on,off=None: dict(k='paper',n=n,on=on,size=[1200,750],**({'off':off} if off else {}))
def LP(cue,z,o,*q,name='lapd',**k): # the screen fills most of the picture; a strong zoom goes to the place that is given
    near=max(z)>1.17; f=1.12 if near else 1.30; return shot(cue,name,(round(z[0]*f,3),round(z[1]*f,3)),o if near else '30% 72%',[SC(*i) for i in q],**k)
W=lambda n,a=None: (lambda *m,**k: who_(n,*m,**({'as':a,**k} if a else k)))
SJ,UR,TR,RM,WF=W('sharmaji','sharma'),W('suraj'),W('tara'),W('ramesh'),W('sharmaain')
N2_=lambda l,n,v: [NE((far(l),n)),VK((far(l),v))]
SHOTS=[
 # one button
 shot({'at':'a1'},'nv3',(1,1.05),'32% 42%',[NE((far('a1'),'calm'))]),
 LP(A('a1','सिर्फ़',-.35),(1.06,1.16),'62% 62%',('sl1',far('a1'))),
 LP(A('a2',pad=-.50),(1.26,1.40),'62% 66%',('sl1',far('a2'))),
 shot(A('a2','salary',-.30),'nv3',(1.06,1.10),'26% 38%',[NE((far('a2'),'worry'))]),
 shot(A('b1',pad=-.75),'nv3',(1,1.04),'36% 42%',[NE((far('b1'),'calm'))],fade=True),
 LP(A('b1','नेहा',-.25),(1,1.05),'50% 44%',('sl0',far('b1'))),
 LP(A('b1','और',-.20),(1.05,1.10),'56% 54%',('sl0',far('b1'),A('b1','paste',.1)),('sl1',A('b1','paste',.1))),
 LP(A('b2',pad=-.55),(1.12,1.24),'42% 50%',('sl0',far('b2'),A('b2','चौदहवीं',-.05)),('sl2',A('b2','चौदहवीं',-.05))),
 shot(A('b3',pad=-.60),'nv3',(1.05,1.09),'27% 38%',[NE((far('b3'),'worry'))]),
 LP(A('b3','उसका',-.20),(1.24,1.32),'40% 50%',('sl2',far('b3'))),
 shot(A('b3','personal',-.45),'nv3',(1.10,1.15),'25% 36%',[NE((far('b3'),'sad'))]),
 shot(A('n1',pad=-.65),'nv3',(1.13,1.16),'25% 36%',[NE((far('n1'),'sad'))]),
 # she did not send it
 LP(A('c1',pad=-.70),(1,1.05),'50% 48%',('sl2',far('c1'),A('c1','delete',.05)),('sl3',A('c1','delete',.05))),
 shot(A('c1','क्योंकि',-.20),'nv3',(1.02,1.06),'32% 42%',[NE((far('c1'),'calm'))]),
 LP(A('c1','उसे',-.45),(1.04,1.09),'50% 48%',('sl3',far('c1'))),
 shot(A('k1',pad=-.60),'nv3',(1.02,1.05),'66% 42%',N2_('k1','calm','calm')),
 shot(A('k1','private',-.45),'nv3',(1,1.03),'50% 42%',N2_('k1','calm','worry')),
 shot(A('d1',pad=-.60),'card3',(1,1.04),'50% 32%',[st('nv0',far('d1'),A('d1','नाम',-.05)),st('nv1',A('d1','नाम',-.05),A('d1','Phone',-.05)),st('nv2',A('d1','Phone',-.05))]),
 shot(A('d1','Staff',-.20),'card3',(1.04,1.08),'50% 74%',[st('nv2',far('d1'),A('d1','Staff',-.05)),st('nv3',A('d1','Staff',-.05),A('d1','Salary',-.05)),st('nv4',A('d1','Salary',-.05),A('d1','sales',-.10)),st('nv5',A('d1','sales',-.10))]),
 shot(A('d2',pad=-.50),'nv3',(1,1.03),'50% 42%',N2_('d2','worry','calm')),
 shot(A('d2','नाम',-.20),'card3',(1,1.05),'50% 40%',[st('sw0',far('d2'),A('d2','Staff',-.05)),st('sw1',A('d2','Staff',-.05),A('d2','Customer',-.05,n=2)),st('sw2',A('d2','Customer',-.05,n=2))]),
 LP(A('d2','सिर्फ़',-.45),(1.04,1.10),'54% 42%',('sl4',far('d2'))),
 shot(A('d3',pad=-.55),'card3',(1,1.04),'50% 34%',[st('dp0',far('d3'),A('d3','Digital',-.05)),st('dp1',A('d3','Digital',-.05))]),
 shot(A('d3','इसके',-.20),'card3',(1.03,1.07),'50% 74%',[st('dp1',far('d3'),A('d3','तेरह',-.05)),st('dp2',A('d3','तेरह',-.05))]),
 shot(A('d4',pad=-.50),'nv3',(1.03,1.06),'70% 40%',N2_('d4','calm','warm')),
 # the same work, without a name
 shot(A('e1',pad=-.75),'nv3',(1,1.03),'34% 42%',[NE((far('e1'),'warm'))],fade=True),
 LP(A('e1','Staff',-.25),(1,1.06),'52% 44%',('sl4',far('e1'))),
 LP(A('e1','Summary',-.25),(1.04,1.10),'46% 54%',('sl4',far('e1'),A('e1','Summary',.05)),('sl5',A('e1','Summary',.05))),
 LP(A('e2',pad=-.60),(1.02,1.05),'50% 50%',('sl5',far('e2'))),
 shot(A('e2','responsibility',-.60),'nv3',(1,1.05),'50% 42%',N2_('e2','calm','calm')),
 # yours
 shot(A('g1',pad=-.75),'card3',(1,1.04),'50% 48%',[st('rx0',far('g1'))],fade=True),
 shot(A('g1','और',-.20),'card3',(1.06,1.12),'50% 32%',[st('rx0',far('g1'),A('g1','private',-.10)),st('rx1',A('g1','private',-.10))]),
 shot(A('g2',pad=-.55),'nv3',(1.04,1.07),'28% 38%',[NE((far('g2'),'warm'))]),
 shot(A('g2','अगर',-.25),'card3',(1,1.07),'50% 50%',[st('qq',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card3','nv0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Keep Data Safe","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Vikram":"Taksh","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
