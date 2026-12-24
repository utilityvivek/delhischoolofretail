#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 1: What Do They Really Want?
# python3 lessons/customers1.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'real-want'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
R1,R2=V('kiran','Kiran','kiran'),V('kiran','Kiran','kiran2');E1=V('neha','Neha','neha');S1,S2=V('sharma','Sharma ji','sharma'),V('sharma','Sharma ji','sharma2');K1=V('kavita','Kavita','kavita');M1=V('meera','Meera','meera')
lines=[
 S1('s0','मुझे, manager से बात करनी है।','Mujhe, manager se baat karni hai.',.5),
 K1('k0','मुझे, manager से बात करनी है।','Mujhe, manager se baat karni hai.',.35),
 M1('m0','मुझे, manager से बात करनी है।','Mujhe, manager se baat karni hai.',.35),
 N1('a1','किरण ने, एक ही दिन में, यह line तीन बार सुनी। और तीनों बार, इसका मतलब, अलग था।','Kiran ne, ek hi din mein, yeh line 3 baar suni. Aur teeno baar, iska matlab, alag tha.',.9),
 N1('b1','सुबह, शर्मा जी की kettle ख़राब थी। किरण ने, supervisor का approval लेकर, एक minute में, नई kettle सामने रख दी। पर शर्मा जी ने, उसे देखा भी नहीं।','Subah, Sharma ji ki kettle kharaab thi. Kiran ne, supervisor ka approval lekar, ek minute mein, nayi kettle saamne rakh di. Par Sharma ji ne, use dekha bhi nahi.',1.2),
 S1('s1','मैंने तीन लोगों को बताया। किसी ने kettle देखी। किसी ने bill देखा। मेरी बात, किसी ने नहीं सुनी।','Maine 3 logon ko bataya. Kisi ne kettle dekhi. Kisi ne bill dekha. Meri baat, kisi ne nahi suni.',.9),
 N1('b2','तो दोपहर को, जब कविता आईं, किरण ने, पाँच minute तक, उनकी बात सुनी। और तीन बार, sorry कहा।','Toh dopahar ko, jab Kavita aayin, Kiran ne, 5 minute tak, unki baat suni. Aur 3 baar, sorry kaha.',1.2),
 K1('k1','Sorry से, यह umbrella ठीक नहीं होगा। कल सुबह, मेरी बेटी, school कैसे जाएगी?','Sorry se, yeh umbrella theek nahi hoga. Kal subah, meri beti, school kaise jaayegi?',.8),
 N1('b3','तो शाम को, किरण ने, मीरा को सुना भी। Sorry भी कहा। और पूरा return process भी समझाया।','Toh shaam ko, Kiran ne, Meera ko suna bhi. Sorry bhi kaha. Aur poora return process bhi samjhaya.',1.1),
 M1('m1','किरण, मेरी cab, बाहर wait कर रही है। मुझे सिर्फ़, duplicate bill चाहिए।','Kiran, meri cab, baahar wait kar rahi hai. Mujhe sirf, duplicate bill chahiye.',.8),
 N2('c1','किरण ने, तीनों बार, सही काम किया था। पर हर बार, गलत customer के लिए।','Kiran ne, teeno baar, sahi kaam kiya tha. Par har baar, galat customer ke liye.',1.5),
 E1('n1','किरण, तीनों के words, एक जैसे थे। ज़रूरत, अलग थी।','Kiran, teeno ke words, ek jaise the. Zaroorat, alag thi.',1.0),
 N3('d1','हर नाराज़ customer, इन तीन में से, एक चीज़ सबसे पहले चाहता है। मेरी बात सुनिए। मेरी problem ठीक कीजिए। या, मेरा time बचाइए।','Har naaraaz customer, in 3 mein se, ek cheez sabse pehle chahta hai. Meri baat suniye. Meri problem theek kijiye. Ya, mera time bachaiye.',1.2),
 N3('d2','यह पता कैसे चलेगा? जो customer, अपनी बात बार-बार repeat करे, उन्हें पहले सुनिए। पूरी बात। बीच में, कुछ मत बोलिए।','Yeh pata kaise chalega? Jo customer, apni baat baar-baar repeat kare, unhe pehle suniye. Poori baat. Beech mein, kuch mat boliye.',.9),
 N3('d3','जो customer, product आपके सामने रखे, और पूछे, अब क्या होगा? उन्हें पहले, solution बताइए।','Jo customer, product aapke saamne rakhe, aur pooche, ab kya hoga? Unhe pehle, solution bataiye.',.9),
 N3('d4','और जो customer, बार-बार घड़ी, phone, या door की तरफ़ देखे, उन्हें पहले, time बताइए। दो minute में हो जाएगा।','Aur jo customer, baar-baar ghadi, phone, ya door ki taraf dekhe, unhe pehle, time bataiye. 2 minute mein ho jaayega.',.9),
 N3('d5','फिर भी समझ न आए, तो एक सवाल पूछिए।','Phir bhi samajh na aaye, toh ek sawaal poochiye.',.9),
 R1('r1','शर्मा जी, सबसे पहले, मैं आपके लिए क्या करूँ?','Sharma ji, sabse pehle, main aapke liye kya karoon?',1.0),
 S2('s2','मेरी बेटी, Canada में है। हर शाम, हम video call पर, साथ में चाय पीते हैं। यह kettle, उसी का gift है। मुझे नई नहीं चाहिए। यही चाहिए।','Meri beti, Canada mein hai. Har shaam, hum video call par, saath mein chai peete hain. Yeh kettle, usi ka gift hai. Mujhe nayi nahi chahiye. Yahi chahiye.',1.2),
 N4('e1','नई kettle, एक minute में मिल सकती थी। इस kettle को repair होने में, दो दिन लगे। और शर्मा जी ने, दोनों दिन, ख़ुशी से wait किया।','Nayi kettle, ek minute mein mil sakti thi. Is kettle ko repair hone mein, 2 din lage. Aur Sharma ji ne, dono din, khushi se wait kiya.',1.6),
 N4('e2','और इस बार, manager का नाम, किसी ने नहीं लिया।','Aur is baar, manager ka naam, kisi ne nahi liya.',.9),
 N5('g1','आज, तीन पुरानी complaints याद कीजिए। हर एक के सामने, दो बातें लिखिए। Customer ने क्या कहा। और customer को, सच में क्या चाहिए था।','Aaj, 3 purani complaints yaad kijiye. Har ek ke saamne, 2 baatein likhiye. Customer ne kya kaha. Aur customer ko, sach mein kya chahiye tha.',1.8),
 N5('g2','क्योंकि कभी-कभी, बात kettle की होती ही नहीं।','Kyonki kabhi-kabhi, baat kettle ki hoti hi nahi.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","kiran":"ALCIIw5qAlLDox8iBl0U","neha":"Kst5kC1XP2R4S1YqEtCL","sharma":"PboFIQ6kckfADmG3UQYF","kavita":"EPxOXSi3HI8SSCmHimu3","meera":"eBGZ6ogyEfEpTLS0qE9E"}
TAG={'s0':'[serious] ','k0':'[serious] ','m0':'[serious] ','a1':'[calm] ','b1':'[calm] ','s1':'[serious] ','b2':'[calm] ','k1':'[serious] ','b3':'[calm] ','m1':'[serious] ','c1':'[serious] ','n1':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[calm] ','r1':'[warmly] ','s2':'[warmly] ','e1':'[warmly] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
KS,KK,KM,NR=two(SJ,KR),two(KV,KR),two(MM,KR),two(NE,KR); up=lambda n,l: st(n,far(l))
SHOTS=[
 # one sentence, three people
 shot({'at':'s0'},'ks1',(1.12,1.16),'24% 40%',KS('s0','stern','worry')),
 shot(A('k0',pad=-.28),'kk1',(1.12,1.16),'24% 40%',KK('k0','stern','worry')),
 shot(A('m0',pad=-.28),'km1',(1.12,1.16),'24% 40%',KM('m0','stern','worry')),
 shot(A('a1',pad=-.45),'km1',(1.04,1.08),'76% 40%',KM('a1','calm','worry')),
 shot(A('a1','और',-.20),'ne1',(1.08,1.13),'76% 40%',NR('a1','calm','worry')),
 # a new kettle
 shot(A('b1',pad=-.85),'ks1',(1,1.03),'50% 46%',KS('b1','worry','calm'),fade=True),
 shot(A('b1','किरण',-.25),'ks1',(1.04,1.07),'74% 42%',KS('b1','worry','calm')),
 shot(A('b1','एक',-.30),'ks1',(1.05,1.12),'50% 82%',KS('b1','worry','smile',st('nw',A('b1','नई',-.05)))),
 shot(A('b1','पर',-.20),'ks1',(1.05,1.08),'26% 40%',KS('b1','sad','worry',up('nw','b1'))),
 shot(A('s1',pad=-.55),'ks1',(1.08,1.11),'25% 40%',KS('s1','stern','worry',up('nw','s1'))),
 shot(A('s1','किसी',-.20),'ks1',(1,1.03),'50% 44%',KS('s1','sad','worry',up('nw','s1'))),
 shot(A('s1','मेरी',-.25),'ks1',(1.29,1.35),'24% 37%',KS('s1','sad','sad',up('nw','s1'))),
 # three times sorry
 shot(A('b2',pad=-.75),'kk1',(1,1.03),'50% 44%',KK('b2','worry','calm'),fade=True),
 shot(A('b2','और',-.20),'kk1',(1.06,1.10),'76% 40%',KK('b2','stern','sad')),
 shot(A('k1',pad=-.50),'kk1',(1.25,1.30),'24% 38%',KK('k1','stern','sad')),
 shot(A('k1','कल',-.25),'kk1',(1.02,1.07),'42% 62%',KK('k1','worry','worry')),
 # the whole process
 shot(A('b3',pad=-.70),'km1',(1,1.03),'50% 44%',KM('b3','worry','smile'),fade=True),
 shot(A('b3','और',-.20),'km1',(1.06,1.10),'76% 40%',KM('b3','worry','smile')),
 shot(A('m1',pad=-.50),'km1',(1.25,1.30),'24% 38%',KM('m1','stern','worry')),
 shot(A('m1','मुझे',-.20),'km1',(1,1.03),'50% 44%',KM('m1','stern','sad')),
 # the right thing for the wrong person
 shot(A('c1',pad=-.80),'card1',(1,1.04),'50% 50%',SQ('j1w','c1',A('c1','तीनों',-.10),A('c1','सही',-.10),A('c1','किया',-.10))),
 shot(A('c1','पर',-.15),'card1',(1.02,1.07),'50% 50%',SQ('j1x','c1',A('c1','हर',-.05),A('c1','गलत',-.05),A('c1','customer',.10))),
 shot(A('n1',pad=-.55),'ne1',(1.02,1.05),'28% 42%',NR('n1','calm','worry')),
 shot(A('n1','ज़रूरत',-.20),'ne1',(1,1.03),'50% 44%',NR('n1','warm','calm')),
 # three needs
 shot(A('d1',pad=-.65),'ne1',(1.08,1.12),'76% 40%',NR('d1','warm','calm')),
 shot(A('d1','एक',-.30),'card1',(1,1.05),'50% 48%',SQ('j1n','d1',A('d1','मेरी',-.05),A('d1','problem',-.25),A('d1','time',-.25))),
 shot(A('d2',pad=-.55),'ks1',(1,1.03),'50% 44%',KS('d2','stern','calm')),
 shot(A('d2','अपनी',-.20),'ks1',(1.08,1.12),'25% 40%',KS('d2','sad','calm')),
 shot(A('d2','उन्हें',-.20),'card1',(1.02,1.06),'50% 34%',SQ('j1s','d2',A('d2','सुनिए',-.15))),
 shot(A('d2','बीच',-.20),'ks1',(1.02,1.05),'70% 42%',KS('d2','calm','calm')),
 shot(A('d3',pad=-.50),'kk1',(1.02,1.08),'38% 66%',KK('d3','worry','calm')),
 shot(A('d3','अब',-.20),'kk1',(1,1.03),'50% 46%',KK('d3','worry','calm',st('nu',A('d3','उन्हें',.05)))),
 shot(A('d3','solution',-.35),'card1',(1.02,1.06),'50% 56%',SQ('j1s','d3',A('d3','solution',-.05),k0=1)),
 shot(A('d4',pad=-.45),'km1',(1.06,1.10),'25% 40%',KM('d4','worry','calm')),
 shot(A('d4','उन्हें',-.20),'card1',(1.02,1.06),'50% 74%',SQ('j1s','d4',A('d4','time',-.05),k0=2)),
 shot(A('d4','दो',-.20),'km1',(1,1.04),'50% 48%',KM('d4','smile','smile',st('bl',A('d4','दो',.25)))),
 shot(A('d5',pad=-.50),'card1',(1,1.04),'50% 50%',SQ('j1q','d5')),
 # one question
 shot(A('r1',pad=-.55),'ks1',(1.04,1.07),'74% 42%',KS('r1','calm','calm')),
 shot(A('s2',pad=-.65),'ks1',(1.26,1.31),'24% 37%',KS('s2','calm','calm')),
 shot(A('s2','हर',-.25),'tea1',(1,1.05),'50% 46%',[SJ((far('s2'),'smile'))]),
 shot(A('s2','यह',-.25),'tea1',(1.10,1.16),'58% 74%',[SJ((far('s2'),'warm'))]),
 shot(A('s2','मुझे',-.25),'ks1',(1.08,1.11),'25% 40%',KS('s2','warm','warm')),
 shot(A('s2','यही',-.20),'ks1',(1,1.05),'46% 62%',KS('s2','smile','smile')),
 shot(A('e1',pad=-.85),'card1',(1,1.04),'50% 50%',SQ('j1k','e1',A('e1','एक',-.05),A('e1','दो',-.05)),fade=True),
 shot(A('e1','और',-.20),'ks1',(1,1.04),'50% 45%',KS('e1','smile','smile')),
 shot(A('e2',pad=-.45),'kk1',(1,1.04),'50% 44%',KK('e2','smile','smile',up('nu','e2'))),
 shot(A('e2','manager',-.20),'km1',(1.02,1.05),'50% 44%',KM('e2','smile','smile',up('bl','e2'))),
 # yours
 shot(A('g1',pad=-.85),'ne1',(1,1.03),'50% 44%',NR('g1','warm','smile'),fade=True),
 shot(A('g1','हर',-.20),'card1',(1,1.05),'50% 50%',SQ('j1g','g1',A('g1','Customer',-.05),A('g1','सच',-.05))),
 shot(A('g2',pad=-.55),'tea1',(1.02,1.08),'50% 46%',[SJ((far('g2'),'smile'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card1','j1n0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"What Do They Really Want?","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Kiran":"Alisha","Neha":"Pooja","Sharma ji":"Sanjay","Kavita":"Kavita","Meera":"Gauri","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
