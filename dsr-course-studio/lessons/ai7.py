#!/usr/bin/env python3
# AI for Store Managers, lesson 7: Training Notes and Quizzes
# python3 lessons/ai7.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'train-and-quiz'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1=V('neha','Neha','neha');X1,X2=V('ramesh','Ramesh ji','ramesh'),V('ramesh','Ramesh ji','ramesh2');R1=V('kiran','Kiran','kiran')
lines=[
 N1('a1','रमेश जी का, आज store में, last day था। और उनके साथ, बाईस साल का experience भी जा रहा था।','Ramesh ji ka, aaj store mein, last day tha. Aur unke saath, 22 saal ka experience bhi ja raha tha.',.9),
 N1('a2','जो कुछ उन्हें पता था, वो कहीं लिखा नहीं था।','Jo kuch unhe pata tha, woh kahin likha nahi tha.',.9),
 N1('b1','नेहा के पास, सिर्फ़ एक दिन था। उसने, एक rule चुना। Store की closing. और AI से कहा। इसे पाँच steps, और तीन quiz questions में लिखिए।','Neha ke paas, sirf ek din tha. Usne, ek rule chuna. Store ki closing. Aur AI se kaha. Ise 5 steps, aur 3 quiz questions mein likhiye.',1.3),
 N1('b2','दो minute में, training note ready था। Clear. Short. Perfect. नेहा ने, वो note, रमेश जी को दिखाया।','2 minute mein, training note ready tha. Clear. Short. Perfect. Neha ne, woh note, Ramesh ji ko dikhaya.',1.0),
 E1('n1','रमेश जी, इसमें क्या नहीं लिखा है?','Ramesh ji, isme kya nahi likha hai?',1.0),
 X1('x1','बहुत अच्छा है, बेटा। बस, एक चीज़ नहीं है। Stock room की, पीछे वाली window.','Bahut achha hai, beta. Bas, ek cheez nahi hai. Stock room ki, peeche waali window.',1.0),
 N2('c1','चार साल पहले, वो window, रात भर खुली रह गई थी। बारिश हुई। और सुबह, बारह cartons, भीग चुके थे।','Chaar saal pehle, woh window, raat bhar khuli reh gayi thi. Baarish hui. Aur subah, 12 cartons, bheeg chuke the.',1.5),
 N2('c2','यह बात, AI नहीं जानता था। किसी file में भी, नहीं लिखी थी। यह सिर्फ़, रमेश जी को याद थी।','Yeh baat, AI nahi jaanta tha. Kisi file mein bhi, nahi likhi thi. Yeh sirf, Ramesh ji ko yaad thi.',1.0),
 N3('d1','इसलिए, training note, ऐसे बनाइए। Step one. एक note में, सिर्फ़ एक rule.','Isliye, training note, aise banaiye. Step one. Ek note mein, sirf ek rule.',1.3),
 N3('d2','Step two. AI से, पाँच steps, और तीन questions लिखवाइए। हर answer के साथ, उसकी वजह भी।','Step two. AI se, 5 steps, aur 3 questions likhwaiye. Har answer ke saath, uski wajah bhi.',.8),
 N3('d3','Step three. एक senior से check करवाइए। और यह मत पूछिए, कि ठीक है? यह पूछिए, इसमें क्या नहीं लिखा है?','Step three. Ek senior se check karwaiye. Aur yeh mat poochiye, ki theek hai? Yeh poochiye, isme kya nahi likha hai?',.9),
 N4('e1','शाम तक, नेहा और रमेश जी ने, ग्यारह rules लिख लिए।','Shaam tak, Neha aur Ramesh ji ne, 11 rules likh liye.',1.5),
 X2('x2','मैं जा रहा हूँ, बेटा। पर अब, थोड़ा सा, यहीं रह जाऊँगा।','Main ja raha hoon, beta. Par ab, thoda sa, yahin reh jaaunga.',1.2),
 N4('e2','अगली रात, किरण ने, पहली बार store close किया। Billing. Lights. Alarm. और फिर, वो stock room में गई।','Agli raat, Kiran ne, pehli baar store close kiya. Billing. Lights. Alarm. Aur phir, woh stock room mein gayi.',1.8),
 R1('k1','पीछे वाली window. Closed.','Peeche waali window. Closed.',1.1),
 N4('e3','और note के नीचे, एक छोटी सी line थी। यह rule, हमें रमेश जी ने सिखाया।','Aur note ke neeche, ek chhoti si line thi. Yeh rule, humein Ramesh ji ne sikhaya.',1.3),
 N5('g1','आज, अपने store का एक rule चुनिए। AI से, पाँच steps और तीन questions लिखवाइए। और एक senior से, check करवाइए।','Aaj, apne store ka ek rule chuniye. AI se, 5 steps aur 3 questions likhwaiye. Aur ek senior se, check karwaiye.',2.0),
 N5('g2','AI, note लिख सकता है। पर उसमें experience, आपके लोगों का होता है।','AI, note likh sakta hai. Par usme experience, aapke logon ka hota hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","ramesh":"iBRcUZbbi4hxPMzDCm71","kiran":"ALCIIw5qAlLDox8iBl0U"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','n1':'[calm] ','x1':'[warmly] ','c1':'[serious] ','c2':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','e1':'[calm] ','x2':'[warmly] ','e2':'[calm] ','k1':'[confident] ','e3':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
R2=lambda l,n,r: [NE((far(l),n)),RM((far(l),r))]
RN=lambda l: dict(k='rain',on=far(l),box=[.315,.035,.695,.345],count=46)
SHOTS=[
 # the last day
 shot({'at':'a1'},'ram7',(1,1.04),'62% 42%',[RM((far('a1'),'calm'))]),
 shot(A('a1','बाईस',-.40),'ram7',(1.07,1.12),'73% 37%',[RM((far('a1'),'warm'))],[chip(A('a1','बाईस',.0),'22 saal')]),
 shot(A('a2',pad=-.55),'ram7',(1,1.03),'50% 42%',R2('a2','sad','calm')),
 shot(A('b1',pad=-.70),'ram7',(1.05,1.08),'27% 38%',[NE((far('b1'),'calm'))]),
 LP(A('b1','Store',-.30),(1,1.04),'50% 44%',('f_0',far('b1'))),
 LP(A('b1','पाँच',-.35),(1.06,1.12),'56% 40%',('f_0',far('b1'))),
 LP(A('b2',pad=-.55),(1,1.05),'48% 54%',('f_0',far('b2'),A('b2','training',-.10)),('f_1',A('b2','training',-.10))),
 shot(A('b2','Clear',-.25),'card7',(1,1.05),'50% 46%',[st('cn0',far('b2'))]),
 shot(A('b2','नेहा',-.25),'ram7',(1,1.03),'44% 42%',R2('b2','smile','calm')),
 shot(A('n1',pad=-.50),'ram7',(1.05,1.08),'27% 38%',R2('n1','calm','calm')),
 shot(A('x1',pad=-.55),'ram7',(1.04,1.07),'73% 38%',R2('x1','calm','warm')),
 shot(A('x1','Stock',-.25),'ram7',(1.55,1.75),'50% 20%'),
 # one night, four years ago
 shot(A('c1',pad=-.80),'win7',(1,1.06),'50% 40%',[RN('c1')],fade=True),
 shot(A('c1','सुबह',-.40),'win7',(1.24,1.34),'50% 92%',[st('wet',far('c1')),RN('c1')]),
 LP(A('c2',pad=-.55),(1.02,1.06),'48% 54%',('f_1',far('c2')),fade=True),
 shot(A('c2','किसी',-.20),'card7',(1.02,1.07),'50% 60%',[st('cn0',far('c2'))]),
 shot(A('c2','रमेश',-.50),'ram7',(1.07,1.11),'73% 37%',[RM((far('c2'),'warm'))]),
 shot(A('d1',pad=-.60),'ram7',(1,1.03),'50% 42%',R2('d1','calm','smile')),
 shot(A('d1','Step',-.30),'card7',(1,1.04),'50% 32%',[st('ho0',far('d1'),A('d1','एक',-.05)),st('ho1',A('d1','एक',-.05))]),
 shot(A('d2',pad=-.45),'card7',(1.02,1.05),'50% 52%',[st('ho1',far('d2'),A('d2','पाँच',-.05)),st('ho2',A('d2','पाँच',-.05))]),
 shot(A('d2','हर',-.20),'card7',(1,1.05),'50% 60%',[st('qz1',far('d2'),A('d2','वजह',-.10)),st('qz2',A('d2','वजह',-.10))]),
 shot(A('d3',pad=-.45),'card7',(1.03,1.06),'50% 78%',[st('ho2',far('d3'),A('d3','senior',-.05)),st('ho3',A('d3','senior',-.05))]),
 shot(A('d3','मत',-.30),'card7',(1,1.03),'50% 50%',[st('kq0',far('d3'))]),
 shot(A('d3','पूछिए',-.35,n=2),'card7',(1,1.06),'50% 50%',[st('kq1',far('d3'))]),
 # something of him stays
 shot(A('e1',pad=-.70),'card7',(1,1.05),'50% 50%',[st('el1',far('e1'),A('e1','नेहा',-.05)),st('el5',A('e1','नेहा',-.05),A('e1','ग्यारह',-.10)),st('el11',A('e1','ग्यारह',-.10))],fade=True),
 shot(A('x2',pad=-.65),'ram7',(1.03,1.06),'70% 40%',R2('x2','sad','warm')),
 shot(A('x2','पर',-.25),'ram7',(1,1.04),'50% 42%',R2('x2','warm','smile')),
 shot(A('e2',pad=-.85),'kir7',(1,1.04),'58% 42%',[KR((far('e2'),'calm'))],fade=True),
 shot(A('e2','Billing',-.25),'card7',(1.02,1.06),'50% 46%',[st('cn0',far('e2'),A('e2','और',-.10)),st('cn1',A('e2','और',-.10))]),
 shot(A('k1',pad=-.65),'kir7',(1.07,1.11),'73% 37%',[KR((far('k1'),'calm'))]),
 shot(A('k1','Closed',-.25),'win7',(1.10,1.20),'50% 36%',[st('shut',far('k1'))]),
 shot(A('e3',pad=-.40),'card7',(1,1.05),'50% 70%',[st('cn1',far('e3'),A('e3','छोटी',-.10)),st('cn2',A('e3','छोटी',-.10))]),
 shot(A('e3','यह',-.25),'card7',(1.22,1.32),'50% 98%',[st('cn2',far('e3'))]),
 # yours
 shot(A('g1',pad=-.85),'ram7',(1,1.03),'50% 42%',R2('g1','smile','smile'),fade=True),
 LP(A('g1','AI',-.25),(1,1.05),'48% 52%',('f_1',far('g1'))),
 shot(A('g1','और',-.20,n=2),'card7',(1,1.05),'50% 50%',[st('kq1',far('g1'))]),
 shot(A('g2',pad=-.55),'kir7',(1.02,1.06),'62% 40%',[KR((far('g2'),'smile'))]),
 shot(A('g2','पर',-.25),'ram7',(1,1.05),'56% 42%',R2('g2','smile','smile')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card7','ho0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Training Notes and Quizzes","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Ramesh ji":"Danish","Kiran":"Alisha","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
