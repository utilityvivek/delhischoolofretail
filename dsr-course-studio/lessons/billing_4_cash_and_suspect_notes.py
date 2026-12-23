#!/usr/bin/env python3
# Billing Without Losses, lesson 4: Cash and Suspect Notes
# python3 lessons/billing_4_cash_and_suspect_notes.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'cash-and-suspect-notes'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
A1,A2=V('neha','Neha','neha'),V('neha','Neha','neha2');H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2');K=V('kavita','Kavita','kavita');J=V('arjun','Arjun','arjun')
lines=[
 N1('a1','इन पाँच नोट्स में से, एक नोट फ़ेक है।','In 5 notes mein se, ek note fake hai.',.9),
 N1('a2','क्या आप उसे पहचान सकते हैं? नेहा भी नहीं पहचान पाई थी।','Kya aap use pehchaan sakte hain? Neha bhi nahi pehchaan paayi thi.',.7),
 N1('b1','कल शाम के रश में, नेहा ने सारे नोट्स बिना चेक किए, ड्रॉअर में रख दिए थे। रात को काउंटिंग के टाइम, एक नोट अलग लगा।','Kal shaam ke rush mein, Neha ne saare notes bina check kiye, drawer mein rakh diye the. Raat ko counting ke time, ek note alag laga.',1.1),
 N1('b2','पाँच सौ रुपये। लगभग उसकी एक दिन की सैलरी।','500 rupaye. Lagbhag uski ek din ki salary.',.7),
 N1('c1','सुबह, कविता जी ने दो हज़ार रुपये दिए। बिल था, चौदह सौ रुपये का।','Subah, Kavita ji ne 2,000 rupaye diye. Bill tha, 1,400 rupaye ka.',1.2),
 K('k1','बाक़ी के पैसे, मेरी बेटी की स्कूल फ़ीस में जाएँगे।','Baaki ke paise, meri beti ki school fees mein jaayenge.',.6),
 N1('c2','नेहा का हाथ, उसी नोट पर रुक गया।','Neha ka haath, usi note par ruk gaya.',.7),
 A1('n1','किसी को पता नहीं चलेगा।','Kisi ko pata nahi chalega.',.7),
 H1('h1','नेहा। वो नोट मुझे दे दीजिए।','Neha. Woh note mujhe de dijiye.',.9),
 N2('c3','कविता जी को दूसरा नोट मिला। और हरप्रीत सर ने, नेहा को अपनी एक पुरानी मिस्टेक बताई।','Kavita ji ko doosra note mila. Aur Harpreet sir ne, Neha ko apni ek puraani mistake bataayi.',1.2),
 H1('h2','दस साल पहले, मैंने भी एक फ़ेक नोट आगे पास कर दिया था। उस पर, ब्लू इंक का एक मार्क था।','10 saal pehle, maine bhi ek fake note aage pass kar diya tha. Us par, blue ink ka ek mark tha.',.9),
 H1('h3','तीन दिन बाद, वही नोट मेरी माँ के पास था। वो मेडिकल स्टोर पर, अपनी दवाई ख़रीद रही थीं।','3 din baad, wahi note meri Maa ke paas tha. Woh medical store par, apni dawaai khareed rahi thin.',.9),
 H1('h4','कैशियर ने सबके सामने कहा, यह नोट फ़ेक है। माँ, उस शॉप पर फिर कभी नहीं गईं।','Cashier ne sabke saamne kaha, yeh note fake hai. Maa, us shop par phir kabhi nahi gayin.',.8),
 N2('c4','फ़ेक नोट आगे पास करने से, लॉस ख़त्म नहीं होता। वो बस, किसी और के घर पहुँच जाता है।','Fake note aage pass karne se, loss khatm nahi hota. Woh bas, kisi aur ke ghar pahunch jaata hai.',1.6),
 N2('c5','और जानबूझकर ऐसा करना, एक क्राइम है।','Aur jaanboojhkar aisa karna, ek crime hai.',.6),
 N2('c6','नेहा का वो नोट, बैंक भेजा गया। बैंक ने रिसीट दी, पर उसके बदले पैसे नहीं मिले। नेहा ने, पाँच सौ रुपये का डिफ़रेंस, क्लोज़िंग शीट में लिख दिया।','Neha ka woh note, bank bheja gaya. Bank ne receipt di, par uske badle paise nahi mile. Neha ne, 500 rupaye ka difference, closing sheet mein likh diya.',.8),
 H2('h5','नोट चेक करने के लिए, तीन वर्ड्स याद रखिए। Look, feel, और tilt.','Note check karne ke liye, 3 words yaad rakhiye. Look, feel, aur tilt.',1.4),
 N3('d1','पहला, look. नोट को लाइट के सामने रखिए। ब्लैंक एरिया में, गांधी जी की फ़ोटो और पाँच सौ का वॉटरमार्क दिखना चाहिए। और लेफ़्ट साइड पर, आधा दिखने वाला पाँच सौ, पूरा दिखना चाहिए।','Pehla, look. Note ko light ke saamne rakhiye. Blank area mein, Gandhi ji ki photo aur 500 ka watermark dikhna chahiye. Aur left side par, aadha dikhne wala 500, poora dikhna chahiye.',.9),
 N3('d2','दूसरा, feel. गांधी जी की फ़ोटो की प्रिंटिंग, अपनी फ़िंगर से चेक कीजिए। असली नोट पर, यह थोड़ी उभरी हुई फ़ील होती है।','Doosra, feel. Gandhi ji ki photo ki printing, apni finger se check kijiye. Asli note par, yeh thodi ubhri hui feel hoti hai.',.8),
 N3('d3','तीसरा, tilt. नोट को थोड़ा तिरछा कीजिए। सिक्योरिटी थ्रेड का कलर, ग्रीन से ब्लू हो जाना चाहिए।','Teesra, tilt. Note ko thoda tirchha kijiye. Security thread ka colour, green se blue ho jaana chahiye.',.8),
 N3('d4','अब, उन पाँच नोट्स को फिर से देखिए।','Ab, un 5 notes ko phir se dekhiye.',1.0),
 N3('d5','चार थ्रेड्स ब्लू हो गए। एक, ग्रीन ही रहा। यही है, वो फ़ेक नोट।','4 threads blue ho gaye. Ek, green hi raha. Yahi hai, woh fake note.',2.2),
 N3('d6','पर एक बात याद रखिए। सिर्फ़ पुराना या गंदा होने से, कोई नोट फ़ेक नहीं हो जाता।','Par ek baat yaad rakhiye. Sirf puraana ya ganda hone se, koi note fake nahi ho jaata.',.9),
 H2('h6','और नोट चेक करने की सही जगह, ड्रॉअर नहीं, काउंटर है।','Aur note check karne ki sahi jagah, drawer nahi, counter hai.',1.2),
 A2('n2','मैडम, आपने मुझे दो हज़ार रुपये दिए हैं।','Madam, aapne mujhe 2,000 rupaye diye hain.',.8),
 N4('e1','अमाउंट बोलकर कन्फ़र्म कीजिए। नोट्स दो बार काउंट कीजिए। और जब तक कस्टमर अपना चेंज काउंट न कर लें, उनके नोट्स काउंटर पर सामने ही रखिए। फिर कोई डिस्प्यूट नहीं होता।','Amount bolkar confirm kijiye. Notes 2 baar count kijiye. Aur jab tak customer apna change count na kar lein, unke notes counter par saamne hi rakhiye. Phir koi dispute nahi hota.',.6),
 N4('f1','एक हफ़्ते बाद, अर्जुन के नोट का थ्रेड, ग्रीन ही रहा।','Ek hafte baad, Arjun ke note ka thread, green hi raha.',1.6),
 A2('n3','सर, यह नोट हमारे चेक में क्लियर नहीं हो रहा है। क्या आप दूसरा नोट दे सकते हैं?','Sir, yeh note hamare check mein clear nahi ho raha hai. Kya aap doosra note de sakte hain?',.9),
 J('j1','मुझे पता नहीं था। यह नोट मुझे कल ही मिला है।','Mujhe pata nahi tha. Yeh note mujhe kal hi mila hai.',.6),
 A2('n4','यह किसी के साथ भी हो सकता है, सर। आप इसे अपने बैंक में चेक करवा लीजिए।','Yeh kisi ke saath bhi ho sakta hai, sir. Aap ise apne bank mein check karwa lijiye.',.6),
 N4('f2','नेहा ने यह बात इतनी politely कही, कि क्यू में किसी को पता भी नहीं चला।','Neha ne yeh baat itni politely kahi, ki queue mein kisi ko pata bhi nahi chala.',.8),
 H2('h7','काश उस दिन, मेरी माँ को भी एक नेहा मिली होती।','Kaash us din, meri Maa ko bhi ek Neha mili hoti.',1.1),
 N4('g1','RBI की रिपोर्ट के हिसाब से, एक साल में, पाँच सौ रुपये के एक लाख इकतालीस हज़ार से ज़्यादा फ़ेक नोट मिले हैं।','RBI ki report ke hisaab se, ek saal mein, 500 rupaye ke 1,41,000 se zyada fake note mile hain.',3.0),
 N4('g2','अपनी अगली शिफ़्ट पर, अपने कलीग के साथ प्रैक्टिस कीजिए। पाँच असली नोट्स चेक कीजिए। Look. Feel. Tilt.','Apni agli shift par, apne colleague ke saath practice kijiye. 5 asli notes check kijiye. Look. Feel. Tilt.',1.0),
 N4('g3','ताकि फ़ेक नोट की जर्नी, आपके काउंटर पर ख़त्म हो जाए।','Taaki fake note ki journey, aapke counter par khatm ho jaaye.',.9),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","harpreet":"jY0hmAM0C7rB85PzKWFO","kavita":"EPxOXSi3HI8SSCmHimu3","arjun":"hC0z6DOwpu8grDLQlXgI"}
TAG={'a1':'[calm] ','b1':'[calm] ','b2':'[serious] ','c1':'[calm] ','c2':'[serious] ','c3':'[calm] ','c4':'[serious] ','c6':'[calm] ','d1':'[confident] ','d4':'[calm] ','d6':'[warmly] ','e1':'[confident] ','f1':'[calm] ','f2':'[warmly] ','g1':'[serious] ','g2':'[confident] ','g3':'[warmly] ','n1':'[calm] ','n2':'[warmly] ','n3':'[calm] ','n4':'[warmly] ','h1':'[calm] ','h2':'[serious] ','h5':'[confident] ','h7':'[calm] ','k1':'[warmly] ','j1':'[serious] '}
record(SLUG, lines, VO, TAG)
Q4=['nikhil','sharmaji','meera','sneha','anjali']; line=lambda *m: [who_(n,*m) for n in Q4]
seq=lambda n,*keys: dict(k='seq',n=n,layer=True,keys=list(keys)); num=lambda i,on: dict(k='num',pt=f'n{i}',text=str(i),on=on); lit=lambda c: st('lit',c); far=lambda at: A(at,pad=-3)
HAND=lambda keys,**k: thing('hand',1150,420,keys,**k)
SHOTS=[
 # five notes, one of them false
 shot({'at':'a1'},'five',(1,1.12),'50% 52%'),
 shot(A('a2','नेहा',-.18),'neha',(1,1.05),'48% 42%',[who_('neha',(far('a2'),'sad'))]),
 shot(A('b1',pad=-.55),'line4',(1,1.05),'50% 40%',line()),
 shot(A('b1','ड्रॉअर',-.35),'drawer',(1,1.05),'40% 50%'),
 shot(A('b1','रात',-.18),'drawer',(1.35,1.65),'8% 45%'),
 shot(A('b2',pad=-.35),'neha',(1.02,1.08),'48% 42%',[who_('neha',(far('b2'),'sad'))],[chip(A('b2','लगभग',-.1),'1 din ki salary')]),
 shot(A('c1',pad=-.60),'kav',(1,1.04),'50% 45%',[who_('kavita')]),
 shot(A('c1','दो',-.18),'cashx',(1,1.05),'50% 40%',over=[chip(A('c1','दो',-.1),'₹2,000',A('c1','बिल',-.15)),chip(A('c1','बिल',-.1),'Bill ₹1,400')]),
 shot(A('k1',pad=-.35),'kav',(1.03,1.08),'50% 45%',[who_('kavita',(A('k1','मेरी',.1),'warm'))]),
 shot(A('k1','स्कूल',-.20),'envc',(1,1.05),'50% 50%',[thing('env',states=[(far('k1'),'no')])]),
 shot(A('c2',pad=-.35),'drawer',(1.02,1.09),'30% 50%',[HAND([A('c2','हाथ',-.35,x=0,y=0,dur=1.5)])]),
 shot(A('n1',pad=-.35),'neha',(1.06,1.12),'48% 42%',[who_('neha',(far('n1'),'sad'))]),
 shot(A('h1',pad=-.45),'harsolo',(1,1.03),'48% 42%',[who_('harpreet',(far('h1'),'calm'))]),
 shot(A('h1','वो',-.20),'drawer',(1.02,1.07),'45% 50%',[thing('ask',1200,-120,[A('h1','वो',-.15,x=0,y=0,dur=1.0)])]),
 # what Harpreet once did
 shot(A('c3',pad=-.70),'envc',(1.02,1.07),'50% 50%',[thing('env')]),
 shot(A('c3','और',-.18),'duo4',(1,1.05),'50% 42%',[who_('harpreet',(far('c3'),'sad')),who_('neha',(far('c3'),'sad'))]),
 shot(A('h2',pad=-.50),'harsolo',(1,1.05),'48% 42%',[who_('harpreet',(far('h2'),'calm'),(A('h2','फ़ेक',-.1),'sad'))]),
 shot(A('h2','उस',-.20),'past',(1,1.08),'45% 45%',[thing('note',900,-60,[A('h2','उस',-.20,x=0,y=0,dur=.9)])],[chip(A('h2','उस',-.1),'10 saal pehle')],fade=True),
 shot(A('h3',pad=-.55),'maa',(1,1.05),'50% 42%',[who_('harmaa',(far('h3'),'calm'))],[chip(A('h3',pad=-.45),'3 din baad')]),
 shot(A('h3','वो',-.20),'past',(1.04,1.10),'45% 45%',[thing('note',keys=[A('h3','दवाई',.0,x=-60,y=24,dur=1.2)])]),
 shot(A('h4',pad=-.40),'maa',(1.12,1.20),'50% 40%',[who_('harmaa',(far('h4'),'worry'),(A('h4','फ़ेक',-.05),'sad'))]),
 shot(A('h4','माँ',-.25),'harsolo',(1.06,1.13),'48% 42%',[who_('harpreet',(far('h4'),'sad'))],fade=True),
 shot(A('c4',pad=-.95),'drawer',(1.35,1.45),'8% 45%',fade=True),
 shot(A('c4','वो',-.18),'envc',(1.02,1.09),'50% 50%',[thing('env')]),
 shot(A('c5',pad=-.35),'neha',(1,1.05),'48% 42%',[who_('neha',(far('c5'),'sad'),(A('c5','क्राइम',.2),'calm'))],[chip(A('c5','क्राइम',-.1),'Yeh ek crime hai')]),
 shot(A('c6',pad=-.50),'papers',(1.30,1.40),'0% 48%'),
 shot(A('c6','नेहा',-.20,n=2),'papers',(1.25,1.32),'100% 48%',[st('diff',A('c6','डिफ़रेंस',-.05)),thing('pen',640,380,[A('c6','नेहा',-.10,n=2,x=30,y=24,dur=.9),A('c6','डिफ़रेंस',.10,x=760,y=420,dur=.9)])]),
 # look, feel, tilt
 shot(A('h5',pad=-.95),'duo4',(1,1.05),'48% 42%',[who_('harpreet',(far('h5'),'warm')),who_('neha',(far('h5'),'calm'))],[term(A('h5','Look',-.1),'Look, feel, tilt','Note check karne ke 3 steps',side='right')],fade=True),
 shot(A('d1',pad=-.50),'look',(1,1.05),'50% 48%',[lit(A('d1','लाइट',.05))],[chip(A('d1','look',-.05),'1  Look',A('d1','ब्लैंक',-.2))]),
 shot(A('d1','ब्लैंक',-.20),'look',(1.95,2.10),'100% 44%',[lit(far('d1'))],[chip(A('d1','वॉटरमार्क',-.15),'Watermark',side='left')]),
 shot(A('d1','और',-.20,n=2),'look',(1.95,2.10),'0% 50%',[lit(A('d1','पूरा',-.10))]),
 shot(A('d2',pad=-.45),'feel',(1,1.12),'45% 60%',[st('up',A('d2','उभरी',-.10)),thing('finger',420,380,[A('d2','फ़ोटो',-.10,x=0,y=0,dur=.8),A('d2','असली',.0,x=70,y=22,dur=.7),A('d2','थोड़ी',.0,x=-30,y=-10,dur=.9),A('d2','होती',.0,x=40,y=14,dur=.8)],d=.6)],[chip(A('d2','feel',-.05),'2  Feel')]),
 shot(A('d3',pad=-.45),'tilt',(1,1.06),'52% 48%',[seq('tilt',A('d3','तिरछा',-.05,to=.32,dur=.9),A('d3','ग्रीन',.15,to=1,dur=1.5))],[chip(A('d3','tilt',-.05),'3  Tilt')]),
 shot(A('d4',pad=-.55),'five',(1,1.06),'50% 52%'),
 shot(A('d4',E,.15),'fivet',(1,1.07),'48% 58%',[st('blue',A('d5','ब्लू',-.45)),st('pick',A('d5','ग्रीन',-.05))]),
 shot(A('d6',pad=-.50),'feel',(1,1.06),'50% 50%',[st('old',far('d6'))],[chip(A('d6','पुराना',-.1),'Purana note bhi asli hota hai',side='left')]),
 # the counter, not the drawer
 shot(A('h6',pad=-.60),'harsolo',(1,1.04),'48% 42%',[who_('harpreet',(far('h6'),'warm'))]),
 shot(A('h6','ड्रॉअर',-.18),'drawer',(1.02,1.05),'40% 50%'),
 shot(A('h6','काउंटर',-.30),'serve4',(1,1.03),'50% 38%',[who_('neha',(far('h6'),'warm'))]),
 shot(A('n2',pad=-.35),'serve4',(1.08,1.13),'50% 34%',[who_('neha',(far('n2'),'warm'),seqs=[G('g','n2','आपने',-.15,A('n2',E,.1))])]),
 shot(A('e1',pad=-.40),'cashx',(1,1.05),'50% 45%',[*[num(i,A('e1','दो',-.10+.22*(i-1))) for i in (1,2,3,4)],thing('change',900,520,[A('e1','अपना',-.35,x=0,y=0,dur=1.0)],d=.6)],[chip(A('e1','अमाउंट',.0),'₹2,000')]),
 shot(A('e1','फिर',-.18),'kav',(1.02,1.05),'50% 45%',[who_('kavita',(far('e1'),'smile'))]),
 # a week later
 shot(A('f1',pad=-.95),'tilt',(1,1.07),'52% 48%',[seq('fake',A('f1','अर्जुन',.0,to=.4,dur=.8),A('f1','थ्रेड',.0,to=1,dur=1.2))],[chip(A('f1',pad=-.4),'1 hafte baad',side='left')],fade=True),
 shot(A('n3',pad=-.50),'serve4',(1,1.05),'50% 38%',[who_('neha',(far('n3'),'calm'),(A('n3','क्या',-.1),'warm'),seqs=[G('g','n3','क्या',-.15,A('n3',E,.1))])]),
 shot(A('j1',pad=-.40),'arjun',(1,1.05),'50% 42%',[who_('arjun',(far('j1'),'worry'))]),
 shot(A('n4',pad=-.35),'neha',(1,1.05),'48% 42%',[who_('neha',(far('n4'),'warm'))]),
 shot(A('n4',E,.02),'arjun',(1.05,1.08),'50% 42%',[who_('arjun',(far('n4'),'calm'),(A('n4',E,.20),'warm'))]),
 shot(A('f2','politely',-.05),'line4',(1,1.07),'50% 40%',line((far('f2'),'calm'))),
 shot(A('h7',pad=-.60),'harsolo',(1,1.07),'48% 42%',[who_('harpreet',(far('h7'),'calm'),(A('h7','मेरी',-.1),'sad'),(A('h7','नेहा',.1),'warm'))]),
 shot(A('h7',E,.20),'maa',(1.02,1.07),'50% 42%',[who_('harmaa',(far('h7'),'calm'))],fade=True),
 # your counter
 shot(A('g1',pad=-.45),'fivet',(1.03,1.09),'35% 70%',[st('blue',far('g1')),st('pick',far('g1'))],[term(A('g1','एक',-.1,n=2),'1,41,907','Fake ₹500 notes, 2025-26 (RBI)',side='right')]),
 shot(A('g2',pad=-.55),'duo4',(1,1.04),'50% 42%',[who_('harpreet',(far('g2'),'warm')),who_('neha',(far('g2'),'warm'))],fade=True),
 shot(A('g2','Look',-.22),'look',(1,1.03),'50% 48%',[lit(A('g2','Look',-.05))]),
 shot(A('g2','Feel',-.22),'feel',(1,1.04),'45% 60%',[st('up',far('g2')),thing('finger',12,10,d=.6)]),
 shot(A('g2','Tilt',-.22),'tilt',(1,1.04),'52% 48%',[seq('tilt',A('g2','Tilt',-.15,to=1,dur=.9))]),
 shot(A('g3',pad=-.45),'serve4',(1,1.10),'50% 36%',[who_('neha',(far('g3'),'smile'))]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"Cash and Suspect Notes","course":"Operations","lessonLabel":"Billing Without Losses","tail":2.4,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Harpreet":"Jiten","Kavita":"Kavita","Arjun":"Yash M","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
