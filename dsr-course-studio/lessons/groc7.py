#!/usr/bin/env python3
# Grocery, lesson 7: Fill Fast at Peak
# python3 lessons/groc7.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'fill-fast'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1=V('neha','Neha','neha');K1=V('nikhil','Nikhil','nikhil');Q1,Q2=V('sneha','Sneha','sneha'),V('sneha','Sneha','sneha2')
lines=[
 N1('a1','शाम छह बजे, स्नेहा ने, अठारह सौ चालीस रुपये की shopping, trolley में ही छोड़ दी। और store से चली गईं।','Shaam 6 baje, Sneha ne, 1,840 rupaye ki shopping, trolley mein hi chhod di. Aur store se chali gayin.',.9),
 N1('a2','वजह थी, अट्ठाईस रुपये का नमक।','Vajah thi, 28 rupaye ka namak.',.9),
 Q1('q1','नमक ही नहीं है, तो बाक़ी सब लेकर, मैं क्या करूँगी? मैं, दूसरे store से, सब एक साथ ख़रीद लूँगी।','Namak hi nahi hai, toh baaki sab lekar, main kya karungi? Main, doosre store se, sab ek saath khareed loongi.',.9),
 N1('b1','नेहा ने, system check किया। नमक के, दो सौ packets थे।','Neha ne, system check kiya. Namak ke, 200 packets the.',1.4),
 N1('b2','नमक, store में ही था। Stock room में। बस, shelf पर नहीं था।','Namak, store mein hi tha. Stock room mein. Bas, shelf par nahi tha.',1.3),
 E1('n1','Customer को, हमारा stock room नहीं दिखता। उन्हें, सिर्फ़ shelf दिखती है।','Customer ko, hamara stock room nahi dikhta. Unhe, sirf shelf dikhti hai.',1.2),
 N2('c1','हर store में, कुछ products ऐसे होते हैं, जो कभी ख़त्म नहीं होने चाहिए। Milk. Bread. Eggs. आटा। नमक। चीनी। चाय।','Har store mein, kuch products aise hote hain, jo kabhi khatm nahi hone chahiye. Milk. Bread. Eggs. Aata. Namak. Cheeni. Chai.',1.3),
 N2('c2','अपने store के, ऐसे बीस products की list बनाइए। यह, आपकी top twenty है।','Apne store ke, aise 20 products ki list banaiye. Yeh, aapki top 20 hai.',.9),
 N2('c3','Peak time से पहले, इन बीस products का extra stock, shelf के पास, back-up zone में रखिए। Stock room से नहीं, वहीं से fill कीजिए।','Peak time se pehle, in 20 products ka extra stock, shelf ke paas, back-up zone mein rakhiye. Stock room se nahi, wahin se fill kijiye.',.9),
 N3('d1','अगली शाम, निखिल तैयार था। पर जल्दी में, उसने एक बड़ी गलती की।','Agli shaam, Nikhil taiyaar tha. Par jaldi mein, usne ek badi galti ki.',1.4),
 N3('d2','उसने trolley पर, इतने cartons रखे, कि सामने, कुछ दिख ही नहीं रहा था।','Usne trolley par, itne cartons rakhe, ki saamne, kuch dikh hi nahi raha tha.',.8),
 N3('d3','मोड़ पर, एक बच्चा खड़ा था।','Mod par, ek bachcha khada tha.',1.0),
 K1('k1','Sorry! मुझे दिखा ही नहीं।','Sorry! Mujhe dikha hi nahi.',2.0),
 N3('d4','किसी को चोट नहीं लगी। पर उस दिन से, निखिल ने, trolley के चार rules बनाए।','Kisi ko chot nahi lagi. Par us din se, Nikhil ne, trolley ke 4 rules banaye.',1.1),
 N4('e1','एक। Cartons, आपकी आँखों से नीचे रहें। दो। Trolley को, धीरे चलाइए। तीन। हर मोड़ पर रुकिए। और चार। Customer, हमेशा पहले।','Ek. Cartons, aapki aankhon se neeche rahen. Do. Trolley ko, dheere chalaiye. Teen. Har mod par rukiye. Aur chaar. Customer, hamesha pehle.',1.1),
 N4('e2','और trolley को, कभी रास्ते में मत छोड़िए। काम ख़त्म, तो trolley, वापस अपनी जगह।','Aur trolley ko, kabhi raaste mein mat chhodiye. Kaam khatm, toh trolley, waapas apni jagah.',.9),
 N4('e3','अगले हफ़्ते, शाम छह बजे, स्नेहा फिर आईं। वो सीधे, नमक की shelf पर गईं।','Agle hafte, shaam 6 baje, Sneha phir aayin. Woh seedhe, namak ki shelf par gayin.',1.4),
 Q2('q2','आज तो, सब कुछ है।','Aaj toh, sab kuch hai.',1.6),
 N5('g1','आज शाम, अपने top twenty products को, full रखिए। हर आधे घंटे में, एक round लगाइए।','Aaj shaam, apne top 20 products ko, full rakhiye. Har aadhe ghante mein, ek round lagaiye.',1.7),
 N5('g2','क्योंकि एक ख़ाली shelf, सिर्फ़ एक product नहीं खोती। वो, पूरी trolley खो देती है।','Kyonki ek khaali shelf, sirf ek product nahi khoti. Woh, poori trolley kho deti hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","nikhil":"sd5bV3QomAJtiGe812sZ","sneha":"xccfcojYYGnqTTxwZEDU"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[serious] ','c1':'[confident] ','c2':'[confident] ','c3':'[confident] ','d1':'[calm] ','d2':'[calm] ','d3':'[serious] ','d4':'[calm] ','e1':'[confident] ','e2':'[confident] ','e3':'[calm] ','g1':'[confident] ','g2':'[warmly] ','n1':'[calm] ','k1':'[serious] ','q1':'[calm] ','q2':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
KD=lambda *m,**k: who_('kid',*m,**k)
S2=lambda l,n,k: [NE((far(l),n)),NK((far(l),k))]
FU=lambda l: st('full',far(l))
SHOTS=[
 # a trolley left behind
 shot({'at':'a1'},'sne7',(1,1.05),'46% 42%',[SN((far('a1'),'sad'))],[chip(A('a1','अठारह',.0),'₹1,840',A('a1','trolley',-.35))]),
 shot(A('a1','trolley',-.30),'sne7',(1.10,1.14),'74% 80%',[SN((far('a1'),'sad'))]),
 shot(A('a1','और',-.25),'sne7',(1.12,1.24),'80% 86%'),
 shot(A('a2',pad=-.60),'sal7',(1,1.10),'50% 55%'),
 shot(A('q1',pad=-.55),'sne7',(1.05,1.08),'28% 38%',[SN((far('q1'),'sad'))]),
 shot(A('q1','मैं',-.20,n=2),'sne7',(1,1.04),'44% 42%',[SN((far('q1'),'worry'))]),
 # it was there all the time
 shot(A('b1',pad=-.75),'card7',(1,1.05),'50% 50%',[st('sy_0',far('b1'),A('b1','check',-.05)),st('sy_1',A('b1','check',-.05),A('b1','दो',-.05)),st('sy_2',A('b1','दो',-.05))]),
 shot(A('b2',pad=-.55),'two7',(1,1.04),'50% 42%',S2('b2','worry','worry')),
 shot(A('b2','बस',-.20),'sal7',(1.05,1.12),'50% 55%'),
 shot(A('n1',pad=-.55),'two7',(1.04,1.07),'26% 38%',S2('n1','calm','worry')),
 shot(A('n1','उन्हें',-.20),'two7',(1,1.03),'50% 42%',S2('n1','calm','calm')),
 # twenty products
 shot(A('c1',pad=-.70),'sal7',(1,1.05),'50% 52%',[FU('c1')]),
 shot(A('c1','Milk',-.25),'card7',(1,1.05),'50% 50%',[st('tp0',far('c1'),A('c1','Milk',-.05)),st('tp1',A('c1','Milk',-.05),A('c1','Bread',-.05)),st('tp2',A('c1','Bread',-.05),A('c1','Eggs',-.05)),st('tp3',A('c1','Eggs',-.05),A('c1','आटा',-.05)),st('tp4',A('c1','आटा',-.05),A('c1','नमक',-.05)),st('tp5',A('c1','नमक',-.05),A('c1','चीनी',-.05)),st('tp6',A('c1','चीनी',-.05),A('c1','चाय',-.05)),st('tp7',A('c1','चाय',-.05))]),
 shot(A('c2',pad=-.55),'card7',(1.03,1.07),'50% 50%',[st('tp7',far('c2'),A('c2','बीस',-.05)),st('tp8',A('c2','बीस',-.05))]),
 shot(A('c2','यह',-.20),'card7',(1.10,1.14),'40% 10%',[st('tp8',far('c2'))]),
 shot(A('c3',pad=-.50),'card7',(1,1.04),'50% 48%',[st('bk0',far('c3'),A('c3','extra',-.05)),st('bk1',A('c3','extra',-.05),A('c3','back',-.10)),st('bk2',A('c3','back',-.10))]),
 shot(A('c3','Stock',-.20),'card7',(1.04,1.08),'50% 72%',[st('bk2',far('c3'),A('c3','वहीं',-.05)),st('bk3',A('c3','वहीं',-.05))]),
 # too many cartons
 shot(A('d1',pad=-.75),'low7',(1,1.05),'50% 42%',[NK((far('d1'),'calm'))],fade=True),
 shot(A('d2',pad=-.55),'tro7',(1,1.05),'30% 50%'),
 shot(A('d3',pad=-.50),'tro7',(1.06,1.12),'92% 62%',[KD((far('d3'),'worry'))]),
 shot(A('k1',pad=-.65),'low7',(1.34,1.38),'50% 28%',[NK((far('k1'),'worry'))]),
 shot(A('d4',pad=-.55),'tro7',(1.02,1.05),'80% 50%',[KD((far('d4'),'calm'))]),
 shot(A('d4','पर',-.20),'low7',(1.04,1.08),'50% 38%',[NK((far('d4'),'calm'))]),
 shot(A('e1',pad=-.60),'low7',(1,1.05),'50% 46%',[NK((far('e1'),'calm'))]),
 shot(A('e1','दो',-.25),'card7',(1,1.04),'50% 38%',[st('tr1',far('e1'),A('e1','धीरे',-.10)),st('tr2',A('e1','धीरे',-.10))]),
 shot(A('e1','तीन',-.25),'card7',(1.03,1.07),'50% 78%',[st('tr2',far('e1'),A('e1','मोड़',-.10)),st('tr3',A('e1','मोड़',-.10),A('e1','Customer',-.05)),st('tr4',A('e1','Customer',-.05))]),
 shot(A('e2',pad=-.50),'low7',(1.02,1.08),'50% 80%'),
 shot(A('e2','काम',-.20),'low7',(1,1.04),'50% 42%',[NK((far('e2'),'smile'))]),
 # she came again
 shot(A('e3',pad=-.80),'sne7',(1,1.04),'40% 42%',[SN((far('e3'),'calm'))],fade=True),
 shot(A('e3','वो',-.20),'sal7',(1.04,1.12),'50% 55%',[FU('e3')]),
 shot(A('q2',pad=-.65),'sne7',(1.05,1.08),'28% 38%',[SN((far('q2'),'smile'))]),
 # yours
 shot(A('g1',pad=-.65),'sal7',(1,1.05),'50% 52%',[FU('g1')],fade=True),
 shot(A('g1','हर',-.20),'card7',(1,1.05),'50% 48%',[st('rn0',far('g1'),A('g1','हर',-.05)),st('rn1',A('g1','हर',-.05),A('g1','घंटे',-.05)),st('rn2',A('g1','घंटे',-.05),A('g1','round',-.05)),st('rn3',A('g1','round',-.05),A('g1',E,-.10)),st('rn4',A('g1',E,-.10))]),
 shot(A('g2',pad=-.50),'sal7',(1.02,1.10),'50% 55%'),
 shot(A('g2','पूरी',-.35),'sne7',(1.10,1.24),'80% 86%'),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card7','sy_0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Fill Fast at Peak","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Nikhil":"Dishant","Sneha":"Kanika","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
