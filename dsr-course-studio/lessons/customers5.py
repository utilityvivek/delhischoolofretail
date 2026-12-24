#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 5: Saying No Nicely
# python3 lessons/customers5.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'say-no'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
R1,R2,R3=V('rohit','Rohit','rohit'),V('rohit','Rohit','rohit2'),V('rohit','Rohit','rohit3');H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2');A1=V('arjun','Arjun','arjun');M1,M2=V('meera','Meera','meera'),V('meera','Meera','meera2')
lines=[
 N1('a1','आज, रोहित को, एक word बोलना मना है। नहीं।','Aaj, Rohit ko, ek word bolna mana hai. Nahi.',.9),
 H1('h1','रोहित, customer को मना करना हो, तो कीजिए। पर यह word बोले बिना। शाम तक।','Rohit, customer ko mana karna ho, toh kijiye. Par yeh word bole bina. Shaam tak.',.9),
 N1('a2','रोहित जीत गया, तो team के samose, हरप्रीत सर की तरफ़ से। हार गया, तो रोहित की तरफ़ से।','Rohit jeet gaya, toh team ke samose, Harpreet sir ki taraf se. Haar gaya, toh Rohit ki taraf se.',.9),
 N1('b1','पहला customer, उसका दोस्त था। अर्जुन।','Pehla customer, uska dost tha. Arjun.',1.1),
 A1('j1','रोहित, दोस्त के लिए, थोड़ा extra discount?','Rohit, dost ke liye, thoda extra discount?',.7),
 R1('r1','अर्जुन, जो offer सबके लिए है, वो आपको ज़रूर मिलेगा। दो shirts पर, दस percent. मैं अभी दिखाता हूँ।','Arjun, jo offer sabke liye hai, woh aapko zaroor milega. 2 shirts par, 10 percent. Main abhi dikhata hoon.',.7),
 N1('b2','Extra discount, मना हो गया। और दो shirts, बिक भी गईं।','Extra discount, mana ho gaya. Aur 2 shirts, bik bhi gayin.',.9),
 N2('c1','क्योंकि रोहित ने, पहले वो बताया, जो हो सकता है। यही, step one है।','Kyonki Rohit ne, pehle woh bataya, jo ho sakta hai. Yahi, step one hai.',.9),
 N2('b3','दोपहर को, एक customer, use की हुई shirt का, refund लेने आए।','Dopahar ko, ek customer, use ki hui shirt ka, refund lene aaye.',1.1),
 R1('r2','Sir, इसकी fitting, मैं आज ही ठीक करवा सकता हूँ। Shirt use हो चुकी है, इसलिए refund, policy से बाहर है। Alteration करवा दूँ, या आपको नया size दिखाऊँ?','Sir, iski fitting, main aaj hi theek karwa sakta hoon. Shirt use ho chuki hai, isliye refund, policy se baahar hai. Alteration karwa doon, ya aapko naya size dikhaoon?',.8),
 N2('c2','Step two. वजह, सिर्फ़ एक line में। Step three. दो options दीजिए। अब choice, customer की है।','Step two. Wajah, sirf ek line mein. Step three. 2 options dijiye. Ab choice, customer ki hai.',.9),
 N3('b4','शाम के सात बजे तक, रोहित जीत रहा था। और तब, मीरा आईं। हाथ में, एक saree थी। चालीस दिन पुरानी। Tag, अभी भी लगा हुआ था।','Shaam ke 7 baje tak, Rohit jeet raha tha. Aur tab, Meera aayin. Haath mein, ek saree thi. 40 din purani. Tag, abhi bhi laga hua tha.',1.5),
 M1('m1','यह, मेरी बहन की शादी के लिए थी। अब वो शादी, cancel हो गई है।','Yeh, meri behen ki shaadi ke liye thi. Ab woh shaadi, cancel ho gayi hai.',1.0),
 N3('b5','Store की policy, पंद्रह दिन की थी। और रोहित के पास, ऐसे moment के लिए, कोई line ready नहीं थी।','Store ki policy, 15 din ki thi. Aur Rohit ke paas, aise moment ke liye, koi line ready nahi thi.',1.4),
 R2('r3','मीरा जी, पहले आप बैठिए। Refund का time, निकल चुका है। पर मैं, supervisor से, store credit के लिए बात कर सकता हूँ। या, यह saree, हम आपके लिए, संभालकर रखेंगे। जब तक आप decide करें।','Meera ji, pehle aap baithiye. Refund ka time, nikal chuka hai. Par main, supervisor se, store credit ke liye baat kar sakta hoon. Ya, yeh saree, hum aapke liye, sambhaalkar rakhenge. Jab tak aap decide karein.',1.2),
 M2('m2','संभालकर रख लीजिए। हो सकता है, किसी और ख़ुशी में, मैं इसे लेने आऊँ।','Sambhaalkar rakh lijiye. Ho sakta hai, kisi aur khushi mein, main ise lene aaoon.',1.2),
 N3('d1','और एक बात। जवाब अगर no है, तो false hope मत दीजिए। देखते हैं, कल आइए। यह line, साफ़ मना करने से, ज़्यादा hurt करती है।','Aur ek baat. Jawaab agar no hai, toh false hope mat dijiye. Dekhte hain, kal aaiye. Yeh line, saaf mana karne se, zyada hurt karti hai.',1.3),
 N4('e1','रात के नौ बजे, store बंद हुआ। और रोहित, जीत चुका था।','Raat ke 9 baje, store band hua. Aur Rohit, jeet chuka tha.',1.1),
 H2('h2','रोहित, आज कोई problem हुई?','Rohit, aaj koi problem hui?',.9),
 R3('r4','नहीं, Sir.','Nahi, Sir.',.6),
 N4('e2','Samose, रोहित की तरफ़ से आए।','Samose, Rohit ki taraf se aaye.',1.7),
 N5('g1','आज, आप भी try कीजिए। तीन requests को, मना कीजिए, वो एक word बोले बिना। पहले, जो हो सकता है। फिर, एक line में वजह। फिर, दो options.','Aaj, aap bhi try kijiye. 3 requests ko, mana kijiye, woh ek word bole bina. Pehle, jo ho sakta hai. Phir, ek line mein wajah. Phir, 2 options.',1.7),
 N5('g2','Customer को, आपका मना करना, याद नहीं रहता। यह याद रहता है, कि आपने, उनके लिए रास्ता ढूँढा।','Customer ko, aapka mana karna, yaad nahi rehta. Yeh yaad rehta hai, ki aapne, unke liye raasta dhoondha.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","rohit":"e7ZLhtmSbbkWc2nP51X6","harpreet":"jY0hmAM0C7rB85PzKWFO","arjun":"hC0z6DOwpu8grDLQlXgI","meera":"eBGZ6ogyEfEpTLS0qE9E"}
TAG={'a1':'[calm] ','h1':'[warmly] ','a2':'[calm] ','b1':'[calm] ','j1':'[warmly] ','r1':'[warmly] ','b2':'[calm] ','c1':'[confident] ','b3':'[calm] ','r2':'[warmly] ','c2':'[confident] ','b4':'[serious] ','m1':'[serious] ','b5':'[serious] ','r3':'[calm] ','m2':'[warmly] ','d1':'[serious] ','e1':'[calm] ','h2':'[calm] ','r4':'[confident] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
HO,AO,CC,ME=two(HA,RO),two(AJ,RO),two(C5,RO),two(MM,RO); up=lambda n,l: st(n,far(l))
SHOTS=[
 # one word
 shot({'at':'a1'},'hr5',(1.03,1.07),'74% 42%',HO('a1','smile','calm')),
 shot(A('a1','नहीं',-.35),'card5',(1,1.05),'50% 52%',[st('j5w0',far('a1'),A('a1','नहीं',.55)),st('j5w1',A('a1','नहीं',.55))]),
 shot(A('h1',pad=-.40),'hr5',(1.02,1.05),'28% 42%',HO('h1','warm','calm')),
 shot(A('h1','पर',-.20),'hr5',(1,1.03),'50% 44%',HO('h1','smile','smile')),
 shot(A('a2',pad=-.55),'hr5',(1.02,1.09),'50% 74%',HO('a2','smile','smile',st('sam',A('a2','samose',-.10)))),
 shot(A('a2','हार',-.25),'hr5',(1.05,1.08),'74% 41%',HO('a2','smile','calm',up('sam','a2'))),
 # a friend
 shot(A('b1',pad=-.70),'ar5',(1,1.03),'50% 44%',AO('b1','smile','smile'),fade=True),
 shot(A('j1',pad=-.35),'ar5',(1.05,1.08),'26% 42%',AO('j1','smile','calm')),
 shot(A('r1',pad=-.45),'ar5',(1.04,1.07),'74% 42%',AO('r1','calm','warm')),
 shot(A('r1','दो',-.25),'ar5',(1,1.05),'52% 58%',AO('r1','warm','smile',up('sh','r1')),[chip(A('r1','दस',-.10),'2 shirts par, 10%')]),
 shot(A('b2',pad=-.55),'ar5',(1.03,1.06),'50% 48%',AO('b2','smile','smile',up('sh','b2'))),
 shot(A('c1',pad=-.55),'card5',(1,1.04),'50% 32%',SQ('j5s','c1',A('c1','जो',-.05))),
 # a used shirt
 shot(A('b3',pad=-.70),'cu5',(1,1.05),'50% 56%',CC('b3','worry','calm'),fade=True),
 shot(A('r2',pad=-.50),'cu5',(1.04,1.07),'74% 42%',CC('r2','worry','warm')),
 shot(A('r2','Shirt',-.25),'cu5',(1.10,1.16),'52% 84%',CC('r2','worry','calm')),
 shot(A('r2','Alteration',-.25),'cu5',(1,1.03),'50% 44%',CC('r2','calm','warm')),
 shot(A('c2',pad=-.55),'card5',(1.02,1.07),'50% 56%',SQ('j5s','c2',A('c2','वजह',-.05),A('c2','दो',-.05),k0=1)),
 shot(A('c2','अब',-.25),'cu5',(1.02,1.05),'46% 44%',CC('c2','smile','smile')),
 # a saree
 shot(A('b4',pad=-.75),'card5',(1,1.04),'50% 54%',[st('j5c0',far('b4'))],fade=True),
 shot(A('b4','और',-.20),'me5',(1,1.03),'50% 44%',ME('b4','sad','calm')),
 shot(A('b4','हाथ',-.25),'sar5',(1,1.05),'48% 52%',[]),
 shot(A('b4','Tag',-.25),'sar5',(1.20,1.30),'80% 76%',[]),
 shot(A('m1',pad=-.65),'me5',(1.05,1.08),'26% 42%',ME('m1','sad','calm')),
 shot(A('m1','अब',-.25),'me5',(1.29,1.35),'24% 37%',ME('m1','sad','sad')),
 shot(A('b5',pad=-.65),'card5',(1,1.05),'50% 50%',SQ('j5p','b5',A('b5','पंद्रह',-.10),A('b5','थी',.0))),
 shot(A('b5','और',-.20),'me5',(1.26,1.32),'76% 37%',ME('b5','sad','worry')),
 shot(A('r3',pad=-.60),'me5',(1.05,1.07),'74% 42%',ME('r3','sad','calm')),
 shot(A('r3','Refund',-.25),'me5',(1,1.03),'50% 44%',ME('r3','sad','calm')),
 shot(A('r3','पर',-.20),'me5',(1.10,1.13),'75% 40%',ME('r3','worry','warm')),
 shot(A('r3','यह',-.35),'sar5',(1.02,1.07),'48% 56%',[]),
 shot(A('r3','संभालकर',-.15),'me5',(1.02,1.05),'50% 46%',ME('r3','calm','warm')),
 shot(A('m2',pad=-.60),'me5',(1.05,1.08),'26% 42%',ME('m2','warm','warm')),
 shot(A('m2','किसी',-.25),'sar5',(1,1.06),'48% 44%',[st('rs',A('m2','ख़ुशी',-.15))]),
 shot(A('d1',pad=-.70),'me5',(1.03,1.06),'74% 42%',ME('d1','calm','calm')),
 shot(A('d1','देखते',-.30),'card5',(1,1.05),'50% 52%',[st('j5f0',far('d1'),A('d1','यह',-.05)),st('j5f1',A('d1','यह',-.05))]),
 # he won
 shot(A('e1',pad=-.75),'hr5',(1,1.03),'50% 44%',HO('e1','calm','smile'),[chip(A('e1','नौ',-.10),'Raat ke 9 baje')],fade=True),
 shot(A('e1','और',-.20),'card5',(1,1.05),'50% 54%',[st('j5c0',far('e1'))]),
 shot(A('h2',pad=-.45),'hr5',(1.04,1.07),'27% 42%',HO('h2','calm','smile')),
 shot(A('r4',pad=-.40),'hr5',(1.33,1.36),'76% 37%',HO('r4','calm','smile')),
 shot(A('e2',pad=-1.35),'card5',(1.04,1.08),'50% 54%',[st('j5c1',far('e2'))]),
 shot(A('e2',pad=-.35),'sam5',(1,1.07),'56% 50%',[]),
 # yours
 shot(A('g1',pad=-.90),'hr5',(1,1.03),'50% 44%',HO('g1','smile','smile',up('sam','g1')),fade=True),
 shot(A('g1','तीन',-.25),'card5',(1,1.04),'50% 52%',[st('j5w1',far('g1'))]),
 shot(A('g1','पहले',-.25),'card5',(1,1.06),'50% 50%',SQ('j5s','g1',A('g1','जो',-.05),A('g1','वजह',-.25),A('g1','दो',-.05))),
 shot(A('g2',pad=-.50),'me5',(1,1.03),'50% 44%',ME('g2','calm','calm')),
 shot(A('g2','यह',-.25),'sar5',(1,1.07),'48% 46%',[st('rs',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card5','j5s0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Saying No Nicely","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Rohit":"Niraj","Harpreet":"Jiten","Arjun":"Yash","Meera":"Gauri","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
