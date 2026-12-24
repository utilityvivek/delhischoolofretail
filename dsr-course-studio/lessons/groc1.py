#!/usr/bin/env python3
# Grocery, lesson 1: Date First
# python3 lessons/groc1.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'date-first'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
R1,R2=V('rohit','Rohit','rohit'),V('rohit','Rohit','rohit2');J1,J2=V('sharma','Sharma ji','sharma'),V('sharma','Sharma ji','sharma2')
lines=[
 N1('a1','शर्मा जी, milk का packet, हमेशा shelf के सबसे पीछे से लेते थे। आगे वाला packet, कभी नहीं।','Sharma ji, milk ka packet, hamesha shelf ke sabse peeche se lete the. Aage waala packet, kabhi nahi.',.9),
 N1('a2','उनको लगता था, कि सबसे fresh packet, पीछे होता है।','Unko lagta tha, ki sabse fresh packet, peeche hota hai.',.8),
 N1('a3','पर उस दिन, सबसे पीछे वाला packet, सबसे पुराना था।','Par us din, sabse peeche waala packet, sabse puraana tha.',.9),
 N1('b1','सुबह आठ बजे, नया milk आया था। रोहित जल्दी में था। उसने, नए packets, सबसे आगे रख दिए।','Subah 8 baje, naya milk aaya tha. Rohit jaldi mein tha. Usne, naye packets, sabse aage rakh diye.',1.3),
 N1('b2','इससे, उसके दो minute बच गए।','Isse, uske 2 minute bach gaye.',.7),
 N1('b3','शाम को, शर्मा जी, वही packet लेकर, वापस आए।','Shaam ko, Sharma ji, wahi packet lekar, waapas aaye.',1.2),
 J1('j1','बेटा, आज मेरी पोती का birthday है। खीर बनानी थी। पर milk, ख़राब था।','Beta, aaj meri poti ka birthday hai. Kheer banaani thi. Par milk, kharaab tha.',1.0),
 N2('c1','रोहित ने, packet को ध्यान से देखा। उस पर, चार चीज़ें लिखी थीं। और उसने, एक भी नहीं पढ़ी थी।','Rohit ne, packet ko dhyaan se dekha. Us par, 4 cheezein likhi thin. Aur usne, ek bhi nahi padhi thi.',1.8),
 N2('d1','एक। Packing date. Product, कब pack हुआ।','Ek. Packing date. Product, kab pack hua.',1.2),
 N2('d2','दो। Best before. इस date तक, quality सबसे अच्छी रहती है।','Do. Best before. Is date tak, quality sabse achhi rehti hai.',.7),
 N2('d3','तीन। Use by, या expiry. इस date के बाद, product बेचना, law के ख़िलाफ़ है।','Teen. Use by, ya expiry. Is date ke baad, product bechna, law ke khilaaf hai.',.7),
 N2('d4','और चार। Batch number. यह बताता है, कि packet, किस lot का है।','Aur chaar. Batch number. Yeh batata hai, ki packet, kis lot ka hai.',.7),
 N2('d5','और date, हमेशा इसी order में पढ़िए। पहले दिन, फिर महीना, फिर साल।','Aur date, hamesha isi order mein padhiye. Pehle din, phir mahina, phir saal.',.8),
 N3('e1','अब shelf का rule याद रखिए। FEFO. First expiry, first out. जो product पहले expire होगा, वो सबसे आगे रहेगा।','Ab shelf ka rule yaad rakhiye. FEFO. First expiry, first out. Jo product pehle expire hoga, woh sabse aage rahega.',1.3),
 N3('e2','यानी नया stock आए, तो पहले, पुराने packets आगे लाइए। फिर, नए packets, उनके पीछे रखिए।','Yaani naya stock aaye, toh pehle, puraane packets aage laaiye. Phir, naye packets, unke peeche rakhiye.',.9),
 N3('e3','और जो product, जल्दी expire होने वाला है, उस पर, अपने store का sticker लगाइए। और supervisor को बताइए।','Aur jo product, jaldi expire hone waala hai, us par, apne store ka sticker lagaiye. Aur supervisor ko bataiye.',.9),
 N4('f1','अगली सुबह, रोहित ने, एक-एक date पढ़ी। दो minute नहीं, सात minute लगे।','Agli subah, Rohit ne, ek-ek date padhi. 2 minute nahi, 7 minute lage.',1.4),
 N4('f2','शर्मा जी आए। और उनका हाथ, फिर सबसे पीछे गया।','Sharma ji aaye. Aur unka haath, phir sabse peeche gaya.',1.1),
 R1('r1','शर्मा जी, आज आप, कोई भी packet लीजिए। हर packet की date, मैंने ख़ुद पढ़ी है।','Sharma ji, aaj aap, koi bhi packet leejiye. Har packet ki date, maine khud padhi hai.',.8),
 N4('f3','उस दिन, शर्मा जी ने, पहली बार, आगे वाला packet लिया।','Us din, Sharma ji ne, pehli baar, aage waala packet liya.',2.0),
 J2('j2','आज, खीर ज़रूर बनेगी।','Aaj, kheer zaroor banegi.',1.0),
 N5('g1','आज, एक shelf चुनिए। और उसके, तीन सबसे पुराने products ढूँढिए। जिनकी date, सबसे पहले आएगी।','Aaj, ek shelf chuniye. Aur uske, 3 sabse puraane products dhoondhiye. Jinki date, sabse pehle aayegi.',1.8),
 N5('g2','और देखिए, कि वो आगे हैं, या पीछे।','Aur dekhiye, ki woh aage hain, ya peeche.',.9),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","rohit":"e7ZLhtmSbbkWc2nP51X6","sharma":"PboFIQ6kckfADmG3UQYF"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[serious] ','d4':'[confident] ','d5':'[calm] ','e1':'[confident] ','e2':'[confident] ','e3':'[confident] ','f1':'[calm] ','f2':'[calm] ','f3':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','j1':'[calm] ','j2':'[warmly] ','r1':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
SJ=lambda *m,**k: who_('sharmaji',*m,**{'as':'sharma',**k})
DR=lambda l,r,s: [RO((far(l),r)),SJ((far(l),s))]
SHOTS=[
 # the one at the back
 shot({'at':'a1'},'dai1',(1,1.05),'60% 42%',[SJ((far('a1'),'calm'))]),
 shot(A('a1','आगे',-.20),'she1',(1.55,1.62),'4% 72%'),
 shot(A('a2',pad=-.50),'dai1',(1.05,1.10),'74% 38%',[SJ((far('a2'),'smile'))]),
 shot(A('a3',pad=-.60),'she1',(1.04,1.10),'60% 45%'),
 shot(A('a3','सबसे',-.15,n=2),'she1',(1.22,1.34),'78% 36%'),
 shot(A('b1',pad=-.80),'dai1',(1,1.04),'30% 42%',[RO((far('b1'),'calm'))],fade=True),
 shot(A('b1','उसने',-.20),'she1',(1.08,1.02),'22% 62%'),
 shot(A('b2',pad=-.45),'dai1',(1.06,1.10),'26% 38%',[RO((far('b2'),'smile'))],[chip(A('b2','दो',.0),'2 minute')]),
 shot(A('b3',pad=-.70),'dai1',(1,1.04),'50% 42%',[st('pk',far('b3')),*DR('b3','calm','sad')],fade=True),
 shot(A('j1',pad=-.45),'dai1',(1.04,1.07),'74% 38%',[st('pk',far('j1')),RO((far('j1'),'calm')),SJ((far('j1'),'warm'),(A('j1','खीर',-.1),'sad'))]),
 shot(A('j1','खीर',-.20),'dai1',(1,1.03),'50% 42%',[st('pk',far('j1')),*DR('j1','sad','sad')]),
 shot(A('j1','ख़राब',-.05),'dai1',(1.08,1.12),'25% 36%',[st('pk',far('j1')),*DR('j1','sad','sad')]),
 # four things on one packet
 shot(A('c1',pad=-.55),'pac1',(1,1.06),'50% 48%'),
 shot(A('c1','और',-.25),'dai1',(1.05,1.10),'26% 38%',[st('pk',far('c1')),RO((far('c1'),'sad'))]),
 shot(A('d1',pad=-.60),'pac1',(1.06,1.12),'50% 40%',[st('lb1',A('d1','Packing',-.05))]),
 shot(A('d2',pad=-.40),'pac1',(1.10,1.14),'50% 48%',[st('lb1',far('d2'),A('d2','Best',-.05)),st('lb2',A('d2','Best',-.05))]),
 shot(A('d3',pad=-.40),'pac1',(1.12,1.18),'50% 62%',[st('lb2',far('d3'),A('d3','Use',-.05)),st('lb3',A('d3','Use',-.05))]),
 shot(A('d3','product',-.20),'pac1',(1.24,1.32),'50% 64%',[st('lb3',far('d3'))]),
 shot(A('d4',pad=-.40),'pac1',(1.14,1.18),'50% 78%',[st('lb3',far('d4'),A('d4','Batch',-.05)),st('lb4',A('d4','Batch',-.05))]),
 shot(A('d5',pad=-.45),'pac1',(1.10,1.14),'50% 62%',[st('lb3',far('d5'))]),
 shot(A('d5','पहले',-.20),'card1',(1,1.05),'50% 45%',[st('dm0',far('d5'),A('d5','दिन',-.10)),st('dm1',A('d5','दिन',-.10),A('d5','महीना',-.10)),st('dm2',A('d5','महीना',-.10),A('d5','साल',-.10)),st('dm3',A('d5','साल',-.10))]),
 # the rule of the shelf
 shot(A('e1',pad=-.65),'dai1',(1,1.03),'34% 42%',[RO((far('e1'),'calm'))]),
 shot(A('e1','FEFO',-.20),'card1',(1,1.05),'50% 45%',[st('fe0',far('e1'),A('e1','First',-.05)),st('fe1',A('e1','First',-.05))]),
 shot(A('e1','जो',-.20),'she1',(1.02,1.10),'24% 60%',[st('ok',far('e1'))]),
 shot(A('e2',pad=-.50),'card1',(1,1.03),'50% 40%',[st('df0',far('e2'),A('e2','पुराने',-.10)),st('df1',A('e2','पुराने',-.10))]),
 shot(A('e2','फिर',-.20),'card1',(1.04,1.08),'50% 55%',[st('df1',far('e2'),A('e2','नए',-.10)),st('df2',A('e2','नए',-.10))]),
 shot(A('e3',pad=-.50),'card1',(1.04,1.09),'50% 80%',[st('df2',far('e3'),A('e3','expire',-.10)),st('df3',A('e3','expire',-.10))]),
 shot(A('e3','supervisor',-.45),'dai1',(1,1.04),'34% 42%',[RO((far('e3'),'calm'))]),
 # seven minutes
 shot(A('f1',pad=-.85),'dai1',(1,1.04),'34% 42%',[RO((far('f1'),'calm'))],fade=True),
 shot(A('f1','दो',-.25),'she1',(1,1.06),'40% 50%',[st('ok',far('f1'))],[chip(A('f1','सात',.0),'7 minute')]),
 shot(A('f2',pad=-.65),'dai1',(1,1.03),'50% 42%',DR('f2','warm','calm')),
 shot(A('f2','और',-.20),'she1',(1.12,1.22),'76% 38%',[st('ok',far('f2'))]),
 shot(A('r1',pad=-.55),'dai1',(1.04,1.07),'28% 38%',DR('r1','warm','calm')),
 shot(A('r1','हर',-.20),'dai1',(1,1.04),'50% 42%',[RO((far('r1'),'warm')),SJ((far('r1'),'calm'),(A('r1',E,-.8),'warm'))]),
 shot(A('f3',pad=-1.10),'dai1',(1.05,1.09),'74% 38%',[RO((far('f3'),'warm')),SJ((far('f3'),'warm'))]),
 shot(A('f3','पहली',-.25),'she1',(1.10,1.20),'16% 66%',[st('ok',far('f3'))]),
 shot(A('j2',pad=-.55),'dai1',(1,1.04),'56% 42%',[st('pk',far('j2')),*DR('j2','smile','smile')]),
 # yours
 shot(A('g1',pad=-.85),'she1',(1,1.04),'40% 50%',[st('ok',far('g1'))],fade=True),
 shot(A('g1','और',-.20),'card1',(1,1.05),'50% 48%',[st('ts0',far('g1'),A('g1','तीन',-.05)),st('ts1',A('g1','तीन',-.05),A('g1','पुराने',-.05)),st('ts2',A('g1','पुराने',-.05),A('g1','ढूँढिए',-.10)),st('ts3',A('g1','ढूँढिए',-.10))]),
 shot(A('g2',pad=-.45),'she1',(1.10,1.0),'50% 48%',[st('ok',far('g2'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card1','dm0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Date First","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Rohit":"Niraj","Sharma ji":"Sanjay","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
