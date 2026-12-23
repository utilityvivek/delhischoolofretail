#!/usr/bin/env python3
# Respect at Work, lesson 2: What the Law Counts as Harassment
# python3 lessons/resp2.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'law-counts'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1=V('nikhil','Nikhil','nikhil');W1,W2=V('vikram','Vikram','vikram'),V('vikram','Vikram','vikram2');Q1=V('sneha','Sneha','sneha')
lines=[
 N1('a1','Table पर, आठ cards थे। और तीन boxes. ठीक। ठीक नहीं। और serious.','Table par, 8 cards the. Aur 3 boxes. Theek. Theek nahi. Aur serious.',.9),
 N1('a2','सात cards, सही box में गए। और आठवाँ card, अगले दिन, ख़ुद store में आ गया।','7 cards, sahi box mein gaye. Aur aathvaan card, agle din, khud store mein aa gaya.',.9),
 W1('v1','हर card पर, एक situation है। पहले सोचिए। फिर, सही box में रखिए।','Har card par, ek situation hai. Pehle sochiye. Phir, sahi box mein rakhiye.',1.2),
 N1('b1','पहला card. काम की तारीफ़ करना। ठीक। दूसरा card. पूछकर help करना। ठीक।','Pehla card. Kaam ki tareef karna. Theek. Doosra card. Poochkar help karna. Theek.',.9),
 N1('b2','तीसरा card. किसी की आवाज़ की, नकल करना। यह, ठीक नहीं।','Teesra card. Kisi ki awaaz ki, nakal karna. Yeh, theek nahi.',.8),
 N2('c0','और फिर, वो cards आए, जिन पर, law बिल्कुल clear है।','Aur phir, woh cards aaye, jin par, law bilkul clear hai.',1.2),
 N2('c1','Unwelcome touch. यानी, ऐसा touch, जो सामने वाले को, नहीं चाहिए। Serious.','Unwelcome touch. Yaani, aisa touch, jo saamne waale ko, nahi chahiye. Serious.',.8),
 N2('c2','Shift, leave या promotion के बदले, sexual favour माँगना। Serious.','Shift, leave ya promotion ke badle, sexual favour maangna. Serious.',.7),
 N2('c3','किसी पर, sexual comment करना। Serious. Phone पर, pornography दिखाना। यह भी, serious.','Kisi par, sexual comment karna. Serious. Phone par, pornography dikhana. Yeh bhi, serious.',.7),
 N3('d1','अब, सिर्फ़ आठवाँ card बचा था। एक staff ने, bill से, customer का number लिया। और रात को, उन्हें personal messages भेजे।','Ab, sirf aathvaan card bacha tha. Ek staff ne, bill se, customer ka number liya. Aur raat ko, unhe personal messages bheje.',1.3),
 K1('k1','यह ग़लत है, Sir. पर customer, हमारी staff तो नहीं हैं। क्या उन पर भी, यह law लगता है?','Yeh galat hai, Sir. Par customer, hamari staff toh nahi hain. Kya un par bhi, yeh law lagta hai?',.9),
 N3('d2','किसी के पास, answer नहीं था। Card, table पर ही रह गया।','Kisi ke paas, answer nahi tha. Card, table par hi reh gaya.',1.0),
 N3('e1','अगली सुबह, स्नेहा store में आईं। उनके पास, shopping list नहीं थी। सिर्फ़, उनका phone था।','Agli subah, Sneha store mein aayin. Unke paas, shopping list nahi thi. Sirf, unka phone tha.',1.4),
 Q1('s1','मैंने अपना number, bill के लिए दिया था। रात के messages के लिए नहीं।','Maine apna number, bill ke liye diya tha. Raat ke messages ke liye nahi.',.9),
 Q1('s2','मैंने, दो बार मना किया। Messages, फिर भी आते रहे।','Maine, 2 baar mana kiya. Messages, phir bhi aate rahe.',.6),
 N3('e2','निखिल ने, वो card देखा। और उसे, serious वाले box में रख दिया।','Nikhil ne, woh card dekha. Aur use, serious waale box mein rakh diya.',2.0),
 N4('f1','यह law, workplace पर, हर woman को protect करता है। Staff हों, trainee हों, या customer. Age, कोई भी हो।','Yeh law, workplace par, har woman ko protect karta hai. Staff hon, trainee hon, ya customer. Age, koi bhi ho.',1.3),
 N4('f2','और कोई भी, unwelcome sexual behaviour, harassment है। बोलकर, लिखकर, या इशारे से।','Aur koi bhi, unwelcome sexual behaviour, harassment hai. Bolkar, likhkar, ya ishaare se.',.8),
 W2('v2','स्नेहा जी, committee से बात करने में, मैं आपकी help करूँगा। और आपका नाम, private रहेगा।','Sneha ji, committee se baat karne mein, main aapki help karunga. Aur aapka naam, private rahega.',1.0),
 N4('f3','Messages किसने भेजे, यह guess करना, team का काम नहीं है। यह, committee की inquiry है।','Messages kisne bheje, yeh guess karna, team ka kaam nahi hai. Yeh, committee ki inquiry hai.',1.0),
 N4('f4','और याद रखिए। यह law, women को protect करता है। पर एक अच्छी company policy, हर colleague को protect करती है।','Aur yaad rakhiye. Yeh law, women ko protect karta hai. Par ek achhi company policy, har colleague ko protect karti hai.',.9),
 N5('g1','अपनी team के साथ, आठ situations लिखिए। और हर situation को, सही box में रखिए। ठीक, ठीक नहीं, या serious.','Apni team ke saath, 8 situations likhiye. Aur har situation ko, sahi box mein rakhiye. Theek, theek nahi, ya serious.',1.6),
 N5('g2','और अगर कोई card, table पर रह जाए, तो यह मत पूछिए, कि वो हमारी staff हैं, या नहीं। यह पूछिए, कि इसमें, उनकी हाँ थी, या नहीं।','Aur agar koi card, table par reh jaaye, toh yeh mat poochiye, ki woh hamari staff hain, ya nahi. Yeh poochiye, ki isme, unki haan thi, ya nahi.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","nikhil":"sd5bV3QomAJtiGe812sZ","vikram":"qDuRKMlYmrm8trt5QyBn","sneha":"xccfcojYYGnqTTxwZEDU"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','c0':'[serious] ','c1':'[serious] ','c2':'[serious] ','c3':'[serious] ','d1':'[calm] ','d2':'[calm] ','e1':'[calm] ','e2':'[calm] ','f1':'[confident] ','f2':'[confident] ','f3':'[serious] ','f4':'[confident] ','g1':'[confident] ','g2':'[warmly] ','v1':'[calm] ','v2':'[warmly] ','k1':'[calm] ','s1':'[serious] ','s2':'[serious] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
VN=lambda l,v='calm',n='calm': [VK((far(l),v)),NK((far(l),n))]
SV=lambda l,s,v: [SN((far(l),s)),VK((far(l),v))]
WM=lambda l,m: [who_(n,(far(l),m)) for n in ('simran','meera','priya','maa')]
def kc(l,i,w,n=None,p=-.05): return [st(f'k{i}a',far(l),A(l,w,p,n=n)),st(f'k{i}b',A(l,w,p,n=n))]
SHOTS=[
 # eight cards
 shot({'at':'a1'},'tab2',(1.06,1.10),'50% 78%'),
 shot(A('a1','और',-.20),'tab2',(1,1.04),'50% 30%'),
 shot(A('a2',pad=-.45),'tab2',(1.02,1.05),'50% 40%',[st('c7',A('a2','सही',-.10))]),
 shot(A('a2','अगले',-.25),'ent2',(1,1.06),'50% 45%'),
 shot(A('v1',pad=-.55),'vik2',(1,1.05),'40% 42%',VN('v1','warm','calm')),
 shot(A('b1',pad=-.45),'card2',(1,1.03),'50% 48%',kc('b1',1,'ठीक')),
 shot(A('b1','दूसरा',-.20),'card2',(1.02,1.05),'50% 48%',[st('k2a',far('b1'),A('b1','ठीक',-.05,n=2)),st('k2b',A('b1','ठीक',-.05,n=2))]),
 shot(A('b2',pad=-.40),'card2',(1,1.04),'50% 48%',kc('b2',3,'ठीक')),
 # where the law is clear
 shot(A('c0',pad=-.55),'tab2',(1.02,1.06),'50% 45%',[st('c3',far('c0'))]),
 shot(A('c1',pad=-.40),'card2',(1,1.04),'50% 48%',kc('c1',4,'Serious')),
 shot(A('c2',pad=-.35),'card2',(1.02,1.06),'50% 48%',kc('c2',5,'Serious')),
 shot(A('c3',pad=-.35),'card2',(1,1.03),'50% 48%',kc('c3',6,'Serious')),
 shot(A('c3','Phone',-.20),'card2',(1.02,1.06),'50% 48%',[st('k7a',far('c3'),A('c3','भी',-.05)),st('k7b',A('c3','भी',-.05))]),
 # card number eight
 shot(A('d1',pad=-.60),'tab2',(1.12,1.18),'96% 82%',[st('c7',far('d1'))]),
 shot(A('d1','एक',-.20),'card2',(1,1.04),'50% 45%',[st('k8a',far('d1'))]),
 shot(A('d1','और',-.20),'pho2',(1,1.05),'45% 42%',[ph((A('d1','personal',-.10),'nm1'),(A('d1','messages',.10),'nm2'))]),
 shot(A('k1',pad=-.45),'vik2',(1.03,1.06),'72% 40%',VN('k1','calm','calm')),
 shot(A('k1','क्या',-.20),'vik2',(1.08,1.12),'82% 36%',VN('k1','calm','worry')),
 shot(A('d2',pad=-.55),'vik2',(1,1.03),'50% 42%',VN('d2','worry','worry')),
 shot(A('d2','Card',-.20),'tab2',(1.14,1.20),'96% 82%',[st('c7',far('d2'))]),
 # it walks in
 shot(A('e1',pad=-.80),'ent2',(1,1.04),'50% 45%',[SN((far('e1'),'sad'))],fade=True),
 shot(A('e1','सिर्फ़',-.20),'ent2',(1.10,1.16),'48% 52%',[SN((far('e1'),'stern'))]),
 shot(A('s1',pad=-.45),'sneh2',(1.03,1.08),'26% 38%',SV('s1','stern','worry')),
 shot(A('s2',pad=-.30),'sneh2',(1.08,1.12),'22% 36%',SV('s2','sad','worry')),
 shot(A('s2','Messages',-.20),'pho2',(1.03,1.09),'45% 42%',[ph((far('s2'),'nm2'),(A('s2','फिर',.0),'nm3'))]),
 shot(A('e2',pad=-1.10),'vik2',(1.10,1.15),'90% 36%',VN('e2','worry','worry')),
 shot(A('e2','और',-.25),'tab2',(1.03,1.08),'72% 40%',[st('c7',far('e2'),A('e2','serious',-.05)),st('c8',A('e2','serious',-.05))]),
 # everybody at the workplace
 shot(A('f1',pad=-.65),'wom2',(1,1.03),'50% 42%',WM('f1','calm')),
 shot(A('f1','Staff',-.20),'wom2',(1.05,1.10),'50% 36%',WM('f1','smile')),
 shot(A('f2',pad=-.45),'card2',(1,1.05),'50% 50%',[st('kf4',far('f2'),A('f2','unwelcome',-.05)),st('kf5',A('f2','unwelcome',-.05))]),
 shot(A('v2',pad=-.50),'sneh2',(1.02,1.06),'74% 40%',SV('v2','calm','warm')),
 shot(A('f3',pad=-.55),'vik2',(1,1.05),'50% 42%',VN('f3','calm','calm'),[chip(A('f3','committee',.0),'Committee ki inquiry')]),
 shot(A('f4',pad=-.50),'wom2',(1.02,1.05),'50% 42%',WM('f4','calm')),
 shot(A('f4','पर',-.20),'team',(1,1.04),'50% 42%',[who_(n,(far('f4'),'smile')) for n in ('rohit','nikhilstaff','priya','ritu')]),
 # yours
 shot(A('g1',pad=-.75),'vik2',(1,1.04),'50% 42%',VN('g1','warm','calm'),fade=True),
 shot(A('g1','और',-.20),'card2',(1,1.05),'50% 48%',[st('bs0',far('g1'),A('g1','ठीक',-.05)),st('bs1',A('g1','ठीक',-.05),A('g1','नहीं',-.25)),st('bs2',A('g1','नहीं',-.25),A('g1','serious',-.05)),st('bs3',A('g1','serious',-.05))]),
 shot(A('g2',pad=-.50),'tab2',(1.10,1.18),'96% 82%',[st('c7',far('g2'))]),
 shot(A('g2','यह',-.20,n=2),'sneh2',(1,1.05),'40% 42%',SV('g2','calm','calm')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card2','k1a')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"What the Law Counts as Harassment","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Vikram":"Taksh","Nikhil":"Dishant","Sneha":"Kanika","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
