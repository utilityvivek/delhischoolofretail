#!/usr/bin/env python3
# Respect at Work, lesson 3: When the Person Is a Customer
# python3 lessons/resp3.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'customer-line'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
T1,T2=V('ritu','Ritu','ritu'),V('ritu','Ritu','ritu2');H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2');M1=V('meera','Meera','meera')
lines=[
 N1('a1','इस store में, कभी-कभी, कोई पूछता है। Blue file, कहाँ है?','Is store mein, kabhi-kabhi, koi poochta hai. Blue file, kahan hai?',.9),
 N1('a2','और अजीब बात यह है, कि इस store में, कोई blue file है ही नहीं।','Aur ajeeb baat yeh hai, ki is store mein, koi blue file hai hi nahi.',.8),
 N1('b1','एक customer था। वो हर Saturday, सिर्फ़ रितु के counter पर आता था।','Ek customer tha. Woh har Saturday, sirf Ritu ke counter par aata tha.',1.3),
 N1('b2','वो महँगे products ख़रीदता था। पर बात, products की कम, और रितु के looks की, ज़्यादा करता था।','Woh mehnge products khareedta tha. Par baat, products ki kam, aur Ritu ke looks ki, zyada karta tha.',.8),
 N1('b3','रितु को, बहुत बुरा लगता था। पर उसका bill, अड़तीस हज़ार रुपये का था। तो वो, चुप रही।','Ritu ko, bahut bura lagta tha. Par uska bill, 38,000 rupaye ka tha. Toh woh, chup rahi.',.8),
 N1('b4','तीसरे Saturday, उसने, रितु का personal number माँगा। और चौथे Saturday, रितु ने, leave ले ली।','Teesre Saturday, usne, Ritu ka personal number maanga. Aur chauthe Saturday, Ritu ne, leave le li.',.9),
 H1('h1','रितु, आपको Saturday की shift से problem है? या किसी customer से?','Ritu, aapko Saturday ki shift se problem hai? Ya kisi customer se?',1.5),
 T1('t1','Sir, उनकी sale, बहुत बड़ी है।','Sir, unki sale, bahut badi hai.',1.6),
 H1('h2','Sale का target, आपका है। पर आपकी safety, मेरी duty है।','Sale ka target, aapka hai. Par aapki safety, meri duty hai.',1.2),
 N2('c1','Law भी, यही कहता है। Store में आने वाले लोगों से भी, staff को safe रखना, employer की duty है।','Law bhi, yahi kehta hai. Store mein aane waale logon se bhi, staff ko safe rakhna, employer ki duty hai.',1.2),
 N2('d1','उस दिन, team ने, तीन steps बनाए। Step one. दो step पीछे आ जाइए। Counter, बीच में रखिए।','Us din, team ne, 3 steps banaye. Step one. 2 step peeche aa jaaiye. Counter, beech mein rakhiye.',1.0),
 N2('d2','Step two. Code word. Blue file, कहाँ है? यह सुनते ही, आपका colleague, आपके पास आ जाएगा।','Step two. Code word. Blue file, kahan hai? Yeh sunte hi, aapka colleague, aapke paas aa jaayega.',.8),
 N2('d3','Step three. आप वहाँ से चले जाइए। अब, customer से, supervisor बात करेंगे।','Step three. Aap wahan se chale jaaiye. Ab, customer se, supervisor baat karenge.',.8),
 N3('e1','अगले Saturday, वो फिर आया। और उसने, फिर वही बातें शुरू कीं।','Agle Saturday, woh phir aaya. Aur usne, phir wahi baatein shuru kin.',1.4),
 T2('t2','प्रिया, blue file, कहाँ है?','Priya, blue file, kahan hai?',1.0),
 N3('e2','सात seconds में, प्रिया वहाँ थी। रितु, stock room में थी। और customer के सामने, हरप्रीत सर थे।','7 seconds mein, Priya wahan thi. Ritu, stock room mein thi. Aur customer ke saamne, Harpreet sir the.',.8),
 H2('h3','Sir, हमारी team से, respect से बात कीजिए। नहीं तो, हम आपको serve नहीं कर पाएँगे।','Sir, hamari team se, respect se baat kijiye. Nahi toh, hum aapko serve nahi kar paayenge.',.8),
 N3('e3','वो, बिना कुछ ख़रीदे, चला गया। उस counter पर, उस शाम, sale zero थी।','Woh, bina kuch khareede, chala gaya. Us counter par, us shaam, sale zero thi.',1.2),
 N4('e4','पर एक और customer ने, सब कुछ देखा था।','Par ek aur customer ne, sab kuch dekha tha.',1.8),
 M1('m1','अब मुझे समझ आया, कि मेरी बेटी, अकेले shopping करने, यहीं क्यों आती है।','Ab mujhe samajh aaya, ki meri beti, akele shopping karne, yahin kyun aati hai.',1.0),
 N4('f1','फिर हरप्रीत सर ने, report लिखी। क्या हुआ, कब हुआ, और किसने देखा।','Phir Harpreet sir ne, report likhi. Kya hua, kab hua, aur kisne dekha.',2.3),
 N4('f2','और रितु को बताया, कि अगर वो चाहें, तो committee में, और police में भी, complaint कर सकती हैं। Store, उनकी help करेगा।','Aur Ritu ko bataya, ki agar woh chahen, toh committee mein, aur police mein bhi, complaint kar sakti hain. Store, unki help karega.',.8),
 N5('g1','आज, अपनी team के साथ, एक code word decide कीजिए। ऐसा code word, जो सुनने में, बिल्कुल normal लगे।','Aaj, apni team ke saath, ek code word decide kijiye. Aisa code word, jo sunne mein, bilkul normal lage.',1.6),
 N5('g2','तो, आपके store की blue file, क्या है?','Toh, aapke store ki blue file, kya hai?',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","harpreet":"jY0hmAM0C7rB85PzKWFO","meera":"eBGZ6ogyEfEpTLS0qE9E"}
TAG={'a1':'[calm] ','a2':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','b4':'[serious] ','c1':'[confident] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','e1':'[serious] ','e2':'[calm] ','e3':'[calm] ','e4':'[calm] ','f1':'[calm] ','f2':'[confident] ','g1':'[confident] ','g2':'[warmly] ','h1':'[warmly] ','h2':'[calm] ','h3':'[serious] ','t1':'[calm] ','t2':'[calm] ','m1':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
HR=lambda l,h,r: [HA((far(l),h)),RT((far(l),r))]
SHOTS=[
 # a file that does not exist
 shot({'at':'a1'},'rit3',(1,1.05),'60% 42%',[RT((far('a1'),'calm'))],[chip(A('a1','Blue',.0),'Blue file, kahan hai?')]),
 shot(A('a2',pad=-.45),'nikst',(1,1.05),'50% 45%',[NK((far('a2'),'calm'))]),
 # every Saturday
 shot(A('b1',pad=-.75),'rit3',(1,1.04),'50% 42%',[RT((far('b1'),'smile')),MAN],[chip(A('b1','Saturday',.0),'Har Saturday')],fade=True),
 shot(A('b2',pad=-.45),'rit3',(1.03,1.05),'60% 40%',[RT((far('b2'),'smile'),(A('b2','रितु',.0),'worry')),MAN]),
 shot(A('b3',pad=-.45),'hr3',(1.10,1.14),'88% 34%',[RT((far('b3'),'sad'))]),
 shot(A('b3','पर',-.20),'rit3',(1.03,1.06),'62% 40%',[RT((far('b3'),'worry'),(A('b3','चुप',-.1),'smile')),MAN],[chip(A('b3','अड़तीस',.0),'₹38,000')]),
 shot(A('b4',pad=-.50),'card3',(1,1.05),'50% 55%',[st('sd2',far('b4'),A('b4','तीसरे',.10)),st('sd3',A('b4','तीसरे',.10),A('b4','चौथे',-.05)),st('sd4',A('b4','चौथे',-.05))]),
 # one question
 shot(A('h1',pad=-.80),'hr3',(1,1.05),'50% 42%',HR('h1','calm','worry'),fade=True),
 shot(A('t1',pad=-1.10),'hr3',(1.08,1.12),'82% 36%',HR('t1','calm','sad')),
 shot(A('h2',pad=-.55),'hr3',(1.06,1.10),'20% 36%',HR('h2','warm','worry')),
 shot(A('c1',pad=-.60),'card3',(1,1.05),'50% 55%',[st('lw0',far('c1'),A('c1','Store',-.05)),st('lw1',A('c1','Store',-.05),A('c1','आने',-.05)),st('lw2',A('c1','आने',-.05),A('c1','लोगों',-.05)),st('lw3',A('c1','लोगों',-.05))]),
 # three steps
 shot(A('d1',pad=-.55),'card3',(1,1.03),'50% 38%',[st('sq0',far('d1'),A('d1','one',-.10)),st('sq1',A('d1','one',-.10))]),
 shot(A('d1','Counter',-.25),'rit3',(1,1.03),'50% 45%',[RT((far('d1'),'calm')),MAN]),
 shot(A('d2',pad=-.40),'card3',(1.02,1.05),'50% 50%',[st('sq1',far('d2'),A('d2','two',-.10)),st('sq2',A('d2','two',-.10),A('d2','Blue',-.10)),st('cw1',A('d2','Blue',-.10))]),
 shot(A('d2','यह',-.20),'rit3',(1,1.04),'70% 42%',[st('two',far('d2')),PR((far('d2'),'warm')),RT((far('d2'),'calm'))]),
 shot(A('d3',pad=-.40),'card3',(1.02,1.05),'50% 78%',[st('sq2',far('d3'),A('d3','three',-.10)),st('sq3',A('d3','three',-.10))]),
 shot(A('d3','अब',-.25),'har3',(1,1.05),'55% 42%',[HA((far('d3'),'calm'))]),
 # Saturday again
 shot(A('e1',pad=-.75),'rit3',(1,1.05),'50% 42%',[RT((far('e1'),'calm'),(A('e1','वही',-.1),'worry')),MAN],fade=True),
 shot(A('t2',pad=-.50),'rit3',(1.03,1.06),'66% 38%',[RT((far('t2'),'calm')),MAN]),
 shot(A('e2',pad=-.45),'rit3',(1,1.05),'60% 42%',[st('two',far('e2')),PR((far('e2'),'calm')),RT((far('e2'),'calm')),MAN],[chip(A('e2','सात',.0),'7 seconds')]),
 shot(A('e2','और',-.25),'har3',(1,1.04),'50% 42%',[HA((far('e2'),'calm')),MAN]),
 shot(A('h3',pad=-.35),'har3',(1.04,1.08),'62% 38%',[HA((far('h3'),'calm'),(A('h3','respect',.0),'stern')),MAN]),
 shot(A('h3','नहीं',-.20),'har3',(1,1.03),'50% 42%',[HA((far('h3'),'stern')),MAN]),
 shot(A('e3',pad=-.60),'har3',(1,1.03),'50% 42%',[HA((far('e3'),'calm'))]),
 shot(A('e3','उस',-.20),'card3',(1,1.05),'50% 60%',[st('zs1',far('e3'),A('e3','zero',-.10)),st('zs2',A('e3','zero',-.10))]),
 # who was watching
 shot(A('e4',pad=-.95),'mee3',(1,1.03),'50% 42%',[MM((far('e4'),'calm')),HA((far('e4'),'calm'))],fade=True),
 shot(A('m1',pad=-.45),'mee3',(1.05,1.10),'24% 36%',[MM((far('m1'),'warm')),HA((far('m1'),'calm'),(A('m1','बेटी',.0),'warm'))]),
 shot(A('m1',E,.15),'mee3',(1.04,1.07),'76% 36%',[MM((far('m1'),'smile')),HA((far('m1'),'smile'))]),
 shot(A('f1',pad=-.60),'card3',(1,1.05),'50% 48%',[st('rq0',far('f1'),A('f1','क्या',-.05)),st('rq1',A('f1','क्या',-.05),A('f1','कब',-.05)),st('rq2',A('f1','कब',-.05),A('f1','किसने',-.05)),st('rq3',A('f1','किसने',-.05)),pen(A('f1','report',-.1,x=60,y=-60,dur=.6),A('f1','कब',-.1,x=40,y=70,dur=.4),A('f1',E,.1,x=860,y=460,dur=.8))]),
 shot(A('f2',pad=-.45),'hr3',(1,1.03),'50% 42%',HR('f2','warm','calm')),
 shot(A('f2','committee',-.25),'card3',(1,1.04),'50% 48%',[st('cp1',far('f2'),A('f2','police',-.05)),st('cp2',A('f2','police',-.05),A('f2','Store',-.05)),st('cp3',A('f2','Store',-.05))]),
 # yours
 shot(A('g1',pad=-.75),'askteam',(1,1.04),'50% 42%',[who_(n,(far('g1'),'smile')) for n in ('rohit','ritu','priya','nikhilstaff')],fade=True),
 shot(A('g1','ऐसा',-.20),'card3',(1,1.05),'50% 45%',[st('cb0',far('g1'))]),
 shot(A('g2',pad=-.55),'rit3',(1,1.06),'62% 42%',[RT((far('g2'),'smile'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card3','sd2')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"When the Person Is a Customer","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Ritu":"Shivani","Harpreet":"Jiten","Meera":"Gauri","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
