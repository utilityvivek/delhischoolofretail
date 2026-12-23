#!/usr/bin/env python3
# First-Time Supervisor, lesson 5: Coach in Two Minutes
# python3 lessons/sup5.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'coach-two-minutes'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2,E3=[V('neha','Neha','neha'+s) for s in ('','2','3')];R1,R2,R3=[V('rohit','Rohit','rohit'+s) for s in ('','2','3')];SN=V('sneha','Sneha','sneha');SH=V('sharmaji','Sharma ji','sharmaji')
lines=[
 N1('a1','नेहा ने, एक sale बचा ली।','Neha ne, ek sale bacha li.',.9),
 N1('a2','और उसी minute, एक salesperson खो दिया।','Aur usi minute, ek salesperson kho diya.',.7),
 N1('b1','रोहित, एक customer को, headphones दिखा रहा था।','Rohit, ek customer ko, headphones dikha raha tha.',1.3),
 R1('r1','इसमें चालीस hours की battery है। Noise cancellation है। Fast charging है। और तीन sound modes भी हैं।','Isme 40 hours ki battery hai. Noise cancellation hai. Fast charging hai. Aur 3 sound modes bhi hain.',.6),
 SN('s1','Thank you. मैं, बाद में देखती हूँ।','Thank you. Main, baad mein dekhti hoon.',.8),
 N1('b2','तभी नेहा आई, और उसने, sale complete कर दी।','Tabhi Neha aayi, aur usne, sale complete kar di.',.8),
 E1('n1','Ma\'am, आपके लिए, यह model best है। Billing, इस तरफ़ है।','Ma\'am, aapke liye, yeh model best hai. Billing, is taraf hai.',.5),
 N1('b3','और customer के जाते ही, नेहा ने, सबके सामने कहा।','Aur customer ke jaate hi, Neha ne, sabke saamne kaha.',.8),
 E1('n2','रोहित, इतनी details, कौन सुनता है?','Rohit, itni details, kaun sunta hai?',.5),
 N1('b4','उसके बाद रोहित ने, पूरे दिन, किसी customer से बात नहीं की।','Uske baad Rohit ne, poore din, kisi customer se baat nahi ki.',1.8),
 N2('c1','नेहा को लगा, उसने help की है। पर रोहित ने उस दिन, कुछ नहीं सीखा।','Neha ko laga, usne help ki hai. Par Rohit ne us din, kuch nahi seekha.',1.0),
 N2('c2','अगले दिन, नेहा ने सिर्फ़ दो minute लिए। और पाँच steps.','Agle din, Neha ne sirf 2 minute liye. Aur 5 steps.',1.2),
 N3('d1','Step one. Watch. बीच में मत बोलिए। सिर्फ़ देखिए। और एक ही बात, note कीजिए।','Step one. Watch. Beech mein mat boliye. Sirf dekhiye. Aur ek hi baat, note kijiye.',1.1),
 N3('d2','Step two. Ask. Customer के जाने के बाद, private में, एक question पूछिए।','Step two. Ask. Customer ke jaane ke baad, private mein, ek question poochiye.',.9),
 E2('n3','रोहित, उस customer को, headphones किस काम के लिए चाहिए थे?','Rohit, us customer ko, headphones kis kaam ke liye chahiye the?',.7),
 R2('r2','मुझे नहीं पता। मैंने, पूछा ही नहीं।','Mujhe nahi pata. Maine, poocha hi nahi.',1.4),
 N3('d3','Mistake, नेहा ने नहीं बताई। रोहित ने, ख़ुद ढूँढी।','Mistake, Neha ne nahi batayi. Rohit ne, khud dhoondhi.',1.3),
 N3('d4','Step three. Show. सिर्फ़ एक चीज़ बताइए।','Step three. Show. Sirf ek cheez bataiye.',.9),
 E2('n4','Features बताने से पहले पूछिए, headphones किसके लिए हैं?','Features bataane se pehle poochiye, headphones kiske liye hain?',.5),
 N3('d5','Step four. Let them try. अगले ही customer के साथ।','Step four. Let them try. Agle hi customer ke saath.',.9),
 R2('r3','सर, headphones किसके लिए हैं?','Sir, headphones kiske liye hain?',.8),
 SH('h1','मेरे लिए, बेटा। मेरा पोता, Canada में है। Video call पर, उसकी आवाज़, साफ़ नहीं आती।','Mere liye, beta. Mera pota, Canada mein hai. Video call par, uski awaaz, saaf nahi aati.',.9),
 N4('e1','इस बार रोहित ने, चार features नहीं बताए। सिर्फ़ एक बताया। Clear voice.','Is baar Rohit ne, 4 features nahi bataye. Sirf ek bataya. Clear voice.',1.2),
 N4('e2','उस रात, शर्मा जी ने, अपने पोते से, चालीस minute बात की।','Us raat, Sharma ji ne, apne pote se, 40 minute baat ki.',1.2),
 N4('e3','Step five. Check again. अगले दिन, फिर देखिए। और जो सही हुआ, वो सबके सामने बताइए।','Step five. Check again. Agle din, phir dekhiye. Aur jo sahi hua, woh sabke saamne bataiye.',1.6),
 E3('n5','कल रोहित ने, एक सही question पूछा। और शर्मा जी, अपने पोते की आवाज़, साफ़ सुन पाए।','Kal Rohit ne, ek sahi question poocha. Aur Sharma ji, apne pote ki awaaz, saaf sun paaye.',.8),
 N5('f1','Correction, private में। Praise, सबके सामने। और एक time पर, सिर्फ़ एक skill.','Correction, private mein. Praise, sabke saamne. Aur ek time par, sirf ek skill.',1.5),
 N5('g1','आज अपनी team में, एक person को, एक skill पर, दो minute coach कीजिए।','Aaj apni team mein, ek person ko, ek skill par, 2 minute coach kijiye.',1.0),
 N5('g2','एक हफ़्ते बाद, निखिल एक customer को, सारे features बता रहा था। और इस बार, रोहित ने सिर्फ़ देखा।','Ek hafte baad, Nikhil ek customer ko, saare features bata raha tha. Aur is baar, Rohit ne sirf dekha.',1.6),
 R3('r4','निखिल, उस customer को, headphones किस काम के लिए चाहिए थे?','Nikhil, us customer ko, headphones kis kaam ke liye chahiye the?',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","rohit":"e7ZLhtmSbbkWc2nP51X6","sneha":"xccfcojYYGnqTTxwZEDU","sharmaji":"PboFIQ6kckfADmG3UQYF"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','b4':'[serious] ','c1':'[calm] ','c2':'[confident] ','d1':'[confident] ','d2':'[confident] ','d3':'[calm] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[warmly] ','e3':'[confident] ','f1':'[confident] ','g1':'[confident] ','g2':'[calm] ','r1':'[confident] ','r2':'[calm] ','r3':'[calm] ','r4':'[warmly] ','s1':'[calm] ','n1':'[confident] ','n2':'[serious] ','n3':'[calm] ','n4':'[warmly] ','n5':'[warmly] ','h1':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO=lambda *m,**k: who_('rohit',*m,**k); RI=lambda *m,**k: who_('ritu',*m,**k); SN_=lambda *m,**k: who_('sneha',*m,**k); SJ=lambda *m,**k: who_('sharmaji',*m,**k); AN=lambda *m,**k: who_('anjali',*m,**k)
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # a sale and a salesperson
 shot({'at':'a1'},'ctr5',(1,1.05),'50% 42%',[st('three',far('a1')),NE((far('a1'),'smile')),RO((far('a1'),'calm')),SN_((far('a1'),'smile'))]),
 shot(A('a2',pad=-.40),'priv5',(1.10,1.18),'84% 36%',[RO((far('a2'),'calm'),(A('a2','salesperson',-.1),'sad'))]),
 shot(A('b1',pad=-.75),'ctr5',(1,1.04),'50% 42%',[RO((far('b1'),'smile')),SN_((far('b1'),'warm'))],fade=True),
 shot(A('r1',pad=-.35),'ctr5',(1.10,1.13),'16% 36%',[RO((far('r1'),'smile')),SN_((far('r1'),'calm'))]),
 shot(A('r1','Noise',-.20),'card5',(1,1.05),'50% 48%',[st('fe4',far('r1'))]),
 shot(A('r1','और',-.25),'ctr5',(1.10,1.14),'88% 36%',[RO((far('r1'),'smile')),SN_((far('r1'),'worry'))]),
 shot(A('s1',pad=-.35),'ctr5',(1.02,1.06),'60% 42%',[RO((far('s1'),'calm')),SN_((far('s1'),'calm'))]),
 shot(A('b2',pad=-.45),'watch5',(1,1.04),'50% 42%',[NE((far('b2'),'smile'))]),
 shot(A('n1',pad=-.45),'ctr5',(1,1.04),'50% 42%',[st('three',far('n1')),NE((far('n1'),'warm')),RO((far('n1'),'calm')),SN_((far('n1'),'calm'),(A('n1','best',.1),'smile'))]),
 shot(A('b3',pad=-.45),'team5',(1,1.04),'50% 42%',[who_(n,(far('b3'),'calm')) for n in ('rohit','ritu','priya','nikhilstaff')]),
 shot(A('n2',pad=-.35),'watch5',(1.06,1.10),'50% 38%',[NE((far('n2'),'calm'))]),
 shot(A('n2',E,-.15),'team5',(1.10,1.16),'36% 38%',[RO((far('n2'),'calm'),(A('n2',E,.0),'sad'))]+[who_(n,(far('n2'),'calm')) for n in ('ritu','priya','nikhilstaff')]),
 shot(A('b4',pad=-.40),'priv5',(1.10,1.16),'84% 36%',[RO((far('b4'),'sad'))]),
 # help that did not help
 shot(A('c1',pad=-.60),'watch5',(1,1.04),'50% 42%',[NE((far('c1'),'smile'),(A('c1','पर',-.1),'worry'))]),
 shot(A('c1','पर',-.10),'priv5',(1.06,1.10),'84% 36%',[RO((far('c1'),'sad'))]),
 shot(A('c2',pad=-.75),'watch5',(1.02,1.05),'50% 42%',[NE((far('c2'),'calm'))],[chip(A('c2','अगले',.0),'Agla din')],fade=True),
 shot(A('c2','पाँच',-.45),'card5',(1,1.04),'50% 48%'),
 # watch
 shot(A('d1',pad=-.55),'card5',(1.03,1.06),'50% 22%',[st('co1',A('d1','Watch',-.05))]),
 shot(A('d1','बीच',-.20),'ctr5',(1,1.03),'50% 42%',[RO((far('d1'),'smile')),SN_((far('d1'),'calm'))],[chip(far('d1'),'1. Watch')]),
 shot(A('d1','सिर्फ़',-.20),'watch5',(1.02,1.06),'50% 42%',[NE((far('d1'),'calm'))],[chip(far('d1'),'1. Watch')]),
 # ask
 shot(A('d2',pad=-.55),'card5',(1.03,1.06),'50% 36%',[st('co1',far('d2'),A('d2','Ask',-.05)),st('co2',A('d2','Ask',-.05))]),
 shot(A('d2','Customer',-.20),'priv5',(1,1.04),'50% 42%',[NE((far('d2'),'calm')),RO((far('d2'),'calm'))],[chip(far('d2'),'2. Ask')]),
 shot(A('n3',pad=-.40),'priv5',(1.08,1.11),'22% 38%',[NE((far('n3'),'warm')),RO((far('n3'),'calm'))]),
 shot(A('n3',E,.10),'priv5',(1.10,1.14),'84% 36%',[NE((far('n3'),'warm')),RO((far('n3'),'calm'),(A('r2','मैंने',-.1),'worry'))]),
 shot(A('d3',pad=-.55),'priv5',(1,1.03),'50% 42%',[NE((far('d3'),'warm')),RO((far('d3'),'calm'))]),
 shot(A('d3','रोहित',-.20),'priv5',(1.12,1.18),'84% 34%',[NE((far('d3'),'warm')),RO((far('d3'),'calm'),(A('d3','ढूँढी',-.2),'smile'))]),
 # show
 shot(A('d4',pad=-.55),'card5',(1.03,1.07),'50% 50%',[st('co2',far('d4'),A('d4','Show',-.05)),st('co3',A('d4','Show',-.05))]),
 shot(A('n4',pad=-.35),'priv5',(1.04,1.07),'30% 40%',[NE((far('n4'),'warm')),RO((far('n4'),'calm'))]),
 shot(A('n4','headphones',-.25),'card5',(1,1.05),'50% 40%',[st('fe1',far('n4'))]),
 # try
 shot(A('d5',pad=-.50),'card5',(1.03,1.07),'50% 64%',[st('co3',far('d5'),A('d5','try',-.1)),st('co4',A('d5','try',-.1))]),
 shot(A('r3',pad=-.55),'sharma5',(1,1.04),'50% 42%',[RO((far('r3'),'warm')),SJ((far('r3'),'calm'))]),
 shot(A('h1',pad=-.45),'sharma5',(1.08,1.12),'86% 38%',[RO((far('h1'),'warm')),SJ((far('h1'),'warm'))]),
 shot(A('h1','Video',-.25),'sharma5',(1.02,1.05),'60% 42%',[RO((far('h1'),'calm')),SJ((far('h1'),'sad'))]),
 shot(A('e1',pad=-.70),'card5',(1,1.04),'50% 45%',[st('fe4',far('e1'),A('e1','सिर्फ़',-.15)),st('fe1',A('e1','सिर्फ़',-.15))]),
 shot(A('e1','Clear',-.30),'sharma5',(1.05,1.10),'40% 42%',[RO((far('e1'),'smile')),SJ((far('e1'),'smile'))]),
 shot(A('e2',pad=-.85),'call5',(1,1.08),'50% 42%',[SJ((far('e2'),'smile'))],fade=True),
 # check again, and say it out loud
 shot(A('e3',pad=-.80),'card5',(1.03,1.07),'50% 80%',[st('co4',far('e3'),A('e3','Check',-.05)),st('co5',A('e3','Check',-.05))],fade=True),
 shot(A('e3','अगले',-.20),'watch5',(1,1.03),'50% 42%',[NE((far('e3'),'smile'))],[chip(far('e3'),'5. Check again')]),
 shot(A('n5',pad=-.50),'watch5',(1.04,1.07),'50% 40%',[NE((far('n5'),'warm'),seqs=[G('g','n5','रोहित',-.2,A('n5','question',.2))])]),
 shot(A('n5','और',-.25),'team5',(1,1.08),'38% 40%',[who_(n,(far('n5'),'smile')) for n in ('rohit','ritu','priya','nikhilstaff')]),
 shot(A('f1',pad=-.70),'priv5',(1,1.03),'50% 42%',[NE((far('f1'),'calm')),RO((far('f1'),'calm'))],[chip(A('f1','Correction',.0),'Correction: private')]),
 shot(A('f1','Praise',-.25),'team5',(1,1.03),'50% 42%',[who_(n,(far('f1'),'smile')) for n in ('rohit','ritu','priya','nikhilstaff')],[chip(A('f1','Praise',.0),'Praise: sabke saamne')]),
 shot(A('f1','एक',-.35),'card5',(1.04,1.08),'50% 50%',[st('co3',far('f1'))],[chip(A('f1','एक',-.1),'Ek skill')]),
 shot(A('g1',pad=-.55),'watch5',(1,1.04),'50% 42%',[NE((far('g1'),'warm'),seqs=[G('g','g1','person',-.2,A('g1','minute',.0))])],[chip(A('g1','दो',.0),'2 minute')]),
 # and it goes on
 shot(A('g2',pad=-.80),'last5',(1,1.04),'50% 42%',[NK((far('g2'),'smile')),AN((far('g2'),'calm'))],[chip(A('g2','एक',.0),'1 hafte baad')],fade=True),
 shot(A('g2','रोहित',-.30),'last5',(1,1.04),'50% 42%',[NK((far('g2'),'smile')),AN((far('g2'),'calm')),RO((far('g2'),'calm'),(A('g2','देखा',-.1),'smile'))]),
 shot(A('r4',pad=-.60),'last5',(1.05,1.12),'70% 40%',[NK((far('r4'),'calm')),RO((far('r4'),'warm'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card5','co0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Coach in Two Minutes","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Rohit":"Niraj","Sneha":"Kanika","Sharma ji":"Sanjay","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
