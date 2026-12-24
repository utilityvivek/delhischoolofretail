#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 4: Returns: the Law and Your Policy
# python3 lessons/customers4.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'return-law'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
S1,S2,S3=V('simran','Simran','simran'),V('simran','Simran','simran2'),V('simran','Simran','simran3');H1=V('harpreet','Harpreet','harpreet');M1,M2=V('mrssharma','Mrs. Sharma','mrssharma'),V('mrssharma','Mrs. Sharma','mrssharma2')
lines=[
 N1('a1','सिमरन ने, एक customer को, return के लिए मना किया।','Simran ne, ek customer ko, return ke liye mana kiya.',.9),
 N1('a2','और ठीक चार minute बाद, वो उसी customer के पीछे, mall में दौड़ रही थी।','Aur theek 4 minute baad, woh usi customer ke peeche, mall mein daud rahi thi.',.9),
 N1('b1','Return desk पर, यह सिमरन का, पहला दिन था। हरप्रीत सर ने, चार सवाल दिए थे। Bill है? Product कैसा है? Reason क्या है? और date क्या है?','Return desk par, yeh Simran ka, pehla din tha. Harpreet sir ne, 4 sawaal diye the. Bill hai? Product kaisa hai? Reason kya hai? Aur date kya hai?',1.4),
 N1('b2','Case one. Kettle, on नहीं होती। Bill है। तीन दिन पुरानी है। जवाब, yes.','Case one. Kettle, on nahi hoti. Bill hai. 3 din purani hai. Jawaab, yes.',.9),
 N1('b3','Case two. Kurta का colour, पसंद नहीं आया। Tag लगा है। Store की exchange policy, सात दिन की है। आज, पाँचवाँ दिन है। Yes.','Case two. Kurta ka colour, pasand nahi aaya. Tag laga hai. Store ki exchange policy, 7 din ki hai. Aaj, paanchva din hai. Yes.',.7),
 N1('b4','Case three. Shirt, use हो चुकी है। और customer का, सिर्फ़ मन बदला है। No.','Case three. Shirt, use ho chuki hai. Aur customer ka, sirf mann badla hai. No.',.7),
 N1('b5','Case four. आठ हज़ार का speaker, ख़राब है। पर सिमरन, सिर्फ़ दो हज़ार तक, approve कर सकती है। तो जवाब है, ask. यानी, supervisor से पूछिए।','Case four. 8,000 ka speaker, kharaab hai. Par Simran, sirf 2,000 tak, approve kar sakti hai. Toh jawaab hai, ask. Yaani, supervisor se poochiye.',.7),
 N1('b6','और फिर आया, case five. एक room heater. बारह दिन पुराना।','Aur phir aaya, case 5. Ek room heater. 12 din purana.',1.0),
 M1('m1','बेटा, यह heater, थोड़ी देर में बंद हो जाता है। रात को, बहुत ठंड लगती है।','Beta, yeh heater, thodi der mein band ho jaata hai. Raat ko, bahut thand lagti hai.',.9),
 S1('s1','Sorry Ma\'am. Exchange, सिर्फ़ सात दिन तक होता है। और यहाँ, लिखा भी है। No refund.','Sorry Ma\'am. Exchange, sirf 7 din tak hota hai. Aur yahan, likha bhi hai. No refund.',.8),
 N1('b7','वो बिना कुछ कहे, heater लेकर चली गईं।','Woh bina kuch kahe, heater lekar chali gayin.',1.1),
 H1('h1','सिमरन, आपने date पूछी। Reason पूछा?','Simran, aapne date poochi. Reason poocha?',1.2),
 N2('c1','Heater, उन्हें नापसंद नहीं था। Heater, defective था। Bill पर, defective product के लिए, कोई time लिखा ही नहीं था। इसीलिए, सिमरन दौड़ रही थी।','Heater, unhe naapasand nahi tha. Heater, defective tha. Bill par, defective product ke liye, koi time likha hi nahi tha. Isiliye, Simran daud rahi thi.',1.5),
 S2('s2','Ma\'am, please रुकिए। गलती मेरी थी।','Ma\'am, please rukiye. Galti meri thi.',1.0),
 N3('d1','यह difference, हमेशा याद रखिए। Customer का मन बदल जाए, तो store की policy. Product defective हो, तो law.','Yeh difference, hamesha yaad rakhiye. Customer ka mann badal jaaye, toh store ki policy. Product defective ho, toh law.',1.2),
 N3('d2','Consumer Protection Act के हिसाब से, defective product, bill पर लिखे time के अंदर, वापस लेने से, मना नहीं कर सकते। Bill पर time न लिखा हो, तो तीस दिन।','Consumer Protection Act ke hisaab se, defective product, bill par likhe time ke andar, wapas lene se, mana nahi kar sakte. Bill par time na likha ho, toh 30 din.',1.0),
 N3('d3','और वो sign? Government की Consumer Handbook कहती है, कि No refund, या No exchange का sign, ख़ुद एक unfair trade practice है। Law में, उसका कोई weight नहीं।','Aur woh sign? Government ki Consumer Handbook kehti hai, ki No refund, ya No exchange ka sign, khud ek unfair trade practice hai. Law mein, uska koi weight nahi.',1.0),
 N3('d4','Customer, National Consumer Helpline, 1915 पर, call भी कर सकते हैं।','Customer, National Consumer Helpline, 1915 par, call bhi kar sakte hain.',.8),
 N3('d5','तो हर return पर, चार सवाल। और फिर, तीन में से, एक जवाब। Yes. No, पर politely, और दूसरे option के साथ। या ask, जब doubt हो, या amount आपकी limit से ज़्यादा हो।','Toh har return par, 4 sawaal. Aur phir, 3 mein se, ek jawaab. Yes. No, par politely, aur doosre option ke saath. Ya ask, jab doubt ho, ya amount aapki limit se zyada ho.',1.0),
 M2('m2','बेटा, आप इतनी दूर, सिर्फ़ इस heater के लिए, दौड़कर आईं?','Beta, aap itni door, sirf is heater ke liye, daudkar aayin?',1.5),
 S3('s3','Ma\'am, रात को, बहुत ठंड होती है।','Ma\'am, raat ko, bahut thand hoti hai.',1.0),
 N4('e1','Supervisor के approval के बाद, नया heater, उसी शाम, उनके घर पहुँचा।','Supervisor ke approval ke baad, naya heater, usi shaam, unke ghar pahuncha.',1.2),
 N5('g1','आज, छह return cases लिखिए। हर एक के सामने, yes, no, या ask. और अपने supervisor से पूछिए, कि आप ख़ुद, कितने रुपए तक, approve कर सकते हैं।','Aaj, 6 return cases likhiye. Har ek ke saamne, yes, no, ya ask. Aur apne supervisor se poochiye, ki aap khud, kitne rupaye tak, approve kar sakte hain.',1.7),
 N5('g2','Date बताती है, कि product कब बिका था। Reason बताता है, कि customer वापस क्यों आए हैं।','Date bataati hai, ki product kab bika tha. Reason bataata hai, ki customer wapas kyun aaye hain.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","simran":"ZI6I4a3UGgs1DXxqWjBV","harpreet":"jY0hmAM0C7rB85PzKWFO","mrssharma":"wSMP2ehaozb5I36yi8vg"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[confident] ','b3':'[confident] ','b4':'[confident] ','b5':'[confident] ','b6':'[calm] ','m1':'[calm] ','s1':'[calm] ','b7':'[serious] ','h1':'[calm] ','c1':'[serious] ','s2':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','m2':'[warmly] ','s3':'[warmly] ','e1':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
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
MQ,HS,CO=two(MS,SM),two(HA,SM),two(MS,SM); SI=lambda l,m,*x: [*x,SM((far(l),m))]; WR=lambda l,m,*x: [MS((far(l),m)),*x]; RU=lambda l,m='worry': [SM((far(l),m),seqs=[{**G('r',l,None,-3,dur=.1),'loop':1.55}])]
SHOTS=[
 # she runs
 shot({'at':'a1'},'ms4',(1,1.04),'50% 44%',MQ('a1','worry','calm')),
 shot(A('a1','मना',-.35),'ms4',(1.10,1.14),'25% 40%',MQ('a1','sad','calm')),
 shot(A('a2',pad=-.55),'run4',(1,1.05),'50% 46%',RU('a2'),[chip(A('a2','चार',-.05),'4 minute baad')]),
 shot(A('a2','mall',-.30),'run4',(1.22,1.38),'50% 34%',RU('a2')),
 # four questions
 shot(A('b1',pad=-.90),'dsk4',(1,1.03),'50% 44%',SI('b1','smile'),fade=True),
 shot(A('b1','हरप्रीत',-.25),'hs4',(1,1.03),'50% 44%',HS('b1','warm','calm')),
 shot(A('b1','Bill',-.35),'card4',(1,1.05),'50% 48%',SQ('j4q','b1',A('b1','Bill',-.05),A('b1','Product',-.05),A('b1','Reason',-.05),A('b1','date',-.05))),
 shot(A('b2',pad=-.60),'dsk4',(1.02,1.05),'40% 50%',SI('b2','calm',st('c1',far('b2')))),
 shot(A('b2','Bill',-.25),'dsk4',(1.07,1.13),'14% 100%',SI('b2','calm',st('c1',far('b2')))),
 shot(A('b2','जवाब',-.25),'card4',(1.02,1.05),'50% 26%',SQ('j4c','b2',A('b2','yes',-.10))),
 shot(A('b3',pad=-.45),'dsk4',(1.02,1.05),'40% 50%',SI('b3','calm',st('c2',far('b3')))),
 shot(A('b3','Tag',-.25),'dsk4',(1.07,1.13),'14% 100%',SI('b3','calm',st('c2',far('b3')))),
 shot(A('b3','Store',-.25),'dsk4',(1.06,1.09),'68% 42%',SI('b3','smile',st('c2',far('b3')))),
 shot(A('b3','Yes',-.40),'card4',(1.02,1.05),'50% 40%',SQ('j4c','b3',A('b3','Yes',-.10),k0=1)),
 shot(A('b4',pad=-.08),'dsk4',(1.04,1.09),'34% 60%',SI('b4','worry',st('c3',far('b4')))),
 shot(A('b4','No',-.45),'card4',(1.02,1.05),'50% 52%',SQ('j4c','b4',A('b4','No',-.10),k0=2)),
 shot(A('b5',pad=-.08),'dsk4',(1.04,1.08),'34% 60%',SI('b5','calm',st('c4',far('b5')))),
 shot(A('b5','पर',-.20),'dsk4',(1.08,1.12),'69% 42%',SI('b5','worry',st('c4',far('b5'))),[chip(A('b5','दो',-.05),'Limit: 2,000 rupaye')]),
 shot(A('b5','ask',-.35),'card4',(1.02,1.05),'50% 66%',SQ('j4c','b5',A('b5','ask',-.10),k0=3)),
 shot(A('b5','यानी',.12),'hs4',(1.02,1.05),'50% 44%',HS('b5','smile','calm')),
 # case five
 shot(A('b6',pad=-.70),'dsk4',(1,1.04),'44% 48%',SI('b6','calm',st('c5',far('b6')))),
 shot(A('b6','बारह',-.45),'dsk4',(1.07,1.13),'14% 100%',SI('b6','calm',st('c5',far('b6'))),[chip(A('b6','बारह',-.10),'12 din')]),
 shot(A('m1',pad=-.55),'ms4',(1.03,1.06),'30% 42%',MQ('m1','worry','calm')),
 shot(A('m1','रात',-.25),'ms4',(1.29,1.35),'24% 37%',MQ('m1','sad','calm')),
 shot(A('s1',pad=-.55),'ms4',(1.05,1.08),'74% 42%',MQ('s1','worry','calm')),
 shot(A('s1','और',-.20),'dsk4',(1.08,1.14),'96% 100%',SI('s1','calm',st('c5',far('s1')))),
 shot(A('b7',pad=-.60),'cor4',(1.12,1.17),'24% 40%',CO('b7','sad',None)),
 shot(A('h1',pad=-.65),'hs4',(1.03,1.06),'28% 42%',HS('h1','calm','calm')),
 shot(A('h1','Reason',-.35),'hs4',(1.26,1.32),'76% 37%',HS('h1','calm','worry')),
 # it was defective
 shot(A('c1',pad=-.95),'cof4',(1,1.04),'44% 46%',WR('c1','worry'),fade=True),
 shot(A('c1','Heater',-.30,n=2),'cof4',(1.14,1.22),'70% 78%',WR('c1','worry')),
 shot(A('c1','Bill',-.25),'card4',(1,1.05),'50% 48%',[st('j4b0',far('c1'),A('c1','कोई',-.10)),st('j4b2',A('c1','कोई',-.10))]),
 shot(A('c1','इसीलिए',-.25),'run4',(1.08,1.18),'50% 40%',RU('c1')),
 shot(A('s2',pad=-.55),'cor4',(1,1.03),'50% 44%',CO('s2','calm','worry')),
 shot(A('s2','गलती',-.25),'cor4',(1.24,1.29),'75% 36%',CO('s2','calm','sad')),
 # policy and law
 shot(A('d1',pad=-.70),'hs4',(1,1.03),'50% 44%',HS('d1','warm','calm')),
 shot(A('d1','Customer',-.25),'card4',(1,1.05),'50% 50%',SQ('j4d','d1',A('d1','policy',-.40),A('d1','law',-.10))),
 shot(A('d2',pad=-.55),'dsk4',(1.07,1.13),'14% 100%',SI('d2','calm',st('c5',far('d2')))),
 shot(A('d2','defective',-.35),'card4',(1,1.05),'50% 40%',SQ('j4l','d2',A('d2','time',-.10))),
 shot(A('d2','Bill',-.25),'card4',(1.05,1.10),'50% 70%',SQ('j4l','d2',A('d2','तीस',-.10),k0=1)),
 shot(A('d3',pad=-.55),'dsk4',(1.08,1.14),'96% 100%',SI('d3','calm')),
 shot(A('d3','Government',-.25),'card4',(1,1.03),'50% 40%',SQ('j4n','d3')),
 shot(A('d3','ख़ुद',-.25),'card4',(1.03,1.09),'50% 56%',[st('j4n0',far('d3'),A('d3','unfair',-.10)),st('j4n1',A('d3','unfair',-.10))]),
 shot(A('d3','Law',-.25),'hs4',(1.03,1.06),'50% 44%',HS('d3','calm','calm')),
 shot(A('d4',pad=-.45),'card4',(1,1.05),'50% 52%',[st('j4h',far('d4'))]),
 shot(A('d5',pad=-.50),'card4',(1,1.03),'50% 48%',SQ('j4q','d5',k0=4)),
 shot(A('d5','और',-.20),'card4',(1,1.04),'50% 40%',SQ('j4a','d5',A('d5','Yes',-.10),A('d5','No',-.10))),
 shot(A('d5','ask',-.30),'card4',(1.06,1.11),'50% 80%',SQ('j4a','d5',A('d5','ask',-.05),k0=2)),
 # it is very cold at night
 shot(A('m2',pad=-.95),'cor4',(1.05,1.08),'28% 41%',CO('m2','warm','warm'),fade=True),
 shot(A('m2','दौड़कर',-.45),'cor4',(1,1.03),'50% 44%',CO('m2','warm','smile')),
 shot(A('s3',pad=-.55),'cor4',(1.26,1.32),'75% 36%',CO('s3','smile','warm')),
 shot(A('e1',pad=-.80),'war4',(1,1.05),'50% 48%',WR('e1','smile'),fade=True),
 # yours
 shot(A('g1',pad=-.80),'card4',(1,1.05),'50% 48%',[st('j4g0',far('g1'),A('g1','कितने',-.10)),st('j4g1',A('g1','कितने',-.10))],fade=True),
 shot(A('g1','supervisor',-.45),'hs4',(1.21,1.24),'5% 42%',HS('g1','smile','calm')),
 shot(A('g1','कितने',-.25),'card4',(1.05,1.10),'50% 84%',[st('j4g1',far('g1'))]),
 shot(A('g2',pad=-.55),'card4',(1,1.04),'50% 40%',[st('j4b1',far('g2'))]),
 shot(A('g2','Reason',-.25),'war4',(1.05,1.11),'44% 44%',WR('g2','smile')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card4','j4q0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Returns: the Law and Your Policy","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Simran":"Riya","Harpreet":"Jiten","Mrs. Sharma":"Dulari","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
