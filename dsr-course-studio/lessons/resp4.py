#!/usr/bin/env python3
# Respect at Work, lesson 4: What to Do If It Happens to You
# python3 lessons/resp4.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'if-it-happens'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
P1,P2,P3=[V('priya','Priya','priya'+s) for s in ('','2','3')];T1=V('ritu','Ritu','ritu');U1=V('sunita','Sunita','sunita')
lines=[
 N1('a1','इस notebook में, सिर्फ़ छह lines हैं। पाँच lines, डर में लिखी गई थीं। और छठी line, सबसे आख़िर में।','Is notebook mein, sirf 6 lines hain. 5 lines, dar mein likhi gayi thin. Aur chhathi line, sabse aakhir mein.',.9),
 N1('b1','प्रिया ने, stock room में, अकेले जाना बंद कर दिया था।','Priya ne, stock room mein, akele jaana band kar diya tha.',1.2),
 N1('b2','वहाँ, एक senior ने, उसकी मर्ज़ी के बिना, उसे touch किया था। प्रिया ने मना किया। तो उसने कहा, आपकी बात, कौन मानेगा?','Wahan, ek senior ne, uski marzi ke bina, use touch kiya tha. Priya ne mana kiya. Toh usne kaha, aapki baat, kaun maanega?',.9),
 N1('b3','प्रिया ने, यह बात किसी को नहीं बताई। पर उस रात, उसने अपनी notebook में, पाँच lines लिखीं।','Priya ne, yeh baat kisi ko nahi batayi. Par us raat, usne apni notebook mein, 5 lines likhin.',1.2),
 N2('c1','Date. Time. जगह। उस person ने, क्या कहा, और क्या किया। और आस-पास, कौन था।','Date. Time. Jagah. Us person ne, kya kaha, aur kya kiya. Aur aas-paas, kaun tha.',.9),
 N2('c2','एक हफ़्ता गया। फिर एक महीना। फिर, दो महीने।','Ek hafta gaya. Phir ek mahina. Phir, 2 mahine.',1.3),
 N2('c3','अठासीवें दिन, प्रिया ने, वो notebook, रितु को दिखाई।','88ve din, Priya ne, woh notebook, Ritu ko dikhayi.',1.2),
 P1('p1','अब शायद, बहुत late हो गया है।','Ab shayad, bahut late ho gaya hai.',1.2),
 T1('t1','नहीं, प्रिया। Law, तीन महीने का time देता है। और आज, अठासीवाँ दिन है।','Nahi, Priya. Law, 3 mahine ka time deta hai. Aur aaj, 88vaan din hai.',.9),
 N3('d1','Complaint, incident के बाद, तीन महीने के अंदर कीजिए। अगर कोई serious reason हो, तो committee, तीन महीने तक, और time दे सकती है।','Complaint, incident ke baad, 3 mahine ke andar kijiye. Agar koi serious reason ho, toh committee, 3 mahine tak, aur time de sakti hai.',1.0),
 P2('p2','पर committee में, कौन है? हमें तो, किसी ने बताया ही नहीं।','Par committee mein, kaun hai? Hamein toh, kisi ne bataya hi nahi.',1.2),
 N3('d2','वो names, staff room की wall पर थे। चाय के shelf के पास। दो साल से। बस, किसी ने पढ़े नहीं थे।','Woh names, staff room ki wall par the. Chai ke shelf ke paas. 2 saal se. Bas, kisi ne padhe nahi the.',1.2),
 N3('d3','जहाँ, दस या उससे ज़्यादा staff हैं, वहाँ Internal Committee होनी ज़रूरी है। उससे कम staff हैं, तो district की, Local Committee में, complaint कीजिए।','Jahan, 10 ya usse zyada staff hain, wahan Internal Committee honi zaroori hai. Usse kam staff hain, toh district ki, Local Committee mein, complaint kijiye.',1.2),
 N3('d4','Complaint, online भी कर सकते हैं। SHe-Box पर। और अगर, अभी danger है, तो पहले, एक सौ बारह पर, call कीजिए।','Complaint, online bhi kar sakte hain. SHe-Box par. Aur agar, abhi danger hai, toh pehle, 112 par, call kijiye.',.9),
 N4('e1','उसी दिन, प्रिया, committee की, सुनीता Ma\'am से मिली।','Usi din, Priya, committee ki, Sunita Ma\'am se mili.',1.4),
 P2('p3','Ma\'am, मेरे पास, कोई proof नहीं है। सिर्फ़, यह पाँच lines हैं।','Ma\'am, mere paas, koi proof nahi hai. Sirf, yeh 5 lines hain.',.8),
 U1('u1','सबसे पहले, एक बात। यह, आपकी ग़लती नहीं है।','Sabse pehle, ek baat. Yeh, aapki galti nahi hai.',1.8),
 U1('u2','Inquiry करना, हमारा काम है। और complaint लिखने में, मैं आपकी help करूँगी।','Inquiry karna, hamara kaam hai. Aur complaint likhne mein, main aapki help karungi.',1.9),
 N4('e2','उस रात, प्रिया ने, notebook में, छठी line लिखी।','Us raat, Priya ne, notebook mein, chhathi line likhi.',1.6),
 P3('p4','आज, किसी ने, मेरी बात मानी।','Aaj, kisi ne, meri baat maani.',1.3),
 N5('g1','आज, अपने staff area में, committee के दो names ढूँढिए। और उनके phone numbers, अपने पास लिखिए।','Aaj, apne staff area mein, committee ke 2 names dhoondhiye. Aur unke phone numbers, apne paas likhiye.',2.9),
 N5('g2','और अगर names, वहाँ नहीं हैं, तो आज ही, अपने manager से पूछिए, क्यों नहीं हैं।','Aur agar names, wahan nahi hain, toh aaj hi, apne manager se poochiye, kyun nahi hain.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","priya":"FFmp1h1BMl0iVHA0JxrI","ritu":"u85ZUJcrmMUUrog2JcvZ","sunita":"bbVWMUlw1NDnUfF7QeBO"}
TAG={'a1':'[calm] ','b1':'[calm] ','b2':'[serious] ','b3':'[calm] ','c1':'[confident] ','c2':'[calm] ','c3':'[calm] ','d1':'[confident] ','d2':'[calm] ','d3':'[confident] ','d4':'[confident] ','e1':'[calm] ','e2':'[calm] ','g1':'[confident] ','g2':'[warmly] ','p1':'[calm] ','p2':'[calm] ','p3':'[calm] ','p4':'[warmly] ','t1':'[confident] ','u1':'[warmly] ','u2':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
PRT=lambda l,p,r: [PR((far(l),p)),RT((far(l),r))]
PS=lambda l,p,u: [PR((far(l),p)),SU((far(l),u))]
PH=lambda *m: who_('priyahome',*m)
SHOTS=[
 # six lines
 shot({'at':'a1'},'card4',(1,1.04),'50% 40%',[st('no0',far('a1'),A('a1','पाँच',-.05)),st('no5',A('a1','पाँच',-.05))]),
 shot(A('a1','और',-.25),'card4',(1.08,1.14),'50% 96%',[st('no5',far('a1'))]),
 shot(A('b1',pad=-.70),'pri4',(1,1.05),'55% 42%',[PR((far('b1'),'worry'))],fade=True),
 shot(A('b2',pad=-.50),'pri4',(1,1.04),'50% 42%',[PR((far('b2'),'worry')),MAN]),
 shot(A('b2','प्रिया',-.20),'pri4',(1.05,1.09),'62% 38%',[PR((far('b2'),'worry'),(A('b2','आपकी',.0),'sad')),MAN]),
 shot(A('b3',pad=-.75),'hom4',(1,1.03),'50% 42%',[PH((far('b3'),'sad'))],fade=True),
 shot(A('b3','पर',-.25),'hom4',(1.05,1.12),'46% 80%',[PH((far('b3'),'worry'))]),
 shot(A('c1',pad=-.50),'card4',(1,1.05),'50% 48%',[st('no0',far('c1'),A('c1','Date',-.05)),st('no1',A('c1','Date',-.05),A('c1','Time',-.05)),st('no2',A('c1','Time',-.05),A('c1','जगह',-.05)),st('no3',A('c1','जगह',-.05),A('c1','कहा',-.15)),st('no4',A('c1','कहा',-.15),A('c1','कौन',-.45)),st('no5',A('c1','कौन',-.45)),pen(A('c1','Date',-.2,x=20,y=-330,dur=.5),A('c1','जगह',-.2,x=20,y=-130,dur=.5),A('c1','कौन',-.5,x=20,y=130,dur=.6),A('c1',E,.1,x=860,y=460,dur=.8))]),
 # eighty-eight days
 shot(A('c2',pad=-.65),'card4',(1,1.05),'50% 55%',[st('dn7',far('c2'),A('c2','महीना',-.10)),st('dn30',A('c2','महीना',-.10),A('c2','दो',-.10)),st('dn60',A('c2','दो',-.10))]),
 shot(A('c3',pad=-.70),'rit4',(1,1.04),'50% 42%',PRT('c3','sad','calm'),[chip(A('c3','अठासीवें',.0),'Day 88')],fade=True),
 shot(A('p1',pad=-.60),'rit4',(1.04,1.06),'28% 38%',PRT('p1','sad','worry')),
 shot(A('t1',pad=-.45),'rit4',(1.04,1.06),'74% 38%',PRT('t1','sad','calm')),
 shot(A('t1','आज',-.25),'card4',(1,1.06),'60% 90%',[st('dn88',far('t1'))]),
 shot(A('d1',pad=-.55),'card4',(1,1.03),'50% 40%',[st('tl0',far('d1'),A('d1','तीन',-.05)),st('tl1',A('d1','तीन',-.05))]),
 shot(A('d1','अगर',-.25),'card4',(1.03,1.07),'50% 75%',[st('tl1',far('d1'),A('d1','committee',-.05)),st('tl2',A('d1','committee',-.05))]),
 # where the names were
 shot(A('p2',pad=-.60),'rit4',(1.02,1.05),'34% 40%',PRT('p2','worry','calm')),
 shot(A('d2',pad=-.70),'post4',(1,1.05),'50% 45%'),
 shot(A('d2','दो',-.20),'post4',(1.10,1.18),'50% 32%',[st('cm1',A('d2','पढ़े',-.20))]),
 shot(A('d3',pad=-.60),'card4',(1,1.03),'50% 40%',[st('ig0',far('d3'),A('d3','दस',-.05)),st('ig1',A('d3','दस',-.05))]),
 shot(A('d3','उससे',-.20,n=2),'card4',(1.03,1.07),'50% 75%',[st('ig1',far('d3'),A('d3','district',-.10)),st('ig2',A('d3','district',-.10))]),
 shot(A('d4',pad=-.50),'card4',(1,1.05),'50% 45%',[st('sx1',far('d4'))]),
 shot(A('d4','और',-.20),'card4',(1.03,1.07),'50% 80%',[st('sx1',far('d4'),A('d4','danger',-.10)),st('sx2',A('d4','danger',-.10))]),
 # somebody listens
 shot(A('e1',pad=-.80),'sun4',(1,1.04),'50% 42%',PS('e1','worry','calm'),fade=True),
 shot(A('p3',pad=-.40),'sun4',(1.03,1.06),'26% 38%',PS('p3','sad','calm')),
 shot(A('u1',pad=-.95),'sun4',(1.04,1.06),'74% 38%',PS('u1','sad','warm')),
 shot(A('u1',E,.10),'sun4',(1.04,1.06),'24% 36%',PS('u1','sad','warm')),
 shot(A('u2',pad=-.15),'sun4',(1,1.03),'50% 42%',[PR((far('u2'),'sad'),(A('u2','help',.0),'calm')),SU((far('u2'),'warm'))]),
 shot(A('e2',pad=-.80),'hom4',(1,1.05),'48% 50%',[PH((far('e2'),'calm'))],fade=True),
 shot(A('p4',pad=-.75),'card4',(1.03,1.09),'50% 94%',[st('no5',far('p4'),A('p4','किसी',-.30)),st('no6',A('p4','किसी',-.30)),pen(A('p4',pad=-.4,x=-20,y=320,dur=.6),A('p4',E,.0,x=860,y=460,dur=.8))]),
 shot(A('p4',E,.25),'hom4',(1.05,1.08),'48% 38%',[PH((far('p4'),'warm'),(A('p4',E,.6),'smile'))]),
 # yours
 shot(A('g1',pad=-.75),'post4',(1.04,1.10),'50% 34%',[st('cm1',far('g1'))],fade=True),
 shot(A('g1','और',-.25),'card4',(1,1.05),'50% 48%',[st('gm0',far('g1'),A('g1','phone',-.35)),st('gm1',A('g1','phone',-.35),A('g1','अपने',-.05,n=2)),st('gm2',A('g1','अपने',-.05,n=2))]),
 shot(A('g2',pad=-.50),'rit4',(1,1.03),'50% 42%',PRT('g2','calm','calm')),
 shot(A('g2','manager',-.35),'harsolo',(1,1.05),'50% 42%',[HA((far('g2'),'calm'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card4','no0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"What to Do If It Happens to You","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Priya":"Tarini","Ritu":"Shivani","Sunita":"Savita","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
