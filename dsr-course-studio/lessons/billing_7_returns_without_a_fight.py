#!/usr/bin/env python3
# Billing Without Losses, lesson 7: Returns Without a Fight
# python3 lessons/billing_7_returns_without_a_fight.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'returns-without-a-fight'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
P1,P2=V('priya','Priya','priya'),V('priya','Priya','priya2');S1,S2=V('sneha','Sneha','sneha'),V('sneha','Sneha','sneha2');K=V('vikram','Vikram','vikram');C=V('kavita','Kavita','kavita')
lines=[
 N1('a1','यह lamp, दो बार बिका।','Yeh lamp, 2 baar bika.',.9),
 N1('a2','पहली बार, यह स्नेहा के घर गया। दूसरी बार, एक बच्ची के study table पर।','Pehli baar, yeh Sneha ke ghar gaya. Doosri baar, ek bachchi ke study table par.',.7),
 N1('a3','और दोनों बार, इसमें एक ही problem थी।','Aur dono baar, isme ek hi problem thi.',.8),
 N1('b1','शनिवार की शाम, स्नेहा यह lamp return करने आईं।','Shanivaar ki shaam, Sneha yeh lamp return karne aayin.',1.3),
 S1('s1','यह lamp बार-बार बंद हो जाता है। और इसकी wire, बहुत गर्म हो जाती है।','Yeh lamp baar-baar band ho jaata hai. Aur iski wire, bahut garam ho jaati hai.',.7),
 P1('p1','सॉरी मैडम। वो notice देखिए। No exchange, no refund.','Sorry madam. Woh notice dekhiye. No exchange, no refund.',.6),
 N1('b2','Argument बढ़ता गया, और क्यू भी। आख़िर में प्रिया ने पैसे लौटा दिए। पर return form में, reason नहीं लिखा।','Argument badhta gaya, aur queue bhi. Aakhir mein Priya ne paise lauta diye. Par return form mein, reason nahi likha.',.9),
 N1('b3','Lamp दिखने में नया था। किसी ने उसे, वापस शेल्फ़ पर रख दिया।','Lamp dikhne mein naya tha. Kisi ne use, wapas shelf par rakh diya.',.9),
 N2('b4','अगले दिन, कविता जी ने वही lamp ख़रीदा। अपनी बेटी के exams के लिए।','Agle din, Kavita ji ne wahi lamp khareeda. Apni beti ke exams ke liye.',1.2),
 N2('c1','रात को, विक्रम सर returns चेक कर रहे थे।','Raat ko, Vikram sir returns check kar rahe the.',1.4),
 K('v1','प्रिया, स्नेहा जी ने वो lamp क्यों return किया था?','Priya, Sneha ji ne woh lamp kyon return kiya tha?',.7),
 P1('p2','सर, उसकी wire गर्म हो रही थी।','Sir, uski wire garam ho rahi thi.',.8),
 K('v2','तो वो lamp, अभी कहाँ है?','Toh woh lamp, abhi kahan hai?',1.1),
 P1('p3','कविता मैडम, please उस lamp को अभी switch off कर दीजिए।','Kavita madam, please us lamp ko abhi switch off kar dijiye.',3.0),
 N2('c2','कुछ सेकंड, phone पर कोई आवाज़ नहीं आई।','Kuch second, phone par koi awaaz nahi aayi.',1.0),
 C('k1','मेरी बेटी, अभी उसी lamp से पढ़ रही थी।','Meri beti, abhi usi lamp se padh rahi thi.',2.5),
 N2('c3','उस रात, सब safe रहे। पर एक reason न लिखने से, बहुत बड़ा नुक़सान हो सकता था।','Us raat, sab safe rahe. Par ek reason na likhne se, bahut bada nuksaan ho sakta tha.',1.6),
 N3('d1','Return का सही तरीक़ा याद रखिए। Step one. बिल और प्रोडक्ट, दोनों माँगिए। बिल न हो, तो mobile number से POS में search कीजिए।','Return ka sahi tareeka yaad rakhiye. Step one. Bill aur product, dono maangiye. Bill na ho, toh mobile number se POS mein search kijiye.',1.4),
 N3('d2','Step two. Problem पूछिए, और reason form में लिखिए। Step three. Supervisor का approval लीजिए।','Step two. Problem poochiye, aur reason form mein likhiye. Step three. Supervisor ka approval lijiye.',.9),
 N3('d3','Step four. Return आए हुए प्रोडक्ट, तीन अलग lots में रखिए। Sell again. Damaged. और back to supplier. Defective प्रोडक्ट, शेल्फ़ पर कभी नहीं जाता।','Step four. Return aaye hue product, 3 alag lots mein rakhiye. Sell again. Damaged. Aur back to supplier. Defective product, shelf par kabhi nahi jaata.',.9),
 N3('d4','और वो notice? कस्टमर का सिर्फ़ मन बदल जाए, तो store की policy चलती है। पर प्रोडक्ट defective हो, तो consumer law के हिसाब से, उसे वापस लेने से मना करना ग़लत है।','Aur woh notice? Customer ka sirf mann badal jaaye, toh store ki policy chalti hai. Par product defective ho, toh consumer law ke hisaab se, use wapas lene se mana karna galat hai.',1.2),
 N4('e1','एक महीने बाद, स्नेहा फिर आईं। एक kettle के साथ, पर बिल के बिना।','Ek mahine baad, Sneha phir aayin. Ek kettle ke saath, par bill ke bina.',1.6),
 P2('p4','कोई बात नहीं, मैडम। अपना mobile number बता दीजिए। और यह बताइए, problem क्या है?','Koi baat nahi, madam. Apna mobile number bata dijiye. Aur yeh bataiye, problem kya hai?',.7),
 S2('s2','आज तो मैं, argument के लिए ready होकर आई थी।','Aaj toh main, argument ke liye ready hokar aayi thi.',.9),
 N4('f1','पाँच मिनट में, return पूरा हो गया। और दीवार का notice भी, अब बदल चुका था।','5 minute mein, return poora ho gaya. Aur deewar ka notice bhi, ab badal chuka tha.',1.7),
 N4('g1','अपनी अगली शिफ़्ट पर, कलीग के साथ role play कीजिए। एक return, बिल के साथ। और एक, बिल के बिना।','Apni agli shift par, colleague ke saath role play kijiye. Ek return, bill ke saath. Aur ek, bill ke bina.',1.8),
 N4('g2','और हर बार, यह ज़रूर पूछिए। Problem क्या है?','Aur har baar, yeh zaroor poochiye. Problem kya hai?',.9),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","priya":"FFmp1h1BMl0iVHA0JxrI","sneha":"xccfcojYYGnqTTxwZEDU","vikram":"qDuRKMlYmrm8trt5QyBn","kavita":"EPxOXSi3HI8SSCmHimu3"}
TAG={'a1':'[calm] ','a3':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','b4':'[calm] ','c1':'[calm] ','c2':'[serious] ','c3':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','e1':'[calm] ','f1':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','s1':'[serious] ','s2':'[warmly] ','p1':'[confident] ','p2':'[calm] ','p3':'[serious] ','p4':'[warmly] ','v1':'[calm] ','v2':'[serious] ','k1':'[calm] '}
record(SLUG, lines, VO, TAG)
far=lambda at: A(at,pad=-3); Q4=['nikhil','sharmaji','meera','sneha','anjali']; line=lambda *m: [who_(n,*m) for n in ('nikhil','arjun','meera','kavita','anjali')]
PR=lambda *m,**k: who_('priya',*m,**k); SN=lambda *m,**k: who_('sneha',*m,**k); VK=lambda *m,**k: who_('vikram',*m,**k); KA=lambda *m,**k: who_('kavita',*m,**k)
blink=lambda n,c,ts: [st(n,{**c,('pad' if 'w' in c else 'delay'):round(c.get('pad' if 'w' in c else 'delay',0)+a,2)},{**c,('pad' if 'w' in c else 'delay'):round(c.get('pad' if 'w' in c else 'delay',0)+b,2)}) for a,b in ts]
SHOTS=[
 # sold twice
 shot({'at':'a1'},'lampc',(1,1.04),'40% 45%',[st('on',A('a1',pad=-.3))]),
 shot(A('a2',pad=-.35),'sneha',(1,1.04),'50% 42%',[SN((far('a2'),'warm'))]),
 shot(A('a2','दूसरी',-.20),'study',(1,1.06),'45% 50%'),
 shot(A('a3',pad=-.40),'study',(1.08,1.18),'40% 40%',[st('hot',A('a3','एक',-.05))]),
 # the argument
 shot(A('b1',pad=-.80),'meetsp',(1,1.04),'50% 45%',[PR((far('b1'),'calm')),SN((far('b1'),'worry'))],fade=True),
 shot(A('s1',pad=-.40),'sneha',(1,1.04),'50% 42%',[SN((far('s1'),'worry'))]),
 shot(A('s1','बार-बार',-.20),'lampc',(1.02,1.08),'40% 45%',[*blink('on',A('s1','बार-बार',-.2),[(-.1,.35),(.55,.70),(.95,1.45),(1.60,1.75)]),st('hot',A('s1','wire',-.05))]),
 shot(A('p1',pad=-.40),'serve7',(1,1.03),'50% 38%',[PR((far('p1'),'calm'),(A('p1','No',-.2),'stern'),seqs=[G('g','p1','notice',-.15)])]),
 shot(A('p1','No',-.20),'notice',(1,1.08),'50% 50%'),
 shot(A('b2',pad=-.45),'meetsp',(1.03,1.06),'50% 42%',[PR((far('b2'),'stern')),SN((far('b2'),'stern'))]),
 shot(A('b2','और',-.20),'line',(1,1.04),'50% 40%',line((far('b2'),'ask'))),
 shot(A('b2','आख़िर',-.20),'meetsp',(1,1.04),'50% 45%',[PR((far('b2'),'calm')),SN((far('b2'),'worry'))]),
 shot(A('b2','पर',-.25),'form7',(1,1.08),'50% 55%',[st('r1',far('b2')),st('bad',A('b2','reason',-.05))]),
 shot(A('b3',pad=-.55),'lampc',(1,1.04),'40% 45%'),
 shot(A('b3','किसी',-.20),'shelf7',(1,1.05),'50% 50%',[st('back',A('b3',E,.05)),thing('put',1100,-40,[A('b3','किसी',-.05,x=8,y=0,dur=1.1),A('b3',E,.05,x=1200,y=60,dur=.8)],[(A('b3',E,.05),'e')],d=.6)]),
 shot(A('b4',pad=-.55),'shelf7',(1.03,1.07),'50% 50%',[st('back',far('b4'),A('b4','वही',-.02)),thing('take',1200,0,[A('b4',pad=-.35,x=8,y=0,dur=.9),A('b4','वही',.25,x=1300,y=-60,dur=1.1)],[(far('b4'),'e'),(A('b4','वही',-.02),'')],d=.6)]),
 shot(A('b4','अपनी',-.20),'study',(1,1.05),'45% 50%'),
 # late that evening
 shot(A('c1',pad=-.75),'duovp',(1,1.03),'46% 42%',[VK((far('c1'),'calm')),PR((far('c1'),'calm'))],fade=True),
 shot(A('c1','returns',-.15),'form7',(1.04,1.10),'50% 58%',[st('bad',far('c1'))]),
 shot(A('v1',pad=-.40),'duovp',(1.03,1.07),'46% 42%',[VK((far('v1'),'calm')),PR((far('v1'),'calm'),(A('v1','return',.2),'worry'))]),
 shot(A('p2',pad=-.55),'pri7',(1,1.05),'52% 42%',[PR((far('p2'),'worry'))]),
 shot(A('v2',pad=-.55),'duovp',(1.08,1.12),'36% 40%',[VK((far('v2'),'stern')),PR((far('v2'),'worry'))]),
 shot(A('v2',E,.25),'shelf7',(1.02,1.10),'50% 50%'),
 shot(A('p3',pad=-1.05),'call7',(1,1.05),'50% 50%',[thing('phone',880,120,[A('p3',pad=-1.05,x=0,y=0,dur=.6)])]),
 shot(A('p3',pad=-.10),'pri7',(1.03,1.09),'52% 42%',[PR((far('p3'),'worry'))]),
 shot(A('p3',E,.20),'study',(1.05,1.12),'40% 42%',[st('hot',far('p3'))]),
 shot(A('c2','phone',-.30),'call7',(1.05,1.10),'50% 45%',[thing('phone')]),
 shot(A('c2',E,.20),'study',(1.14,1.18),'40% 42%',[st('hot',far('c2'),A('c2',E,.85)),st('off',A('c2',E,.85))]),
 shot(A('k1',pad=-.35),'kavn',(1,1.07),'50% 42%',[KA((far('k1'),'worry'),(A('k1','उसी',.0),'sad'))]),
 shot(A('c3',pad=-.85),'pri7',(1,1.05),'52% 42%',[PR((far('c3'),'sad'),(A('c3','safe',.1),'calm'))]),
 shot(A('c3','पर',-.20),'form7',(1.06,1.12),'50% 58%',[st('bad',far('c3'))]),
 # the four steps
 shot(A('d1',pad=-.75),'form7',(1,1.04),'50% 48%',[st('r1',A('d1','दोनों',-.05)),thing('pen',760,420,[A('d1','Step',-.2,x=40,y=-60,dur=.9),A('d1','बिल',.9,n=2,x=900,y=460,dur=.8)],d=.6)],[term(A('d1','Return',.3),'4 steps','Return ka sahi tareeka')],fade=True),
 shot(A('d1','बिल',-.25,n=2),'pos7',(1,1.05),'50% 48%',[st('s1',A('d1','mobile',.0)),st('s2',A('d1','search',.0))]),
 shot(A('d2',pad=-.40),'form7',(1,1.05),'50% 55%',[st('r1',far('d2')),st('r2',A('d2','reason',.1)),st('r3',A('d2','approval',-.05)),thing('pen',760,420,[A('d2','Problem',-.1,x=60,y=30,dur=.8),A('d2','reason',.9,x=900,y=460,dur=.8)],d=.6)]),
 shot(A('d3',pad=-.45),'lots',(1,1.05),'50% 50%',[st('hA',A('d3','Sell',-.05)),st('hB',A('d3','Damaged',-.05)),st('hC',A('d3','back',-.05))]),
 shot(A('d3','Defective',-.25),'lots',(1.10,1.20),'92% 50%',[st('in',A('d3','Defective',.15))]),
 shot(A('d4',pad=-.55),'notice',(1,1.05),'50% 50%'),
 shot(A('d4','कस्टमर',-.20),'serve7',(1,1.05),'50% 38%',[PR((far('d4'),'calm'))],[chip(A('d4','मन',-.1),'Mann badla: store policy')]),
 shot(A('d4','पर',-.20),'lampc',(1,1.08),'40% 45%',[st('hot',far('d4'))],[chip(A('d4','defective',-.1),'Defective: consumer law')]),
 # a month later
 shot(A('e1',pad=-.85),'meetsp',(1,1.05),'50% 45%',[st('ket',far('e1')),PR((far('e1'),'calm')),SN((far('e1'),'stern'))],[chip(A('e1',pad=-.5),'1 mahine baad')],fade=True),
 shot(A('p4',pad=-.40),'serve7',(1,1.05),'50% 38%',[PR((far('p4'),'warm'),seqs=[G('g','p4','अपना',-.15,A('p4','और',-.3))])]),
 shot(A('p4','और',-.20),'pri7',(1.02,1.06),'52% 42%',[PR((far('p4'),'warm'))]),
 shot(A('s2',pad=-.45),'sneha',(1,1.06),'50% 42%',[SN((far('s2'),'warm'))]),
 shot(A('s2',E,.15),'meetsp',(1.03,1.06),'50% 42%',[st('ket',far('s2')),PR((far('s2'),'smile')),SN((far('s2'),'smile'))]),
 shot(A('f1',pad=-.45),'pos7',(1.02,1.06),'50% 48%',[st('s2',far('f1')),st('s3',A('f1','return',-.05))]),
 shot(A('f1','और',-.20),'notice',(1,1.07),'50% 50%',[st('new',A('f1','बदल',-.05))]),
 # your shift
 shot(A('g1',pad=-.65),'duovp',(1,1.04),'50% 42%',[VK((far('g1'),'warm')),PR((far('g1'),'warm'))],fade=True),
 shot(A('g1','एक',-.20),'form7',(1,1.05),'50% 50%',[st('r1',A('g1','बिल',-.05))]),
 shot(A('g1','और',-.15),'pos7',(1,1.04),'50% 48%',[st('s1',A('g1','बिल',-.05,n=2)),st('s2',A('g1','बिना',.1))]),
 shot(A('g2',pad=-.45),'serve7',(1,1.09),'50% 37%',[PR((far('g2'),'warm'),(A('g2',E,.0),'smile'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"Returns Without a Fight","course":"Operations","lessonLabel":"Billing Without Losses","tail":2.4,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Priya":"Tarini","Sneha":"Kanika","Vikram":"Taksh","Kavita":"Kavita","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
