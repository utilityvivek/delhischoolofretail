#!/usr/bin/env python3
# First-Time Supervisor, lesson 3: The Five-Minute Huddle
# python3 lessons/sup3.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'five-minute-huddle'
N1,N2,N3,N4,N5,N6=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5','6')]
E1,E2,E3=[V('neha','Neha','neha'+s) for s in ('','2','3')];K=V('nikhil','Nikhil','nikhil')
lines=[
 N1('a1','इस huddle में, निखिल ने hand raise किया था। उसे एक ज़रूरी बात बतानी थी।','Is huddle mein, Nikhil ne hand raise kiya tha. Use ek zaroori baat batani thi.',.9),
 N1('a2','पर किसी ने, उसकी तरफ़ नहीं देखा।','Par kisi ne, uski taraf nahi dekha.',.8),
 N1('a3','और उस एक बात के बिना, store ने उसी दिन, ग्यारह sales lose कीं।','Aur us ek baat ke bina, store ne usi din, 11 sales lose kin.',.9),
 N1('b1','उस सुबह, बाहर बारिश हो रही थी। Huddle, नौ बजकर पचास मिनट पर start हुई।','Us subah, baahar baarish ho rahi thi. Huddle, 9:50 par start hui.',1.4),
 E1('n1','कल का target miss हुआ। Display ठीक नहीं था। और billing भी, बहुत slow थी।','Kal ka target miss hua. Display theek nahi tha. Aur billing bhi, bahut slow thi.',.7),
 N1('b2','पाँच मिनट। फिर दस मिनट। फिर बाईस मिनट।','5 minute. Phir 10 minute. Phir 22 minute.',.8),
 N6('b3','Store के बाहर, customers बारिश में wait कर रहे थे।','Store ke baahar, customers baarish mein wait kar rahe the.',1.5),
 E1('n2','तो बताइए, आज का goal क्या है?','Toh bataiye, aaj ka goal kya hai?',.9),
 N6('b4','किसी के पास, कोई answer नहीं था।','Kisi ke paas, koi answer nahi tha.',2.0),
 N2('c1','नेहा को डर था, कि कोई point miss न हो जाए। इसलिए उसने सब कुछ कहा। और team को, कुछ भी याद नहीं रहा।','Neha ko dar tha, ki koi point miss na ho jaaye. Isliye usne sab kuch kaha. Aur team ko, kuch bhi yaad nahi raha.',1.1),
 N2('c2','अगले दिन, delivery late आई। Store open होने में, सिर्फ़ पाँच मिनट बचे थे।','Agle din, delivery late aayi. Store open hone mein, sirf 5 minute bache the.',1.4),
 N2('c3','अब लंबी बात का time नहीं था। नेहा ने, सिर्फ़ चार चीज़ें कहीं।','Ab lambi baat ka time nahi tha. Neha ne, sirf 4 cheezein kahin.',.8),
 N3('d1','पहली। कल का number.','Pehli. Kal ka number.',1.1),
 E2('n3','कल हमने, चालीस bills बनाए।','Kal humne, 40 bills banaye.',.4),
 N3('d2','दूसरी। आज का goal.','Doosri. Aaj ka goal.',.7),
 E2('n4','आज का goal है, पैंतालीस bills.','Aaj ka goal hai, 45 bills.',.4),
 N3('d3','तीसरी। सिर्फ़ एक focus.','Teesri. Sirf ek focus.',.7),
 E2('n5','आज हर customer को, door पर welcome कीजिए।','Aaj har customer ko, door par welcome kijiye.',.4),
 N3('d4','और चौथी। एक thank you. नाम लेकर, और काम बताकर।','Aur chauthi. Ek thank you. Naam lekar, aur kaam bataakar.',.8),
 E2('n6','निखिल, कल आपने पूरा stock room, अकेले organise किया। Thank you.','Nikhil, kal aapne poora stock room, akele organise kiya. Thank you.',.6),
 N4('e1','सबने निखिल की तरफ़ देखा। और इस बार, निखिल ने अपनी बात कही।','Sabne Nikhil ki taraf dekha. Aur is baar, Nikhil ne apni baat kahi.',1.5),
 K('k1','मैडम, बाहर बारिश है। और umbrellas, shelf पर नहीं हैं। दो carton, stock room में रखे हैं।','Madam, baahar baarish hai. Aur umbrellas, shelf par nahi hain. 2 carton, stock room mein rakhe hain.',.9),
 N4('e2','कल ग्यारह customers ने, umbrella माँगी थी। और हर बार team ने कहा था, stock नहीं है।','Kal 11 customers ne, umbrella maangi thi. Aur har baar team ne kaha tha, stock nahi hai.',1.4),
 N4('e3','यही बात, निखिल कल बताना चाहता था।','Yahi baat, Nikhil kal bataana chahta tha.',1.0),
 E3('n7','तो आज का focus, umbrella है। Thank you, निखिल।','Toh aaj ka focus, umbrella hai. Thank you, Nikhil.',1.2),
 N4('e4','Huddle, चार मिनट चालीस second में ख़त्म हुई। और शाम तक, इक्यावन bills बने।','Huddle, 4 minute 40 second mein khatm hui. Aur shaam tak, 51 bills bane.',2.7),
 N5('f1','Huddle के तीन rules याद रखिए। Standing. On time. Every day.','Huddle ke 3 rules yaad rakhiye. Standing. On time. Every day.',3.6),
 N5('f2','और end में, एक question ज़रूर पूछिए। क्या किसी को, कुछ बताना है?','Aur end mein, ek question zaroor poochiye. Kya kisi ko, kuch bataana hai?',.8),
 N5('g1','अपनी अगली shift पर, एक huddle lead कीजिए। और phone पर, पाँच मिनट का timer set कीजिए।','Apni agli shift par, ek huddle lead kijiye. Aur phone par, 5 minute ka timer set kijiye.',1.4),
 N5('g2','और अपनी team में, उस person की तरफ़ ज़रूर देखिए, जो सबसे कम बोलता है।','Aur apni team mein, us person ki taraf zaroor dekhiye, jo sabse kam bolta hai.',1.3),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","nikhil":"sd5bV3QomAJtiGe812sZ"}
TAG={'a1':'[calm] ','a2':'[serious] ','a3':'[serious] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','b4':'[serious] ','c1':'[calm] ','c2':'[calm] ','c3':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','e1':'[warmly] ','e2':'[calm] ','e3':'[calm] ','e4':'[confident] ','f1':'[confident] ','f2':'[calm] ','g1':'[confident] ','g2':'[warmly] ','n1':'[serious] ','n2':'[calm] ','n3':'[confident] ','n4':'[confident] ','n5':'[confident] ','n6':'[warmly] ','n7':'[warmly] ','k1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
HUD=lambda m,seqs=(),pre=None: [who_(n,*( [(m[0],m[1])] if isinstance(m,tuple) else m)) for n in ('priya','rohit','ritu')]+[who_('nikhilstaff',*([(m[0],m[1])] if isinstance(m,tuple) else m),seqs=list(seqs))]
HUD2=lambda team,nik: [who_(n,team) for n in ('priya','rohit','ritu')]+[NK(*nik)]
CROWD=lambda *m: [who_(n,*m) for n in ('nikhil','arjun','meera','kavita','anjali')]
DOOR=[.36,.0,.64,.5625]; RAIN=dict(k='rain',box=DOOR,count=46); pen=lambda *k: thing('pen',760,460,list(k),d=.6)
RAIN2=[dict(k='rain',count=90)]; RAIN3=[dict(k='rain',count=34)]
SHOTS=[
 # a hand nobody sees
 shot({'at':'a1'},'hud',(1,1.07),'92% 40%',HUD((far('a1'),'calm'),[G('h','a1','hand',-.15)])),
 shot(A('a1','उसे',-.15),'nikh',(1,1.05),'50% 42%',[NK((far('a1'),'worry'),seqs=[G('h','a1','hand',-3)])]),
 shot(A('a2',pad=-.40),'speech',(1,1.03),'50% 42%',[NE((far('a2'),'worry'))]),
 shot(A('a2','नहीं',-.35),'hud',(1.10,1.14),'96% 38%',HUD((far('a2'),'calm'),[G('h','a1','hand',-3,A('a2',E,-.1))])),
 shot(A('a3',pad=-.35),'line',(1,1.05),'50% 45%',CROWD((far('a3'),'calm'),(A('a3','ग्यारह',-.2),'ask')),[chip(A('a3','ग्यारह',.0),'11 sales lost')]),
 # twenty-two minutes
 shot(A('b1',pad=-.75),'wait',(1,1.05),'50% 45%',[RAIN],fade=True),
 shot(A('b1','Huddle',-.20),'clock3',(1,1.05),'55% 48%'),
 shot(A('n1',pad=-.40),'speech',(1,1.03),'50% 42%',[NE((far('n1'),'worry'),seqs=[G('g','n1','target',-.2,A('n1','Display',-.4))])]),
 shot(A('n1','Display',-.15),'hud',(1,1.04),'50% 42%',HUD((far('n1'),'calm'))),
 shot(A('n1','billing',-.25),'speech',(1.08,1.12),'50% 36%',[NE((far('n1'),'worry'))]),
 shot(A('b2',pad=-.45),'clock3',(1.02,1.12),'55% 48%',[dict(k='seq',n='go',keys=[A('b2','पाँच',-.1,to=5/22,dur=.45),A('b2','दस',-.1,to=10/22,dur=.45),A('b2','बाईस',-.15,to=1,dur=.9)])]),
 shot(A('b2',E,.05),'hud',(1.03,1.05),'50% 42%',HUD((far('b2'),'worry'))),
 shot(A('b3',pad=-.35),'wait',(1,1.07),'50% 45%',[st('people',far('b3')),RAIN]),
 shot(A('n2',pad=-.45),'speech',(1.02,1.05),'50% 42%',[NE((far('n2'),'calm'))]),
 shot(A('n2',E,.20),'hud',(1,1.05),'50% 42%',HUD((far('n2'),'worry'))),
 shot(A('b4',pad=-.10),'speech',(1.08,1.13),'50% 36%',[NE((far('b4'),'worry'))]),
 # why
 shot(A('c1',pad=-.55),'nehab',(1,1.05),'50% 40%',[NE((far('c1'),'sad'))]),
 shot(A('c1','इसलिए',-.20),'hcard',(1,1.04),'45% 45%'),
 shot(A('c1','team',-.25),'hud',(1.02,1.06),'50% 42%',HUD((far('c1'),'worry'))),
 # five minutes left
 shot(A('c2',pad=-.75),'nikst',(1,1.05),'50% 45%',[NK((far('c2'),'calm'))],[chip(A('c2','अगले',.0),'Agla din',side='left')],fade=True),
 shot(A('c2','Store',-.25),'tim',(1,1.05),'50% 48%',[thing('phone',60,420,[A('c2','Store',-.25,x=0,y=0,dur=.6)],d=.6)]),
 shot(A('c3',pad=-.45),'speech',(1,1.03),'50% 42%',[NE((far('c3'),'calm'))]),
 shot(A('c3','सिर्फ़',-.20),'hcard',(1,1.05),'45% 45%'),
 # the four things
 shot(A('d1',pad=-.55),'hcard',(1.04,1.08),'45% 25%',[st('hc1',A('d1','number',-.05))]),
 shot(A('n3',pad=-.20),'speech',(1,1.03),'50% 42%',[NE((far('n3'),'warm'))]),
 shot(A('d2',pad=-.35),'hcard',(1.04,1.08),'45% 40%',[st('hc1',far('d2'),A('d2','goal',-.05)),st('hc2',A('d2','goal',-.05))]),
 shot(A('n4',pad=-.20),'speech',(1.08,1.11),'50% 36%',[NE((far('n4'),'warm'),seqs=[G('g','n4','पैंतालीस',-.3,A('n4',E,-.1))])]),
 shot(A('d3',pad=-.35),'hcard',(1.04,1.08),'45% 58%',[st('hc2',far('d3'),A('d3','focus',-.05)),st('hc3',A('d3','focus',-.05))]),
 shot(A('n5',pad=-.20),'speech',(1,1.03),'50% 42%',[NE((far('n5'),'warm'))]),
 shot(A('n5','door',-.25),'prient',(1,1.04),'50% 42%',[PR((far('n5'),'smile'))]),
 shot(A('d4',pad=-.45),'hcard',(1.04,1.09),'45% 78%',[st('hc3',far('d4'),A('d4','नाम',-.05)),st('hc4',A('d4','नाम',-.05))]),
 shot(A('n6',pad=-.35),'speech',(1.02,1.05),'50% 42%',[NE((far('n6'),'warm'),seqs=[G('g','n6','निखिल',-.2,A('n6','stock',.2))])]),
 shot(A('n6','stock',-.10),'nikh',(1,1.04),'50% 42%',[NK((far('n6'),'calm'))]),
 shot(A('n6','Thank',-.20),'nikh',(1.10,1.16),'48% 34%',[NK((far('n6'),'calm'),(A('n6','Thank',.35),'smile'))]),
 # they look at him
 shot(A('e1',pad=-.70),'hud2',(1,1.05),'60% 42%',HUD2((far('e1'),'warm'),[(far('e1'),'warm')])),
 shot(A('e1','इस',-.20),'nikh',(1,1.03),'50% 42%',[NK((far('e1'),'calm'),seqs=[G('h','e1','बार',-.1)])]),
 shot(A('k1',pad=-.35),'hud2',(1.05,1.09),'78% 40%',HUD2((far('k1'),'warm'),[(far('k1'),'calm')])),
 shot(A('k1','umbrellas',-.20),'umbs',(1,1.05),'50% 50%'),
 shot(A('k1','दो',-.20),'cart',(1,1.08),'42% 48%'),
 # what he wanted to say
 shot(A('e2',pad=-.60),'wait',(1.02,1.07),'50% 45%',[st('people',far('e2')),RAIN],[chip(A('e2','ग्यारह',.0),'Kal: 11 customers')]),
 shot(A('e2','हर',-.20),'umbs',(1.06,1.12),'50% 62%'),
 shot(A('e3',pad=-.50),'hud',(1.05,1.12),'94% 38%',HUD((far('e3'),'calm'),[G('h','e3','यही',-3)]),tone='flash'),
 shot(A('n7',pad=-.55),'speech',(1,1.04),'50% 42%',[NE((far('n7'),'smile'))]),
 shot(A('n7','focus',-.20),'hcard',(1.04,1.09),'45% 58%',[st('hc4',far('n7'),A('n7','umbrella',-.05)),st('hc5',A('n7','umbrella',-.05))]),
 shot(A('n7','Thank',-.20),'hud2',(1.02,1.06),'70% 42%',HUD2((far('n7'),'smile'),[(far('n7'),'warm'),(A('n7','Thank',.5),'smile')])),
 shot(A('n7',E,.40),'umbs',(1,1.04),'50% 50%',[st('u2',A('n7',E,.70),A('n7',E,1.0)),st('u4',A('n7',E,1.0),A('n7',E,1.3)),st('u6',A('n7',E,1.3))]),
 shot(A('e4',pad=-.35),'tim',(1,1.05),'50% 48%',[thing('phone',0,0,[],[(far('e4'),'done')],d=.6)]),
 shot(A('e4','शाम',-.25),'hcard',(1.02,1.08),'45% 82%',[st('dy0',far('e4'),A('e4','इक्यावन',.0)),st('dy1',A('e4','इक्यावन',.0))]),
 shot(A('e4',E,.35),'parade',(1,1.05),'50% 45%',RAIN2+[who_(n,(far('e4'),'smile')) for n in ('kavita','sharmaji','meera')]+RAIN3),
 # three rules and one question
 shot(A('f1',pad=-.75),'speech',(1,1.03),'50% 42%',[NE((far('f1'),'warm'))],fade=True),
 shot(A('f1','Standing',-.38),'hud',(1,1.04),'50% 42%',HUD((far('f1'),'smile')),[chip(A('f1','Standing',.0),'1. Standing')]),
 shot(A('f1','On',-.15),'clock3',(1,1.04),'55% 48%',over=[chip(A('f1','On',.0),'2. On time')]),
 shot(A('f1','Every',-.15),'prient',(1,1.04),'50% 42%',[PR((far('f1'),'warm'))],[chip(A('f1','Every',.0),'3. Every day')]),
 shot(A('f2',pad=-.40),'speech',(1.02,1.05),'50% 42%',[NE((far('f2'),'warm'),seqs=[G('g','f2','question',-.2,A('f2','क्या',.2))])]),
 shot(A('f2','क्या',-.20),'hud',(1,1.05),'50% 42%',HUD((far('f2'),'calm')),[dict(term(A('f2','कुछ',-.2),'Kisi ko kuch bataana hai?','Har huddle ka aakhri question'),side='left')]),
 # yours
 shot(A('g1',pad=-.75),'hcard',(1,1.05),'45% 48%',[st('hc4',far('g1')),pen(A('g1','अपनी',-.2,x=60,y=60,dur=.8),A('g1','कीजिए',-.1,x=860,y=480,dur=.8))],fade=True),
 shot(A('g1','phone',-.25),'tim',(1,1.05),'50% 48%',[thing('phone',60,420,[A('g1','phone',-.25,x=0,y=0,dur=.6)],d=.6)]),
 shot(A('g2',pad=-.65),'hud',(1,1.10),'94% 38%',HUD((far('g2'),'calm')),fade=True),
 shot(A('g2','सबसे',-.25),'nikh',(1,1.06),'50% 42%',[NK((far('g2'),'calm'),(A('g2',E,-.1),'smile'),seqs=[G('h','g2','है',.25)])]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5','narrator6')}},"lesson":{"title":"The Five-Minute Huddle","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Nikhil":"Dishant","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
