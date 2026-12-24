#!/usr/bin/env python3
# AI for Store Managers, lesson 1: What AI Can and Can't Do
# python3 lessons/ai1.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'ai-can-cannot'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1,K2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');M1,M2=V('meera','Meera','meera'),V('meera','Meera','meera2');I1=V('ai','AI','ai')
lines=[
 N1('a1','रात के, नौ बजकर चालीस minute. मीरा, store के सामने खड़ी थीं। और shutter, बंद था।','Raat ke, 9 bajkar 40 minute. Meera, store ke saamne khadi thin. Aur shutter, band tha.',.9),
 N1('a2','पर उनके phone पर, store का message था। आज, रात दस बजे तक, खुला है।','Par unke phone par, store ka message tha. Aaj, raat 10 baje tak, khula hai.',.9),
 N1('a3','यह message, store में, किसी ने नहीं लिखा था।','Yeh message, store mein, kisi ne nahi likha tha.',1.2),
 N1('b1','उसी दिन, दोपहर को, विक्रम ने AI से कहा। हमारे customers के लिए, एक festival message लिखिए।','Usi din, dopahar ko, Vikram ne AI se kaha. Hamare customers ke liye, ek festival message likhiye.',1.4),
 I1('i1','ज़रूर! Festival की shopping, अब और आसान। हमारा store, आज रात दस बजे तक, आपके लिए खुला है।','Zaroor! Festival ki shopping, ab aur aasaan. Hamara store, aaj raat 10 baje tak, aapke liye khula hai.',.8),
 N1('b2','Message सुंदर था। और विक्रम ने, बिना check किए, पाँच सौ customers को भेज दिया। Store, नौ बजे बंद होता है।','Message sundar tha. Aur Vikram ne, bina check kiye, 500 customers ko bhej diya. Store, 9 baje band hota hai.',.9),
 M1('m1','कल मेरी बेटी का, पहला school day है। उसके shoes लेने आई थी।','Kal meri beti ka, pehla school day hai. Uske shoes lene aayi thi.',1.4),
 K1('k1','मीरा जी, I am sorry. गलती AI की नहीं, मेरी है। मैंने check नहीं किया।','Meera ji, I am sorry. Galti AI ki nahi, meri hai. Maine check nahi kiya.',.9),
 N2('c1','AI को, closing time पता नहीं था। पर उसने, यह नहीं बताया। उसने एक अंदाज़ा लगाया। और पूरे confidence से लिख दिया।','AI ko, closing time pata nahi tha. Par usne, yeh nahi bataya. Usne ek andaaza lagaya. Aur poore confidence se likh diya.',1.7),
 N3('d1','तो AI, किन कामों में अच्छा है? चार कामों में। Draft लिखना। लंबी report की, short summary बनाना। Translation. और नए ideas.','Toh AI, kin kaamon mein achha hai? 4 kaamon mein. Draft likhna. Lambi report ki, short summary banana. Translation. Aur naye ideas.',1.2),
 N3('d2','और तीन चीज़ों पर, AI की बात, कभी final मत मानिए। आपके store के facts. आज के prices. और law.','Aur 3 cheezon par, AI ki baat, kabhi final mat maaniye. Aapke store ke facts. Aaj ke prices. Aur law.',.9),
 N3('d3','क्योंकि AI, गलत होने पर भी, उतना ही sure लगता है।','Kyonki AI, galat hone par bhi, utna hi sure lagta hai.',.9),
 N3('d4','इसलिए, एक rule. Draft, AI का। Check, आपका।','Isliye, ek rule. Draft, AI ka. Check, aapka.',.9),
 N4('e1','उस रात, विक्रम ने, shutter दोबारा खुलवाया। सिर्फ़ एक customer के लिए।','Us raat, Vikram ne, shutter dobara khulwaya. Sirf ek customer ke liye.',1.7),
 M2('m2','Thank you. अब मेरी बेटी, कल नए shoes पहनेगी।','Thank you. Ab meri beti, kal naye shoes pehnegi.',1.0),
 N4('e2','अगली बार, timing विक्रम ने ख़ुद लिखी। Price ख़ुद check किया। और पूरा message, भेजने से पहले पढ़ा। सिर्फ़ तीन minute लगे।','Agli baar, timing Vikram ne khud likhi. Price khud check kiya. Aur poora message, bhejne se pehle padha. Sirf 3 minute lage.',1.6),
 N5('g1','आज, AI से, अपने store के बारे में, पाँच सवाल पूछिए। और उसके जवाबों में, एक गलती ढूँढिए।','Aaj, AI se, apne store ke baare mein, 5 sawaal poochiye. Aur uske jawaabon mein, ek galti dhoondhiye.',1.8),
 N5('g2','गलती मिल जाए, तो घबराइए मत। उसे ढूँढना ही, आपका काम है।','Galti mil jaaye, toh ghabraiye mat. Use dhoondhna hi, aapka kaam hai.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","vikram":"qDuRKMlYmrm8trt5QyBn","meera":"eBGZ6ogyEfEpTLS0qE9E","ai":"puSx6jKmsrGQMNOlBw1X"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[serious] ','b1':'[calm] ','i1':'[confident] ','b2':'[calm] ','m1':'[calm] ','k1':'[serious] ','c1':'[serious] ','d1':'[confident] ','d2':'[serious] ','d3':'[serious] ','d4':'[confident] ','e1':'[calm] ','m2':'[warmly] ','e2':'[calm] ','g1':'[confident] ','g2':'[warmly] '}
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
S2=lambda l,m,v: [MM((far(l),m)),VK((far(l),v))]
UP=lambda l: st('up',far(l))
SHOTS=[
 # twenty to ten
 shot({'at':'a1'},'shu1',(1,1.03),'50% 44%',[MM((far('a1'),'calm'))]),
 shot(A('a1','मीरा',-.25),'shu1',(1.05,1.09),'30% 40%',[MM((far('a1'),'calm'))]),
 shot(A('a1','और',-.25),'shu1',(1.10,1.16),'28% 38%',[MM((far('a1'),'sad'))]),
 shot(A('a2',pad=-.55),'pho1',(1,1.04),'46% 30%',[ph()]),
 shot(A('a2','रात',-.35),'pho1',(1.12,1.20),'42% 34%',[ph()]),
 shot(A('a3',pad=-.60),'shu1',(1.03,1.07),'34% 42%',[MM((far('a3'),'sad'))]),
 shot(A('b1',pad=-.75),'nv3',(1,1.04),'62% 42%',[VK((far('b1'),'calm'))],fade=True),
 LP(A('b1','हमारे',-.30),(1,1.05),'50% 46%',('a_0',far('b1'),A('b1','हमारे',.35)),('a_1',A('b1','हमारे',.35))),
 LP(A('i1',pad=-.35),(1.02,1.06),'48% 50%',('a_1',far('i1'),A('i1',pad=-.05)),('a_2',A('i1',pad=-.05))),
 LP(A('i1','हमारा',-.20),(1.12,1.18),'44% 52%',('a_2',far('i1'))),
 shot(A('b2',pad=-.55),'nv3',(1.04,1.08),'72% 38%',[VK((far('b2'),'smile'))],[chip(A('b2','पाँच',.0),'500 customers')]),
 LP(A('b2','Store',-.25),(1.10,1.20),'50% 54%',('a_2',far('b2'),A('b2','नौ',-.10)),('a_3',A('b2','नौ',-.10))),
 # she came for shoes
 shot(A('m1',pad=-.65),'shu1',(1.03,1.06),'32% 40%',S2('m1','sad','worry'),fade=True),
 shot(A('m1','उसके',-.20),'shu1',(1,1.03),'50% 44%',S2('m1','calm','sad')),
 shot(A('k1',pad=-.50),'shu1',(1.05,1.08),'72% 38%',S2('k1','calm','worry')),
 shot(A('k1','मैंने',-.20),'shu1',(1,1.03),'50% 44%',S2('k1','calm','sad')),
 # it never says that it does not know
 LP(A('c1',pad=-.70),(1,1.04),'50% 50%',('a_3',far('c1'))),
 shot(A('c1','उसने',-.20,n=2),'nv3',(1.04,1.08),'72% 38%',[VK((far('c1'),'worry'))]),
 LP(A('c1','पूरे',-.35),(1.20,1.28),'50% 54%',('a_3',far('c1'))),
 shot(A('d1',pad=-.55),'nv3',(1,1.04),'60% 42%',[VK((far('d1'),'calm'))]),
 shot(A('d1','चार',-.20),'card1',(1,1.04),'50% 36%',[st('gd0',far('d1'),A('d1','Draft',-.05)),st('gd1',A('d1','Draft',-.05),A('d1','short',-.05)),st('gd2',A('d1','short',-.05))]),
 shot(A('d1','Translation',-.20),'card1',(1.04,1.08),'50% 72%',[st('gd2',far('d1'),A('d1','Translation',-.05)),st('gd3',A('d1','Translation',-.05),A('d1','नए',-.05)),st('gd4',A('d1','नए',-.05))]),
 shot(A('d2',pad=-.50),'nv3',(1.03,1.06),'70% 40%',[VK((far('d2'),'worry'))]),
 shot(A('d2','आपके',-.25),'card1',(1,1.05),'50% 52%',[st('bd0',far('d2'),A('d2','facts',-.35)),st('bd1',A('d2','facts',-.35),A('d2','prices',-.35)),st('bd2',A('d2','prices',-.35),A('d2','law',-.10)),st('bd3',A('d2','law',-.10))]),
 LP(A('d3',pad=-.50),(1.06,1.14),'48% 50%',('a_2',far('d3'))),
 shot(A('d4',pad=-.50),'card1',(1,1.05),'50% 52%',[st('ru0',far('d4'),A('d4','Draft',-.05)),st('ru1',A('d4','Draft',-.05),A('d4','Check',-.05)),st('ru2',A('d4','Check',-.05))]),
 # the shutter, once more
 shot(A('e1',pad=-.75),'shu1',(1,1.04),'54% 44%',S2('e1','calm','warm'),fade=True),
 shot(A('e1','दोबारा',-.30),'shu1',(1,1.04),'50% 46%',[st('up',A('e1','दोबारा',.15)),*S2('e1','calm','warm')]),
 shot(A('e1','सिर्फ़',-.15),'shu1',(1.05,1.09),'34% 40%',[UP('e1'),*S2('e1','smile','warm')]),
 shot(A('m2',pad=-.45),'shu1',(1.02,1.05),'34% 42%',[UP('m2'),*S2('m2','smile','warm')]),
 LP(A('e2',pad=-.75),(1,1.05),'50% 50%',('a_4',far('e2')),fade=True),
 shot(A('e2','और',-.20),'nv3',(1,1.05),'62% 42%',[VK((far('e2'),'calm'),(A('e2','सिर्फ़',.0),'smile'))],[chip(A('e2','सिर्फ़',.0),'3 minute')]),
 # yours
 shot(A('g1',pad=-.75),'card1',(1,1.04),'50% 48%',[st('fq0',far('g1'))],fade=True),
 shot(A('g1','और',-.20),'card1',(1.03,1.08),'50% 50%',[st('fq0',far('g1'),A('g1','एक',-.05)),st('fq1',A('g1','एक',-.05))]),
 shot(A('g2',pad=-.55),'nv3',(1.02,1.05),'66% 40%',[VK((far('g2'),'warm'))]),
 shot(A('g2','उसे',-.20),'shu1',(1,1.04),'50% 45%',[UP('g2'),*S2('g2','smile','warm')]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card1','gd0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"What AI Can and Can't Do","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Vikram":"Taksh","Meera":"Gauri","AI":"Girish","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
