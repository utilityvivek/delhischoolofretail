#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 2: Five Steps for Any Complaint
# python3 lessons/customers2.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'five-steps'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
T1,T2=V('ritu','Ritu','ritu'),V('ritu','Ritu','ritu2');S1,S2=V('sneha','Sneha','sneha'),V('sneha','Sneha','sneha2');H1=V('harpreet','Harpreet','harpreet')
lines=[
 N1('a1','तीन दिन तक, स्नेहा का phone, उनके सामने रखा रहा। खाने के time भी। Office की meeting में भी।','3 din tak, Sneha ka phone, unke saamne rakha raha. Khaane ke time bhi. Office ki meeting mein bhi.',.9),
 N1('a2','क्योंकि एक store ने कहा था। हम, आपको call करेंगे।','Kyonki ek store ne kaha tha. Hum, aapko call karenge.',.9),
 N1('b1','Monday को, स्नेहा का नया laptop, charge नहीं हो रहा था। रितु ने, पूरी बात सुनी। Sorry भी कहा। और फिर, एक छोटी सी line बोली।','Monday ko, Sneha ka naya laptop, charge nahi ho raha tha. Ritu ne, poori baat suni. Sorry bhi kaha. Aur phir, ek chhoti si line boli.',1.4),
 T1('t1','Don\'t worry, Ma\'am. हम आपको call करेंगे।','Don\'t worry, Ma\'am. Hum aapko call karenge.',.8),
 N1('b2','रितु ने सोचा, call, निखिल करेगा। निखिल ने सोचा, call, रितु करेगी। और तीन दिन तक, दोनों ने, यही सोचा।','Ritu ne socha, call, Nikhil karega. Nikhil ne socha, call, Ritu karegi. Aur 3 din tak, dono ne, yahi socha.',1.1),
 S1('s1','Laptop ख़राब होना, छोटी बात थी। किसी का call न आना, बड़ी बात थी।','Laptop kharaab hona, chhoti baat thi. Kisi ka call na aana, badi baat thi.',1.4),
 H1('h1','रितु, आपने कहा, हम call करेंगे। हम में से, कौन?','Ritu, aapne kaha, hum call karenge. Hum mein se, kaun?',1.2),
 N2('c1','सारी problem, इसी एक word में थी। हम। जब सब responsible होते हैं, तो कोई responsible नहीं होता।','Saari problem, isi ek word mein thi. Hum. Jab sab responsible hote hain, toh koi responsible nahi hota.',1.3),
 N3('d1','इसलिए, हर complaint में, पाँच steps याद रखिए। Step one. पहले, ख़ुद को calm कीजिए। एक गहरी साँस। Customer आपसे नहीं, problem से नाराज़ है।','Isliye, har complaint mein, 5 steps yaad rakhiye. Step one. Pehle, khud ko calm kijiye. Ek gehri saans. Customer aapse nahi, problem se naaraaz hai.',1.2),
 N3('d2','Step two. पूरी बात सुनिए। यह डर मत रखिए, कि यह बहुत लंबा चलेगा। Doctors पर एक study हुई। जब doctor बीच में नहीं बोले, तो सौ में से अठहत्तर patients ने, दो minute के अंदर, अपनी बात पूरी कर ली।','Step two. Poori baat suniye. Yeh dar mat rakhiye, ki yeh bahut lamba chalega. Doctors par ek study hui. Jab doctor beech mein nahi bole, toh 100 mein se 78 patients ne, 2 minute ke andar, apni baat poori kar li.',.9),
 N3('d3','Step three. परेशानी के लिए, sorry कहिए। गलती किसकी है, यह बाद में देखेंगे।','Step three. Pareshani ke liye, sorry kahiye. Galti kiski hai, yeh baad mein dekhenge.',.9),
 N3('d4','Step four. Problem solve कीजिए। या बताइए, कौन करेगा, और कब तक। नाम के साथ। और time के साथ।','Step four. Problem solve kijiye. Ya bataiye, kaun karega, aur kab tak. Naam ke saath. Aur time ke saath.',.9),
 T2('t2','स्नेहा जी, मैं, रितु, कल शाम पाँच बजे तक, ख़ुद आपको call करूँगी।','Sneha ji, main, Ritu, kal shaam 5 baje tak, khud aapko call karoongi.',.8),
 N3('d5','और step five. बाद में पूछिए, कि सब ठीक है या नहीं।','Aur step five. Baad mein poochiye, ki sab theek hai ya nahi.',.9),
 N4('e1','अगले दिन, शाम के पाँच बजे। Laptop का part, अभी तक नहीं आया था। रितु के पास, बताने के लिए, कोई अच्छी news नहीं थी।','Agle din, shaam ke 5 baje. Laptop ka part, abhi tak nahi aaya tha. Ritu ke paas, bataane ke liye, koi achhi news nahi thi.',1.6),
 N4('e2','आप होते, तो call करते?','Aap hote, toh call karte?',1.0),
 T2('t3','स्नेहा जी, part अभी नहीं आया। कल दोपहर, बारह बजे तक आएगा। मैं, सवा बारह बजे, आपको फिर call करूँगी।','Sneha ji, part abhi nahi aaya. Kal dopahar, 12 baje tak aayega. Main, 12:15 baje, aapko phir call karoongi.',1.2),
 S2('s2','Thank you, रितु. अब मैं, phone देखना बंद कर सकती हूँ।','Thank you, Ritu. Ab main, phone dekhna band kar sakti hoon.',1.1),
 N4('e3','उस call से, laptop ठीक नहीं हुआ था। पर भरोसा, ठीक हो गया था।','Us call se, laptop theek nahi hua tha. Par bharosa, theek ho gaya tha.',1.2),
 N5('g1','आज, अपने colleague के साथ, role play कीजिए। एक customer, और एक staff. पाँचों steps, पूरे कीजिए। और step four में, अपना नाम और time, ज़रूर बोलिए।','Aaj, apne colleague ke saath, role play kijiye. Ek customer, aur ek staff. Paanchon steps, poore kijiye. Aur step four mein, apna naam aur time, zaroor boliye.',1.8),
 N5('g2','हम call करेंगे। यह, सिर्फ़ एक line है। मैं, पाँच बजे तक call करूँगी। यह, एक promise है।','Hum call karenge. Yeh, sirf ek line hai. Main, 5 baje tak call karoongi. Yeh, ek promise hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","sneha":"xccfcojYYGnqTTxwZEDU","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','t1':'[warmly] ','b2':'[calm] ','s1':'[serious] ','h1':'[calm] ','c1':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','t2':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[calm] ','t3':'[calm] ','s2':'[warmly] ','e3':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
RS,RN,HR=two(SN,RT),two(RT,NK),two(HA,RT); WA=lambda l,m: [SN((far(l),m))]
SHOTS=[
 # three days
 shot({'at':'a1'},'wai2',(1,1.04),'50% 46%',WA('a1','calm')),
 shot(A('a1','उनके',-.25),'pho2',(1,1.06),'52% 46%',[PH_('w2_0',far('a1'))]),
 shot(A('a1','खाने',-.25),'wai2',(1.07,1.11),'44% 42%',WA('a1','worry')),
 shot(A('a1','Office',-.20),'pho2',(1.05,1.10),'52% 40%',[PH_('w2_1',far('a1'))]),
 shot(A('a2',pad=-.55),'wai2',(1.05,1.08),'44% 42%',WA('a2','worry')),
 shot(A('a2','हम',-.25),'wai2',(1.12,1.17),'43% 38%',WA('a2','sad')),
 # one small line
 shot(A('b1',pad=-.85),'rs2',(1,1.04),'50% 58%',RS('b1','worry','calm'),fade=True),
 shot(A('b1','रितु',-.25),'rs2',(1.03,1.06),'74% 42%',RS('b1','worry','warm')),
 shot(A('b1','और',-.20),'rs2',(1,1.03),'50% 44%',RS('b1','calm','warm')),
 shot(A('t1',pad=-.50),'rs2',(1.07,1.10),'75% 40%',RS('t1','calm','warm')),
 shot(A('b2',pad=-.65),'rn2',(1.08,1.12),'26% 40%',RN('b2','calm','calm')),
 shot(A('b2','निखिल',-.25,n=2),'rn2',(1.08,1.12),'74% 40%',RN('b2','calm','calm')),
 shot(A('b2','और',-.20),'rn2',(1,1.03),'50% 44%',RN('b2','smile','smile')),
 shot(A('b2','दोनों',-.30),'pho2',(1.02,1.09),'52% 44%',[PH_('w2_2',far('b2'))]),
 shot(A('s1',pad=-.75),'rs2',(1.04,1.07),'26% 42%',RS('s1','stern','worry'),fade=True),
 shot(A('s1','किसी',-.25),'rs2',(1.12,1.16),'25% 39%',RS('s1','sad','sad')),
 shot(A('h1',pad=-.60),'hr3',(1.02,1.05),'28% 42%',HR('h1','calm','worry')),
 shot(A('h1','हम',-.20,n=2),'hr3',(1,1.03),'50% 44%',HR('h1','calm','sad')),
 shot(A('c1',pad=-.70),'hr3',(1.09,1.12),'74% 40%',HR('c1','calm','worry')),
 shot(A('c1','हम',-.30),'card2',(1,1.05),'50% 52%',[st('j2h0',far('c1'),A('c1','कोई',-.10)),st('j2h1',A('c1','कोई',-.10))]),
 # five steps
 shot(A('d1',pad=-.65),'hr3',(1,1.03),'50% 44%',HR('d1','warm','calm')),
 shot(A('d1','Step',-.25),'card2',(1,1.05),'50% 30%',SQ('j2s','d1',A('d1','calm',-.30))),
 shot(A('d1','Customer',-.25),'rs2',(1.03,1.06),'34% 42%',RS('d1','stern','calm')),
 shot(A('d2',pad=-.50),'card2',(1.03,1.06),'50% 40%',SQ('j2s','d2',A('d2','पूरी',-.10),k0=1)),
 shot(A('d2','यह',-.20),'rs2',(1.05,1.08),'72% 42%',RS('d2','worry','worry')),
 shot(A('d2','Doctors',-.30),'card2',(1,1.05),'50% 48%',[st('j2d0',far('d2'),A('d2','अठहत्तर',.10)),st('j2d1',A('d2','अठहत्तर',.10))]),
 shot(A('d2','दो',-.25),'card2',(1.06,1.10),'50% 80%',[st('j2d1',far('d2'))]),
 shot(A('d3',pad=-.50),'card2',(1.03,1.06),'50% 52%',SQ('j2s','d3',A('d3','sorry',-.10),k0=2)),
 shot(A('d3','गलती',-.25),'rs2',(1,1.03),'50% 44%',RS('d3','calm','warm')),
 shot(A('d4',pad=-.50),'card2',(1.03,1.06),'50% 68%',SQ('j2s','d4',A('d4','कौन',-.10),k0=3)),
 shot(A('d4','नाम',-.25),'card2',(1,1.05),'50% 50%',SQ('j2n','d4',A('d4','नाम',-.05),A('d4','time',-.10))),
 shot(A('t2',pad=-.50),'rs2',(1.06,1.09),'75% 40%',RS('t2','calm','calm')),
 shot(A('t2','कल',-.20),'rs2',(1,1.03),'50% 44%',RS('t2','calm','warm'),[chip(A('t2','शाम',.0),'Kal, 5 baje tak')]),
 shot(A('d5',pad=-.50),'card2',(1.03,1.06),'50% 84%',SQ('j2s','d5',A('d5','सब',-.10),k0=4)),
 # five o'clock
 shot(A('e1',pad=-.90),'rn2',(1.10,1.14),'26% 40%',RN('e1','calm','calm'),[chip(A('e1','शाम',-.10),'Shaam ke 5 baje')],fade=True),
 shot(A('e1','Laptop',-.25),'card2',(1,1.05),'50% 40%',SQ('j2u','e1',A('e1','नहीं',-.15))),
 shot(A('e1','रितु',-.25),'rn2',(1.14,1.18),'26% 38%',RN('e1','worry','calm')),
 shot(A('e2',pad=-.55),'rn2',(1.20,1.24),'26% 37%',RN('e2','worry','calm')),
 shot(A('t3',pad=-.80),'pho2',(1,1.06),'52% 42%',[PH_('w2_3',far('t3'))]),
 shot(A('t3','part',-.25),'cal2',(1,1.03),'50% 42%',[RT((far('t3'),'worry'))]),
 shot(A('t3','कल',-.25),'sne2',(1,1.03),'50% 42%',WA('t3','calm')),
 shot(A('t3','मैं',-.25),'cal2',(1.05,1.08),'50% 40%',[RT((far('t3'),'calm'))]),
 shot(A('s2',pad=-.55),'sne2',(1.04,1.07),'50% 40%',WA('s2','smile')),
 shot(A('e3',pad=-.60),'rs2',(1,1.05),'50% 62%',RS('e3','calm','calm'),fade=True),
 shot(A('e3','पर',-.20),'cal2',(1.08,1.11),'50% 40%',[RT((far('e3'),'smile'))]),
 # yours
 shot(A('g1',pad=-.80),'hr3',(1,1.03),'50% 44%',HR('g1','warm','calm'),fade=True),
 shot(A('g1','पाँचों',-.25),'card2',(1,1.05),'50% 52%',SQ('j2s','g1',k0=5)),
 shot(A('g1','अपना',-.25),'card2',(1.02,1.07),'50% 50%',SQ('j2n','g1',A('g1','time',-.10),k0=1)),
 shot(A('g2',pad=-.55),'card2',(1,1.05),'50% 50%',SQ('j2p','g2',A('g2','यह',-.05),A('g2','promise',-.45))),
 shot(A('g2','promise',.35),'rs2',(1,1.03),'50% 48%',RS('g2','smile','smile',st('ok',far('g2')))),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card2','j2s0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Five Steps for Any Complaint","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Ritu":"Shivani","Sneha":"Kanika","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
