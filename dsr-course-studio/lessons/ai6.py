#!/usr/bin/env python3
# AI for Store Managers, lesson 6: From Report to Three Actions
# python3 lessons/ai6.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'report-to-actions'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1,K2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');T1=V('tara','Tara','tara');I1=V('ai','AI','ai')
lines=[
 N1('a1','विक्रम के घर के door पर, एक chit लगी थी। Papa, आज story?','Vikram ke ghar ke door par, ek chit lagi thi. Papa, aaj story?',.9),
 N1('a2','इस हफ़्ते की, यह चौथी chit थी। और चारों रातें, विक्रम के आने तक, तारा सो चुकी थी।','Is hafte ki, yeh chauthi chit thi. Aur chaaron raatein, Vikram ke aane tak, Tara so chuki thi.',.9),
 N1('b1','वजह थी, sales report. हर रात, एक घंटा। Numbers पढ़ना, वजह ढूँढना, और area manager को, तीन actions भेजना।','Wajah thi, sales report. Har raat, ek ghanta. Numbers padhna, wajah dhoondhna, aur area manager ko, 3 actions bhejna.',1.3),
 N1('b2','उस रात, विक्रम ने AI की help ली। सिर्फ़ totals लिखे। किसी का नाम नहीं। और पूछा, sales कम क्यों हुई?','Us raat, Vikram ne AI ki help li. Sirf totals likhe. Kisi ka naam nahi. Aur poocha, sales kam kyun hui?',1.0),
 I1('i1','Sales, अठारह percent कम हुई है। Main reason, पिछले हफ़्ते की बारिश।','Sales, 18 percent kam hui hai. Main reason, pichhle hafte ki baarish.',.9),
 K1('k1','बारिश? पिछले हफ़्ते, एक दिन भी बारिश नहीं हुई।','Baarish? Pichhle hafte, ek din bhi baarish nahi hui.',1.0),
 N2('c1','और percent भी, गलत था। चार लाख से, तीन लाख चालीस हज़ार। यह अठारह नहीं, पंद्रह percent है।','Aur percent bhi, galat tha. 4 lakh se, 3 lakh 40 hazaar. Yeh 18 nahi, 15 percent hai.',1.4),
 N2('c2','AI, numbers पढ़ सकता है। पर वो, आपके store में खड़ा नहीं था। इसलिए, सही तरीक़ा, तीन steps का है।','AI, numbers padh sakta hai. Par woh, aapke store mein khada nahi tha. Isliye, sahi tareeka, 3 steps ka hai.',1.0),
 N3('d1','Step one. सिर्फ़ totals लिखिए। Sales, bills, और footfall. इस हफ़्ते के, और पिछले हफ़्ते के।','Step one. Sirf totals likhiye. Sales, bills, aur footfall. Is hafte ke, aur pichhle hafte ke.',1.2),
 N3('d2','Step two. तीन likely reasons माँगिए। Likely का मतलब है, शायद। इसलिए हर reason, store में जाकर check कीजिए।','Step two. 3 likely reasons maangiye. Likely ka matlab hai, shaayad. Isliye har reason, store mein jaakar check kijiye.',.9),
 N3('d3','Step three. तीन actions माँगिए। हर action में, तीन बातें हों। क्या, कौन, और कब तक।','Step three. 3 actions maangiye. Har action mein, 3 baatein hon. Kya, kaun, aur kab tak.',.9),
 N3('d4','और हर number, calculator पर, ख़ुद check कीजिए।','Aur har number, calculator par, khud check kijiye.',.8),
 N4('e1','AI के तीन reasons में से, एक सही निकला। Saturday को, एक trial room बंद था। विक्रम ने, पहला action लिखा। कल ग्यारह बजे तक, trial room ठीक।','AI ke 3 reasons mein se, ek sahi nikla. Saturday ko, ek trial room band tha. Vikram ne, pehla action likha. Kal 11 baje tak, trial room theek.',1.6),
 N4('e2','Report, एक घंटे में नहीं, पंद्रह minute में पूरी हुई। और उस रात, door पर, कोई chit नहीं थी।','Report, ek ghante mein nahi, 15 minute mein poori hui. Aur us raat, door par, koi chit nahi thi.',1.2),
 T1('t1','पापा! पापा, आज story?','Papa! Papa, aaj story?',1.6),
 K2('k2','आज, दो stories.','Aaj, do stories.',.8),
 N5('g1','आज, पिछले हफ़्ते के totals से, यही कीजिए। तीन reasons. तीन actions. और हर number का, अपना check.','Aaj, pichhle hafte ke totals se, yahi kijiye. 3 reasons. 3 actions. Aur har number ka, apna check.',2.0),
 N5('g2','AI, आपका एक घंटा बचा सकता है। वो घंटा किसका होगा, यह आप decide कीजिए।','AI, aapka ek ghanta bacha sakta hai. Woh ghanta kiska hoga, yeh aap decide kijiye.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","vikram":"qDuRKMlYmrm8trt5QyBn","tara":"nUX4UWK0Tf1qh5zvFZWR","ai":"puSx6jKmsrGQMNOlBw1X"}
TAG={'a1':'[calm] ','a2':'[calm] ','b1':'[calm] ','b2':'[calm] ','i1':'[confident] ','k1':'[calm] ','c1':'[serious] ','c2':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','e1':'[calm] ','e2':'[calm] ','t1':'[warmly] ','k2':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
LN=lambda cue,z,o,*q,**k: LP(cue,z,o,*q,name='lapn',**k)
V=lambda l,m: [VK((far(l),m))]
FT=lambda l,v,t: [VK((far(l),v)),TR((far(l),t))]
SHOTS=[
 # a note on the door
 shot({'at':'a1'},'doo6',(1,1.08),'48% 46%'),
 shot(A('a1','Papa',-.30),'doo6',(1.30,1.42),'49% 38%'),
 shot(A('a2',pad=-.55),'doo6',(1.16,1.06),'48% 44%'),
 shot(A('a2','और',-.25),'off6',(1,1.05),'40% 42%',V('a2','sad'),fade=True),
 shot(A('b1',pad=-.60),'off6',(1.05,1.09),'32% 38%',V('b1','calm')),
 LN(A('b1','Numbers',-.25),(1,1.04),'50% 48%',('e_0',far('b1'))),
 shot(A('b1','area',-.35),'off6',(1.02,1.05),'36% 40%',V('b1','worry')),
 shot(A('b2',pad=-.60),'off6',(1,1.04),'40% 42%',V('b2','calm')),
 LN(A('b2','सिर्फ़',-.20),(1.02,1.08),'54% 44%',('e_0',far('b2'))),
 LN(A('i1',pad=-.45),(1.04,1.07),'46% 60%',('e_0',far('i1'),A('i1',pad=-.05)),('e_1',A('i1',pad=-.05))),
 LN(A('i1','Main',-.20),(1.14,1.22),'44% 66%',('e_1',far('i1'))),
 shot(A('k1',pad=-.50),'off6',(1.06,1.09),'32% 38%',V('k1','worry')),
 # it was not there
 LN(A('c1',pad=-.65),(1.10,1.16),'44% 64%',('e_2',far('c1'),A('c1','गलत',-.10)),('e_3',A('c1','गलत',-.10))),
 shot(A('c1','चार',-.20),'card6',(1,1.05),'50% 52%',[st('ca0',far('c1'),A('c1','चार',-.05)),st('ca1',A('c1','चार',-.05),A('c1','तीन',-.05)),st('ca2',A('c1','तीन',-.05),A('c1','पंद्रह',-.10)),st('ca3',A('c1','पंद्रह',-.10))]),
 LN(A('c2',pad=-.55),(1,1.03),'50% 50%',('e_1',far('c2'))),
 shot(A('c2','पर',-.20),'off6',(1.02,1.06),'36% 40%',V('c2','calm')),
 shot(A('c2','इसलिए',-.20),'card6',(1,1.03),'50% 46%',[st('st0',far('c2'))]),
 shot(A('d1',pad=-.55),'card6',(1.02,1.04),'50% 30%',[st('st0',far('d1'),A('d1','सिर्फ़',-.05)),st('st1',A('d1','सिर्फ़',-.05))]),
 shot(A('d1','Sales',-.20),'card6',(1,1.05),'50% 52%',[st('to0',far('d1'),A('d1','Sales',-.05)),st('to1',A('d1','Sales',-.05),A('d1','bills',-.05)),st('to2',A('d1','bills',-.05),A('d1','footfall',-.05)),st('to3',A('d1','footfall',-.05))]),
 shot(A('d2',pad=-.50),'card6',(1.03,1.06),'50% 52%',[st('st1',far('d2'),A('d2','तीन',-.05)),st('st2',A('d2','तीन',-.05))]),
 LN(A('d2','Likely',-.20),(1.02,1.07),'44% 52%',('e_4',far('d2'))),
 shot(A('d3',pad=-.50),'card6',(1.04,1.07),'50% 80%',[st('st2',far('d3'),A('d3','तीन',-.05)),st('st3',A('d3','तीन',-.05))]),
 shot(A('d3','हर',-.20),'card6',(1,1.05),'50% 50%',[st('ac0',far('d3'))]),
 shot(A('d4',pad=-.45),'card6',(1.03,1.08),'50% 74%',[st('ca3',far('d4'))]),
 # one of the three was right
 LN(A('e1',pad=-.70),(1.03,1.09),'44% 54%',('e_4',far('e1'),A('e1','सही',-.20)),('e_5',A('e1','सही',-.20)),fade=True),
 shot(A('e1','Saturday',-.20),'off6',(1.04,1.08),'34% 40%',V('e1','calm')),
 shot(A('e1','विक्रम',-.20),'card6',(1,1.05),'50% 50%',[st('ac0',far('e1'),A('e1','कल',-.05)),st('ac1',A('e1','कल',-.05),A('e1','ग्यारह',.1)),st('ac2',A('e1','ग्यारह',.1),A('e1','trial',.1,n=2)),st('ac3',A('e1','trial',.1,n=2))]),
 shot(A('e2',pad=-.60),'card6',(1,1.05),'50% 52%',[st('tv_0',far('e2'),A('e2','एक',-.05)),st('tv_1',A('e2','एक',-.05),A('e2','पंद्रह',-.05)),st('tv_2',A('e2','पंद्रह',-.05))]),
 shot(A('e2','और',-.25),'doo6',(1,1.08),'48% 46%',[st('no',far('e2'))],fade=True),
 shot(A('t1',pad=-.85),'tar6',(1.02,1.06),'62% 56%',FT('t1','warm','smile'),fade=True),
 shot(A('k2',pad=-.40),'tar6',(1,1.05),'46% 46%',FT('k2','smile','smile')),
 # yours
 shot(A('g1',pad=-.90),'off6',(1.02,1.05),'36% 40%',V('g1','calm'),fade=True),
 shot(A('g1','तीन',-.40),'card6',(1,1.05),'50% 50%',[st('gg0',far('g1'),A('g1','तीन',-.05)),st('gg1',A('g1','तीन',-.05),A('g1','तीन',-.05,n=2)),st('gg2',A('g1','तीन',-.05,n=2),A('g1','हर',-.05)),st('gg3',A('g1','हर',-.05))]),
 shot(A('g2',pad=-.55),'off6',(1,1.04),'40% 42%',V('g2','smile')),
 shot(A('g2','वो',-.25),'tar6',(1,1.05),'48% 48%',FT('g2','smile','smile'),fade=True),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card6','ca0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"From Report to Three Actions","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Vikram":"Taksh","Tara":"Mini","AI":"Girish","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
