#!/usr/bin/env python3
# Billing Without Losses, lesson 6: MRP, Rounding and Discounts
# python3 lessons/billing_6_mrp_rounding_discounts.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'mrp-rounding-discounts'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
R1,R2=V('rohit','Rohit','rohit'),V('rohit','Rohit','rohit2');H=V('harpreet','Harpreet','harpreet');M1,M2=V('meera','Meera','meera'),V('meera','Meera','meera2')
lines=[
 N1('a1','Same प्रोडक्ट। Same काउंटर। Same मिनट।','Same product. Same counter. Same minute.',.9),
 N1('a2','पर दो कस्टमर्स ने, दो अलग price दिए। एक सौ अस्सी रुपये, और दो सौ रुपये।','Par 2 customers ne, 2 alag price diye. 180 rupaye, aur 200 rupaye.',.6),
 N1('a3','इस प्रोडक्ट का MRP था, एक सौ निन्यानवे रुपये पचास पैसे। यानी, दोनों बिल ग़लत थे।','Is product ka MRP tha, 199 rupaye 50 paise. Yaani, dono bill galat the.',.8),
 N1('b1','रोहित ने कोई पैसा, अपने पास नहीं रखा था। उससे सिर्फ़, दो छोटी mistakes हुईं।','Rohit ne koi paisa, apne paas nahi rakha tha. Usse sirf, 2 chhoti mistakes huin.',1.1),
 N1('b2','पहले, अर्जुन आया। रोहित का पुराना friend.','Pehle, Arjun aaya. Rohit ka puraana friend.',.7),
 R1('r1','आप मेरे friend हैं। मैं आपका बिल, एक सौ अस्सी कर देता हूँ।','Aap mere friend hain. Main aapka bill, 180 kar deta hoon.',.6),
 N1('b3','अगली कस्टमर, मीरा जी थीं। तीन साल से, इसी store की कस्टमर।','Agli customer, Meera ji thin. 3 saal se, isi store ki customer.',.9),
 M1('m1','मेरा बिल दो सौ कैसे हुआ? MRP तो एक सौ निन्यानवे पचास है।','Mera bill 200 kaise hua? MRP toh 199.50 hai.',.7),
 R1('r2','मैडम, सिर्फ़ पचास पैसे का round off है। इतना तो सब करते हैं।','Madam, sirf 50 paise ka round off hai. Itna toh sab karte hain.',.6),
 N2('b4','मीरा जी ने कुछ नहीं कहा। उन्होंने सिर्फ़, अर्जुन के बिल की तरफ़ देखा।','Meera ji ne kuch nahi kaha. Unhone sirf, Arjun ke bill ki taraf dekha.',1.2),
 M1('m2','तो discount, सिर्फ़ friends के लिए है?','Toh discount, sirf friends ke liye hai?',1.0),
 H('h1','रोहित, पचास पैसे छोटा अमाउंट है। पर कस्टमर का trust, छोटा नहीं होता।','Rohit, 50 paise chhota amount hai. Par customer ka trust, chhota nahi hota.',2.2),
 N2('c1','जयपुर में, एक restaurant का बिल था, एक हज़ार छह सौ अड़तालीस रुपये पचास पैसे। कस्टमर से, एक हज़ार छह सौ उनचास रुपये लिए गए।','Jaipur mein, ek restaurant ka bill tha, 1,648 rupaye 50 paise. Customer se, 1,649 rupaye liye gaye.',1.4),
 N2('c2','मामला consumer commission तक पहुँचा। अक्टूबर दो हज़ार छब्बीस में order आया। पचास पैसे वापस कीजिए। और साथ में, दस हज़ार रुपये।','Maamla consumer commission tak pahuncha. October 2026 mein order aaya. 50 paise wapas kijiye. Aur saath mein, 10,000 rupaye.',.9),
 N3('d1','Rule number one. MRP से ज़्यादा, कभी charge मत कीजिए। Rounding से भी नहीं।','Rule number one. MRP se zyada, kabhi charge mat kijiye. Rounding se bhi nahi.',1.4),
 N3('d2','UPI और card पर, exact अमाउंट लीजिए। कैश में change न हो, तो अमाउंट नीचे round होता है, ऊपर नहीं।','UPI aur card par, exact amount lijiye. Cash mein change na ho, toh amount neeche round hota hai, upar nahi.',.8),
 N3('d3','और पचास पैसे का coin, आज भी valid है। कस्टमर दें, तो accept कीजिए।','Aur 50 paise ka coin, aaj bhi valid hai. Customer dein, toh accept kijiye.',.7),
 N3('d4','Rule number two. सिर्फ़ approved discount दीजिए। Friend हों, family हो, या regular कस्टमर। अपनी तरफ़ से, price कभी change मत कीजिए।','Rule number two. Sirf approved discount dijiye. Friend hon, family ho, ya regular customer. Apni taraf se, price kabhi change mat kijiye.',1.1),
 N3('d5','Rule number three. हर कस्टमर को बिल दीजिए। बिल पर MRP, discount, और total, तीनों साफ़ दिखते हैं।','Rule number three. Har customer ko bill dijiye. Bill par MRP, discount, aur total, teenon saaf dikhte hain.',1.1),
 N4('e1','अगले दिन, मीरा जी फिर आईं। रोहित ने उनके लिए, एक coin संभालकर रखा था।','Agle din, Meera ji phir aayin. Rohit ne unke liye, ek coin sambhaalkar rakha tha.',1.6),
 R2('r3','मैडम, कल मुझसे mistake हुई थी। यह आपके पचास पैसे।','Madam, kal mujhse mistake hui thi. Yeh aapke 50 paise.',.7),
 R2('r3b','और यह, आपका सही बिल।','Aur yeh, aapka sahi bill.',1.5),
 M2('m3','मुझे पचास पैसे नहीं चाहिए थे। मुझे सिर्फ़, same price चाहिए था।','Mujhe 50 paise nahi chahiye the. Mujhe sirf, same price chahiye tha.',1.0),
 R2('r4','आज इस प्रोडक्ट पर, दस percent का offer है, मैडम। और यह offer, सबके लिए है।','Aaj is product par, 10 percent ka offer hai, madam. Aur yeh offer, sabke liye hai.',1.9),
 N4('g1','अपनी अगली शिफ़्ट पर, store के तीन offers चेक कीजिए। हर offer की conditions, अपने कलीग को बोलकर समझाइए।','Apni agli shift par, store ke 3 offers check kijiye. Har offer ki conditions, apne colleague ko bolkar samjhaiye.',2.1),
 N4('g2','Same प्रोडक्ट। Same काउंटर। Same price.','Same product. Same counter. Same price.',1.0),
 N4('g3','हर कस्टमर के लिए।','Har customer ke liye.',.7),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","rohit":"e7ZLhtmSbbkWc2nP51X6","harpreet":"jY0hmAM0C7rB85PzKWFO","meera":"eBGZ6ogyEfEpTLS0qE9E"}
TAG={'a1':'[calm] ','a3':'[serious] ','b1':'[calm] ','b3':'[warmly] ','b4':'[serious] ','c1':'[calm] ','c2':'[serious] ','d1':'[confident] ','d2':'[confident] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','g1':'[confident] ','g2':'[calm] ','g3':'[warmly] ','r1':'[warmly] ','r2':'[confident] ','r3':'[serious] ','r4':'[warmly] ','m1':'[calm] ','m2':'[serious] ','m3':'[calm] ','h1':'[calm] '}
record(SLUG, lines, VO, TAG)
far=lambda at: A(at,pad=-3); L3=['nikhil','arjun','meera','kavita','anjali']; line=lambda *m: [who_(n,*m) for n in L3]
RO=lambda *m,**k: who_('rohit',*m,**k); ME=lambda *m,**k: who_('meera',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k); AR=lambda *m,**k: who_('arjun',*m,**k)
SHOTS=[
 # two bills
 shot({'at':'a1'},'packc',(1,1.03),'50% 52%'),
 shot(A('a1','Same',-.15,n=2),'server',(1,1.03),'50% 38%',[RO((far('a1'),'calm'))]),
 shot(A('a1','Same',-.15,n=3),'line',(1,1.03),'50% 40%',line()),
 shot(A('a2',pad=-.40),'twob',(1,1.06),'50% 48%'),
 shot(A('a3',pad=-.40),'packc',(1.05,1.14),'50% 66%',[st('hl',A('a3','MRP',-.05))]),
 shot(A('a3','यानी',-.20),'twob',(1.02,1.05),'50% 48%',[st('xa',A('a3','दोनों',-.05)),st('xb',A('a3','दोनों',.30))]),
 # how it happened
 shot(A('b1',pad=-.65),'rohit',(1,1.05),'50% 42%',[RO((far('b1'),'calm'),(A('b1','mistakes',-.3),'sad'))],fade=True),
 shot(A('b2',pad=-.40),'meetra',(1,1.04),'50% 45%',[RO((far('b2'),'smile')),AR((far('b2'),'smile'))]),
 shot(A('r1','मैं',-.20),'bills',(1.02,1.07),'50% 42%',[st('q180',A('r1','एक',-.05))]),
 shot(A('b3',pad=-.50),'meetrm',(1,1.05),'50% 45%',[RO((far('b3'),'warm')),ME((far('b3'),'warm'))]),
 shot(A('m1',pad=-.35),'meera',(1,1.03),'50% 42%',[ME((far('m1'),'ask'))]),
 shot(A('m1','MRP',-.20),'packc',(1.10,1.16),'50% 66%',[st('hl',far('m1'))]),
 shot(A('r2',pad=-.35),'server',(1,1.05),'50% 38%',[st('q200',far('r2')),RO((far('r2'),'smile'),seqs=[G('g','r2','सिर्फ़',-.15,A('r2','इतना',-.3))])]),
 shot(A('b4',pad=-.60),'meera',(1.02,1.07),'50% 42%',[ME((far('b4'),'calm'),(A('b4','उन्होंने',-.3),'sad'))]),
 shot(A('b4','अर्जुन',-.25),'twob',(1.75,1.95),'0% 48%'),
 shot(A('m2',pad=-.50),'meera',(1.06,1.10),'50% 42%',[ME((far('m2'),'sad'))]),
 shot(A('m2',E,.30),'rohit',(1.04,1.09),'50% 42%',[RO((far('m2'),'sad'))]),
 shot(A('h1',pad=-.45),'duorh',(1,1.06),'48% 42%',[HA((far('h1'),'calm'),(A('h1','पर',-.1),'warm')),RO((far('h1'),'sad'))]),
 # Jaipur
 shot(A('c1',pad=-.75),'rest',(1,1.06),'55% 45%',[st('up',A('c1','कस्टमर',-.05))],[chip(A('c1',pad=-.4),'Jaipur: real case')],fade=True),
 shot(A('c2',pad=-.45),'order',(1,1.06),'50% 45%',[st('o1',A('c2','पचास',-.05)),st('o2',A('c2','दस',-.05))]),
 # three rules
 shot(A('d1',pad=-.75),'packc',(1,1.05),'50% 55%',[st('hl',A('d1','MRP',-.05))],[chip(A('d1','Rule',.05),'Rule 1: MRP se zyada nahi')],fade=True),
 shot(A('d1','Rounding',-.25),'bills',(1,1.05),'50% 45%',[st('up',A('d1','Rounding',-.05))]),
 shot(A('d2',pad=-.35),'bills',(1.05,1.10),'50% 45%',[st('ex',far('d2')),st('dn',A('d2','अमाउंट',-.15,n=2))]),
 shot(A('d3',pad=-.35),'coins5',(1,1.12),'50% 48%',over=[chip(A('d3','valid',-.1),'Valid coin')]),
 shot(A('d4',pad=-.65),'offone',(1,1.05),'35% 55%',[st('hl',A('d4','approved',-.05))],[chip(A('d4','Rule',.05),'Rule 2: Approved discount')]),
 shot(A('d4','Friend',-.20),'line',(1,1.04),'50% 40%',line((far('d4'),'calm'))),
 shot(A('d4','अपनी',-.20),'bills',(1,1.05),'50% 45%',[st('no',A('d4','price',-.05))]),
 shot(A('d5',pad=-.65),'giveb',(1,1.06),'50% 50%',[thing('bill',-900,40,[A('d5',pad=-.65,x=0,y=0,dur=.8)],[(far('d5'),'bof0'),(A('d5','MRP',-.05),'bof1'),(A('d5','discount',-.05),'bof2'),(A('d5','total',-.05),'bof3')])],[chip(A('d5','Rule',.05),'Rule 3: Sabko bill')]),
 # the next day
 shot(A('e1',pad=-.85),'meetrm',(1,1.04),'50% 45%',[RO((far('e1'),'calm')),ME((far('e1'),'calm'))],fade=True),
 shot(A('e1','रोहित',-.20),'coins5',(1.08,1.16),'50% 48%'),
 shot(A('r3',pad=-.40),'meetrm',(1.03,1.06),'42% 40%',[RO((far('r3'),'sad')),ME((far('r3'),'calm'))]),
 shot(A('r3','यह',-.20),'palm',(1,1.06),'52% 45%',[thing('palm',700,60,[A('r3','यह',-.20,x=0,y=0,dur=.6)],[(far('r3'),'no'),(A('r3','पैसे',.0),'')]),thing('give',-820,-120,[A('r3','यह',-.05,x=0,y=0,dur=.75),A('r3','पैसे',.05,x=-1350,y=-160,dur=1.1)],[(A('r3','पैसे',.0),'no')])]),
 shot(A('r3b',pad=-.45),'giveb',(1,1.05),'50% 50%',[thing('bill',-900,40,[A('r3b',pad=-.45,x=0,y=0,dur=.7)])]),
 shot(A('m3',pad=-.45),'meera',(1,1.06),'50% 42%',[ME((far('m3'),'calm'),(A('m3','same',.1),'warm'))]),
 shot(A('m3',E,.15),'rohit',(1.03,1.06),'50% 42%',[RO((far('m3'),'calm'))]),
 shot(A('r4',pad=-.40),'server',(1.02,1.06),'50% 38%',[st('off',A('r4','offer',-.05)),RO((far('r4'),'warm'),seqs=[G('g','r4','इस',-.15,A('r4','और',-.4))])]),
 shot(A('r4','और',-.20),'offone',(1.05,1.10),'32% 60%',[st('hl',A('r4','सबके',-.05))]),
 shot(A('r4',E,.10),'meetrm',(1.02,1.05),'50% 45%',[RO((far('r4'),'smile')),ME((far('r4'),'warm'))]),
 # your shift
 shot(A('g1',pad=-.55),'offers',(1,1.06),'50% 50%',[st('hA',A('g1','हर',.0)),st('hB',A('g1','हर',.45)),st('hC',A('g1','हर',.90)),*[dict(k='num',pt=f'o{i}',text=str(i),on=A('g1','तीन',-.1+.28*(i-1)),off=A('g1','हर',-.1)) for i in (1,2,3)]],fade=True),
 shot(A('g1','अपने',-.20),'duorh',(1,1.04),'50% 42%',[HA((far('g1'),'warm')),RO((far('g1'),'warm'))]),
 shot(A('g2',pad=-.45),'packc',(1,1.03),'50% 52%'),
 shot(A('g2','Same',-.15,n=2),'server',(1,1.03),'50% 38%',[RO((far('g2'),'smile'))]),
 shot(A('g2','Same',-.15,n=3),'giveb',(1.05,1.08),'50% 60%',[thing('bill',states=[(far('g2'),'bof3')])]),
 shot(A('g3',pad=-.35),'line',(1,1.08),'50% 40%',line()),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"MRP, Rounding and Discounts","course":"Operations","lessonLabel":"Billing Without Losses","tail":2.4,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Rohit":"Niraj","Harpreet":"Jiten","Meera":"Gauri","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
