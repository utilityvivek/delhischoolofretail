#!/usr/bin/env python3
# AI for Store Managers, lesson 4: Messages in Two Languages
# python3 lessons/ai4.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'two-languages'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
J1,J2=V('sharma','Sharma ji','sharma'),V('sharma','Sharma ji','sharma2');R1=V('rohit','Rohit','rohit');I1,I2=V('ai','AI','ai'),V('ai','AI','ai2')
lines=[
 N1('a1','शर्मा जी ने, message तीन बार पढ़ा। हर spelling सही थी। और उन्हें, कुछ समझ नहीं आया।','Sharma ji ne, message 3 baar padha. Har spelling sahi thi. Aur unhe, kuch samajh nahi aaya.',.9),
 I1('i1','Dear customer, your consignment has been deferred, owing to unforeseen logistical constraints.','Dear customer, your consignment has been deferred, owing to unforeseen logistical constraints.',.9),
 N1('b1','उस दिन, उनकी fiftieth anniversary थी। उन्होंने, अपनी wife के लिए, एक radio order किया था। पुराने गानों वाला।','Us din, unki fiftieth anniversary thi. Unhone, apni wife ke liye, ek radio order kiya tha. Puraane gaanon waala.',1.3),
 J1('j1','बेटा, क्या मेरा order, cancel हो गया है?','Beta, kya mera order, cancel ho gaya hai?',1.2),
 R1('r1','नहीं Sir! Order cancel नहीं हुआ है। Delivery, सिर्फ़ चार घंटे late है।','Nahi Sir! Order cancel nahi hua hai. Delivery, sirf 4 ghante late hai.',.8),
 N2('c1','रोहित ने, वो message, ज़ोर से पढ़ा। और बीच में, ख़ुद रुक गया। हम तो, ऐसे बात ही नहीं करते।','Rohit ne, woh message, zor se padha. Aur beech mein, khud ruk gaya. Hum toh, aise baat hi nahi karte.',1.5),
 N2('c2','Message, AI ने लिखा था। Grammar perfect थी। पर customer, grammar नहीं पढ़ता। वो, अपना जवाब ढूँढता है।','Message, AI ne likha tha. Grammar perfect thi. Par customer, grammar nahi padhta. Woh, apna jawaab dhoondhta hai.',1.0),
 N3('d1','इसलिए, हर message में, चार बातें लिखिए। क्या हुआ। अब, कब होगा। हम क्या कर रहे हैं। और किसे call करना है।','Isliye, har message mein, 4 baatein likhiye. Kya hua. Ab, kab hoga. Hum kya kar rahe hain. Aur kise call karna hai.',1.3),
 N3('d2','AI से, दोनों languages माँगिए। आसान Hinglish. और simple English. फिर customer को, वही भेजिए, जो उन्हें आसान लगे।','AI se, dono languages maangiye. Aasaan Hinglish. Aur simple English. Phir customer ko, wahi bhejiye, jo unhe aasaan lage.',.9),
 I2('i2','नमस्ते। आपका radio, आज ग्यारह बजे की जगह, तीन बजे पहुँचेगा। देर के लिए, sorry. कोई सवाल हो, तो हमें call कीजिए।','Namaste. Aapka radio, aaj 11 baje ki jagah, 3 baje pahunchega. Der ke liye, sorry. Koi sawaal ho, toh humein call kijiye.',1.0),
 N3('d3','और customer का नाम, AI में मत लिखिए। नाम, रोहित ने, भेजते समय ख़ुद जोड़ा।','Aur customer ka naam, AI mein mat likhiye. Naam, Rohit ne, bhejte samay khud joda.',.9),
 N3('d4','भेजने से पहले, एक test. Message ज़ोर से पढ़िए। अगर आप, यह line, customer के सामने नहीं बोल सकते, तो उसे बदल दीजिए।','Bhejne se pehle, ek test. Message zor se padhiye. Agar aap, yeh line, customer ke saamne nahi bol sakte, toh use badal dijiye.',.9),
 N4('e1','ठीक तीन बजे, शर्मा जी के घर की bell बजी। और शाम को, वो radio, पचास साल पुराना गाना सुना रहा था।','Theek 3 baje, Sharma ji ke ghar ki bell baji. Aur shaam ko, woh radio, 50 saal puraana gaana suna raha tha.',1.7),
 J2('j2','इस बार, message मैंने एक ही बार पढ़ा।','Is baar, message maine ek hi baar padha.',1.3),
 N5('g1','आज, एक delay message लिखिए। पहले Hinglish में, फिर English में। और दोनों को, ज़ोर से पढ़िए।','Aaj, ek delay message likhiye. Pehle Hinglish mein, phir English mein. Aur dono ko, zor se padhiye.',1.9),
 N5('g2','Team का notice हो, या offer. Test, वही एक है। क्या यह, आपकी आवाज़ जैसा लगता है?','Team ka notice ho, ya offer. Test, wahi ek hai. Kya yeh, aapki aawaaz jaisa lagta hai?',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","rohit":"e7ZLhtmSbbkWc2nP51X6","sharma":"PboFIQ6kckfADmG3UQYF","ai":"puSx6jKmsrGQMNOlBw1X"}
TAG={'a1':'[calm] ','i1':'[serious] ','b1':'[calm] ','j1':'[calm] ','r1':'[warmly] ','c1':'[calm] ','c2':'[serious] ','d1':'[confident] ','d2':'[confident] ','i2':'[warmly] ','d3':'[serious] ','d4':'[confident] ','e1':'[warmly] ','j2':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
S2=lambda l,s,r: [SJ((far(l),s)),RO((far(l),r))]
H4=lambda l,s,w: [SJ((far(l),s)),WF((far(l),w))]
SHOTS=[
 # three times
 shot({'at':'a1'},'mor4',(1,1.05),'48% 42%',[SJ((far('a1'),'calm'))]),
 shot(A('a1','हर',-.20),'pho4',(1,1.06),'44% 34%',[ph()]),
 shot(A('a1','और',-.25),'mor4',(1.10,1.16),'48% 36%',[SJ((far('a1'),'worry'))]),
 shot(A('i1',pad=-.50),'pho4',(1.08,1.12),'42% 34%',[ph()]),
 shot(A('i1','owing',-.30),'pho4',(1.18,1.26),'42% 42%',[ph()]),
 shot(A('b1',pad=-.75),'mor4',(1.02,1.06),'48% 42%',[SJ((far('b1'),'calm'))],fade=True),
 shot(A('b1','radio',-.45),'rad4',(1.55,1.70),'50% 92%',fade=True),
 shot(A('j1',pad=-.65),'sr4',(1.03,1.06),'30% 40%',S2('j1','worry','calm'),fade=True),
 shot(A('r1',pad=-.45),'sr4',(1.04,1.06),'72% 38%',S2('r1','worry','warm')),
 shot(A('r1','Delivery',-.20),'sr4',(1,1.03),'50% 42%',S2('r1','calm','warm'),[chip(A('r1','चार',.0),'4 ghante late')]),
 # we do not talk like this
 shot(A('c1',pad=-.70),'pho4',(1.04,1.08),'42% 36%',[ph()]),
 shot(A('c1','बीच',-.35),'sr4',(1.07,1.11),'73% 37%',[RO((far('c1'),'worry'))]),
 shot(A('c1','हम',-.20),'sr4',(1,1.03),'54% 42%',S2('c1','calm','worry')),
 LP(A('c2',pad=-.55),(1,1.05),'48% 48%',('c_3',far('c2'))),
 shot(A('c2','पर',-.20),'sr4',(1.05,1.09),'28% 38%',S2('c2','calm','calm')),
 shot(A('d1',pad=-.60),'card4',(1,1.04),'50% 36%',[st('mb0',far('d1'),A('d1','क्या',-.05)),st('mb1',A('d1','क्या',-.05),A('d1','कब',-.25)),st('mb2',A('d1','कब',-.25))]),
 shot(A('d1','हम',-.20),'card4',(1.04,1.08),'50% 76%',[st('mb2',far('d1'),A('d1','हम',-.05)),st('mb3',A('d1','हम',-.05),A('d1','किसे',-.05)),st('mb4',A('d1','किसे',-.05))]),
 LP(A('d2',pad=-.50),(1,1.05),'50% 52%',('c_0',far('d2'),A('d2','Hinglish',-.25)),('c_1',A('d2','Hinglish',-.25),A('d2','English',-.25)),('c_2',A('d2','English',-.25))),
 shot(A('d2','फिर',-.20),'sr4',(1,1.03),'50% 42%',S2('d2','calm','smile')),
 shot(A('i2',pad=-.55),'pho4',(1.04,1.08),'42% 34%',[ph((far('i2'),'pe1'))]),
 shot(A('i2','देर',-.25),'pho4',(1.14,1.22),'42% 48%',[ph((far('i2'),'pe1'))]),
 shot(A('d3',pad=-.55),'card4',(1,1.05),'50% 48%',[st('nm0',far('d3'),A('d3','मत',-.10)),st('nm1',A('d3','मत',-.10))]),
 shot(A('d3','रोहित',-.35),'sr4',(1.05,1.08),'72% 38%',[RO((far('d3'),'smile'))]),
 shot(A('d3','ख़ुद',-.45),'card4',(1.04,1.09),'50% 74%',[st('nm1',far('d3'),A('d3','ख़ुद',-.05)),st('nm2',A('d3','ख़ुद',-.05))]),
 shot(A('d4',pad=-.50),'card4',(1,1.04),'50% 50%',[st('rd0',far('d4'))]),
 shot(A('d4','अगर',-.20),'card4',(1.02,1.07),'50% 50%',[st('rd1',far('d4'))]),
 shot(A('d4','बदल',-.45),'sr4',(1.04,1.07),'72% 38%',[RO((far('d4'),'warm'))]),
 # fifty years
 shot(A('e1',pad=-.80),'mor4',(1.02,1.06),'48% 42%',[SJ((far('e1'),'calm'))],fade=True),
 shot(A('e1','शाम',-.55),'hom4',(1,1.05),'50% 44%',H4('e1','warm','smile'),fade=True),
 shot(A('j2',pad=-.65),'hom4',(1.06,1.10),'30% 38%',H4('j2','smile','warm')),
 # yours
 shot(A('g1',pad=-.90),'card4',(1,1.05),'50% 50%',[st('dl0',far('g1'),A('g1','Hinglish',-.25)),st('dl1',A('g1','Hinglish',-.25),A('g1','English',-.25)),st('dl2',A('g1','English',-.25))],fade=True),
 shot(A('g1','दोनों',-.40),'card4',(1.02,1.06),'50% 50%',[st('rd0',far('g1'))]),
 shot(A('g2',pad=-.55),'sr4',(1,1.04),'50% 42%',S2('g2','smile','smile')),
 shot(A('g2','क्या',-.25),'card4',(1,1.06),'50% 50%',[st('vo',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card4','mb0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Messages in Two Languages","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Rohit":"Niraj","Sharma ji":"Sanjay","AI":"Girish","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
