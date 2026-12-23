#!/usr/bin/env python3
# Respect at Work, lesson 6: The First Hour
# python3 lessons/resp6.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'first-hour'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
W1,W2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');I1,I2=V('kiran','Kiran','kiran'),V('kiran','Kiran','kiran2')
lines=[
 N1('a1','शाम, पाँच बजकर दस minute पर, विक्रम के पास, एक complaint आई।','Shaam, 5:10 par, Vikram ke paas, ek complaint aayi.',.9),
 N1('a2','अगले एक घंटे में, उन्होंने, तीन अच्छे काम किए। और वो तीनों, ग़लत थे।','Agle ek ghante mein, unhone, 3 achhe kaam kiye. Aur woh teeno, galat the.',.9),
 I1('i1','Sir, एक senior, मुझे रोज़, personal messages भेजते हैं। मैंने, कई बार मना किया है।','Sir, ek senior, mujhe roz, personal messages bhejte hain. Maine, kai baar mana kiya hai.',1.2),
 N1('b1','विक्रम, किरण की help करना चाहते थे। इसलिए उन्होंने, सबसे पहले, सब कुछ check करना चाहा।','Vikram, Kiran ki help karna chahte the. Isliye unhone, sabse pehle, sab kuch check karna chaha.',1.0),
 W1('v1','क्या आप sure हैं? शायद, वो सिर्फ़ joke कर रहे थे।','Kya aap sure hain? Shayad, woh sirf joke kar rahe the.',.7),
 N1('b2','दूसरा काम। उन्होंने, दोनों को, एक ही room में बुलाया। ताकि बात, वहीं settle हो जाए।','Doosra kaam. Unhone, dono ko, ek hi room mein bulaya. Taaki baat, wahin settle ho jaaye.',1.0),
 N1('b3','अब किरण, उसी person के सामने थी, जिससे वो डरती थी।','Ab Kiran, usi person ke saamne thi, jisse woh darti thi.',.8),
 N1('b4','तीसरा काम। उन्होंने, किरण की shift बदल दी। ताकि वो safe रहे। पर नई shift में, उसका incentive, आधा हो गया।','Teesra kaam. Unhone, Kiran ki shift badal di. Taaki woh safe rahe. Par nayi shift mein, uska incentive, aadha ho gaya.',1.0),
 N2('c1','छह बजकर दस minute पर, किरण ने, सिर्फ़ एक line कही।','6:10 par, Kiran ne, sirf ek line kahi.',1.2),
 I1('i2','Sir, काश, मैंने आपको, बताया ही नहीं होता।','Sir, kaash, maine aapko, bataya hi nahi hota.',.9),
 N2('d0','अब घड़ी को, वापस, पाँच बजकर दस minute पर ले चलते हैं।','Ab ghadi ko, waapas, 5:10 par le chalte hain.',3.2),
 N2('d1','Step one. सिर्फ़ सुनिए। उन्हें, बीच में मत रोकिए। और फिर, thank you कहिए।','Step one. Sirf suniye. Unhe, beech mein mat rokiye. Aur phir, thank you kahiye.',1.1),
 W2('v2','मुझे बताने के लिए, thank you. यह, आसान नहीं था। अब आप, अकेली नहीं हैं।','Mujhe batane ke liye, thank you. Yeh, aasaan nahi tha. Ab aap, akeli nahi hain.',.7),
 N3('d2','Step two. पूछिए, कि क्या वो, अभी safe हैं। और उन्हें, उस person के साथ, अकेला मत छोड़िए।','Step two. Poochiye, ki kya woh, abhi safe hain. Aur unhe, us person ke saath, akela mat chhodiye.',1.1),
 N3('d3','Step three. Investigate मत कीजिए। Judge मत कीजिए। और settle मत करवाइए। यह सब, committee का काम है।','Step three. Investigate mat kijiye. Judge mat kijiye. Aur settle mat karwaiye. Yeh sab, committee ka kaam hai.',.9),
 N3('d4','Step four. कोई revenge नहीं। कोई punishment नहीं। और उनकी request के बिना, उनकी shift, मत बदलिए।','Step four. Koi revenge nahi. Koi punishment nahi. Aur unki request ke bina, unki shift, mat badliye.',.9),
 N3('d5','Step five. उसी दिन, complaint को, committee तक पहुँचाइए। Law के हिसाब से, inquiry, नब्बे दिनों में, पूरी होनी चाहिए।','Step five. Usi din, complaint ko, committee tak pahunchaiye. Law ke hisaab se, inquiry, 90 dinon mein, poori honi chahiye.',.9),
 N4('e1','इस बार, छह बजकर दस minute पर, किरण, committee की सुनीता Ma\'am के साथ थी। Shift वही थी। Counter भी, वही था।','Is baar, 6:10 par, Kiran, committee ki Sunita Ma\'am ke saath thi. Shift wahi thi. Counter bhi, wahi tha.',1.4),
 I2('i3','Thank you, Sir. आपने मुझसे, proof नहीं माँगा।','Thank you, Sir. Aapne mujhse, proof nahi maanga.',1.0),
 N4('e2','उस एक घंटे में, विक्रम ने, सबसे कम बोला। और सबसे ज़्यादा help की।','Us ek ghante mein, Vikram ne, sabse kam bola. Aur sabse zyada help ki.',1.6),
 N5('g1','अपने colleague के साथ, complaint के, पहले पाँच minute का, role play कीजिए।','Apne colleague ke saath, complaint ke, pehle 5 minute ka, role play kijiye.',1.6),
 N5('g2','क्योंकि पहला घंटा, investigation का नहीं होता। वो, trust का होता है।','Kyonki pehla ghanta, investigation ka nahi hota. Woh, trust ka hota hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","vikram":"qDuRKMlYmrm8trt5QyBn","kiran":"ALCIIw5qAlLDox8iBl0U"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','b4':'[calm] ','c1':'[calm] ','d0':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','d5':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','v1':'[calm] ','v2':'[warmly] ','i1':'[calm] ','i2':'[calm] ','i3':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
VKR=lambda l,v,k: [VK((far(l),v)),KR((far(l),k))]
T6=lambda l: st('t610',far(l))
SHOTS=[
 # ten past five
 shot({'at':'a1'},'kir6',(1,1.05),'60% 35%',VKR('a1','calm','worry')),
 shot(A('a2',pad=-.45),'card6',(1,1.05),'50% 45%',[st('gd0',far('a2'))]),
 shot(A('i1',pad=-.55),'kir6',(1.03,1.06),'74% 38%',VKR('i1','calm','worry')),
 shot(A('i1','मैंने',-.20),'kir6',(1,1.03),'46% 42%',VKR('i1','worry','sad')),
 # three good deeds
 shot(A('b1',pad=-.55),'kir6',(1.03,1.06),'26% 38%',VKR('b1','worry','worry')),
 shot(A('v1',pad=-.35),'kir6',(1,1.03),'44% 42%',[VK((far('v1'),'calm')),KR((far('v1'),'worry'),(A('v1','joke',.0),'sad'))]),
 shot(A('b2',pad=-.60),'roo6',(1,1.05),'50% 42%',[KR((far('b2'),'worry')),MAN]),
 shot(A('b3',pad=-.45),'roo6',(1.08,1.14),'56% 36%',[KR((far('b3'),'sad')),MAN]),
 shot(A('b4',pad=-.55),'card6',(1,1.03),'50% 42%',[st('si1',far('b4'))]),
 shot(A('b4','पर',-.25),'card6',(1.03,1.07),'50% 72%',[st('si1',far('b4'),A('b4','नई',-.05)),st('si2',A('b4','नई',-.05))]),
 # ten past six
 shot(A('c1',pad=-.70),'kir6',(1,1.03),'58% 36%',[T6('c1')]+VKR('c1','calm','sad'),fade=True),
 shot(A('i2',pad=-.45),'kir6',(1.03,1.06),'76% 38%',[T6('i2')]+VKR('i2','calm','sad')),
 shot(A('i2',E,.25),'card6',(1,1.04),'50% 55%',[st('gd1',far('i2'),A('i2',E,.75)),st('gd2',A('i2',E,.75),A('i2',E,1.25)),st('gd3',A('i2',E,1.25))]),
 shot(A('d0',pad=-.55),'clo6',(1,1.08),'55% 48%',[dict(k='seq',n='back',keys=[A('d0','वापस',-.25,to=1,dur=1.7)])]),
 # the same hour, done right
 shot(A('d1',pad=-.60),'card6',(1,1.04),'50% 35%',[st('sf0',far('d1'),A('d1','सिर्फ़',-.05)),st('sf1',A('d1','सिर्फ़',-.05))]),
 shot(A('d1','उन्हें',-.20),'kir6',(1.02,1.05),'70% 40%',VKR('d1','calm','worry')),
 shot(A('v2',pad=-.35),'kir6',(1.02,1.05),'32% 40%',[VK((far('v2'),'warm')),KR((far('v2'),'worry'),(A('v2','अकेली',.0),'calm'))]),
 shot(A('v2','अब',-.20),'kir6',(1.03,1.06),'72% 38%',VKR('v2','warm','calm')),
 shot(A('d2',pad=-.60),'card6',(1,1.04),'50% 42%',[st('sf1',far('d2'),A('d2','पूछिए',-.05)),st('sf2',A('d2','पूछिए',-.05))]),
 shot(A('d2','और',-.20),'kir6',(1,1.04),'50% 42%',VKR('d2','calm','calm')),
 shot(A('d3',pad=-.50),'card6',(1,1.05),'50% 50%',[st('xx0',far('d3'),A('d3','Investigate',-.05)),st('xx1',A('d3','Investigate',-.05),A('d3','Judge',-.05)),st('xx2',A('d3','Judge',-.05),A('d3','settle',-.05)),st('xx3',A('d3','settle',-.05))]),
 shot(A('d4',pad=-.50),'card6',(1.02,1.06),'50% 68%',[st('sf3',far('d4'),A('d4','revenge',-.10)),st('sf4',A('d4','revenge',-.10))]),
 shot(A('d4','और',-.20),'kic6',(1,1.04),'50% 42%',[KR((far('d4'),'calm'))]),
 shot(A('d5',pad=-.50),'card6',(1.03,1.06),'50% 82%',[st('sf4',far('d5'),A('d5','उसी',-.05)),st('sf5',A('d5','उसी',-.05))]),
 shot(A('d5','Law',-.25),'card6',(1,1.05),'50% 60%',[st('nn1',far('d5'),A('d5','नब्बे',-.10)),st('nn2',A('d5','नब्बे',-.10))]),
 shot(A('e1',pad=-.75),'sun6',(1,1.05),'50% 42%',[KR((far('e1'),'calm')),SU((far('e1'),'warm'))],fade=True),
 shot(A('e1','Shift',-.25),'kic6',(1,1.05),'50% 42%',[KR((far('e1'),'smile'))]),
 shot(A('i3',pad=-.55),'kir6',(1.02,1.05),'70% 40%',[T6('i3')]+VKR('i3','calm','warm')),
 shot(A('e2',pad=-.95),'kir6',(1.03,1.06),'28% 38%',[T6('e2')]+VKR('e2','warm','smile')),
 shot(A('e2','और',-.20),'kir6',(1,1.03),'50% 42%',[T6('e2')]+VKR('e2','warm','smile')),
 # yours
 shot(A('g1',pad=-.75),'vik2',(1,1.05),'50% 42%',[VK((far('g1'),'calm')),NK((far('g1'),'calm'))],fade=True),
 shot(A('g2',pad=-.55),'card6',(1,1.05),'50% 45%',[st('sf5',far('g2'))]),
 shot(A('g2','वो',-.25),'kir6',(1,1.05),'50% 42%',[T6('g2')]+VKR('g2','warm','smile')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card6','sf0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"The First Hour","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Vikram":"Taksh","Kiran":"Alisha","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
