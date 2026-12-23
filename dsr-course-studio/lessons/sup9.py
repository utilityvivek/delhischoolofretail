#!/usr/bin/env python3
# First-Time Supervisor, lesson 9: Keep Your Good People
# python3 lessons/sup9.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'keep-people'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2=V('neha','Neha','neha'),V('neha','Neha','neha2');S1,S2=V('simran','Simran','simran'),V('simran','Simran','simran2')
lines=[
 N1('a1','सिमरन के bag में, एक letter था। Resignation letter.','Simran ke bag mein, ek letter tha. Resignation letter.',.9),
 N1('a2','और store में, यह बात किसी को पता नहीं थी।','Aur store mein, yeh baat kisi ko pata nahi thi.',.9),
 N1('b1','सिमरन को join किए, सैंतालीस दिन हुए थे। कोई एक बड़ी problem नहीं थी। छोटी-छोटी बातें थीं।','Simran ko join kiye, 47 din hue the. Koi ek badi problem nahi thi. Chhoti-chhoti baatein thin.',1.3),
 N1('b2','पहले हफ़्ते, किसी ने उसका नाम नहीं पूछा। दूसरे हफ़्ते, shift timing, रात को बताई गई। और महीने के end में, incentive समझ नहीं आया।','Pehle hafte, kisi ne uska naam nahi poocha. Doosre hafte, shift timing, raat ko batayi gayi. Aur mahine ke end mein, incentive samajh nahi aaya.',.8),
 N1('b3','नए लोग, सबसे ज़्यादा, पहले नब्बे दिनों में job छोड़ते हैं। एक दिन में नहीं। धीरे-धीरे।','Naye log, sabse zyada, pehle 90 dinon mein job chhodte hain. Ek din mein nahi. Dheere-dheere.',1.0),
 N2('c1','पर उस दिन नेहा ने, चार signs notice किए। सिमरन late आने लगी थी। चुप रहने लगी थी। Lunch अकेले करती थी। और phone पर बात करने, बाहर जाती थी।','Par us din Neha ne, 4 signs notice kiye. Simran late aane lagi thi. Chup rehne lagi thi. Lunch akele karti thi. Aur phone par baat karne, baahar jaati thi.',1.3),
 N2('c2','नेहा ने, उसे office में नहीं बुलाया। वो दो cup चाय लेकर, break room में आई।','Neha ne, use office mein nahi bulaya. Woh 2 cup chai lekar, break room mein aayi.',1.0),
 E1('n1','सिमरन, इस हफ़्ते, क्या अच्छा रहा?','Simran, is hafte, kya achha raha?',1.0),
 E1('n2','और आपके काम में, क्या problem आ रही है?','Aur aapke kaam mein, kya problem aa rahi hai?',1.4),
 S1('s1','मुझे आज तक, समझ नहीं आया, कि मेरा incentive, बनता कैसे है।','Mujhe aaj tak, samajh nahi aaya, ki mera incentive, banta kaise hai.',1.4),
 S1('s2','और closing के बाद, घर जाने के लिए, bus नहीं मिलती।','Aur closing ke baad, ghar jaane ke liye, bus nahi milti.',.8),
 N3('d1','पहली problem, नेहा ने उसी time solve की। एक bill का example लेकर, सिर्फ़ पाँच minute में।','Pehli problem, Neha ne usi time solve ki. Ek bill ka example lekar, sirf 5 minute mein.',1.4),
 N3('d2','दूसरी problem, उसके हाथ में नहीं थी। इसलिए नेहा ने, वो problem, हरप्रीत सर तक पहुँचाई।','Doosri problem, uske haath mein nahi thi. Isliye Neha ne, woh problem, Harpreet sir tak pahunchayi.',.9),
 E2('n3','सर, closing के बाद, सिमरन को bus नहीं मिलती। दो और लोगों की भी, यही problem है। Friday तक, cab का answer चाहिए।','Sir, closing ke baad, Simran ko bus nahi milti. 2 aur logon ki bhi, yahi problem hai. Friday tak, cab ka answer chahiye.',.8),
 N3('d3','क्या problem है। कितने लोगों की है। और answer, कब तक चाहिए। Problem, ऐसे ऊपर तक पहुँचाइए।','Kya problem hai. Kitne logon ki hai. Aur answer, kab tak chahiye. Problem, aise upar tak pahunchaiye.',.9),
 N4('e1','नब्बेवें दिन, सिमरन ने नेहा को, एक letter दिया।','90ve din, Simran ne Neha ko, ek letter diya.',2.7),
 S2('s3','Ma\'am, date देखिए। यह मैंने, सैंतालीसवें दिन लिखा था।','Ma\'am, date dekhiye. Yeh maine, 47ve din likha tha.',2.0),
 N4('e2','उसी letter के पीछे, सिमरन ने, store के लिए, तीन नए ideas लिखे थे।','Usi letter ke peechhe, Simran ne, store ke liye, 3 naye ideas likhe the.',2.4),
 N5('g1','इस हफ़्ते, अपनी team में, दो लोगों से, दो questions पूछिए। क्या अच्छा रहा? और क्या problem आ रही है?','Is hafte, apni team mein, 2 logon se, 2 questions poochiye. Kya achha raha? Aur kya problem aa rahi hai?',2.7),
 N5('g2','क्योंकि letter लिखने से पहले, हर कोई, कुछ दिन चुप रहता है।','Kyonki letter likhne se pehle, har koi, kuch din chup rehta hai.',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","simran":"ZI6I4a3UGgs1DXxqWjBV"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','c1':'[calm] ','c2':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','n1':'[warmly] ','n2':'[calm] ','n3':'[confident] ','s1':'[calm] ','s2':'[calm] ','s3':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
SM=lambda *m,**k: who_('simran',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # nobody knew
 shot({'at':'a1'},'bag9',(1,1.07),'50% 40%'),
 shot(A('a2',pad=-.45),'sim9',(1,1.04),'50% 45%',[SM((far('a2'),'calm'),(A('a2','पता',.0),'worry'))]),
 shot(A('b1',pad=-.70),'card9',(1,1.05),'50% 48%',[st('nd47',far('b1'))],fade=True),
 shot(A('b1','कोई',-.25),'sim9',(1.05,1.10),'50% 40%',[SM((far('b1'),'calm'),(A('b1','बातें',.0),'sad'))]),
 shot(A('b2',pad=-.45),'card9',(1,1.03),'50% 35%',[st('we0',far('b2'),A('b2','पहले',.05)),st('we1',A('b2','पहले',.05),A('b2','दूसरे',-.05)),st('we2',A('b2','दूसरे',-.05))]),
 shot(A('b2','महीने',-.35),'card9',(1.06,1.10),'50% 82%',[st('we2',far('b2'),A('b2','महीने',-.05)),st('we3',A('b2','महीने',-.05))]),
 shot(A('b3',pad=-.55),'card9',(1,1.04),'50% 48%',[st('nd90',far('b3'))]),
 shot(A('b3','एक',-.30),'bag9',(1.08,1.14),'48% 25%'),
 # four signs, two cups
 shot(A('c1',pad=-.70),'neh6',(1,1.04),'50% 42%',[NE((far('c1'),'calm'),(A('c1','notice',.0),'worry'))],fade=True),
 shot(A('c1','सिमरन',-.30),'card9',(1,1.04),'50% 35%',[st('sg0',far('c1'),A('c1','late',-.05)),st('sg1',A('c1','late',-.05),A('c1','चुप',-.05)),st('sg2',A('c1','चुप',-.05))]),
 shot(A('c1','Lunch',-.25),'sim9',(1,1.04),'50% 55%',[SM((far('c1'),'sad'))]),
 shot(A('c1','और',-.25),'card9',(1.06,1.10),'50% 82%',[st('sg3',far('c1'),A('c1','phone',-.10)),st('sg4',A('c1','phone',-.10))]),
 shot(A('c2',pad=-.60),'neh6',(1.05,1.08),'50% 40%',[NE((far('c2'),'calm'))]),
 shot(A('c2','वो',-.25),'tea9',(1,1.04),'50% 45%',[NE((far('c2'),'warm')),SM((far('c2'),'calm'))]),
 shot(A('n1',pad=-.50),'tea9',(1.03,1.06),'30% 40%',[NE((far('n1'),'warm')),SM((far('n1'),'calm'),(A('n1','अच्छा',.0),'worry'))],[chip(A('n1','क्या',.0),'Question 1')]),
 shot(A('n2',pad=-.50),'tea9',(1.02,1.05),'40% 42%',[NE((far('n2'),'calm')),SM((far('n2'),'worry'))],[chip(A('n2','क्या',.0),'Question 2')]),
 shot(A('s1',pad=-.90),'tea9',(1.03,1.06),'70% 40%',[NE((far('s1'),'calm')),SM((far('s1'),'sad'),(A('s1','मेरा',.0),'worry'))]),
 shot(A('s2',pad=-.40),'tea9',(1,1.02),'50% 42%',[NE((far('s2'),'calm')),SM((far('s2'),'worry'))]),
 shot(A('s2','घर',-.20),'stop9',(1,1.06),'30% 45%',[SM((far('s2'),'worry'))],[chip(A('s2','bus',.0),'Closing ke baad')]),
 # what she can solve, and what she cannot
 shot(A('d1',pad=-.70),'tea9',(1,1.03),'50% 42%',[NE((far('d1'),'warm')),SM((far('d1'),'calm'))],fade=True),
 shot(A('d1','एक',-.25),'card9',(1,1.05),'50% 48%',[st('ic0',far('d1'),A('d1','bill',-.05)),st('ic1',A('d1','bill',-.05),A('d1','लेकर',-.05)),st('ic2',A('d1','लेकर',-.05),A('d1','पाँच',.05)),st('ic3',A('d1','पाँच',.05)),pen(A('d1','एक',-.1,x=60,y=-40,dur=.6),A('d1','पाँच',.0,x=40,y=110,dur=.5),A('d1',E,.1,x=860,y=460,dur=.8))]),
 shot(A('d2',pad=-.50),'stop9',(1.03,1.07),'30% 42%',[SM((far('d2'),'sad'))]),
 shot(A('d2','इसलिए',-.25),'harp9',(1,1.03),'50% 42%',[NE((far('d2'),'calm')),HA((far('d2'),'warm'))]),
 shot(A('n3',pad=-.40),'harp9',(1.05,1.08),'24% 38%',[NE((far('n3'),'calm')),HA((far('n3'),'calm'))]),
 shot(A('n3','दो',-.20),'harp9',(1.06,1.10),'78% 38%',[NE((far('n3'),'calm')),HA((far('n3'),'calm'))],[chip(A('n3','दो',.0),'3 log')]),
 shot(A('n3','Friday',-.20),'harp9',(1.02,1.05),'40% 40%',[NE((far('n3'),'calm')),HA((far('n3'),'calm'),(A('n3','answer',.0),'warm'))],[chip(A('n3','Friday',.0),'Friday tak')]),
 shot(A('d3',pad=-.55),'card9',(1,1.05),'50% 48%',[st('up1',A('d3','क्या',-.05),A('d3','कितने',-.05)),st('up0',far('d3'),A('d3','क्या',-.05)),st('up2',A('d3','कितने',-.05),A('d3','कब',-.05)),st('up3',A('d3','कब',-.05))]),
 shot(A('d3',E,.15),'stop9',(1,1.04),'50% 45%',[st('cab',far('d3')),SM((far('d3'),'smile'))],[chip(A('d3',E,.25),'Friday')]),
 # day ninety
 shot(A('e1',pad=-.75),'give9',(1,1.04),'50% 42%',[NE((far('e1'),'calm'),(A('e1','letter',.1),'worry')),SM((far('e1'),'calm'))],[chip(A('e1','नब्बेवें',.0),'Day 90')],fade=True),
 shot(A('e1',E,.20),'give9',(1.08,1.13),'24% 36%',[NE((far('e1'),'worry')),SM((far('e1'),'calm'))]),
 shot(A('s3',pad=-.35),'give9',(1.05,1.08),'72% 38%',[NE((far('s3'),'worry')),SM((far('s3'),'warm'),(A('s3','date',.0),'smile'))]),
 shot(A('s3','यह',-.20),'card9',(1,1.06),'50% 30%',[st('lt0',far('s3'),A('s3','सैंतालीसवें',-.05)),st('lt1',A('s3','सैंतालीसवें',-.05))]),
 shot(A('s3',E,.45),'give9',(1.06,1.10),'24% 36%',[NE((far('s3'),'worry'),(A('s3',E,.9),'warm')),SM((far('s3'),'smile'))]),
 shot(A('e2',pad=-.40),'card9',(1,1.05),'50% 48%',[st('ie0',far('e2'),A('e2','store',-.05)),st('ie1',A('e2','store',-.05),A('e2','तीन',-.05)),st('ie2',A('e2','तीन',-.05),A('e2','ideas',-.05)),st('ie3',A('e2','ideas',-.05))]),
 shot(A('e2',E,.15),'give9',(1,1.04),'50% 42%',[NE((far('e2'),'smile')),SM((far('e2'),'smile'))]),
 # yours
 shot(A('g1',pad=-.75),'tea9',(1,1.04),'50% 45%',[NE((far('g1'),'warm')),SM((far('g1'),'smile'))],fade=True),
 shot(A('g1','दो',-.20,n=2),'card9',(1,1.05),'50% 48%',[st('qu0',far('g1'),A('g1','क्या',-.05)),st('qu1',A('g1','क्या',-.05),A('g1','और',-.05)),st('qu2',A('g1','और',-.05))]),
 shot(A('g2',pad=-.55),'bag9',(1,1.05),'50% 35%'),
 shot(A('g2','हर',-.20),'sim9',(1,1.08),'50% 42%',[SM((far('g2'),'calm'),(A('g2','चुप',.0),'sad'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card9','nd47')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Keep Your Good People","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Simran":"Riya","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
