#!/usr/bin/env python3
# Grocery, lesson 6: Expired and Damaged: Off the Shelf
# python3 lessons/groc6.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'off-the-shelf'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2=V('neha','Neha','neha'),V('neha','Neha','neha2');R1=V('rohit','Rohit','rohit');K1=V('nikhil','Nikhil','nikhil')
lines=[
 N1('a1','Biscuit का यह packet, चार बार shelf से हटाया गया। और चारों बार, यह, ख़ुद वापस आ गया।','Biscuit ka yeh packet, 4 baar shelf se hataya gaya. Aur chaaron baar, yeh, khud waapas aa gaya.',.9),
 N1('b1','Monday को, नेहा ने देखा, कि यह expire हो चुका है। उसने इसे, stock room में रख दिया।','Monday ko, Neha ne dekha, ki yeh expire ho chuka hai. Usne ise, stock room mein rakh diya.',1.2),
 N1('b2','अगले दिन, packet फिर shelf पर था। इस बार, प्रिया ने हटाया। और packet, फिर वापस। दो हफ़्ते तक, यही चलता रहा।','Agle din, packet phir shelf par tha. Is baar, Priya ne hataya. Aur packet, phir waapas. 2 hafte tak, yahi chalta raha.',.9),
 E1('n1','इसे, वापस कौन रख रहा है?','Ise, waapas kaun rakh raha hai?',1.0),
 N1('b3','CCTV में, जवाब मिला। और जवाब, एक नहीं था।','CCTV mein, jawaab mila. Aur jawaab, ek nahi tha.',1.1),
 N2('c1','एक दिन रोहित। एक दिन रितु। एक दिन सिमरन। और एक दिन, निखिल। हर किसी ने, stock room में, एक अकेला packet देखा। और उसे, उसकी सही जगह पर रख दिया।','Ek din Rohit. Ek din Ritu. Ek din Simran. Aur ek din, Nikhil. Har kisi ne, stock room mein, ek akela packet dekha. Aur use, uski sahi jagah par rakh diya.',1.3),
 K1('k1','मुझे लगा, मैं help कर रहा हूँ।','Mujhe laga, main help kar raha hoon.',1.0),
 N2('c2','सब, help ही कर रहे थे। पर packet पर, किसी ने नहीं लिखा था, कि इसे, बेचना नहीं है।','Sab, help hi kar rahe the. Par packet par, kisi ne nahi likha tha, ki ise, bechna nahi hai.',1.5),
 N3('d1','इसलिए, हमेशा चार steps पूरे कीजिए। Step one. हटाइए। Expired, या damaged product, तुरंत shelf से हटाइए।','Isliye, hamesha 4 steps poore kijiye. Step one. Hataiye. Expired, ya damaged product, turant shelf se hataiye.',1.3),
 N3('d2','Step two. अलग रखिए। एक fixed जगह पर। जहाँ, बेचने वाला stock, कभी नहीं रखा जाता।','Step two. Alag rakhiye. Ek fixed jagah par. Jahan, bechne waala stock, kabhi nahi rakha jaata.',.9),
 N3('d3','Step three. Mark कीजिए। बड़े अक्षरों में लिखिए। Not for sale.','Step three. Mark kijiye. Bade aksharon mein likhiye. Not for sale.',.9),
 N3('d4','Step four. Record कीजिए। Product, quantity, date, और reason.','Step four. Record kijiye. Product, quantity, date, aur reason.',.9),
 N3('d5','फूला हुआ packet, टूटी हुई seal, या leak करता हुआ डिब्बा। यह भी, damaged products हैं।','Phoola hua packet, tooti hui seal, ya leak karta hua dibba. Yeh bhi, damaged products hain.',1.0),
 N4('e1','तभी रोहित को, एक idea आया।','Tabhi Rohit ko, ek idea aaya.',1.4),
 R1('r1','सिर्फ़ कुछ ही दिन तो ज़्यादा हुए हैं। नई date का sticker लगा दें?','Sirf kuch hi din toh zyada hue hain. Nayi date ka sticker laga dein?',.8),
 E2('n2','नहीं, रोहित। Date बदलना, customer के साथ धोखा है। और law के ख़िलाफ़ भी।','Nahi, Rohit. Date badalna, customer ke saath dhokha hai. Aur law ke khilaaf bhi.',1.6),
 N4('e2','Date, या label, कभी मत बदलिए। चाहे, एक ही दिन की बात हो। चाहे, कोई भी कहे।','Date, ya label, kabhi mat badaliye. Chahe, ek hi din ki baat ho. Chahe, koi bhi kahe.',1.1),
 N4('e3','पाँचवीं बार, वो packet, red box में रखा गया। उस पर लिखा था, not for sale. और इस बार, वो वापस नहीं आया।','Paanchvi baar, woh packet, red box mein rakha gaya. Us par likha tha, not for sale. Aur is baar, woh waapas nahi aaya.',1.4),
 N5('g1','आज, एक section check कीजिए। Expired और damaged products हटाइए। और record पूरा भरिए।','Aaj, ek section check kijiye. Expired aur damaged products hataiye. Aur record poora bhariye.',1.7),
 N5('g2','याद रखिए। Shelf से हटाना, सिर्फ़ आधा काम है। बाक़ी आधा काम, उसे वापस आने से रोकना है।','Yaad rakhiye. Shelf se hataana, sirf aadha kaam hai. Baaki aadha kaam, use waapas aane se rokna hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","rohit":"e7ZLhtmSbbkWc2nP51X6","nikhil":"sd5bV3QomAJtiGe812sZ"}
TAG={'a1':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','c1':'[calm] ','c2':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[serious] ','e3':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','n1':'[calm] ','n2':'[serious] ','r1':'[calm] ','k1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
W2=lambda l,n,r: [NE((far(l),n)),RO((far(l),r))]
GP=lambda on,off=None: st('gap',on,off)
SHOTS=[
 # four times
 shot({'at':'a1'},'bis6',(1,1.05),'50% 56%',[GP(A('a1','हटाया',-.05))]),
 shot(A('a1','और',-.20),'bis6',(1.12,1.22),'50% 56%',[GP(far('a1'),A('a1','वापस',-.05))]),
 shot(A('b1',pad=-.75),'two6',(1.02,1.06),'28% 40%',[NE((far('b1'),'worry'))],fade=True),
 shot(A('b1','उसने',-.20),'bis6',(1.06,1.10),'50% 56%',[GP(A('b1','stock',-.10))]),
 shot(A('b2',pad=-.45),'bis6',(1.10,1.15),'50% 56%',[GP(A('b2','हटाया',-.10))]),
 shot(A('b2','और',-.20),'bis6',(1.0,1.08),'50% 56%',[GP(far('b2'),A('b2','फिर',-.10,n=2))]),
 shot(A('b2','दो',-.20),'two6',(1.05,1.08),'26% 38%',[NE((far('b2'),'worry'))]),
 shot(A('n1',pad=-.45),'two6',(1.08,1.11),'26% 38%',[NE((far('n1'),'worry'))]),
 # who?
 shot(A('b3',pad=-.60),'card6',(1,1.04),'50% 48%',[st('cc_0',far('b3'))]),
 shot(A('c1',pad=-.55),'card6',(1.02,1.05),'50% 48%',[st('cc_0',far('c1'),A('c1','रोहित',-.05)),st('cc_1',A('c1','रोहित',-.05),A('c1','रितु',-.05)),st('cc_2',A('c1','रितु',-.05))]),
 shot(A('c1','सिमरन',-.25),'card6',(1.06,1.10),'50% 70%',[st('cc_2',far('c1'),A('c1','सिमरन',-.05)),st('cc_3',A('c1','सिमरन',-.05),A('c1','निखिल',-.05)),st('cc_4',A('c1','निखिल',-.05))]),
 shot(A('c1','हर',-.20),'nig6',(1,1.05),'50% 42%',[NK((far('c1'),'smile'))]),
 shot(A('c1','उसकी',-.45),'bis6',(1.08,1.14),'50% 56%',[GP(far('c1'),A('c1','रख',-.10))]),
 shot(A('k1',pad=-.60),'nig6',(1.06,1.10),'52% 38%',[NK((far('k1'),'sad'))]),
 shot(A('c2',pad=-.65),'two6',(1,1.03),'50% 42%',W2('c2','calm','calm')),
 shot(A('c2','पर',-.20),'nig6',(1.22,1.32),'54% 94%',[NK((far('c2'),'calm'))]),
 # four steps
 shot(A('d1',pad=-.65),'two6',(1.03,1.05),'28% 40%',[NE((far('d1'),'calm'))]),
 shot(A('d1','Step',-.25),'card6',(1,1.05),'50% 32%',[st('ro_0',far('d1'),A('d1','हटाइए',-.05)),st('ro_1',A('d1','हटाइए',-.05))]),
 shot(A('d2',pad=-.50),'card6',(1.02,1.05),'50% 48%',[st('ro_1',far('d2'),A('d2','अलग',-.05)),st('ro_2',A('d2','अलग',-.05))]),
 shot(A('d2','जहाँ',-.20),'red6',(1,1.06),'50% 50%'),
 shot(A('d3',pad=-.50),'card6',(1.03,1.06),'50% 66%',[st('ro_2',far('d3'),A('d3','Mark',-.05)),st('ro_3',A('d3','Mark',-.05))]),
 shot(A('d3','Not',-.35),'red6',(1.20,1.30),'48% 72%'),
 shot(A('d4',pad=-.50),'card6',(1.04,1.07),'50% 88%',[st('ro_3',far('d4'),A('d4','Record',-.05)),st('ro_4',A('d4','Record',-.05))]),
 shot(A('d4','Product',-.25),'card6',(1,1.05),'50% 48%',[st('rc0',far('d4'),A('d4','Product',-.05)),st('rc1',A('d4','Product',-.05),A('d4','quantity',-.05)),st('rc2',A('d4','quantity',-.05),A('d4','date',-.05)),st('rc3',A('d4','date',-.05),A('d4','reason',-.05)),st('rc4',A('d4','reason',-.05))]),
 shot(A('d5',pad=-.50),'card6',(1,1.05),'50% 52%',[st('dd0',far('d5'),A('d5','फूला',-.05)),st('dd1',A('d5','फूला',-.05),A('d5','टूटी',-.05)),st('dd2',A('d5','टूटी',-.05),A('d5','leak',-.05)),st('dd3',A('d5','leak',-.05))]),
 shot(A('d5','यह',-.20),'red6',(1.02,1.08),'50% 45%'),
 # a bad idea
 shot(A('e1',pad=-.75),'two6',(1.04,1.07),'74% 38%',[RO((far('e1'),'smile'))],fade=True),
 shot(A('r1',pad=-.45),'two6',(1,1.04),'54% 42%',W2('r1','calm','smile')),
 shot(A('n2',pad=-.65),'two6',(1.05,1.08),'26% 38%',W2('n2','stern','sad')),
 shot(A('n2','और',-.20),'two6',(1,1.03),'50% 42%',W2('n2','stern','sad')),
 shot(A('e2',pad=-.55),'card6',(1,1.05),'50% 48%',[st('nd_0',far('e2'),A('e2','कभी',-.10)),st('nd_1',A('e2','कभी',-.10))]),
 shot(A('e2','चाहे',-.20),'two6',(1.02,1.05),'50% 40%',W2('e2','stern','worry')),
 shot(A('e3',pad=-.65),'red6',(1,1.08),'50% 48%',[st('in',A('e3','red',-.10))],fade=True),
 shot(A('e3','उस',-.20),'red6',(1.18,1.24),'48% 72%',[st('in',far('e3'))]),
 shot(A('e3','और',-.20),'bis6',(1.04,1.12),'50% 56%',[GP(far('e3'))]),
 # yours
 shot(A('g1',pad=-.80),'two6',(1,1.04),'50% 42%',W2('g1','warm','smile'),fade=True),
 shot(A('g1','और',-.20,n=2),'card6',(1,1.05),'50% 48%',[st('rc0',far('g1'),A('g1','record',-.05)),st('rc2',A('g1','record',-.05),A('g1','पूरा',-.05)),st('rc4',A('g1','पूरा',-.05))]),
 shot(A('g2',pad=-.55),'bis6',(1.10,1.16),'50% 56%',[GP(far('g2'))]),
 shot(A('g2','बाक़ी',-.20),'red6',(1,1.08),'50% 50%',[st('in',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card6','cc_0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Expired and Damaged: Off the Shelf","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Nikhil":"Dishant","Rohit":"Niraj","Neha":"Pooja","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
