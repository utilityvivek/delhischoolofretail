#!/usr/bin/env python3
# AI for Store Managers, lesson 2: Ask Well
# python3 lessons/ai2.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'ask-well'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2');K1,K2=V('nikhil','Nikhil','nikhil'),V('nikhil','Nikhil','nikhil2');I1,I2=V('ai','AI','ai'),V('ai','AI','ai2')
lines=[
 N1('a1','हरप्रीत सर ने, AI को सिर्फ़ चार words लिखे। Staff के लिए notice.','Harpreet sir ne, AI ko sirf 4 words likhe. Staff ke liye notice.',.9),
 N1('a2','जवाब में, पूरा एक page आया। और वो page, पूरे store में, किसी ने नहीं पढ़ा।','Jawaab mein, poora ek page aaya. Aur woh page, poore store mein, kisi ne nahi padha.',.9),
 I1('i1','Respected employees. This is to inform all concerned, that with reference to the above subject...','Respected employees. This is to inform all concerned, that with reference to the above subject...',1.0),
 H1('h1','निखिल, यह AI, मेरी age के लोगों के लिए नहीं है।','Nikhil, yeh AI, meri age ke logon ke liye nahi hai.',1.1),
 K1('k1','Sir, एक बात पूछूँ? मेरे पहले दिन, आपने मुझे काम, कैसे समझाया था?','Sir, ek baat poochhoon? Mere pehle din, aapne mujhe kaam, kaise samjhaya tha?',1.0),
 N2('c1','हरप्रीत को, वो सुबह याद आई। उन्होंने, सिर्फ़ यह नहीं कहा था, कि shelf ठीक कीजिए। उन्होंने, पाँच बातें बताई थीं।','Harpreet ko, woh subah yaad aayi. Unhone, sirf yeh nahi kaha tha, ki shelf theek kijiye. Unhone, 5 baatein batayi thin.',1.6),
 N2('c2','AI भी, ऐसा ही एक नया colleague है। Smart है। पर उसने, आपका store कभी नहीं देखा।','AI bhi, aisa hi ek naya colleague hai. Smart hai. Par usne, aapka store kabhi nahi dekha.',1.0),
 N3('d1','तो उसे भी, पाँच बातें बताइए। एक। आप कौन हैं। मैं, एक shoe store का manager हूँ।','Toh use bhi, 5 baatein bataiye. Ek. Aap kaun hain. Main, ek shoe store ka manager hoon.',1.2),
 N3('d2','दो। आपको क्या चाहिए। Staff के लिए, एक छोटा notice.','Do. Aapko kya chahiye. Staff ke liye, ek chhota notice.',.8),
 N3('d3','तीन। Facts. कल से, store, दस बजे की जगह, साढ़े नौ बजे खुलेगा।','Teen. Facts. Kal se, store, 10 baje ki jagah, 9:30 baje khulega.',.8),
 N3('d4','चार। Format. सिर्फ़ तीन lines. और पाँच। Language. आसान Hinglish, जैसे हम team से बात करते हैं।','Chaar. Format. Sirf 3 lines. Aur paanch. Language. Aasaan Hinglish, jaise hum team se baat karte hain.',.8),
 I2('i2','Team, कल से store, साढ़े नौ बजे खुलेगा। Please, सवा नौ बजे तक पहुँचिए। कोई problem हो, तो आज ही बताइए।','Team, kal se store, 9:30 baje khulega. Please, 9:15 baje tak pahunchiye. Koi problem ho, toh aaj hi bataiye.',1.3),
 N4('e1','और पहला जवाब, final नहीं होता। हरप्रीत ने फिर लिखा। इसे थोड़ा और friendly बनाइए। और आख़िरी line, उन्होंने ख़ुद जोड़ी।','Aur pehla jawaab, final nahi hota. Harpreet ne phir likha. Ise thoda aur friendly banaiye. Aur aakhri line, unhone khud jodi.',1.2),
 H2('h2','कल की चाय, मेरी तरफ़ से।','Kal ki chai, meri taraf se.',.8),
 N4('e2','इस बार, notice सबने पढ़ा। और अगली सुबह, सवा नौ बजे, पूरी team वहाँ थी।','Is baar, notice sabne padha. Aur agli subah, 9:15 baje, poori team wahan thi.',1.3),
 K2('k2','Sir, आप तो बीस साल से, यही कर रहे हैं। नए लोगों को, काम समझाना।','Sir, aap toh 20 saal se, yahi kar rahe hain. Naye logon ko, kaam samjhana.',1.1),
 N5('g1','आज, अपनी एक कमज़ोर request चुनिए। उसे, तीन बार improve कीजिए। और हर बार, पाँचों बातें check कीजिए।','Aaj, apni ek kamzor request chuniye. Use, 3 baar improve kijiye. Aur har baar, paanchon baatein check kijiye.',1.9),
 N5('g2','AI बदला नहीं था। सिर्फ़ सवाल, बेहतर हुआ था।','AI badla nahi tha. Sirf sawaal, behtar hua tha.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","harpreet":"jY0hmAM0C7rB85PzKWFO","nikhil":"sd5bV3QomAJtiGe812sZ","ai":"puSx6jKmsrGQMNOlBw1X"}
TAG={'a1':'[calm] ','a2':'[calm] ','i1':'[serious] ','h1':'[calm] ','k1':'[warmly] ','c1':'[calm] ','c2':'[confident] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','i2':'[confident] ','e1':'[calm] ','h2':'[warmly] ','e2':'[warmly] ','k2':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
H2=lambda l,h,n: [HA((far(l),h)),NK((far(l),n))]
TM=lambda l,m: [who_(n,(far(l),m)) for n in ('rohit','ritu','priya','nikhilstaff')]
SHOTS=[
 # four words
 shot({'at':'a1'},'hn2',(1,1.05),'38% 42%',[HA((far('a1'),'calm'))]),
 LP(A('a1','Staff',-.25),(1.04,1.10),'56% 40%',('b_0',far('a1'))),
 LP(A('a2',pad=-.50),(1,1.05),'50% 50%',('b_0',far('a2'),A('a2','पूरा',-.05)),('b_1',A('a2','पूरा',-.05))),
 shot(A('a2','और',-.25),'askteam',(1,1.05),'50% 42%',TM('a2','calm')),
 shot(A('i1',pad=-.55),'card2',(1.02,1.08),'50% 26%',[st('nt_0',far('i1'))]),
 shot(A('i1','that',-.20),'card2',(1.12,1.22),'50% 60%',[st('nt_0',far('i1'))]),
 shot(A('h1',pad=-.60),'hn2',(1.03,1.06),'30% 40%',H2('h1','worry','calm')),
 shot(A('k1',pad=-.50),'hn2',(1.04,1.07),'72% 38%',H2('k1','calm','calm')),
 shot(A('k1','मेरे',-.20),'hn2',(1,1.03),'52% 42%',H2('k1','calm','warm')),
 # his first morning
 shot(A('c1',pad=-.80),'day2',(1,1.04),'50% 42%',[HA((far('c1'),'warm')),NK((far('c1'),'worry'))],fade=True),
 shot(A('c1','सिर्फ़',-.35),'day2',(1.06,1.10),'72% 38%',[HA((far('c1'),'warm')),NK((far('c1'),'calm'))]),
 shot(A('c1','पाँच',-.55),'day2',(1.05,1.09),'32% 38%',[HA((far('c1'),'warm')),NK((far('c1'),'smile'))]),
 LP(A('c2',pad=-.55),(1.03,1.09),'44% 44%',('b_1',far('c2')),fade=True),
 shot(A('c2','पर',-.25),'hn2',(1,1.04),'44% 42%',H2('c2','smile','warm')),
 # five things
 shot(A('d1',pad=-.55),'hn2',(1.05,1.08),'28% 38%',[HA((far('d1'),'calm'))]),
 shot(A('d1','एक',-.20),'card2',(1,1.04),'50% 26%',[st('fp0',far('d1'),A('d1','कौन',-.25)),st('fp1',A('d1','कौन',-.25))]),
 shot(A('d2',pad=-.45),'card2',(1.02,1.05),'50% 40%',[st('fp1',far('d2'),A('d2','आपको',-.05)),st('fp2',A('d2','आपको',-.05))]),
 shot(A('d3',pad=-.45),'card2',(1.03,1.06),'50% 55%',[st('fp2',far('d3'),A('d3','Facts',-.05)),st('fp3',A('d3','Facts',-.05))]),
 shot(A('d3','store',-.35),'card2',(1.08,1.12),'50% 55%',[st('fp3',far('d3'))]),
 shot(A('d4',pad=-.45),'card2',(1.04,1.07),'50% 72%',[st('fp3',far('d4'),A('d4','Format',-.05)),st('fp4',A('d4','Format',-.05))]),
 shot(A('d4','पाँच',-.35),'card2',(1.06,1.10),'50% 88%',[st('fp4',far('d4'),A('d4','Language',-.05)),st('fp5',A('d4','Language',-.05))]),
 LP(A('i2',pad=-.75),(1,1.05),'50% 48%',('b_2',far('i2'),A('i2',pad=-.10)),('b_3',A('i2',pad=-.10))),
 LP(A('i2','Please',-.20),(1.12,1.18),'46% 60%',('b_3',far('i2'))),
 # the last line is his own
 shot(A('e1',pad=-.65),'hn2',(1.02,1.05),'34% 40%',[HA((far('e1'),'calm'))]),
 LP(A('e1','इसे',-.35),(1.02,1.07),'52% 44%',('b_4',far('e1'))),
 shot(A('e1','आख़िरी',-.40),'hn2',(1.06,1.09),'28% 38%',[HA((far('e1'),'smile'))]),
 LP(A('h2',pad=-.45),(1.10,1.18),'44% 56%',('b_4',far('h2'),A('h2',pad=.10)),('b_5',A('h2',pad=.10))),
 shot(A('e2',pad=-.60),'card2',(1,1.05),'50% 70%',[st('nt_1',far('e2'))]),
 shot(A('e2','और',-.20),'askteam',(1,1.05),'50% 42%',TM('e2','smile'),fade=True),
 shot(A('k2',pad=-.65),'hn2',(1.03,1.06),'70% 40%',H2('k2','calm','warm')),
 shot(A('k2','नए',-.20),'hn2',(1,1.03),'50% 42%',H2('k2','smile','smile')),
 # yours
 shot(A('g1',pad=-.80),'card2',(1,1.05),'50% 50%',[st('im0',far('g1'),A('g1','एक',-.05)),st('im1',A('g1','एक',-.05),A('g1','उसे',-.05)),st('im2',A('g1','उसे',-.05),A('g1','improve',-.05)),st('im3',A('g1','improve',-.05))],fade=True),
 shot(A('g1','और',-.20),'card2',(1,1.05),'50% 50%',[st('fp5',far('g1'))]),
 LP(A('g2',pad=-.50),(1,1.04),'50% 50%',('b_1',far('g2'))),
 LP(A('g2','सिर्फ़',-.25),(1.04,1.10),'46% 54%',('b_5',far('g2'))),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card2','fp0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Ask Well","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Harpreet":"Jiten","Nikhil":"Dishant","AI":"Girish","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
