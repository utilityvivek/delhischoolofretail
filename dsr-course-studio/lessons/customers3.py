#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 3: Words That Help, Words That Hurt
# python3 lessons/customers3.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'words-help'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1,K2,K3=V('nikhil','Nikhil','nikhil'),V('nikhil','Nikhil','nikhil2'),V('nikhil','Nikhil','nikhil3');V1=V('vikram','Vikram','vikram');C1,C2=V('kavita','Kavita','kavita'),V('kavita','Kavita','kavita2')
lines=[
 N1('a1','यह, एक phone call की recording है। ध्यान से सुनिए।','Yeh, ek phone call ki recording hai. Dhyaan se suniye.',.9),
 C1('c0','मेरा नया fridge, दो दिन से बंद है। उसमें, मेरी माँ की दवा रखी है।','Mera naya fridge, 2 din se band hai. Usme, meri Maa ki dawa rakhi hai.',.8,radio=True),
 K1('k0','Madam, शांत हो जाइए। यह company की policy है। तीन दिन लगेंगे।','Madam, shaant ho jaaiye. Yeh company ki policy hai. 3 din lagenge.',.5,radio=True),
 N1('a2','विक्रम सर ने, यह recording, team को सुनाई। और निखिल ने, तुरंत कहा।','Vikram sir ne, yeh recording, team ko sunayi. Aur Nikhil ne, turant kaha.',1.0),
 K1('k1','Sir, इस colleague को, training की ज़रूरत है।','Sir, is colleague ko, training ki zaroorat hai.',.6),
 N1('a3','पूरा room, चुप हो गया। क्योंकि recording में, वो आवाज़, निखिल की अपनी थी।','Poora room, chup ho gaya. Kyonki recording mein, woh aawaaz, Nikhil ki apni thi.',1.0),
 K1('k2','पर Sir, मैंने तो, ऊँची आवाज़ में बात भी नहीं की।','Par Sir, maine toh, oonchi aawaaz mein baat bhi nahi ki.',1.3),
 V1('v1','सही है। आपकी आवाज़ polite थी। आपके words नहीं थे।','Sahi hai. Aapki aawaaz polite thi. Aapke words nahi the.',1.0),
 N2('c1','निखिल ने कहा था, शांत हो जाइए। कविता ने सुना, आपकी problem, इतनी बड़ी नहीं है।','Nikhil ne kaha tha, shaant ho jaaiye. Kavita ne suna, aapki problem, itni badi nahi hai.',1.4),
 N2('c2','निखिल ने कहा था, यह policy है। कविता ने सुना, मैं आपकी help नहीं करूँगा।','Nikhil ne kaha tha, yeh policy hai. Kavita ne suna, main aapki help nahi karoonga.',.9),
 N3('d1','इसलिए, इन पाँच lines को, आज ही बदल दीजिए। शांत हो जाइए, की जगह, कहिए।','Isliye, in 5 lines ko, aaj hi badal dijiye. Shaant ho jaaiye, ki jagah, kahiye.',1.2),
 K2('k3','मैं समझ सकता हूँ, यह सच में परेशानी की बात है।','Main samajh sakta hoon, yeh sach mein pareshani ki baat hai.',.5),
 N3('d2','यह policy है, की जगह।','Yeh policy hai, ki jagah.',.7),
 K2('k4','मैं आपके लिए, यह कर सकता हूँ।','Main aapke liye, yeh kar sakta hoon.',.4),
 N3('d3','यह आपकी गलती है, की जगह।','Yeh aapki galti hai, ki jagah.',.7),
 K2('k5','चलिए, साथ में देखते हैं, कि क्या हुआ।','Chaliye, saath mein dekhte hain, ki kya hua.',.4),
 N3('d4','यह मेरा काम नहीं है, की जगह।','Yeh mera kaam nahi hai, ki jagah.',.7),
 K2('k6','मैं आपको, सही person से connect करता हूँ।','Main aapko, sahi person se connect karta hoon.',.4),
 N3('d5','और, मुझे नहीं पता, की जगह।','Aur, mujhe nahi pata, ki jagah.',.7),
 K2('k7','एक minute दीजिए, मैं अभी पता करता हूँ।','Ek minute dijiye, main abhi pata karta hoon.',.4),
 N4('f1','और एक छोटा सा word, जो पैसों से भी strong है। एक online company के, नाराज़ customers पर, study हुई। जिन्हें पैसे offer हुए, उनमें से इक्कीस percent ने, अपना बुरा review वापस लिया। जिन्हें sorry कहा गया, और वजह बताई गई, उनमें से पैंतालीस percent ने।','Aur ek chhota sa word, jo paison se bhi strong hai. Ek online company ke, naaraaz customers par, study hui. Jinhe paise offer hue, unme se 21 percent ne, apna bura review wapas liya. Jinhe sorry kaha gaya, aur wajah batayi gayi, unme se 45 percent ne.',1.2),
 N4('e1','उसी शाम, निखिल ने, कविता को, ख़ुद call किया।','Usi shaam, Nikhil ne, Kavita ko, khud call kiya.',1.2),
 K3('k8','कविता जी, कल मैंने आपसे, ठीक से बात नहीं की। I am sorry. आपकी माँ की दवा, अभी कहाँ है?','Kavita ji, kal maine aapse, theek se baat nahi ki. I am sorry. Aapki Maa ki dawa, abhi kahan hai?',.8),
 C2('c3','Neighbour के fridge में, safe है। पर thank you. दवा के बारे में, आपने पहली बार पूछा।','Neighbour ke fridge mein, safe hai. Par thank you. Dawa ke baare mein, aapne pehli baar poocha.',1.1),
 N4('e2','Fridge, उतने ही दिन में ठीक हुआ। बदला था, तो सिर्फ़, बात करने का तरीका।','Fridge, utne hi din mein theek hua. Badla tha, toh sirf, baat karne ka tareeka.',1.4),
 N5('g1','आज, ऐसी पाँच lines लिखिए, जो customer को hurt करती हैं। और हर line के सामने, एक नई line, जो help करती है।','Aaj, aisi 5 lines likhiye, jo customer ko hurt karti hain. Aur har line ke saamne, ek nayi line, jo help karti hai.',1.8),
 N5('g2','फिर उन्हें, ज़ोर से पढ़िए। और सोचिए, कि इस recording में, customer आप हैं।','Phir unhe, zor se padhiye. Aur sochiye, ki is recording mein, customer aap hain.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","nikhil":"sd5bV3QomAJtiGe812sZ","vikram":"qDuRKMlYmrm8trt5QyBn","kavita":"EPxOXSi3HI8SSCmHimu3"}
TAG={'a1':'[calm] ','c0':'[serious] ','k0':'[calm] ','a2':'[calm] ','k1':'[confident] ','a3':'[serious] ','k2':'[calm] ','v1':'[calm] ','c1':'[serious] ','c2':'[serious] ','d1':'[confident] ','k3':'[warmly] ','d2':'[confident] ','k4':'[warmly] ','d3':'[confident] ','k5':'[warmly] ','d4':'[confident] ','k6':'[warmly] ','d5':'[confident] ','k7':'[warmly] ','f1':'[confident] ','e1':'[calm] ','k8':'[serious] ','c3':'[warmly] ','e2':'[calm] ','g1':'[confident] ','g2':'[warmly] '}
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
TM=lambda l,v,n,r='calm': [VK((far(l),v)),RT((far(l),r)),NK((far(l),n))]; NI=lambda l,m: [NK((far(l),m))]; KA=lambda l,m: [KV((far(l),m))]
SHOTS=[
 # listen
 LP({'at':'a1'},(1,1.05),'50% 46%',('r3_0',far('a1'))),
 LP(A('c0',pad=-.45),(1.02,1.07),'50% 46%',('r3_1',far('c0'))),
 shot(A('c0','उसमें',-.25),'med3',(1,1.06),'50% 62%',[]),
 LP(A('k0',pad=-.35),(1.02,1.07),'50% 50%',('r3_2',far('k0'))),
 LP(A('k0','तीन',-.25),(1.20,1.26),'46% 62%',('r3_2',far('k0'))),
 shot(A('a2',pad=-.55),'tm3',(1,1.03),'50% 44%',TM('a2','calm','calm')),
 shot(A('a2','और',-.20),'tm3',(1.10,1.14),'60% 40%',TM('a2','calm','calm')),
 shot(A('k1',pad=-.35),'tm3',(1.16,1.19),'60% 38%',TM('k1','calm','calm')),
 shot(A('a3',pad=-.60),'tm3',(1,1.03),'50% 44%',TM('a3','calm','worry','worry')),
 LP(A('a3','क्योंकि',-.25),(1.02,1.08),'50% 46%',('r3_2',far('a3'),A('a3','निखिल',-.15)),('r3_3',A('a3','निखिल',-.15))),
 shot(A('k2',pad=-.75),'tm3',(1.36,1.42),'60% 34%',TM('k2','calm','worry')),
 shot(A('v1',pad=-.50),'tm3',(1.06,1.09),'20% 42%',TM('v1','calm','worry')),
 LP(A('v1','words',-.45),(1.20,1.27),'46% 60%',('r3_3',far('v1'),A('v1','words',-.05)),('r3_4',A('v1','words',-.05))),
 # what she heard
 shot(A('c1',pad=-.75),'card3',(1,1.04),'50% 40%',SQ('j3a','c1')),
 shot(A('c1','कविता',-.25),'kav3',(1.02,1.06),'52% 42%',KA('c1','sad')),
 shot(A('c1','आपकी',-.25),'card3',(1.03,1.07),'50% 62%',[st('j3a1',far('c1'))]),
 shot(A('c2',pad=-.45),'card3',(1,1.04),'50% 40%',SQ('j3b','c2')),
 shot(A('c2','कविता',-.25),'kav3',(1.09,1.13),'52% 40%',KA('c2','sad')),
 shot(A('c2','मैं',-.25),'card3',(1.03,1.07),'50% 62%',[st('j3b1',far('c2'))]),
 # five better lines
 shot(A('d1',pad=-.65),'tm3',(1,1.04),'36% 44%',TM('d1','warm','calm')),
 shot(A('d1','शांत',-.30),'card3',(1,1.04),'50% 28%',[st('j3o1',far('d1'))]),
 shot(A('k3',pad=-.40),'nik3',(1.02,1.05),'50% 42%',NI('k3','warm')),
 shot(A('d2',pad=-.35),'card3',(1.01,1.05),'50% 38%',[st('j3c1',far('d2'),A('d2','policy',-.20)),st('j3o2',A('d2','policy',-.20))]),
 shot(A('k4',pad=-.30),'nik3',(1.07,1.09),'50% 40%',NI('k4','warm')),
 shot(A('d3',pad=-.35),'card3',(1.01,1.05),'50% 50%',[st('j3c2',far('d3'),A('d3','गलती',-.25)),st('j3o3',A('d3','गलती',-.25))]),
 shot(A('k5',pad=-.30),'nik3',(1.03,1.06),'50% 42%',NI('k5','calm')),
 shot(A('d4',pad=-.35),'card3',(1.01,1.05),'50% 64%',[st('j3c3',far('d4'),A('d4','काम',-.25)),st('j3o4',A('d4','काम',-.25))]),
 shot(A('k6',pad=-.30),'nik3',(1.08,1.10),'50% 40%',NI('k6','warm')),
 shot(A('d5',pad=-.35),'card3',(1.01,1.05),'50% 78%',[st('j3c4',far('d5'),A('d5','नहीं',-.25)),st('j3o5',A('d5','नहीं',-.25))]),
 shot(A('k7',pad=-.30),'nik3',(1.03,1.06),'50% 42%',NI('k7','smile')),
 # a small strong word
 shot(A('f1',pad=-.60),'card3',(1,1.04),'50% 52%',[st('j3c5',far('f1'))]),
 shot(A('f1','online',-.35),'card3',(1,1.05),'50% 36%',SQ('j3f','f1',A('f1','इक्कीस',-.05))),
 shot(A('f1','sorry',-.45),'kav3',(1.03,1.07),'52% 42%',KA('f1','calm')),
 shot(A('f1','वजह',-.05),'card3',(1.02,1.09),'50% 66%',SQ('j3f','f1',A('f1','पैंतालीस',-.05),k0=1)),
 # where is the medicine?
 shot(A('e1',pad=-.75),'nik3',(1,1.03),'50% 44%',NI('e1','calm'),fade=True),
 shot(A('k8',pad=-.50),'nik3',(1.06,1.09),'50% 41%',NI('k8','sad')),
 shot(A('k8','आपकी',-.25),'nik3',(1.22,1.28),'50% 36%',NI('k8','worry')),
 shot(A('c3',pad=-.50),'kav3',(1,1.03),'50% 44%',KA('c3','calm')),
 shot(A('c3','दवा',-.25),'kav3',(1.24,1.30),'53% 37%',KA('c3','smile')),
 shot(A('e2',pad=-.80),'med3',(1,1.06),'50% 60%',[st('on',A('e2','ठीक',-.20))],fade=True),
 shot(A('e2','बदला',-.25),'nik3',(1.03,1.07),'50% 42%',NI('e2','smile')),
 # yours
 shot(A('g1',pad=-.85),'card3',(1,1.04),'50% 40%',SQ('j3g','g1',A('g1','hurt',-.15)),fade=True),
 shot(A('g1','और',-.20),'nik3',(1.03,1.06),'50% 42%',NI('g1','warm')),
 shot(A('g1','एक',-.25),'card3',(1.03,1.08),'50% 66%',SQ('j3g','g1',A('g1','help',-.15),k0=1)),
 shot(A('g2',pad=-.55),'tm3',(1,1.03),'50% 44%',TM('g2','smile','smile','smile')),
 LP(A('g2','सोचिए',-.25),(1,1.05),'50% 46%',('r3_1',far('g2'))),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card3','j3c0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Words That Help, Words That Hurt","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Nikhil":"Dishant","Vikram":"Taksh","Kavita":"Kavita","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
