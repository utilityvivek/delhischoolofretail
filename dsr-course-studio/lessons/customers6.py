#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 6: When It Crosses the Line
# python3 lessons/customers6.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'crosses-line'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
U1,U2=V('suraj','Suraj','suraj'),V('suraj','Suraj','suraj2');P1=V('priya','Priya','priya');V1,V2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');X1=V('stranger','Customer','stranger')
lines=[
 N1('a1','यह video, दो लाख लोगों ने देखा। पर इसमें, सबसे ज़रूरी, सिर्फ़ एक second है।','Yeh video, 2 lakh logon ne dekha. Par isme, sabse zaroori, sirf ek second hai.',.9),
 N1('a2','उस एक second में, सूरज का हाथ, customer के phone की तरफ़ बढ़ा।','Us ek second mein, Suraj ka haath, customer ke phone ki taraf badha.',.9),
 N1('b1','रात के आठ बजे थे। एक offer, कल ख़त्म हो चुका था। और एक customer, बहुत नाराज़ था।','Raat ke 8 baje the. Ek offer, kal khatm ho chuka tha. Aur ek customer, bahut naaraaz tha.',1.3),
 X1('x1','Board पर offer लिखा है! मुझे, यही price चाहिए!','Board par offer likha hai! Mujhe, yahi price chahiye!',.8),
 N1('b2','सूरज ने, पूरी बात सुनी। Sorry कहा। और दूसरा offer भी बताया। यहाँ तक, यह एक normal complaint थी।','Suraj ne, poori baat suni. Sorry kaha. Aur doosra offer bhi bataya. Yahan tak, yeh ek normal complaint thi.',.9),
 X1('x2','आप लोग, सबको cheat करते हैं! अब पूरी दुनिया देखेगी!','Aap log, sabko cheat karte hain! Ab poori duniya dekhegi!',.8),
 N1('b3','और उसने, अपना phone, सूरज के face के सामने कर दिया। Recording, चालू थी।','Aur usne, apna phone, Suraj ke face ke saamne kar diya. Recording, chaalu thi.',.9),
 N2('c1','नाराज़ customer, problem पर गुस्सा करता है। उसकी help कीजिए। पर जब गाली हो, धमकी हो, या customer नशे में हो, तो line cross हो चुकी है। अब पहला काम, safety है।','Naaraaz customer, problem par gussa karta hai. Uski help kijiye. Par jab gaali ho, dhamki ho, ya customer nashe mein ho, toh line cross ho chuki hai. Ab pehla kaam, safety hai.',1.4),
 N3('d1','Step one. दो step पीछे आ जाइए। अपने हाथ, वहाँ रखिए, जहाँ सबको दिखें। और customer के phone को, कभी touch मत कीजिए।','Step one. 2 step peeche aa jaaiye. Apne haath, wahan rakhiye, jahan sabko dikhein. Aur customer ke phone ko, kabhi touch mat kijiye.',1.1),
 U1('u1','Sir, मैं आपकी help करना चाहता हूँ। Please, respect से बात कीजिए।','Sir, main aapki help karna chahta hoon. Please, respect se baat kijiye.',.9),
 N3('d2','Step two. Signal. सूरज ने, अपना हाथ, अपने badge पर रख दिया। Customer को, कुछ अलग नहीं लगा। पर पूरी team, इसका मतलब जानती थी।','Step two. Signal. Suraj ne, apna haath, apne badge par rakh diya. Customer ko, kuch alag nahi laga. Par poori team, iska matlab jaanti thi.',1.0),
 N3('d3','Step three. दूसरा person. प्रिया, तुरंत वहाँ आई। और उसने, बाकी customers को, दूसरी side भेज दिया।','Step three. Doosra person. Priya, turant wahan aayi. Aur usne, baaki customers ko, doosri side bhej diya.',1.0),
 P1('p1','आप please, इस तरफ़ आ जाइए। मैं आपकी help करती हूँ।','Aap please, is taraf aa jaaiye. Main aapki help karti hoon.',.7),
 N3('d4','Step four. Supervisor. अब बात, सूरज नहीं, विक्रम सर करेंगे।','Step four. Supervisor. Ab baat, Suraj nahi, Vikram sir karenge.',.9),
 V1('v1','Sir, मैं विक्रम, supervisor. मैं आपकी बात, यहीं सुनूँगा। लेकिन बाकी customers को, please record मत कीजिए।','Sir, main Vikram, supervisor. Main aapki baat, yahin sunoonga. Lekin baaki customers ko, please record mat kijiye.',.9),
 N3('d5','और अगर कोई धमकी दे, या मारने की कोशिश करे, तो बहस मत कीजिए। सबको दूर कीजिए। और 112 पर, call कीजिए।','Aur agar koi dhamki de, ya maarne ki koshish kare, toh bahas mat kijiye. Sabko door kijiye. Aur 112 par, call kijiye.',1.1),
 N4('e1','वो चला गया। और रात को, उसने वो video, post कर दिया। Caption था, इस store का staff देखिए।','Woh chala gaya. Aur raat ko, usne woh video, post kar diya. Caption tha, is store ka staff dekhiye.',1.4),
 N4('e2','और दो लाख लोगों ने, देखा। एक staff member, जो दो step पीछे गया। और जिसने, एक बार भी, ऊँची आवाज़ में बात नहीं की।','Aur 2 lakh logon ne, dekha. Ek staff member, jo 2 step peeche gaya. Aur jisne, ek baar bhi, oonchi aawaaz mein baat nahi ki.',.9),
 N4('e3','सबसे ऊपर, एक comment था। यह store, कहाँ है? मुझे यहीं shopping करनी है।','Sabse upar, ek comment tha. Yeh store, kahan hai? Mujhe yahin shopping karni hai.',.9),
 U2('u2','Sir, उस एक second में, मेरा हाथ, उसके phone तक जा रहा था।','Sir, us ek second mein, mera haath, uske phone tak ja raha tha.',1.5),
 V2('v2','मुझे पता है। इसीलिए, हमारा signal, badge पर है। गुस्से में, हाथ को भी, एक जगह चाहिए।','Mujhe pata hai. Isiliye, hamara signal, badge par hai. Gusse mein, haath ko bhi, ek jagah chahiye.',1.1),
 N5('g1','आज, अपनी team के साथ, एक signal decide कीजिए। हाथ, badge पर। या कोई और signal. पर वो, team के हर person को, पता हो।','Aaj, apni team ke saath, ek signal decide kijiye. Haath, badge par. Ya koi aur signal. Par woh, team ke har person ko, pata ho.',1.8),
 N5('g2','क्योंकि उस एक second में, सोचने का time नहीं होता।','Kyonki us ek second mein, sochne ka time nahi hota.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","suraj":"ejEbxInt9RlLEamjv6DW","priya":"FFmp1h1BMl0iVHA0JxrI","vikram":"qDuRKMlYmrm8trt5QyBn","stranger":"WeK8ylKjTV2trMlayizC"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','x1':'[serious] ','b2':'[calm] ','x2':'[serious] ','b3':'[serious] ','c1':'[serious] ','d1':'[confident] ','u1':'[calm] ','d2':'[confident] ','d3':'[confident] ','p1':'[warmly] ','d4':'[confident] ','v1':'[calm] ','d5':'[serious] ','e1':'[calm] ','e2':'[calm] ','e3':'[warmly] ','u2':'[serious] ','v2':'[warmly] ','g1':'[confident] ','g2':'[serious] '}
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
SJ,UR,KV,AJ,AN,MS,C5=W('sharmaji','sharma'),W('suraj'),W('kavita'),W('arjun'),W('anjali'),W('sharmaain','mrssharma'),W('cust5')
PH_=lambda n,on,off=None: dict(k='paper',n=n,on=on,size=[620,1300],**({'off':off} if off else {}))
REC=lambda l,t=12: dict(k='rec',on=far(l),**{'from':t})
def SQ(p,l,*c,k0=0): # pages that fill up line by line: p + number, the next one at every cue
    q=[far(l),*c]; return [st(p+str(k0+i),q[i],q[i+1] if i+1<len(q) else None) for i in range(len(q))]
def two(X,Y): return lambda l,a,b,*x: [*x,*([X((far(l),a))] if a else []),*([Y((far(l),b))] if b else [])]
SU_=lambda l,m,*x,t=12,s=(),**k: [UR((far(l),m),seqs=list(s),**k),*x,REC(l,t)]; SX=lambda l,m,*x: [UR((far(l),m)),*x]; ph6=lambda *s: thing('phone',0,0,[],list(s)); UV=two(UR,VK); mp=dict(MAN,states=[{'at':'a1','delay':-3,'n':'ph'}])
PC=lambda l,m,c='worry': [SJ((far(l),c)),AN((far(l),c)),PR((far(l),m))]
SHOTS=[
 # one second
 shot({'at':'a1'},'pho6',(1,1.05),'46% 40%',[ph6()]),
 shot(A('a1','पर',-.20),'sur6',(1,1.04),'50% 42%',SU_('a1','worry',t=8)),
 shot(A('a2',pad=-.45),'sur6',(1.03,1.10),'52% 46%',SU_('a2','stern',t=11,s=[G('r','a2','हाथ',-.15,dur=.7)])),
 # an offer that ended yesterday
 shot(A('b1',pad=-.85),'str6',(1,1.03),'50% 44%',SX('b1','calm',MAN),[chip(A('b1','आठ',-.10),'Raat ke 8 baje')],fade=True),
 shot(A('b1','एक',-.25),'card6',(1,1.05),'50% 52%',[st('j6o',far('b1'))]),
 shot(A('b1','और',-.20),'str6',(1.04,1.08),'46% 42%',SX('b1','worry',MAN)),
 shot(A('x1',pad=-.35),'str6',(1.10,1.14),'56% 40%',SX('x1','worry',MAN)),
 shot(A('b2',pad=-.50),'str6',(1.05,1.09),'60% 40%',SX('b2','calm',MAN)),
 shot(A('b2','यहाँ',-.25),'str6',(1,1.03),'50% 44%',SX('b2','calm',MAN)),
 shot(A('x2',pad=-.35),'str6',(1.08,1.12),'54% 40%',SX('x2','worry',MAN)),
 shot(A('b3',pad=-.50),'str6',(1,1.05),'44% 42%',SX('b3','worry',dict(MAN,states=[{**A('b3','phone',-.15),'n':'ph'}]))),
 shot(A('b3','Recording',-.25),'sur6',(1,1.04),'50% 42%',SU_('b3','worry',t=0)),
 # angry, or over the line
 shot(A('c1',pad=-.70),'str6',(1.03,1.07),'56% 42%',SX('c1','calm',MAN)),
 shot(A('c1','पर',-.30,n=2),'card6',(1,1.05),'50% 50%',SQ('j6x','c1',A('c1','गाली',-.05),A('c1','धमकी',-.05),A('c1','नशे',-.05))),
 shot(A('c1','अब',-.25),'card6',(1.02,1.07),'50% 62%',SQ('j6l','c1',A('c1','safety',-.15),k0=1)),
 # four steps
 shot(A('d1',pad=-.55),'card6',(1,1.04),'50% 30%',SQ('j6s','d1',A('d1','दो',-.05))),
 shot(A('d1','पीछे',-.10),'stp6',(1,1.03),'50% 44%',SX('d1','calm',MAN)),
 shot(A('d1','अपने',-.25),'stp6',(1.10,1.14),'54% 56%',SX('d1','calm',MAN)),
 shot(A('d1','और',-.20),'card6',(1,1.05),'50% 52%',[st('j6h',far('d1'))]),
 shot(A('u1',pad=-.55),'sur6',(1,1.03),'50% 42%',SU_('u1','calm',t=16)),
 shot(A('d2',pad=-.55),'card6',(1.02,1.05),'50% 44%',SQ('j6s','d2',A('d2','Signal',-.05),k0=1)),
 shot(A('d2','सूरज',-.25),'sur6',(1.02,1.10),'50% 56%',SU_('d2','calm',t=21,s=[G('b','d2','badge',-.40,dur=.6)])),
 shot(A('d2','Customer',-.25),'far6',(1.02,1.05),'44% 44%',SX('d2','calm',MAN)),
 shot(A('d2','पर',-.20,n=2),'pri6',(1.10,1.14),'20% 40%',PC('d2','calm','calm')),
 shot(A('d3',pad=-.50),'card6',(1.02,1.05),'50% 58%',SQ('j6s','d3',A('d3','दूसरा',-.05),k0=2)),
 shot(A('d3','प्रिया',-.30),'far6',(1.02,1.05),'60% 44%',[st('two',far('d3')),PR((far('d3'),'calm')),UR((far('d3'),'calm')),MAN]),
 shot(A('d3','और',-.20),'pri6',(1,1.03),'50% 44%',PC('d3','calm')),
 shot(A('p1',pad=-.45),'pri6',(1.04,1.07),'32% 42%',PC('p1','warm','calm')),
 shot(A('d4',pad=-.50),'card6',(1.02,1.05),'50% 74%',SQ('j6s','d4',A('d4','Supervisor',-.05),k0=3)),
 shot(A('d4','अब',-.25),'vik6',(1,1.03),'50% 44%',[VK((far('d4'),'calm')),MAN]),
 shot(A('v1',pad=-.50),'vik6',(1.05,1.08),'60% 42%',[VK((far('v1'),'calm')),MAN]),
 shot(A('v1','लेकिन',-.20),'vik6',(1.12,1.16),'62% 39%',[VK((far('v1'),'warm')),MAN]),
 shot(A('d5',pad=-.60),'far6',(1.03,1.07),'50% 44%',[st('two',far('d5')),PR((far('d5'),'calm')),UR((far('d5'),'worry')),MAN]),
 shot(A('d5','सबको',-.25),'pri6',(1.02,1.05),'50% 44%',PC('d5','calm')),
 shot(A('d5','और',-.15,n=2),'card6',(1,1.05),'50% 54%',[st('j6e',far('d5'))]),
 # the video
 shot(A('e1',pad=-.85),'uv6',(1,1.03),'50% 44%',UV('e1','sad','calm'),fade=True),
 shot(A('e1','उसने',-.25),'pho6',(1,1.05),'46% 40%',[ph6()]),
 shot(A('e1','Caption',-.25),'pho6',(1.12,1.20),'44% 66%',[ph6()]),
 shot(A('e2',pad=-.50),'pho6',(1.04,1.07),'46% 44%',[ph6()]),
 shot(A('e2','एक',-.25),'far6',(1.04,1.08),'56% 44%',SX('e2','calm',MAN)),
 shot(A('e2','और',-.20,n=2),'sur6',(1.02,1.07),'50% 44%',SU_('e2','calm',t=34,s=[G('b','e2',None,-3,dur=.1)])),
 shot(A('e3',pad=-.50),'pho6',(1.02,1.05),'46% 44%',[ph6((A('e3','यह',-.15),'vd1'))]),
 shot(A('e3','मुझे',-.35),'pho6',(1.14,1.22),'44% 74%',[ph6((far('e3'),'vd1'))]),
 # a place for the hand
 shot(A('u2',pad=-.75),'uv6',(1.02,1.05),'28% 42%',UV('u2','worry','calm'),fade=True),
 shot(A('u2','मेरा',-.25),'sur6',(1.05,1.10),'52% 46%',SU_('u2','stern',t=11,s=[G('r','u2','मेरा',.0,dur=.8)])),
 shot(A('v2',pad=-.60),'uv6',(1.04,1.07),'74% 42%',UV('v2','worry','warm')),
 shot(A('v2','गुस्से',-.25),'uv6',(1.20,1.26),'74% 48%',UV('v2','smile','smile')),
 # yours
 shot(A('g1',pad=-.80),'pri6',(1.02,1.05),'32% 44%',PC('g1','warm','calm'),fade=True),
 shot(A('g1','एक',-.25),'card6',(1,1.05),'50% 40%',SQ('j6g','g1',A('g1','हाथ',-.10))),
 shot(A('g1','पर',-.20,n=2),'uv6',(1,1.03),'50% 44%',UV('g1','smile','smile')),
 shot(A('g1','person',-.45),'card6',(1.03,1.08),'50% 70%',SQ('j6g','g1',A('g1','person',-.10),k0=1)),
 shot(A('g2',pad=-.60),'sur6',(1.02,1.09),'50% 48%',[UR((far('g2'),'worry'),(A('g2','नहीं',.2),'calm'),seqs=[G('r','g2',None,-.50,back=A('g2','सोचने',-.10),dur=.6),G('b','g2','time',-.05,dur=.6)]),REC('g2',11)]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card6','j6s0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"When It Crosses the Line","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Suraj":"Ketan","Priya":"Tarini","Vikram":"Taksh","Customer":"Srikant","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
