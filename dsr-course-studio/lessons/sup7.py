#!/usr/bin/env python3
# First-Time Supervisor, lesson 7: When Tempers Rise
# python3 lessons/sup7.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'tempers-rise'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1=V('neha','Neha','neha');P1,P2=V('priya','Priya','priya'),V('priya','Priya','priya2');K=V('nikhil','Nikhil','nikhil');X=V('stranger','Stranger','stranger')
lines=[
 N1('a1','Store के बीच में, दो लोग, ज़ोर-ज़ोर से बहस कर रहे थे।','Store ke beech mein, 2 log, zor-zor se bahas kar rahe the.',.9),
 P1('p1','वो मेरे customer थे! मैंने उन्हें, पूरा एक घंटा दिया था!','Woh mere customer the! Maine unhe, poora ek ghanta diya tha!',.4),
 K('k1','पर bill मैंने बनाया है! यह मेरी sale है!','Par bill maine banaya hai! Yeh meri sale hai!',.2),
 N1('a2','और सबसे मुश्किल बात यह थी, कि दोनों सही थे।','Aur sabse mushkil baat yeh thi, ki dono sahi the.',1.0),
 N1('b1','Customers, shopping छोड़कर, उन्हें देख रहे थे। दो लोग, store से चले गए।','Customers, shopping chhodkar, unhe dekh rahe the. 2 log, store se chale gaye.',1.0),
 N1('b2','नेहा ने ज़ोर से नहीं कहा, चुप रहिए। उसने अपनी आवाज़, और धीमी कर दी।','Neha ne zor se nahi kaha, chup rahiye. Usne apni awaaz, aur dheemi kar di.',.9),
 E1('n1','प्रिया, आप stock room में जाइए। निखिल, आप break room में। मैं दोनों से मिलूँगी।','Priya, aap stock room mein jaaiye. Nikhil, aap break room mein. Main dono se milungi.',.7),
 N2('d1','Step one. Separate. दोनों को, customers से दूर, अलग-अलग जगह भेजिए।','Step one. Separate. Dono ko, customers se door, alag-alag jagah bhejiye.',1.2),
 N2('d2','Step two. Listen. पहले एक की, फिर दूसरे की, पूरी बात सुनिए। बीच में मत बोलिए।','Step two. Listen. Pehle ek ki, phir doosre ki, poori baat suniye. Beech mein mat boliye.',.9),
 N2('c1','सुबह प्रिया ने, customer को सब कुछ दिखाया था। दोपहर को वो वापस आए, और निखिल ने bill बनाया। दोनों, सच बोल रहे थे।','Subah Priya ne, customer ko sab kuch dikhaya tha. Dopahar ko woh wapas aaye, aur Nikhil ne bill banaya. Dono, sach bol rahe the.',1.0),
 N2('d3','Step three. Decide. नेहा ने sale का credit, दोनों को आधा-आधा दिया। और आगे के लिए, एक clear rule बनाया।','Step three. Decide. Neha ne sale ka credit, dono ko aadha-aadha diya. Aur aage ke liye, ek clear rule banaya.',.9),
 N2('d4','Step four. Record. क्या हुआ, और क्या decide हुआ, उसी दिन लिखिए।','Step four. Record. Kya hua, aur kya decide hua, usi din likhiye.',.9),
 N3('e1','पर उस दिन का असली test, अभी बाकी था।','Par us din ka asli test, abhi baaki tha.',2.0),
 N3('e2','रात नौ बजे, एक आदमी billing counter पर आया। और उसने, एक display stand गिरा दिया।','Raat 9 baje, ek aadmi billing counter par aaya. Aur usne, ek display stand gira diya.',.9),
 X('x1','पैसे अभी चाहिए! नहीं तो, यहाँ से कोई बाहर नहीं जाएगा!','Paise abhi chahiye! Nahi toh, yahan se koi baahar nahi jaayega!',.8),
 N3('e3','Customer नाराज़ हो, तो उनकी बात सुनिए। Decision आपके हाथ में न हो, तो manager को बुलाइए।','Customer naaraaz ho, toh unki baat suniye. Decision aapke haath mein na ho, toh manager ko bulaiye.',1.4),
 N3('e4','पर अगर कोई धमकी दे, किसी को मारे, या सामान तोड़े, तो बहस मत कीजिए। सबको दूर कीजिए। और 112 पर, call कीजिए।'.replace('112','एक सौ बारह'),'Par agar koi dhamki de, kisi ko maare, ya saamaan tode, toh bahas mat kijiye. Sabko door kijiye. Aur 112 par, call kijiye.',.8),
 N4('f1','निखिल, customers को दूसरे door से बाहर ले गया। और प्रिया ने, call किया।','Nikhil, customers ko doosre door se baahar le gaya. Aur Priya ne, call kiya.',1.1),
 P2('p2','मैं DSR Store से बोल रही हूँ। Main Market, shop number बारह। एक आदमी, धमकी दे रहा है। Store में, पाँच लोग हैं।','Main DSR Store se bol rahi hoon. Main Market, shop number 12. Ek aadmi, dhamki de raha hai. Store mein, 5 log hain.',.9),
 N4('f2','एक सौ बारह को, तीन बातें बताइए। कहाँ। क्या हुआ। और कितने लोग।','112 ko, 3 baatein bataiye. Kahan. Kya hua. Aur kitne log.',1.0),
 N4('f3','Help, time पर आ गई। और किसी को, चोट नहीं लगी।','Help, time par aa gayi. Aur kisi ko, chot nahi lagi.',1.2),
 N4('f4','दोपहर को, जो दो लोग बहस कर रहे थे, रात को उन्होंने, साथ मिलकर, सबको safe रखा।','Dopahar ko, jo 2 log bahas kar rahe the, raat ko unhone, saath milkar, sabko safe rakha.',1.8),
 N5('g1','इस हफ़्ते, अपने दो colleagues के साथ, role play कीजिए। Separate, listen, decide, record.','Is hafte, apne 2 colleagues ke saath, role play kijiye. Separate, listen, decide, record.',1.6),
 N5('g2','और अपने store का address, इतना अच्छे से याद रखिए, कि डर में भी, एक line में बता सकें।','Aur apne store ka address, itna achhe se yaad rakhiye, ki dar mein bhi, ek line mein bata saken.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","priya":"FFmp1h1BMl0iVHA0JxrI","nikhil":"sd5bV3QomAJtiGe812sZ","stranger":"WeK8ylKjTV2trMlayizC"}
TAG={'a1':'[calm] ','a2':'[calm] ','b1':'[serious] ','b2':'[calm] ','c1':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','e1':'[serious] ','e2':'[serious] ','e3':'[confident] ','e4':'[serious] ','f1':'[calm] ','f2':'[confident] ','f3':'[calm] ','f4':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','p1':'[serious] ','k1':'[serious] ','n1':'[calm] ','x1':'[serious] ','p2':'[serious] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
SJ=lambda *m,**k: who_('sharmaji',*m,**k); AN=lambda *m,**k: who_('anjali',*m,**k); FT=lambda p,n: [PR(p),NK(n)]
CROWD=lambda *m: [who_(n,*m) for n in ('nikhil','arjun','meera','kavita','anjali')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # both of them right
 shot({'at':'a1'},'fight7',(1.11,1.15),'50% 14%',FT((far('a1'),'stern'),(far('a1'),'stern'))),
 shot(A('p1',pad=-.25),'fight7',(1.14,1.18),'10% 18%',FT((far('p1'),'stern'),(far('p1'),'stern'))),
 shot(A('k1',pad=-.12),'fight7',(1.14,1.18),'90% 18%',FT((far('k1'),'stern'),(far('k1'),'stern'))),
 shot(A('a2',pad=-.40),'fight7',(1.11,1.16),'50% 14%',FT((far('a2'),'stern'),(far('a2'),'stern'))),
 shot(A('b1',pad=-.55),'line',(1,1.05),'50% 45%',CROWD((far('b1'),'ask'))),
 shot(A('b2',pad=-.45),'speech',(1,1.03),'50% 42%',[NE((far('b2'),'calm'))]),
 shot(A('b2','उसने',-.20),'speech',(1.08,1.13),'50% 36%',[NE((far('b2'),'calm'))]),
 shot(A('n1',pad=-.40),'speech',(1.02,1.05),'50% 42%',[NE((far('n1'),'calm'),seqs=[G('g','n1','stock',-.3,A('n1','निखिल',.1))])]),
 shot(A('n1','निखिल',-.15),'fight7',(1.11,1.14),'60% 14%',FT((far('n1'),'calm'),(far('n1'),'calm'))),
 # four steps
 shot(A('d1',pad=-.70),'card7',(1,1.04),'50% 40%',[st('sp1',A('d1','Separate',-.05))],fade=True),
 shot(A('d1','दोनों',-.20),'nikb7',(1,1.04),'50% 45%',[NK((far('d1'),'calm'))],[chip(far('d1'),'1. Separate')]),
 shot(A('d2',pad=-.50),'card7',(1.02,1.05),'50% 45%',[st('sp1',far('d2'),A('d2','Listen',-.05)),st('sp2',A('d2','Listen',-.05))]),
 shot(A('d2','पहले',-.20),'lis7',(1,1.05),'50% 42%',[NE((far('d2'),'calm')),PR((far('d2'),'sad'),(A('d2','पूरी',.0),'calm'))],[chip(far('d2'),'2. Listen')]),
 shot(A('c1',pad=-.55),'lis7',(1.08,1.12),'82% 38%',[NE((far('c1'),'calm')),PR((far('c1'),'calm'))],[chip(A('c1','सुबह',.0),'Subah: Priya')]),
 shot(A('c1','दोपहर',-.25),'nikb7',(1.05,1.08),'50% 42%',[NK((far('c1'),'smile'))],[chip(A('c1','दोपहर',.0),'Dopahar: Nikhil')]),
 shot(A('c1','दोनों',-.25),'fight7',(1.11,1.15),'50% 14%',FT((far('c1'),'sad'),(far('c1'),'sad'))),
 shot(A('d3',pad=-.50),'card7',(1.02,1.05),'50% 55%',[st('sp2',far('d3'),A('d3','Decide',-.05)),st('sp3',A('d3','Decide',-.05))]),
 shot(A('d3','नेहा',-.20),'card7',(1,1.06),'50% 50%',[st('cr2',far('d3'),A('d3','rule',-.25)),st('cr3',A('d3','rule',-.25))]),
 shot(A('d4',pad=-.50),'card7',(1.02,1.06),'50% 70%',[st('sp3',far('d4'),A('d4','Record',-.05)),st('sp4',A('d4','Record',-.05)),pen(A('d4','क्या',-.1,x=50,y=60,dur=.7))]),
 shot(A('d4',E,.15),'pair7',(1,1.03),'50% 42%',[NE((far('d4'),'calm')),PR((far('d4'),'calm')),NK((far('d4'),'calm'))]),
 # nine at night
 shot(A('e1',pad=-.50),'speech',(1.04,1.08),'50% 40%',[NE((far('e1'),'calm'),(A('e1','अभी',-.1),'worry'))]),
 shot(A('e2',pad=-.75),'man7',(1,1.04),'50% 45%',[NE((far('e2'),'calm'),(A('e2','और',.0),'worry')),dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)],[chip(A('e2','नौ',.0),'9:00 PM')],fade=True),
 shot(A('e2','display',-.25),'fallen7',(1,1.05),'50% 50%',[st('up',far('e2'),A('e2','गिरा',-.05))]),
 shot(A('x1',pad=-.45),'man7',(1.03,1.06),'40% 42%',[NE((far('x1'),'worry')),dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)]),
 # who do you call?
 shot(A('e3',pad=-.70),'speech',(1,1.03),'50% 42%',[NE((far('e3'),'calm'))]),
 shot(A('e3','Decision',-.25),'card7',(1,1.04),'50% 40%',[st('dc0',far('e3'),A('e3','manager',-.25)),st('dc1',A('e3','manager',-.25))]),
 shot(A('e4',pad=-.45),'fallen7',(1.04,1.09),'50% 55%'),
 shot(A('e4','तो',-.20),'speech',(1.06,1.10),'50% 38%',[NE((far('e4'),'calm'))]),
 shot(A('e4','और',-.35),'card7',(1.02,1.08),'50% 78%',[st('dc1',far('e4'),A('e4','सौ',-.25)),st('dc2',A('e4','सौ',-.25))]),
 # the same two
 shot(A('f1',pad=-.70),'exit7',(1,1.05),'50% 42%',[SJ((far('f1'),'worry')),NK((far('f1'),'calm')),AN((far('f1'),'worry'))],fade=True),
 shot(A('f1','और',-.20),'pcall7',(1,1.03),'50% 42%',[PR((far('f1'),'worry'))]),
 shot(A('p2',pad=-.45),'pcall7',(1.05,1.10),'50% 38%',[PR((far('p2'),'worry'),(A('p2','Main',.0),'calm'))]),
 shot(A('p2','एक',-.20),'man7',(1.02,1.05),'40% 42%',[NE((far('p2'),'calm')),dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)]),
 shot(A('p2','Store',-.20,n=2),'pcall7',(1.12,1.16),'50% 36%',[PR((far('p2'),'worry'))]),
 shot(A('f2',pad=-.50),'card7',(1,1.05),'50% 48%',[st('ca0',far('f2'),A('f2','कहाँ',-.05)),st('ca1',A('f2','कहाँ',-.05),A('f2','क्या',-.05)),st('ca2',A('f2','क्या',-.05),A('f2','कितने',-.05)),st('ca3',A('f2','कितने',-.05))]),
 shot(A('f3',pad=-.55),'exit7',(1.02,1.06),'60% 42%',[SJ((far('f3'),'calm')),NK((far('f3'),'calm')),AN((far('f3'),'calm'))]),
 shot(A('f3',E,.10),'speech',(1,1.03),'50% 42%',[NE((far('f3'),'warm'))]),
 shot(A('f4',pad=-.45),'fight7',(1.12,1.15),'50% 14%',FT((far('f4'),'stern'),(far('f4'),'stern')),tone='flash'),
 shot(A('f4','रात',-.20),'pair7',(1,1.05),'50% 42%',[NE((far('f4'),'warm')),PR((far('f4'),'smile')),NK((far('f4'),'smile'))]),
 # yours
 shot(A('g1',pad=-.75),'pair7',(1.02,1.05),'50% 42%',[NE((far('g1'),'warm')),PR((far('g1'),'smile')),NK((far('g1'),'smile'))],[chip(A('g1','role',.0),'Role play')],fade=True),
 shot(A('g1','Separate',-.25),'card7',(1,1.05),'50% 48%',[st('sp1',A('g1','Separate',-.05),A('g1','listen',-.05)),st('sp2',A('g1','listen',-.05),A('g1','decide',-.05)),st('sp3',A('g1','decide',-.05),A('g1','record',-.05)),st('sp4',A('g1','record',-.05))]),
 shot(A('g2',pad=-.50),'card7',(1.03,1.08),'50% 30%',[st('ca1',far('g2'))]),
 shot(A('g2','इतना',-.20),'pcall7',(1,1.06),'50% 42%',[PR((far('g2'),'worry'),(A('g2','बता',.0),'calm'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card7','sp0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"When Tempers Rise","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Priya":"Tarini","Nikhil":"Dishant","Stranger":"Srikant","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
