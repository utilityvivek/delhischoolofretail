#!/usr/bin/env python3
# Grocery, lesson 4: Clean Hands, Clean Store
# python3 lessons/groc4.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'clean-hands'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
W1,W2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');I1=V('kiran','Kiran','kiran')
lines=[
 N1('a1','सुबह नौ बजे, विक्रम ने, अपने एक हाथ पर, थोड़ा सा green colour लगाया।','Subah 9 baje, Vikram ne, apne ek haath par, thoda sa green colour lagaya.',.9),
 N1('a2','और फिर, रोज़ की तरह, काम किया। हाथ, एक बार भी नहीं धोए।','Aur phir, roz ki tarah, kaam kiya. Haath, ek baar bhi nahi dhoye.',.8),
 N1('a3','शाम तक, वो green colour, छब्बीस जगह पहुँच चुका था।','Shaam tak, woh green colour, 26 jagah pahunch chuka tha.',1.0),
 N1('b1','Door handle. Trolley. Billing screen. सेब। Bread का packet.','Door handle. Trolley. Billing screen. Seb. Bread ka packet.',1.1),
 N1('b2','और छब्बीसवीं जगह? एक बच्चे का juice.','Aur 26vi jagah? Ek bachche ka juice.',1.3),
 W1('w1','यह सिर्फ़ colour था। Germs होते, तो किसी को दिखते भी नहीं।','Yeh sirf colour tha. Germs hote, toh kisi ko dikhte bhi nahi.',1.8),
 N2('c1','इसलिए, हाथ कब धोने हैं, यह याद रखिए। काम शुरू करने से पहले। Toilet के बाद। Raw meat, egg, या कचरा छूने के बाद। और खाँसने या छींकने के बाद।','Isliye, haath kab dhone hain, yeh yaad rakhiye. Kaam shuru karne se pehle. Toilet ke baad. Raw meat, egg, ya kachra chhoone ke baad. Aur khaansne ya chheenkne ke baad.',1.3),
 N2('c2','और कैसे? Soap, और पानी। कम से कम, बीस seconds. उँगलियों के बीच, और नाख़ूनों के नीचे भी। फिर, साफ़ paper से सुखाइए।','Aur kaise? Soap, aur paani. Kam se kam, 20 seconds. Ungliyon ke beech, aur naakhoonon ke neeche bhi. Phir, saaf paper se sukhaiye.',1.0),
 N3('d1','पर germs, सिर्फ़ हाथ से नहीं फैलते। Raw food, और ready-to-eat food, हमेशा अलग रखिए। Fridge में, raw meat, सबसे नीचे।','Par germs, sirf haath se nahi phailte. Raw food, aur ready-to-eat food, hamesha alag rakhiye. Fridge mein, raw meat, sabse neeche.',1.2),
 N3('d2','और pests के signs देखिए। Droppings. कटे हुए packets. दीवार में holes. दिखें, तो उसी time, supervisor को बताइए।','Aur pests ke signs dekhiye. Droppings. Kate hue packets. Deewar mein holes. Dikhen, toh usi time, supervisor ko bataiye.',1.0),
 N4('e1','अगली सुबह, किरण काम पर आई। उसका चेहरा, बहुत थका हुआ था।','Agli subah, Kiran kaam par aayi. Uska chehra, bahut thaka hua tha.',1.4),
 W2('w2','किरण, आप ठीक हैं?','Kiran, aap theek hain?',.8),
 I1('i1','रात से, पेट ख़राब है, Sir. पर छुट्टी लेती, तो section कौन देखता?','Raat se, pet kharaab hai, Sir. Par chhutti leti, toh section kaun dekhta?',1.0),
 N4('e2','किरण की नीयत, बहुत अच्छी थी। पर बीमारी में, food को touch करने से, सैकड़ों लोग बीमार हो सकते हैं।','Kiran ki neeyat, bahut achhi thi. Par beemaari mein, food ko touch karne se, saikdon log beemaar ho sakte hain.',1.2),
 W2('w3','बताने के लिए, thank you. आज आप, food के पास नहीं रहेंगी। पहले, doctor को दिखाइए।','Batane ke liye, thank you. Aaj aap, food ke paas nahi rahengi. Pehle, doctor ko dikhaiye.',1.0),
 N4('e3','बीमार हों, तो छुपाइए मत। Supervisor को बताइए। और जब तक ठीक न हों, food को touch मत कीजिए। हाथ पर cut हो, तो उसे, waterproof plaster से cover कीजिए।','Beemaar hon, toh chhupaiye mat. Supervisor ko bataiye. Aur jab tak theek na hon, food ko touch mat kijiye. Haath par cut ho, toh use, waterproof plaster se cover kijiye.',1.1),
 N5('g1','आज, किसी senior के साथ, hand-wash test कीजिए। हाथ पर थोड़ा सा colour लगाइए, और बीस seconds धोइए।','Aaj, kisi senior ke saath, hand-wash test kijiye. Haath par thoda sa colour lagaiye, aur 20 seconds dhoiye.',1.8),
 N5('g2','फिर देखिए, colour कहाँ बचा है। क्योंकि germs भी, वहीं बचते हैं।','Phir dekhiye, colour kahan bacha hai. Kyonki germs bhi, wahin bachte hain.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","vikram":"qDuRKMlYmrm8trt5QyBn","kiran":"ALCIIw5qAlLDox8iBl0U"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[serious] ','b1':'[calm] ','b2':'[serious] ','c1':'[confident] ','c2':'[confident] ','d1':'[confident] ','d2':'[confident] ','e1':'[calm] ','e2':'[calm] ','e3':'[confident] ','g1':'[confident] ','g2':'[warmly] ','w1':'[serious] ','w2':'[warmly] ','w3':'[warmly] ','i1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
K4=lambda l,v,k: [VK((far(l),v)),KR((far(l),k))]
P=lambda l,n: st(n,far(l))
SHOTS=[
 # one green hand
 shot({'at':'a1'},'gre4',(1,1.04),'50% 42%',[VK((far('a1'),'calm'))]),
 shot(A('a1','थोड़ा',-.30),'gre4',(1.22,1.36),'86% 24%',[VK((far('a1'),'calm'))]),
 shot(A('a2',pad=-.55),'pnt4',(1,1.05),'50% 60%'),
 shot(A('a2','हाथ',-.20),'gre4',(1.04,1.08),'56% 38%',[VK((far('a2'),'calm'))]),
 shot(A('a3',pad=-.55),'card4',(1,1.05),'50% 55%',[st('cn_1',far('a3'),A('a3','छब्बीस',-.10)),st('cn_2',A('a3','छब्बीस',-.10))]),
 shot(A('b1',pad=-.50),'pnt4',(1,1.05),'50% 66%',[st('p1',A('b1','Door',.05),A('b1','Trolley',.05)),st('p2',A('b1','Trolley',.05),A('b1','Billing',.05)),st('p3',A('b1','Billing',.05))]),
 shot(A('b1','सेब',-.20),'pnt4',(1.16,1.22),'74% 74%',[st('p3',far('b1'),A('b1','सेब',.05)),st('p4',A('b1','सेब',.05),A('b1','Bread',.05)),st('p5',A('b1','Bread',.05))]),
 shot(A('b2',pad=-.50),'pnt4',(1.15,1.40),'93% 74%',[st('p5',far('b2'),A('b2','juice',.0)),st('p6',A('b2','juice',.0))]),
 shot(A('w1',pad=-.75),'gre4',(1.04,1.08),'54% 40%',[VK((far('w1'),'warm'))]),
 shot(A('w1','Germs',-.20),'gre4',(1.14,1.20),'62% 34%',[VK((far('w1'),'calm'))]),
 # when, and how
 shot(A('c1',pad=-.60),'was4',(1,1.04),'50% 45%',[VK((far('c1'),'calm'))],fade=True),
 shot(A('c1','काम',-.25),'card4',(1,1.04),'50% 38%',[st('wh0',far('c1'),A('c1','काम',-.05)),st('wh1',A('c1','काम',-.05),A('c1','Toilet',-.05)),st('wh2',A('c1','Toilet',-.05))]),
 shot(A('c1','Raw',-.25),'card4',(1.04,1.08),'50% 75%',[st('wh2',far('c1'),A('c1','Raw',-.05)),st('wh3',A('c1','Raw',-.05),A('c1','खाँसने',-.05)),st('wh4',A('c1','खाँसने',-.05))]),
 shot(A('c2',pad=-.50),'was4',(1.03,1.07),'50% 60%',[VK((far('c2'),'warm'))]),
 shot(A('c2','कम',-.20),'card4',(1.03,1.06),'50% 48%',[st('hw1',far('c2'),A('c2','बीस',-.05)),st('hw2',A('c2','बीस',-.05))]),
 shot(A('c2','उँगलियों',-.20),'was4',(1.24,1.36),'50% 88%',[VK((far('c2'),'warm'))]),
 shot(A('c2','फिर',-.20),'card4',(1.03,1.06),'50% 85%',[st('hw3',far('c2'),A('c2','साफ़',-.05)),st('hw4',A('c2','साफ़',-.05))]),
 shot(A('d1',pad=-.60),'pnt4',(1.06,1.0),'50% 60%',[P('d1','p6')]),
 shot(A('d1','Raw',-.20),'card4',(1,1.05),'50% 60%',[st('fr0',far('d1'))]),
 shot(A('d1','Fridge',-.20),'card4',(1.05,1.10),'50% 80%',[st('fr0',far('d1'),A('d1','नीचे',-.45)),st('fr1',A('d1','नीचे',-.45))]),
 shot(A('d2',pad=-.55),'card4',(1,1.05),'50% 52%',[st('pe0',far('d2'),A('d2','Droppings',-.05)),st('pe1',A('d2','Droppings',-.05),A('d2','कटे',-.05)),st('pe2',A('d2','कटे',-.05),A('d2','दीवार',-.05)),st('pe3',A('d2','दीवार',-.05))]),
 shot(A('d2','दिखें',-.20),'kir4',(1.04,1.07),'26% 38%',[VK((far('d2'),'calm'))]),
 # she came all the same
 shot(A('e1',pad=-.75),'kir4',(1,1.03),'62% 42%',[KR((far('e1'),'sad'))],fade=True),
 shot(A('e1','उसका',-.20),'kir4',(1.09,1.14),'74% 36%',[KR((far('e1'),'sad'))]),
 shot(A('w2',pad=-.50),'kir4',(1,1.02),'42% 42%',K4('w2','worry','sad')),
 shot(A('i1',pad=-.45),'kir4',(1.04,1.07),'74% 38%',K4('i1','worry','sad')),
 shot(A('i1','पर',-.20),'kir4',(1,1.03),'54% 42%',K4('i1','worry','worry')),
 shot(A('e2',pad=-.60),'kir4',(1.05,1.08),'74% 38%',[KR((far('e2'),'worry'))]),
 shot(A('e2','पर',-.20),'pnt4',(1,1.06),'50% 64%',[P('e2','p6')]),
 shot(A('w3',pad=-.55),'kir4',(1.02,1.05),'34% 40%',K4('w3','warm','worry')),
 shot(A('w3','पहले',-.20),'kir4',(1,1.03),'50% 42%',K4('w3','warm','calm')),
 shot(A('e3',pad=-.60),'kir4',(1.05,1.08),'74% 38%',[KR((far('e3'),'calm'))]),
 shot(A('e3','Supervisor',-.25),'card4',(1,1.05),'50% 40%',[st('il0',far('e3'),A('e3','Supervisor',-.05)),st('il1',A('e3','Supervisor',-.05),A('e3','food',-.05)),st('il2',A('e3','food',-.05))]),
 shot(A('e3','हाथ',-.20),'card4',(1.05,1.09),'50% 88%',[st('il2',far('e3'),A('e3','waterproof',-.10)),st('il3',A('e3','waterproof',-.10))]),
 # yours
 shot(A('g1',pad=-.75),'kir4',(1,1.03),'50% 42%',K4('g1','warm','calm'),fade=True),
 shot(A('g1','थोड़ा',-.45),'gre4',(1.16,1.24),'84% 26%',[VK((far('g1'),'warm'))]),
 shot(A('g1','बीस',-.30),'was4',(1.10,1.22),'50% 86%',[VK((far('g1'),'warm'))]),
 shot(A('g2',pad=-.60),'gre4',(1.26,1.36),'86% 24%',[VK((far('g2'),'calm'))]),
 shot(A('g2','क्योंकि',-.20),'pnt4',(1,1.05),'50% 62%',[P('g2','p6')]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card4','cn_1')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Clean Hands, Clean Store","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Vikram":"Taksh","Kiran":"Alisha","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
