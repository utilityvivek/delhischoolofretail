#!/usr/bin/env python3
# Respect at Work, lesson 5: If You See It
# python3 lessons/resp5.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'if-you-see'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
K1,K2,K3=[V('nikhil','Nikhil','nikhil'+s) for s in ('','2','3')];S1=V('simran','Simran','simran')
lines=[
 N1('a1','चार लोग, देख रहे थे। और चारों, एक ही बात सोच रहे थे। कोई और बोलेगा।','4 log, dekh rahe the. Aur chaaron, ek hi baat soch rahe the. Koi aur bolega.',.9),
 N1('b1','एक vendor, सिमरन के, बहुत पास खड़ा था। सिमरन, एक step पीछे गई। वो, एक step और पास आ गया।','Ek vendor, Simran ke, bahut paas khada tha. Simran, ek step peeche gayi. Woh, ek step aur paas aa gaya.',1.2),
 N1('b2','निखिल को, ग़ुस्सा आया। फिर, डर लगा। अगर मैं ग़लत समझ रहा हूँ, तो?','Nikhil ko, gussa aaya. Phir, dar laga. Agar main galat samajh raha hoon, toh?',1.0),
 N1('b3','उसे कोई बड़ी बात, नहीं सूझी। तो उसने, एक बहुत छोटी सी बात कही।','Use koi badi baat, nahi soojhi. Toh usne, ek bahut chhoti si baat kahi.',.9),
 K1('k1','Excuse me, सिमरन। यह carton, कहाँ रखना है?','Excuse me, Simran. Yeh carton, kahan rakhna hai?',.9),
 N1('b4','Carton, ख़ाली था। पर उस एक सवाल की वजह से, सिमरन, वहाँ से जा पाई।','Carton, khaali tha. Par us ek sawaal ki wajah se, Simran, wahan se jaa paayi.',1.2),
 N2('c1','Step one. Interrupt कीजिए। एक simple excuse से। Fight करने की, ज़रूरत नहीं है।','Step one. Interrupt kijiye. Ek simple excuse se. Fight karne ki, zaroorat nahi hai.',1.1),
 K2('k2','अब मैं, सबके सामने, उस vendor से बात करूँगा!','Ab main, sabke saamne, us vendor se baat karunga!',1.0),
 S1('s1','नहीं, निखिल। मुझे hero नहीं चाहिए। मुझे बस, पाँच minute, कोई साथ चाहिए।','Nahi, Nikhil. Mujhe hero nahi chahiye. Mujhe bas, 5 minute, koi saath chahiye.',.9),
 N2('c2','Step two. साथ रहिए। उन्हें, अकेला मत छोड़िए।','Step two. Saath rahiye. Unhe, akela mat chhodiye.',2.0),
 K2('k3','मैं यहीं हूँ। आप बताइए। आप क्या चाहती हैं?','Main yahin hoon. Aap bataiye. Aap kya chahti hain?',1.0),
 N2('c3','Step three. पूछिए, कि वो क्या चाहती हैं। यह decision, उनका है। आपका नहीं।','Step three. Poochiye, ki woh kya chahti hain. Yeh decision, unka hai. Aapka nahi.',1.0),
 S1('s2','मुझे, नेहा Ma\'am को बताना है। क्या आप, मेरे साथ चलेंगे?','Mujhe, Neha Ma\'am ko batana hai. Kya aap, mere saath chalenge?',.9),
 N3('d1','शाम को, तीन लोगों ने, निखिल से पूछा। आज, वहाँ क्या हुआ था?','Shaam ko, 3 logon ne, Nikhil se poocha. Aaj, wahan kya hua tha?',2.7),
 K3('k4','कुछ नहीं। मैं, carton की जगह पूछ रहा था।','Kuch nahi. Main, carton ki jagah pooch raha tha.',.8),
 N3('d2','Step four. Story मत फैलाइए। यह बात, किसे बतानी है, यह सिर्फ़ वो decide करेंगी।','Step four. Story mat phailaiye. Yeh baat, kise bataani hai, yeh sirf woh decide karengi.',1.0),
 N3('d3','और अगर danger लगे, तो पास मत जाइए। Security, या supervisor को बुलाइए। या, एक सौ बारह पर, call कीजिए।','Aur agar danger lage, toh paas mat jaaiye. Security, ya supervisor ko bulaiye. Ya, 112 par, call kijiye.',1.0),
 N4('e1','दो हफ़्ते बाद, एक customer, रितु के, बहुत पास आ गया।','2 hafte baad, ek customer, Ritu ke, bahut paas aa gaya.',1.5),
 N4('e2','इस बार, चार लोगों ने, सिर्फ़ देखा नहीं। चारों, रितु के पास आए।','Is baar, 4 logon ne, sirf dekha nahi. Chaaron, Ritu ke paas aaye.',1.0),
 N4('e3','एक को, price पूछना था। एक को, time. एक को, stock room की key चाहिए थी। और निखिल के पास, वही ख़ाली carton था।','Ek ko, price poochna tha. Ek ko, time. Ek ko, stock room ki key chahiye thi. Aur Nikhil ke paas, wahi khaali carton tha.',.8),
 N4('e4','किसी ने, fight नहीं की। बस, रितु अकेली नहीं थी।','Kisi ne, fight nahi ki. Bas, Ritu akeli nahi thi.',1.2),
 N5('g1','इस हफ़्ते, अपने colleague के साथ, interrupt करने के, दो तरीक़े practice कीजिए।','Is hafte, apne colleague ke saath, interrupt karne ke, 2 tareeke practice kijiye.',1.7),
 N5('g2','और अगली बार, जब आपको लगे, कि कोई और बोलेगा, तो याद रखिए। बाक़ी सब भी, यही सोच रहे हैं।','Aur agli baar, jab aapko lage, ki koi aur bolega, toh yaad rakhiye. Baaki sab bhi, yahi soch rahe hain.',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","nikhil":"sd5bV3QomAJtiGe812sZ","simran":"ZI6I4a3UGgs1DXxqWjBV"}
TAG={'a1':'[serious] ','b1':'[serious] ','b2':'[calm] ','b3':'[calm] ','b4':'[calm] ','c1':'[confident] ','c2':'[confident] ','c3':'[confident] ','d1':'[calm] ','d2':'[confident] ','d3':'[serious] ','e1':'[serious] ','e2':'[calm] ','e3':'[warmly] ','e4':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','k1':'[calm] ','k2':'[serious] ','k3':'[calm] ','k4':'[calm] ','s1':'[calm] ','s2':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
HU=lambda l,m,**o: [who_(n,(far(l),o.get(n,m))) for n in ('rohit','ritu','priya','nikhilstaff')]
NS2=lambda l,n,s: [NK((far(l),n)),SM((far(l),s))]
FR=lambda l,m,r='calm': [who_(n,(far(l),r if n=='ritu' else m)) for n in ('rohit','priya','ritu','simran','nikhilstaff')]
SHOTS=[
 # four people
 shot({'at':'a1'},'hud',(1.06,1.10),'50% 16%',HU('a1','worry')),
 shot(A('a1','कोई',-.20),'hud',(1.12,1.18),'94% 30%',HU('a1','worry')),
 shot(A('b1',pad=-.60),'ven5',(1.03,1.05),'46% 42%',[SM((far('b1'),'worry')),MAN]),
 shot(A('b1','वो',-.20),'ven5',(1.10,1.16),'48% 32%',[SM((far('b1'),'sad')),MAN]),
 shot(A('b2',pad=-.55),'nikh',(1,1.05),'50% 42%',[NK((far('b2'),'calm'),(A('b2','डर',-.1),'worry'))]),
 shot(A('b3',pad=-.50),'nikh',(1.07,1.12),'50% 38%',[NK((far('b3'),'worry'),(A('b3','छोटी',.0),'calm'))]),
 shot(A('k1',pad=-.55),'ven5',(1.03,1.06),'62% 42%',[st('two',far('k1')),SM((far('k1'),'worry')),NK((far('k1'),'calm')),MAN]),
 shot(A('b4',pad=-.60),'ven5',(1.06,1.10),'84% 40%',[st('two',far('b4')),SM((far('b4'),'worry'),(A('b4','सिमरन',.0),'calm')),NK((far('b4'),'calm'))]),
 # what to do
 shot(A('c1',pad=-.60),'card5',(1,1.05),'50% 38%',[st('is0',far('c1'),A('c1','Interrupt',-.05)),st('is1',A('c1','Interrupt',-.05))]),
 shot(A('c1','Fight',-.25),'nikh',(1,1.04),'50% 42%',[NK((far('c1'),'calm'))]),
 shot(A('k2',pad=-.60),'two5',(1,1.04),'36% 42%',NS2('k2','stern','sad')),
 shot(A('s1',pad=-.50),'two5',(1.03,1.06),'74% 38%',NS2('s1','calm','sad')),
 shot(A('s1','बस',-.45),'two5',(1,1.03),'60% 42%',NS2('s1','worry','sad')),
 shot(A('s1',E,.20),'two5',(1.04,1.06),'26% 36%',NS2('s1','worry','sad')),
 shot(A('c2',pad=-.45),'card5',(1.02,1.05),'50% 45%',[st('is1',far('c2'),A('c2','साथ',-.05)),st('is2',A('c2','साथ',-.05))]),
 shot(A('k3',pad=-.55),'two5',(1,1.04),'40% 42%',NS2('k3','warm','calm')),
 shot(A('c3',pad=-.50),'card5',(1.03,1.06),'50% 62%',[st('is2',far('c3'),A('c3','पूछिए',-.05)),st('is3',A('c3','पूछिए',-.05))]),
 shot(A('s2',pad=-.50),'two5',(1.02,1.05),'66% 40%',NS2('s2','warm','calm')),
 shot(A('s2',E,.20),'tea9',(1,1.04),'50% 42%',[NE((far('s2'),'warm')),SM((far('s2'),'worry'))]),
 # not a story to tell
 shot(A('d1',pad=-.75),'askteam',(1.06,1.10),'50% 16%',HU('d1','calm'),fade=True),
 shot(A('k4',pad=-.40),'askteam',(1.12,1.16),'94% 30%',HU('k4','calm')),
 shot(A('d2',pad=-.55),'card5',(1.03,1.06),'50% 80%',[st('is3',far('d2'),A('d2','Story',-.05)),st('is4',A('d2','Story',-.05))]),
 shot(A('d3',pad=-.50),'card5',(1,1.05),'50% 50%',[st('dg0',far('d3'),A('d3','Security',-.05)),st('dg1',A('d3','Security',-.05),A('d3','supervisor',-.05)),st('dg2',A('d3','supervisor',-.05))]),
 shot(A('d3','सौ',-.60),'card5',(1.06,1.10),'50% 85%',[st('dg2',far('d3'),A('d3','सौ',-.25)),st('dg3',A('d3','सौ',-.25))]),
 # two weeks later
 shot(A('e1',pad=-.80),'four5',(1,1.05),'42% 42%',[RT((far('e1'),'worry')),MAN],fade=True),
 shot(A('e2',pad=-.50),'four5',(1.08,1.12),'48% 32%',[RT((far('e2'),'worry')),MAN]),
 shot(A('e2','चारों',-.25),'four5',(1,1.04),'55% 42%',[st('all',far('e2'))]+FR('e2','calm','calm')+[MAN]),
 shot(A('e3',pad=-.45),'card5',(1,1.05),'50% 50%',[st('ex0',far('e3'),A('e3','price',-.15)),st('ex1',A('e3','price',-.15),A('e3','time',-.15)),st('ex2',A('e3','time',-.15))]),
 shot(A('e3','stock',-.50),'card5',(1.05,1.10),'50% 80%',[st('ex2',far('e3'),A('e3','stock',-.15)),st('ex3',A('e3','stock',-.15),A('e3','निखिल',-.05)),st('ex4',A('e3','निखिल',-.05))]),
 shot(A('e4',pad=-.70),'four5',(1.03,1.08),'62% 42%',[st('all',far('e4'))]+FR('e4','smile','smile')),
 # yours
 shot(A('g1',pad=-.75),'card5',(1,1.05),'50% 48%',[st('mt0',far('g1'),A('g1','दो',-.05)),st('mt1',A('g1','दो',-.05),A('g1','practice',-.05)),st('mt2',A('g1','practice',-.05))],fade=True),
 shot(A('g2',pad=-.55),'hud',(1.06,1.09),'50% 16%',HU('g2','calm')),
 shot(A('g2','बाक़ी',-.25),'hud',(1.10,1.16),'50% 28%',HU('g2','worry')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card5','is0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"If You See It","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Nikhil":"Dishant","Simran":"Riya","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
