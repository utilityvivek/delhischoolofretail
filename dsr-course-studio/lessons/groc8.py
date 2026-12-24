#!/usr/bin/env python3
# Grocery, lesson 8: When a Customer Complains About Food
# python3 lessons/groc8.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'food-complaint'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
P1,P2=V('priya','Priya','priya'),V('priya','Priya','priya2');A1=V('kavita','Kavita','kavita');W1=V('vikram','Vikram','vikram')
lines=[
 N1('a1','एक छोटा सा number, dustbin में था। और उस number के बिना, इकतालीस घरों को, कोई नहीं बचा सकता था।','Ek chhota sa number, dustbin mein tha. Aur us number ke bina, 41 gharon ko, koi nahi bacha sakta tha.',.9),
 N1('b1','रात के नौ बज रहे थे। कविता, milk का एक packet लेकर, service desk पर आईं।','Raat ke 9 baj rahe the. Kavita, milk ka ek packet lekar, service desk par aayin.',1.3),
 A1('k1','यह milk, आज ही लिया था। Expiry, दो दिन बाद की है। पर ख़राब निकला। मेरी बेटी, बीमार हो जाती।','Yeh milk, aaj hi liya tha. Expiry, 2 din baad ki hai. Par kharaab nikla. Meri beti, beemaar ho jaati.',.8),
 N1('b2','प्रिया ने, तुरंत sorry कहा। Supervisor से approval लेकर, refund दिया। और packet, dustbin में फेंक दिया।','Priya ne, turant sorry kaha. Supervisor se approval lekar, refund diya. Aur packet, dustbin mein phenk diya.',1.0),
 N1('b3','दो minute में, customer ख़ुश। Problem solved.','2 minute mein, customer khush. Problem solved.',.8),
 W1('w1','प्रिया, वो packet कहाँ है?','Priya, woh packet kahan hai?',1.4),
 P1('p1','वो तो, मैंने फेंक दिया, Sir.','Woh toh, maine phenk diya, Sir.',1.0),
 W1('w2','उस पर, batch number था। अगर एक packet ख़राब है, तो उसी batch के, बाक़ी packets भी, ख़राब हो सकते हैं।','Us par, batch number tha. Agar ek packet kharaab hai, toh usi batch ke, baaki packets bhi, kharaab ho sakte hain.',1.6),
 N2('c1','और तब, प्रिया को याद आया। सुबह, duty से पहले, उसने भी, वही milk ख़रीदा था। अपने घर के लिए।','Aur tab, Priya ko yaad aaya. Subah, duty se pehle, usne bhi, wahi milk khareeda tha. Apne ghar ke liye.',1.8),
 P1('p2','Hello, माँ? Fridge में, जो milk है, उसे मत पीजिए। Please.','Hello, Maa? Fridge mein, jo milk hai, use mat peejiye. Please.',1.2),
 N2('c2','Dustbin से, packet मिला। Batch number, चार सौ सत्रह। Shelf पर, उसी batch के, तेईस packets थे। और इकतालीस, बिक चुके थे।','Dustbin se, packet mila. Batch number, 417. Shelf par, usi batch ke, 23 packets the. Aur 41, bik chuke the.',1.5),
 N3('d1','इसलिए, food complaint में, पाँच steps याद रखिए। Step one. ध्यान से सुनिए। और thank you कहिए। बहस मत कीजिए।','Isliye, food complaint mein, 5 steps yaad rakhiye. Step one. Dhyaan se suniye. Aur thank you kahiye. Bahas mat kijiye.',1.3),
 N3('d2','Step two. Product, और bill, संभालकर रखिए। Product को, कभी मत फेंकिए।','Step two. Product, aur bill, sambhaalkar rakhiye. Product ko, kabhi mat phenkiye.',.9),
 N3('d3','Step three. Batch number, और expiry date लिखिए।','Step three. Batch number, aur expiry date likhiye.',.8),
 N3('d4','Step four. Supervisor को, उसी time बताइए।','Step four. Supervisor ko, usi time bataiye.',.8),
 N3('d5','और step five. उसी batch के, सारे packets, shelf से हटाइए। जब तक, supervisor का decision न आए।','Aur step five. Usi batch ke, saare packets, shelf se hataiye. Jab tak, supervisor ka decision na aaye.',.9),
 N4('e1','उस रात, team ने, loyalty list से, इकतालीस घरों को call किया। कंपनी को भी बताया।','Us raat, team ne, loyalty list se, 41 gharon ko call kiya. Company ko bhi bataya.',1.4),
 N4('e2','और सबसे पहला call, कविता को था।','Aur sabse pehla call, Kavita ko tha.',1.2),
 P2('p3','कविता जी, thank you. आपकी वजह से, आज, इकतालीस घर safe हैं।','Kavita ji, thank you. Aapki vajah se, aaj, 41 ghar safe hain.',1.0),
 N5('g1','अपने colleague के साथ, एक role play कीजिए। एक customer, ख़राब milk लेकर आए हैं। पाँचों steps, पूरे कीजिए।','Apne colleague ke saath, ek role play kijiye. Ek customer, kharaab milk lekar aaye hain. Paanchon steps, poore kijiye.',1.8),
 N5('g2','Refund, एक customer की help करता है। Batch number, सबकी।','Refund, ek customer ki help karta hai. Batch number, sabki.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","priya":"FFmp1h1BMl0iVHA0JxrI","kavita":"EPxOXSi3HI8SSCmHimu3","vikram":"qDuRKMlYmrm8trt5QyBn"}
TAG={'a1':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[serious] ','c2':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[calm] ','g1':'[confident] ','g2':'[warmly] ','k1':'[serious] ','p1':'[calm] ','p2':'[serious] ','p3':'[warmly] ','w1':'[calm] ','w2':'[serious] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
KV=lambda *m,**k: who_('kavita',*m,**k)
C2=lambda l,k,p: [KV((far(l),k)),PR((far(l),p))]
V2=lambda l,v,p: [VK((far(l),v)),PR((far(l),p))]
SHOTS=[
 # a number in the dustbin
 shot({'at':'a1'},'bin8',(1,1.12),'52% 40%'),
 shot(A('a1','और',-.20),'card8',(1,1.05),'50% 52%',[st('ho0',far('a1'))]),
 shot(A('b1',pad=-.75),'des8',(1,1.04),'50% 42%',C2('b1','worry','calm'),fade=True),
 shot(A('b1','packet',-.35),'des8',(1.09,1.14),'40% 60%',C2('b1','worry','calm')),
 shot(A('k1',pad=-.50),'des8',(1.04,1.07),'26% 38%',C2('k1','worry','calm')),
 shot(A('k1','पर',-.20),'des8',(1,1.03),'50% 42%',C2('k1','sad','worry')),
 shot(A('k1','मेरी',-.20),'des8',(1.07,1.11),'26% 36%',C2('k1','sad','worry')),
 shot(A('b2',pad=-.60),'des8',(1.03,1.06),'70% 40%',C2('b2','calm','warm')),
 shot(A('b2','और',-.20),'bin8',(1.05,1.12),'52% 42%'),
 shot(A('b3',pad=-.50),'des8',(1,1.03),'50% 42%',[st('nomilk',far('b3')),*C2('b3','smile','smile')]),
 # where is it?
 shot(A('w1',pad=-.75),'vik8',(1.02,1.05),'30% 40%',V2('w1','calm','calm'),fade=True),
 shot(A('p1',pad=-.55),'vik8',(1.05,1.08),'74% 38%',V2('p1','worry','calm')),
 shot(A('w2',pad=-.75),'vik8',(1.04,1.07),'26% 38%',V2('w2','worry','worry')),
 shot(A('w2','अगर',-.20),'vik8',(1,1.04),'50% 42%',[VK((far('w2'),'worry')),PR((far('w2'),'calm'),(A('w2','उसी',.0),'worry'))]),
 shot(A('w2','बाक़ी',-.20),'vik8',(1.07,1.11),'74% 38%',V2('w2','worry','worry')),
 shot(A('c1',pad=-.70),'vik8',(1.09,1.13),'74% 36%',[PR((far('c1'),'worry'))]),
 shot(A('c1','सुबह',-.20),'des8',(1,1.04),'60% 42%',[PR((far('c1'),'calm'))],fade=True),
 shot(A('c1','अपने',-.30),'des8',(1.12,1.18),'52% 70%',[PR((far('c1'),'calm'))]),
 shot(A('p2',pad=-.65),'pcall7',(1,1.03),'50% 42%',[PR((far('p2'),'worry'))]),
 shot(A('p2','उसे',-.20),'pcall7',(1.07,1.11),'50% 38%',[PR((far('p2'),'worry'))]),
 # batch 417
 shot(A('c2',pad=-.75),'bin8',(1.10,1.16),'52% 42%',fade=True),
 shot(A('c2','Batch',-.25),'card8',(1,1.03),'50% 40%',[st('bt0',far('c2'),A('c2','चार',-.05)),st('bt1',A('c2','चार',-.05),A('c2','तेईस',-.05)),st('bt2',A('c2','तेईस',-.05))]),
 shot(A('c2','और',-.20),'card8',(1.04,1.08),'50% 84%',[st('bt2',far('c2'),A('c2','इकतालीस',-.05)),st('bt3',A('c2','इकतालीस',-.05))]),
 # five steps
 shot(A('d1',pad=-.65),'vik8',(1,1.03),'50% 42%',V2('d1','calm','calm')),
 shot(A('d1','Step',-.25),'card8',(1,1.05),'50% 28%',[st('fv0',far('d1'),A('d1','ध्यान',-.10)),st('fv1',A('d1','ध्यान',-.10))]),
 shot(A('d2',pad=-.50),'card8',(1.02,1.05),'50% 42%',[st('fv1',far('d2'),A('d2','Product',-.10)),st('fv2',A('d2','Product',-.10))]),
 shot(A('d2','कभी',-.65),'bin8',(1.0,1.05),'52% 42%'),
 shot(A('d3',pad=-.50),'card8',(1.03,1.06),'50% 58%',[st('fv2',far('d3'),A('d3','Batch',-.05)),st('fv3',A('d3','Batch',-.05))]),
 shot(A('d4',pad=-.45),'card8',(1.04,1.07),'50% 74%',[st('fv3',far('d4'),A('d4','Supervisor',-.05)),st('fv4',A('d4','Supervisor',-.05))]),
 shot(A('d5',pad=-.45),'card8',(1.05,1.09),'50% 90%',[st('fv4',far('d5'),A('d5','उसी',-.05)),st('fv5',A('d5','उसी',-.05))]),
 shot(A('d5','जब',-.20),'vik8',(1.02,1.05),'44% 40%',V2('d5','calm','calm')),
 # forty-one homes
 shot(A('e1',pad=-.75),'card8',(1,1.05),'50% 52%',[st('ho0',far('e1'),A('e1','loyalty',-.05)),st('ho1',A('e1','loyalty',-.05),A('e1','इकतालीस',-.10)),st('ho20',A('e1','इकतालीस',-.10),A('e1','call',-.05)),st('ho41',A('e1','call',-.05))],fade=True),
 shot(A('e1','कंपनी',-.20),'vik8',(1,1.03),'34% 42%',V2('e1','warm','calm')),
 shot(A('p3',pad=-.60),'pcall7',(1,1.03),'50% 42%',[PR((far('p3'),'calm'))]),
 shot(A('p3','आपकी',-.20),'pcall7',(1.06,1.10),'50% 38%',[PR((far('p3'),'calm'))]),
 # yours
 shot(A('g1',pad=-.80),'des8',(1,1.04),'50% 42%',C2('g1','worry','warm'),fade=True),
 shot(A('g1','पाँचों',-.25),'card8',(1,1.05),'50% 50%',[st('fv5',far('g1'))]),
 shot(A('g2',pad=-.50),'des8',(1.02,1.05),'44% 40%',C2('g2','smile','smile')),
 shot(A('g2','Batch',-.25),'card8',(1,1.06),'50% 52%',[st('ho41',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card8','ho0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"When a Customer Complains About Food","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Priya":"Tarini","Kavita":"Kavita","Vikram":"Taksh","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
