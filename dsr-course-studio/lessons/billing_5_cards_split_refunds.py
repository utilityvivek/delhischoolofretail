#!/usr/bin/env python3
# Billing Without Losses, lesson 5: Cards, Split Payments and Refunds
# python3 lessons/billing_5_cards_split_refunds.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'cards-split-refunds'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
K1,K2=V('nikhil','Nikhil','nikhil'),V('nikhil','Nikhil','nikhil2');H=V('harpreet','Harpreet','harpreet');X1,X2=V('sharmaji','Sharma ji','sharmaji'),V('sharmaji','Sharma ji','sharmaji2')
lines=[
 N1('a1','शर्मा जी के कार्ड का PIN, सिर्फ़ दो लोगों को पता था। शर्मा जी को, और कैशियर निखिल को।','Sharma ji ke card ka PIN, sirf 2 logon ko pata tha. Sharma ji ko, aur cashier Nikhil ko.',.9),
 N1('a2','और उस रात, किसी ने उसी कार्ड से, बीस हज़ार रुपये withdraw कर लिए।','Aur us raat, kisi ne usi card se, 20,000 rupaye withdraw kar liye.',.8),
 N1('a3','अब सारे सवाल, निखिल से पूछे जाएँगे।','Ab saare sawaal, Nikhil se pooche jaayenge.',.7),
 N1('b1','उस सुबह, निखिल सिर्फ़ help करना चाहता था।','Us subah, Nikhil sirf help karna chahta tha.',1.3),
 X1('x1','बेटा, मुझे यह keypad ठीक से दिखता नहीं। मेरा PIN, आप ही enter कर दीजिए।','Beta, mujhe yeh keypad theek se dikhta nahi. Mera PIN, aap hi enter kar dijiye.',.7),
 N1('b2','शर्मा जी ने अपना PIN, पूरी क्यू के सामने बोलकर बता दिया। और निखिल ने, PIN enter कर दिया।','Sharma ji ne apna PIN, poori queue ke saamne bolkar bata diya. Aur Nikhil ne, PIN enter kar diya.',.7),
 N1('b3','शाम को मार्केट में, शर्मा जी का वॉलेट चोरी हो गया। रात तक, अकाउंट से बीस हज़ार रुपये जा चुके थे।','Shaam ko market mein, Sharma ji ka wallet chori ho gaya. Raat tak, account se 20,000 rupaye ja chuke the.',1.0),
 K1('n1','सर, मैंने कुछ ग़लत नहीं किया। मैं तो सिर्फ़ उनकी help कर रहा था।','Sir, maine kuch galat nahi kiya. Main toh sirf unki help kar raha tha.',1.0),
 H('h1','मुझे पता है, निखिल। पर आप यह prove कैसे करेंगे?','Mujhe pata hai, Nikhil. Par aap yeh prove kaise karenge?',.8),
 N2('c1','दो दिन बाद, CCTV की recording चेक हुई। वही सुबह। वही काउंटर।','2 din baad, CCTV ki recording check hui. Wahi subah. Wahi counter.',2.0),
 N2('c2','और शर्मा जी के ठीक पीछे, एक आदमी। उसने भी PIN सुन लिया था।','Aur Sharma ji ke theek peechhe, ek aadmi. Usne bhi PIN sun liya tha.',.8),
 N2('c3','निखिल innocent था। पर वो दो दिन, वो कभी नहीं भूल पाया।','Nikhil innocent tha. Par woh 2 din, woh kabhi nahi bhool paaya.',.9),
 H('h2','कस्टमर अपना PIN, हमेशा ख़ुद enter करते हैं। यह rule सिर्फ़ कस्टमर को नहीं, आपको भी protect करता है।','Customer apna PIN, hamesha khud enter karte hain. Yeh rule sirf customer ko nahi, aapko bhi protect karta hai.',1.1),
 N2('d0','अगले हफ़्ते, शर्मा जी अपने नए कार्ड के साथ वापस आए।','Agle hafte, Sharma ji apne naye card ke saath wapas aaye.',1.5),
 X1('x2','सॉरी बेटा। मेरी वजह से, आपको बहुत परेशानी हुई।','Sorry beta. Meri wajah se, aapko bahut pareshani hui.',.8),
 K1('n2','कोई बात नहीं, सर। इस बार PIN आप enter करेंगे, और मैं आपकी help करूँगा।','Koi baat nahi, sir. Is baar PIN aap enter karenge, aur main aapki help karunga.',.8),
 N3('d1','बिल था, आठ हज़ार दो सौ रुपये का। शर्मा जी ने दो हज़ार कैश दिए, और बाक़ी कार्ड से। इसे split payment कहते हैं।','Bill tha, 8,200 rupaye ka. Sharma ji ne 2,000 cash diye, aur baaki card se. Ise split payment kehte hain.',1.3),
 N3('d2','Split payment में, हर पार्ट अलग enter कीजिए। पहले, दो हज़ार कैश। फिर, छह हज़ार दो सौ कार्ड।','Split payment mein, har part alag enter kijiye. Pehle, 2,000 cash. Phir, 6,200 card.',.7),
 N3('d3','PIN से पहले, मशीन का अमाउंट बोलकर चेक कीजिए।','PIN se pehle, machine ka amount bolkar check kijiye.',.8),
 K1('n3','सर, एक मिनट। मशीन पर बासठ हज़ार लिखा है। एक ज़ीरो extra है।','Sir, ek minute. Machine par 62,000 likha hai. Ek zero extra hai.',.7),
 N3('d5','अमाउंट सही होने पर, मशीन कस्टमर के सामने रखिए। और PIN के टाइम, अपनी नज़र दूसरी तरफ़ रखिए।','Amount sahi hone par, machine customer ke saamne rakhiye. Aur PIN ke time, apni nazar doosri taraf rakhiye.',1.0),
 N3('d6','पाँच हज़ार रुपये तक, कस्टमर कार्ड tap कर सकते हैं। उससे ऊपर, PIN ज़रूरी है।','5,000 rupaye tak, customer card tap kar sakte hain. Usse upar, PIN zaroori hai.',.8),
 N3('d7','मशीन पर approved आए, तो स्लिप का अमाउंट बिल से match कीजिए। उसके बाद ही, बिल close कीजिए।','Machine par approved aaye, toh slip ka amount bill se match kijiye. Uske baad hi, bill close kijiye.',.8),
 N4('e1','दो दिन बाद, शर्मा जी वही प्रोडक्ट return करने आए।','2 din baad, Sharma ji wahi product return karne aaye.',1.5),
 X2('x3','बेटा, सारे पैसे कैश में ही दे दीजिए।','Beta, saare paise cash mein hi de dijiye.',.7),
 K2('n4','सर, कार्ड का refund, कार्ड पर ही जाता है। हरप्रीत सर के approval के बाद, मैं आपको स्लिप देता हूँ।','Sir, card ka refund, card par hi jaata hai. Harpreet sir ke approval ke baad, main aapko slip deta hoon.',.7),
 N4('e2','दो हज़ार, कैश में। छह हज़ार दो सौ, उसी कार्ड पर। जिस mode से payment आया, refund उसी mode में जाता है।','2,000, cash mein. 6,200, usi card par. Jis mode se payment aaya, refund usi mode mein jaata hai.',.8),
 N4('f1','उस रात closing में, कैश match हुआ। कार्ड match हुआ। और निखिल, आराम से सोया।','Us raat closing mein, cash match hua. Card match hua. Aur Nikhil, aaraam se soya.',1.3),
 N4('g1','अपनी अगली शिफ़्ट पर, supervisor के साथ एक training bill बनाइए। उसमें, एक split payment enter कीजिए।','Apni agli shift par, supervisor ke saath ek training bill banaiye. Usmein, ek split payment enter kijiye.',1.4),
 N4('g2','और अगर कोई कस्टमर, आपको अपना PIN बताने लगें, तो politely कहिए।','Aur agar koi customer, aapko apna PIN bataane lagein, toh politely kahiye.',.8),
 K2('n5','सर, PIN आप ख़ुद enter कीजिए। मैं यहीं हूँ।','Sir, PIN aap khud enter kijiye. Main yahin hoon.',.8),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","nikhil":"sd5bV3QomAJtiGe812sZ","harpreet":"jY0hmAM0C7rB85PzKWFO","sharmaji":"PboFIQ6kckfADmG3UQYF"}
TAG={'a1':'[calm] ','a2':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[serious] ','c1':'[calm] ','c2':'[serious] ','c3':'[calm] ','d0':'[calm] ','d1':'[confident] ','d3':'[confident] ','d5':'[confident] ','d7':'[confident] ','e1':'[calm] ','e2':'[confident] ','f1':'[warmly] ','g1':'[confident] ','g2':'[calm] ','n1':'[serious] ','n2':'[warmly] ','n3':'[calm] ','n4':'[calm] ','n5':'[warmly] ','h1':'[calm] ','h2':'[confident] ','x1':'[calm] ','x2':'[serious] ','x3':'[calm] '}
record(SLUG, lines, VO, TAG)
far=lambda at: A(at,pad=-3); nk=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k})
dots=lambda p,c,step=.34: [st(f'{p}{i}',{**c,('pad' if 'w' in c else 'delay'):round(c.get('pad' if 'w' in c else 'delay',0)+step*(i-1),2)}) for i in (1,2,3,4)]
press=lambda c,step=.34: [{**c,('pad' if 'w' in c else 'delay'):round(c.get('pad' if 'w' in c else 'delay',0)+step*i-.12,2),'x':x,'y':y,'dur':.16} for i,(x,y) in enumerate(((0,0),(150,96),(6,100),(150,4)))]
SHOTS=[
 # only two people knew
 shot({'at':'a1'},'pinpad',(1,1.06),'50% 30%',[st('m0',far('a1')),*dots('m',A('a1','PIN',.05))]),
 shot(A('a1','शर्मा',-.20,n=2),'sharma',(1,1.04),'50% 42%',[who_('sharmaji',(far('a1'),'calm'))]),
 shot(A('a1','और',-.20),'nik',(1,1.05),'48% 42%',[nk((far('a1'),'calm'))]),
 shot(A('a2',pad=-.45),'bankph',(1,1.07),'50% 50%',[thing('phone',880,120,[A('a2',pad=-.45,x=0,y=0,dur=.8)])]),
 shot(A('a3',pad=-.40),'nik',(1.06,1.14),'48% 42%',[nk((far('a3'),'sad'))]),
 # that morning
 shot(A('b1',pad=-.80),'serve5',(1,1.05),'50% 38%',[st('m',far('b1')),nk((far('b1'),'smile'))],fade=True),
 shot(A('x1',pad=-.40),'sharma',(1,1.04),'50% 42%',[who_('sharmaji',(far('x1'),'calm'))]),
 shot(A('x1','मेरा',-.18),'pinpad',(1,1.05),'50% 30%',[st('m0',far('x1'))]),
 shot(A('b2',pad=-.40),'cctv',(1,1.05),'50% 45%'),
 shot(A('b2','और',-.20),'pinpad',(1.02,1.06),'50% 30%',[st('m0',far('b2')),*dots('m',A('b2','PIN',.0,n=2)),thing('nfinger',760,420,[A('b2','और',-.10,x=60,y=40,dur=.7),*press(A('b2','PIN',.0,n=2))],still=True,d=.6)]),
 shot(A('b3',pad=-.60),'sharma',(1.02,1.07),'50% 42%',[who_('sharmaji',(far('b3'),'sad'))],[chip(A('b3',pad=-.4),'Usi shaam')]),
 shot(A('b3','रात',-.20),'bankph',(1.02,1.09),'50% 50%',[thing('phone')]),
 shot(A('n1',pad=-.60),'duohn',(1,1.05),'52% 42%',[who_('harpreet',(far('n1'),'calm')),nk((far('n1'),'worry'))]),
 shot(A('h1',pad=-.40),'harsolo',(1,1.05),'48% 42%',[who_('harpreet',(far('h1'),'calm'))]),
 shot(A('h1',E,.12),'nik',(1.04,1.09),'48% 42%',[nk((far('h1'),'sad'))]),
 # the recording
 shot(A('c1',pad=-.35),'cctv',(1,1.05),'50% 45%',[st('cam',far('c1'))]),
 shot(A('c2',pad=-.35),'cctv',(1.30,1.62),'74% 46%',[st('cam',far('c2')),st('mark',A('c2','एक',-.05))]),
 shot(A('c3',pad=-.40),'nik',(1,1.06),'48% 42%',[nk((far('c3'),'sad'),(A('c3','innocent',.1),'calm'),(A('c3','पर',.1),'sad'))]),
 shot(A('h2',pad=-.55),'duohn',(1,1.07),'48% 42%',[who_('harpreet',(far('h2'),'warm')),nk((far('h2'),'sad'),(A('h2','आपको',.1),'calm'))],[term(A('h2','protect',-.15),'PIN sirf customer ka','Customer bhi safe, aap bhi safe',side='right')]),
 # he comes back
 shot(A('d0',pad=-.80),'meet5',(1,1.04),'50% 45%',[nk((far('d0'),'calm')),who_('sharmaji',(far('d0'),'sad'))],fade=True),
 shot(A('x2',pad=-.35),'sharma',(1,1.05),'50% 42%',[who_('sharmaji',(far('x2'),'sad'))]),
 shot(A('n2',pad=-.40),'meet5',(1.03,1.08),'40% 40%',[nk((far('n2'),'warm')),who_('sharmaji',(far('n2'),'sad'),(A('n2','मैं',.2),'warm'))]),
 # one bill, two ways to pay
 shot(A('d1',pad=-.75),'possplit',(1,1.05),'50% 48%',fade=True),
 shot(A('d1','शर्मा',-.20),'cashx',(1,1.05),'50% 35%',over=[chip(A('d1','दो',-.1,n=2),'Cash ₹2,000')]),
 shot(A('d1','इसे',-.20),'meet5',(1.05,1.08),'50% 45%',[nk((far('d1'),'warm')),who_('sharmaji',(far('d1'),'warm'))],over=[term(A('d1','split',-.1),'Split payment','Ek bill, 2 payment modes')]),
 shot(A('d2',pad=-.35),'possplit',(1.05,1.10),'50% 48%',[st('s1',A('d2','दो',-.05)),st('s2',A('d2','छह',-.05))]),
 shot(A('d3',pad=-.40),'pinpad',(1,1.06),'50% 28%',[st('62',far('d3'))]),
 shot(A('n3',pad=-.35),'serve5',(1.02,1.05),'50% 36%',[st('s1',far('n3')),nk((far('n3'),'calm'),seqs=[G('g','n3','एक',-.15)])]),
 shot(A('n3','मशीन',-.20),'pinpad',(1.12,1.22),'50% 14%',[st('62',far('n3')),st('62x',A('n3','एक',-.05,n=2))]),
 shot(A('d5',pad=-.45),'pinpad',(1.02,1.05),'50% 25%',[st('62x',far('d5'),A('d5','सही',-.05))]),
 shot(A('d5','मशीन',-.20),'meet5',(1.02,1.05),'52% 60%',[nk((far('d5'),'calm')),who_('sharmaji',(far('d5'),'calm'))]),
 shot(A('d5','और',-.20),'away',(1,1.05),'50% 45%',[nk((far('d5'),'warm')),who_('sharmaji',(far('d5'),'calm'))]),
 shot(A('d6',pad=-.40),'pinpad',(1,1.05),'50% 35%',[st('tap',far('d6')),thing('tapc',760,300,[A('d6','कस्टमर',-.15,x=30,y=20,dur=.8)],d=.6)],[chip(A('d6',pad=-.2),'₹5,000 tak: tap')]),
 shot(A('d6','उससे',-.20),'pinpad',(1,1.05),'50% 35%',[st('p0',far('d6')),*dots('p',A('d6','PIN',.05),.30),thing('sfinger',760,420,[A('d6','उससे',-.10,x=50,y=30,dur=.6),*press(A('d6','PIN',.05),.30)],still=True,d=.6)],[chip(A('d6','उससे',-.05),'₹5,000 se upar: PIN')]),
 shot(A('d7',pad=-.40),'pinpad',(1.03,1.08),'50% 22%',[st('p4',far('d7')),st('ok',A('d7','approved',-.05))]),
 shot(A('d7','स्लिप',-.25),'slips',(1,1.05),'50% 42%',[st('m1',A('d7','अमाउंट',-.05)),st('m2',A('d7','बिल',-.05))]),
 shot(A('d7','उसके',-.20),'possplit',(1.02,1.05),'50% 48%',[st('s2',far('d7'))]),
 # the refund
 shot(A('e1',pad=-.80),'meet5',(1,1.04),'50% 45%',[nk((far('e1'),'warm')),who_('sharmaji',(far('e1'),'calm'))],[chip(A('e1',pad=-.5),'2 din baad')],fade=True),
 shot(A('x3',pad=-.35),'sharma',(1.02,1.06),'50% 42%',[who_('sharmaji',(far('x3'),'calm'))]),
 shot(A('n4',pad=-.40),'serve5',(1,1.05),'50% 38%',[st('r0',far('n4')),nk((far('n4'),'warm'),seqs=[G('g','n4','refund',-.15,A('n4','हरप्रीत',-.5))])]),
 shot(A('n4','हरप्रीत',-.20),'harsolo',(1.02,1.05),'48% 42%',[who_('harpreet',(far('n4'),'warm'))]),
 shot(A('n4','मैं',-.20),'give5',(1,1.04),'50% 50%',[thing('slip',-900,60,[A('n4','मैं',-.20,x=0,y=0,dur=.8)])]),
 shot(A('e2',pad=-.40),'possplit',(1.02,1.07),'50% 48%',[st('r0',far('e2')),st('r1',A('e2','दो',-.05)),st('r2',A('e2','छह',-.05))]),
 shot(A('e2','जिस',-.20),'give5',(1.02,1.07),'50% 50%',[thing('slip')],[term(A('e2','refund',-.15),'Same mode refund','Cash ka cash, card ka card',side='right')]),
 # that night, and your shift
 shot(A('f1',pad=-.70),'closing',(1,1.05),'50% 45%',[st('c1',A('f1','match',.05)),st('c2',A('f1','match',.05,n=2)),thing('pen',700,360,[A('f1',pad=-.2,x=60,y=-110,dur=.8),A('f1','कार्ड',-.1,x=40,y=10,dur=.5),A('f1','और',-.3,x=800,y=420,dur=.8)],d=.6)],fade=True),
 shot(A('f1','और',-.05),'nik',(1,1.05),'48% 42%',[nk((far('f1'),'warm'))]),
 shot(A('g1',pad=-.70),'duohn',(1,1.04),'50% 42%',[who_('harpreet',(far('g1'),'warm')),nk((far('g1'),'warm'))],fade=True),
 shot(A('g1','उसमें',-.20),'possplit',(1,1.05),'50% 48%',[st('s1',A('g1','split',-.1)),st('s2',A('g1','enter',.0))]),
 shot(A('g2',pad=-.45),'cctv',(1,1.06),'50% 45%'),
 shot(A('n5',pad=-.50),'serve5',(1,1.09),'50% 37%',[nk((far('n5'),'warm'),(A('n5',E,.1),'smile'),seqs=[G('g','n5','आप',-.15,A('n5','मैं',-.2))])]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"Cards, Split Payments and Refunds","course":"Operations","lessonLabel":"Billing Without Losses","tail":2.4,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Nikhil":"Dishant","Harpreet":"Jiten","Sharma ji":"Sanjay","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
