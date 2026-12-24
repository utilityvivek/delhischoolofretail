#!/usr/bin/env python3
# Grocery, lesson 5: Weigh and Price Right
# python3 lessons/groc5.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'weigh-right'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
T1,T2=V('ritu','Ritu','ritu'),V('ritu','Ritu','ritu2');H1=V('harpreet','Harpreet','harpreet')
lines=[
 N1('a1','रितु ने, अड़तालीस रुपये में, एक ख़ाली plastic box ख़रीदा। अपने ही store से। और उसे, पता भी नहीं था।','Ritu ne, 48 rupaye mein, ek khaali plastic box khareeda. Apne hi store se. Aur use, pata bhi nahi tha.',.9),
 N1('b1','Duty ख़त्म हो चुकी थी। और आज रितु, staff नहीं, customer थी। माँ के लिए, आधा kilo काजू लेने थे।','Duty khatm ho chuki thi. Aur aaj Ritu, staff nahi, customer thi. Maa ke liye, aadha kilo kaaju lene the.',1.2),
 N1('b2','Counter पर, एक नए colleague ने, काजू को box में रखा, और box को, scale पर रख दिया। Label print हुआ। रितु घर गई।','Counter par, ek naye colleague ne, kaaju ko box mein rakha, aur box ko, scale par rakh diya. Label print hua. Ritu ghar gayi.',.9),
 N1('b3','घर पर, माँ ने, काजू अपने scale पर रखे। चार सौ साठ gram. चालीस gram कम।','Ghar par, Maa ne, kaaju apne scale par rakhe. 460 gram. 40 gram kam.',1.0),
 T1('t1','माँ, आपका scale ग़लत होगा।','Maa, aapka scale galat hoga.',.8),
 N2('c1','Scale सही था। चालीस gram, उस ख़ाली box का weight था। और काजू, बारह सौ रुपये kilo थे।','Scale sahi tha. 40 gram, us khaali box ka weight tha. Aur kaaju, 1,200 rupaye kilo the.',1.6),
 N2('c2','यानी, अड़तालीस रुपये, सिर्फ़ box के।','Yaani, 48 rupaye, sirf box ke.',.8),
 N2('c3','और तब, रितु को याद आया। आज सुबह, तीस customers के काजू, उसने भी, ऐसे ही weigh किए थे।','Aur tab, Ritu ko yaad aaya. Aaj subah, 30 customers ke kaaju, usne bhi, aise hi weigh kiye the.',1.5),
 T1('t2','तीस customers. चौदह सौ चालीस रुपये।','30 customers. 1,440 rupaye.',1.8),
 H1('h1','अच्छा किया, कि आपने ख़ुद बताया। अब, हर बार, यह चार चीज़ें कीजिए।','Achha kiya, ki aapne khud bataya. Ab, har baar, yeh 4 cheezein kijiye.',1.2),
 N3('d1','एक। Zero देखिए। Scale ख़ाली हो, तो screen पर, zero दिखना चाहिए।','Ek. Zero dekhiye. Scale khaali ho, toh screen par, zero dikhna chahiye.',.9),
 N3('d2','दो। ख़ाली box को, पहले scale पर रखिए। फिर, tare button press कीजिए। Screen, फिर से zero हो जाएगी। अब, product रखिए।','Do. Khaali box ko, pehle scale par rakhiye. Phir, tare button press kijiye. Screen, phir se zero ho jaayegi. Ab, product rakhiye.',.9),
 N3('d3','तीन। Verification stamp देखिए। हर scale को, Legal Metrology department से, time पर verify करवाना ज़रूरी है। Stamp पुराना हो, तो supervisor को बताइए।','Teen. Verification stamp dekhiye. Har scale ko, Legal Metrology department se, time par verify karwana zaroori hai. Stamp puraana ho, toh supervisor ko bataiye.',.9),
 N3('d4','चार। Label मिलाइए। Product का नाम सही है? और एक kilo का price, साफ़ लिखा है?','Chaar. Label milaiye. Product ka naam sahi hai? Aur ek kilo ka price, saaf likha hai?',.9),
 N4('e1','अगले दिन, हरप्रीत सर ने, counter पर, एक notice लगाया। जिन customers ने, कल काजू ख़रीदे थे, उनके extra पैसे, वापस किए जाएँगे।','Agle din, Harpreet sir ne, counter par, ek notice lagaya. Jin customers ne, kal kaaju khareede the, unke extra paise, waapas kiye jaayenge.',1.4),
 N4('e2','ग्यारह लोग आए। और उनमें से नौ ने, पैसे लेकर, उसी दिन, फिर से काजू ख़रीदे।','11 log aaye. Aur unme se 9 ne, paise lekar, usi din, phir se kaaju khareede.',1.0),
 T2('t3','माँ, आपका scale, बिल्कुल सही था।','Maa, aapka scale, bilkul sahi tha.',1.5),
 N5('g1','आज, पाँच products weigh कीजिए। और हर एक का label मिलाइए। नाम, weight, और price.','Aaj, 5 products weigh kijiye. Aur har ek ka label milaiye. Naam, weight, aur price.',1.7),
 N5('g2','और हर customer से पहले, screen पर zero देखिए। Trust, वहीं से शुरू होता है।','Aur har customer se pehle, screen par zero dekhiye. Trust, wahin se shuru hota hai.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','c1':'[serious] ','c2':'[calm] ','c3':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','h1':'[warmly] ','t1':'[calm] ','t2':'[calm] ','t3':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
RH=lambda *m,**k: who_('rituhome',*m,**{'as':'ritu',**k})
CO=lambda l,r,k: [RH((far(l),r)),KR((far(l),k))]
HO=lambda l,m,r: [MA((far(l),m)),RH((far(l),r))]
HR=lambda l,r,h: [RT((far(l),r)),HA((far(l),h))]
SC=lambda l,n: st(n,far(l))
SHOTS=[
 # an empty box for forty-eight rupees
 shot({'at':'a1'},'sca5',(1,1.08),'50% 60%',[SC('a1','box')],[chip(A('a1','अड़तालीस',.0),'₹48')]),
 shot(A('a1','अपने',-.25),'cou5',(1,1.04),'44% 42%',CO('a1','smile','smile')),
 shot(A('b1',pad=-.75),'cou5',(1.04,1.07),'28% 38%',[RH((far('b1'),'smile'))],fade=True),
 shot(A('b1','माँ',-.20),'cou5',(1,1.04),'50% 42%',CO('b1','smile','smile')),
 shot(A('b2',pad=-.60),'cou5',(1.05,1.08),'70% 42%',CO('b2','calm','calm')),
 shot(A('b2','और',-.20),'sca5',(1.02,1.08),'50% 60%',[SC('b2','wrong')]),
 shot(A('b2','Label',-.20),'card5',(1,1.05),'50% 55%',[st('la0',far('b2'))]),
 shot(A('b3',pad=-.75),'hom5',(1,1.04),'44% 42%',HO('b3','calm','smile'),fade=True),
 shot(A('b3','चार',-.25),'kit5',(1,1.10),'50% 70%'),
 shot(A('t1',pad=-.40),'hom5',(1.04,1.07),'74% 38%',HO('t1','calm','calm')),
 # what the box weighed
 shot(A('c1',pad=-.70),'card5',(1,1.04),'50% 36%',[st('bx0',far('c1'),A('c1','चालीस',-.05)),st('bx1',A('c1','चालीस',-.05))]),
 shot(A('c1','और',-.20),'card5',(1.03,1.06),'50% 55%',[st('bx1',far('c1'),A('c1','बारह',-.05)),st('bx2',A('c1','बारह',-.05))]),
 shot(A('c2',pad=-.45),'card5',(1.05,1.10),'50% 84%',[st('bx2',far('c2'),A('c2','अड़तालीस',-.05)),st('bx3',A('c2','अड़तालीस',-.05))]),
 shot(A('c3',pad=-.65),'hom5',(1.05,1.09),'74% 38%',[RH((far('c3'),'worry'))]),
 shot(A('c3','आज',-.20),'har5',(1,1.05),'36% 42%',[RT((far('c3'),'calm'))],[chip(A('c3','तीस',.0),'30 customers')]),
 shot(A('t2',pad=-.65),'har5',(1.04,1.07),'26% 38%',HR('t2','sad','calm'),[chip(A('t2','चौदह',.0),'₹1,440')],fade=True),
 shot(A('h1',pad=-.55),'har5',(1.03,1.05),'70% 40%',HR('h1','worry','warm')),
 shot(A('h1','अब',-.20),'har5',(1,1.03),'50% 42%',HR('h1','calm','calm')),
 # four checks
 shot(A('d1',pad=-.55),'card5',(1,1.04),'50% 32%',[st('st0',far('d1'),A('d1','Zero',-.05)),st('st1',A('d1','Zero',-.05))]),
 shot(A('d1','Scale',-.20),'sca5',(1.16,1.26),'46% 92%'),
 shot(A('d2',pad=-.50),'sca5',(1,1.05),'50% 60%',[SC('d2','box')]),
 shot(A('d2','tare',-.60),'sca5',(1.18,1.26),'66% 92%',[SC('d2','box')]),
 shot(A('d2','Screen',-.20),'sca5',(1.12,1.18),'46% 92%',[st('box',far('d2'),A('d2','zero',-.10)),st('tare',A('d2','zero',-.10))]),
 shot(A('d2','अब',-.20),'sca5',(1.02,1.07),'50% 60%',[SC('d2','right')]),
 shot(A('d3',pad=-.50),'card5',(1.03,1.07),'50% 64%',[st('st2',far('d3'),A('d3','Verification',-.05)),st('st3',A('d3','Verification',-.05))]),
 shot(A('d3','हर',-.20),'sca5',(1.34,1.50),'20% 92%',[],[term(A('d3','Legal',.0),'Legal Metrology','Weight aur measure ka department',A('d3','पुराना',-.55),side='right')]),
 shot(A('d3','पुराना',-.45),'har5',(1,1.04),'50% 42%',HR('d3','calm','calm')),
 shot(A('d4',pad=-.50),'card5',(1.04,1.08),'50% 88%',[st('st3',far('d4'),A('d4','Label',-.05)),st('st4',A('d4','Label',-.05))]),
 shot(A('d4','Product',-.20),'card5',(1,1.05),'50% 42%',[st('la0',far('d4'),A('d4','नाम',-.05)),st('la1',A('d4','नाम',-.05),A('d4','kilo',-.20)),st('la2',A('d4','kilo',-.20))]),
 # a notice on the counter
 shot(A('e1',pad=-.75),'har5',(1,1.04),'56% 42%',HR('e1','calm','warm'),fade=True),
 shot(A('e1','जिन',-.20),'card5',(1,1.06),'50% 48%',[st('nt1',far('e1'))]),
 shot(A('e2',pad=-.55),'cou5',(1,1.05),'62% 42%',[KR((far('e2'),'smile'))],[chip(A('e2','ग्यारह',.0),'11 customers',A('e2','उनमें',-.25))]),
 shot(A('e2','उनमें',-.20),'cou5',(1.07,1.11),'74% 38%',[KR((far('e2'),'smile'))]),
 shot(A('t3',pad=-.70),'hom5',(1.02,1.06),'56% 40%',[MA((far('t3'),'calm'),(A('t3','बिल्कुल',.0),'smile')),RH((far('t3'),'warm'))],fade=True),
 # yours
 shot(A('g1',pad=-.75),'card5',(1,1.04),'50% 48%',[st('fp0',far('g1'),A('g1','products',-.05)),st('fp1',A('g1','products',-.05))],fade=True),
 shot(A('g1','और',-.20),'card5',(1,1.05),'50% 50%',[st('la0',far('g1'),A('g1','नाम',-.05)),st('la1',A('g1','नाम',-.05),A('g1','weight',-.05)),st('la3',A('g1','weight',-.05),A('g1','price',-.05)),st('la2',A('g1','price',-.05))]),
 shot(A('g2',pad=-.55),'sca5',(1.10,1.20),'46% 92%'),
 shot(A('g2','Trust',-.25),'har5',(1,1.04),'50% 42%',HR('g2','warm','warm')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card5','bx0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Weigh and Price Right","course":"Core","lessonLabel":"Grocery","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Ritu":"Shivani","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
