#!/usr/bin/env python3
# Respect at Work, lesson 1: What Respect Looks Like on the Floor
# python3 lessons/resp1.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'respect-floor'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1=V('neha','Neha','neha');R1,R2=V('rohit','Rohit','rohit'),V('rohit','Rohit','rohit2');S1=V('simran','Simran','simran')
lines=[
 N1('a1','Team के group पर, रोहित ने, एक joke भेजा। सब हँसे। सिमरन भी हँसी।','Team ke group par, Rohit ne, ek joke bheja. Sab hanse. Simran bhi hansi.',.9),
 N1('a2','और दो minute बाद, सिमरन ने, वो group छोड़ दिया।','Aur 2 minute baad, Simran ne, woh group chhod diya.',.9),
 N1('a3','अगर वो हँस रही थी, तो उसने group क्यों छोड़ा?','Agar woh hans rahi thi, toh usne group kyun chhoda?',.8),
 N1('b1','रोहित, team का सबसे funny person था। उसे लगता था, कि jokes से, नए लोग भी, जल्दी team का part बन जाते हैं।','Rohit, team ka sabse funny person tha. Use lagta tha, ki jokes se, naye log bhi, jaldi team ka part ban jaate hain.',1.2),
 N1('b2','सुबह, उसने सबके सामने कहा था।','Subah, usne sabke saamne kaha tha.',.9),
 R1('r1','वाह सिमरन! आज तो, आप heroine लग रही हैं!','Waah Simran! Aaj toh, aap heroine lag rahi hain!',.4),
 N1('b3','Lunch में, उसने सिमरन के कंधे पर, हाथ रखा। और शाम को, सिमरन की photo पर, एक funny sticker लगाकर, group में भेज दिया।','Lunch mein, usne Simran ke kandhe par, haath rakha. Aur shaam ko, Simran ki photo par, ek funny sticker lagakar, group mein bhej diya.',.8),
 N1('b4','तीनों बार, सिमरन हँसी।','Teeno baar, Simran hansi.',.8),
 N2('c1','अगले दिन, नेहा ने, सबको एक-एक chit दी।','Agle din, Neha ne, sabko ek-ek chit di.',1.3),
 E1('n1','अपना नाम मत लिखिए। सिर्फ़ यह लिखिए, कि हमारी team में, आपको क्या अच्छा नहीं लगता।','Apna naam mat likhiye. Sirf yeh likhiye, ki hamari team mein, aapko kya achha nahi lagta.',.6),
 N2('c2','छह लोग। छह chits. नेहा ने, पढ़ना शुरू किया।','6 log. 6 chits. Neha ne, padhna shuru kiya.',.9),
 N2('c3','पहली chit. मेरे looks पर comments. दूसरी chit. वही बात। तीसरी। चौथी। पाँचवीं। हर chit पर, वही बात।','Pehli chit. Mere looks par comments. Doosri chit. Wahi baat. Teesri. Chauthi. Paanchvi. Har chit par, wahi baat.',.8),
 N2('c4','छठी chit, रोहित की थी। उस पर लिखा था, कुछ नहीं। यहाँ, सब ख़ुश हैं।','Chhathi chit, Rohit ki thi. Us par likha tha, kuch nahi. Yahan, sab khush hain.',1.2),
 R2('r2','पर, सब तो हँसते थे।','Par, sab toh hanste the.',1.8),
 S1('s1','मैं नई थी, रोहित जी। अगर मैं नहीं हँसती, तो मैं अकेली रह जाती।','Main nayi thi, Rohit ji. Agar main nahi hansti, toh main akeli reh jaati.',1.3),
 N3('d1','हँसी का मतलब, हमेशा हाँ नहीं होता। Respect का test, यह नहीं है, कि आपका मतलब क्या था। Test यह है, कि सामने वाले को, कैसा लगा।','Hansi ka matlab, hamesha haan nahi hota. Respect ka test, yeh nahi hai, ki aapka matlab kya tha. Test yeh hai, ki saamne waale ko, kaisa laga.',2.5),
 N3('d2','चार जगह, ध्यान रखिए। एक। Jokes. किसी की body, looks, या personal life पर, joke मत कीजिए।','4 jagah, dhyaan rakhiye. Ek. Jokes. Kisi ki body, looks, ya personal life par, joke mat kijiye.',1.0),
 N3('d3','दो। Touch. किसी को, पूछे बिना, touch मत कीजिए। Hello, या namaste, काफ़ी है।','Do. Touch. Kisi ko, pooche bina, touch mat kijiye. Hello, ya namaste, kaafi hai.',.8),
 N3('d4','तीन। Comments. Looks पर नहीं, काम पर comment कीजिए।','Teen. Comments. Looks par nahi, kaam par comment kijiye.',.8),
 N3('d5','चार। WhatsApp. Team group में, सिर्फ़ काम की बातें। और किसी की photo, उनकी permission के बिना, कभी मत भेजिए।','Chaar. WhatsApp. Team group mein, sirf kaam ki baatein. Aur kisi ki photo, unki permission ke bina, kabhi mat bhejiye.',.8),
 N4('e1','शाम को, रोहित, सिमरन के पास आया।','Shaam ko, Rohit, Simran ke paas aaya.',1.3),
 R2('r3','सिमरन, मुझे लगा, आप ख़ुश हैं। मैंने कभी, पूछा ही नहीं। Sorry. अब, ऐसा नहीं होगा।','Simran, mujhe laga, aap khush hain. Maine kabhi, poocha hi nahi. Sorry. Ab, aisa nahi hoga.',.6),
 R2('r4','और, आपका आज का display, बहुत अच्छा बना है।','Aur, aapka aaj ka display, bahut achha bana hai.',.9),
 N4('e2','इस बार, सिमरन, सच में हँसी।','Is baar, Simran, sach mein hansi.',1.4),
 N5('g1','आज, अपनी team के लिए, respect का एक rule लिखिए।','Aaj, apni team ke liye, respect ka ek rule likhiye.',1.8),
 N5('g2','और अगली बार, जब सब हँस रहे हों, तो एक बार देखिए। कौन, सिर्फ़ साथ देने के लिए, हँस रहा है।','Aur agli baar, jab sab hans rahe hon, toh ek baar dekhiye. Kaun, sirf saath dene ke liye, hans raha hai.',1.2),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","rohit":"e7ZLhtmSbbkWc2nP51X6","simran":"ZI6I4a3UGgs1DXxqWjBV"}
TAG={'a1':'[calm] ','a2':'[serious] ','a3':'[calm] ','b1':'[calm] ','b2':'[calm] ','b3':'[calm] ','b4':'[calm] ','c1':'[calm] ','c2':'[calm] ','c3':'[serious] ','c4':'[calm] ','d1':'[serious] ','d2':'[confident] ','d3':'[confident] ','d4':'[confident] ','d5':'[confident] ','e1':'[calm] ','e2':'[warmly] ','g1':'[confident] ','g2':'[warmly] ','n1':'[calm] ','r1':'[warmly] ','r2':'[calm] ','r3':'[serious] ','r4':'[warmly] ','s1':'[calm] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
def TM(l,m='smile',**o): return [who_(n,(far(l),o.get(n,m))) for n in ('ritu','kiran','simran','rohit','priya','nikhilstaff')]
FU=lambda l,r,s: [RO((far(l),r)),SM((far(l),s))]
SHOTS=[
 # she laughed, and she left
 shot({'at':'a1'},'wa1',(1,1.04),'45% 40%',[ph((A('a1','सब',-.05),'wg1'),(A('a1','सिमरन',-.05),'wg2'))]),
 shot(A('a2',pad=-.40),'wa1',(1.04,1.10),'45% 55%',[ph((far('a2'),'wg2'),(A('a2','group',.05),'wg3'))]),
 shot(A('a3',pad=-.45),'sim9',(1,1.05),'50% 42%',[SM((far('a3'),'sad'))]),
 # the funny one
 shot(A('b1',pad=-.70),'team1',(1,1.04),'50% 42%',TM('b1'),fade=True),
 shot(A('b1','उसे',-.25),'team1',(1.10,1.14),'62% 35%',TM('b1')),
 shot(A('b2',pad=-.45),'fun1',(1,1.03),'50% 42%',FU('b2','smile','calm')),
 shot(A('r1',pad=-.25),'fun1',(1.08,1.12),'20% 35%',[RO((far('r1'),'smile')),SM((far('r1'),'calm'),(A('r1',E,-.1),'smile'))]),
 shot(A('b3',pad=-.40),'fun1',(1.14,1.18),'92% 32%',[RO((far('b3'),'smile')),SM((far('b3'),'calm'),(A('b3','कंधे',.0),'worry'))]),
 shot(A('b3','और',-.25),'wa1',(1,1.05),'45% 40%',[ph((far('b3'),'wp0'))]),
 shot(A('b4',pad=-.40),'fun1',(1.12,1.16),'92% 32%',[RO((far('b4'),'smile')),SM((far('b4'),'smile'))]),
 # six chits
 shot(A('c1',pad=-.75),'speech',(1,1.03),'50% 42%',[NE((far('c1'),'calm'))],fade=True),
 shot(A('n1',pad=-.35),'speech',(1.05,1.09),'50% 38%',[NE((far('n1'),'warm'))]),
 shot(A('c2',pad=-.45),'card1',(1,1.03),'50% 45%',[st('ci0',far('c2'))]),
 shot(A('c3',pad=-.40),'card1',(1,1.04),'50% 38%',[st('ci0',far('c3'),A('c3','पहली',-.05)),st('ci1',A('c3','पहली',-.05),A('c3','दूसरी',-.05)),st('ci2',A('c3','दूसरी',-.05))]),
 shot(A('c3','तीसरी',-.35),'card1',(1.05,1.10),'50% 62%',[st('ci2',far('c3'),A('c3','तीसरी',-.05)),st('ci3',A('c3','तीसरी',-.05),A('c3','चौथी',-.05)),st('ci4',A('c3','चौथी',-.05),A('c3','पाँचवीं',-.05)),st('ci5',A('c3','पाँचवीं',-.05))]),
 shot(A('c4',pad=-.55),'card1',(1.10,1.16),'72% 88%',[st('ci5',far('c4'),A('c4','कुछ',-.10)),st('ci6',A('c4','कुछ',-.10))]),
 shot(A('r2',pad=-1.10),'team1',(1,1.03),'50% 42%',TM('r2','sad',nikhilstaff='worry',rohit='calm')),
 shot(A('s1',pad=-.70),'fun1',(1.05,1.09),'80% 36%',FU('s1','sad','sad')),
 shot(A('s1',E,.25),'fun1',(1.12,1.16),'10% 32%',FU('s1','sad','sad')),
 # what respect is
 shot(A('d1',pad=-.60),'sim9',(1.03,1.07),'50% 40%',[SM((far('d1'),'calm'))]),
 shot(A('d1','Respect',-.25),'card1',(1,1.05),'50% 48%',[st('rt0',far('d1'),A('d1','आपका',-.10)),st('rt1',A('d1','आपका',-.10),A('d1','सामने',-.10)),st('rt2',A('d1','सामने',-.10))]),
 shot(A('d2',pad=-.55),'card1',(1,1.05),'50% 35%',[st('rf0',far('d2'),A('d2','Jokes',-.05)),st('rf1',A('d2','Jokes',-.05))]),
 shot(A('d2','किसी',-.20),'wa1',(1,1.05),'45% 40%',[ph((far('d2'),'wg1'))]),
 shot(A('d3',pad=-.45),'card1',(1.03,1.06),'50% 45%',[st('rf1',far('d3'),A('d3','Touch',-.05)),st('rf2',A('d3','Touch',-.05))]),
 shot(A('d3','Hello',-.25),'prient',(1,1.04),'50% 42%',[PR((far('d3'),'smile'))]),
 shot(A('d4',pad=-.45),'card1',(1.04,1.08),'50% 65%',[st('rf2',far('d4'),A('d4','Comments',-.05)),st('rf3',A('d4','Comments',-.05))]),
 shot(A('d5',pad=-.45),'card1',(1.05,1.09),'50% 80%',[st('rf3',far('d5'),A('d5','WhatsApp',-.05)),st('rf4',A('d5','WhatsApp',-.05))]),
 shot(A('d5','और',-.25),'wa1',(1.02,1.07),'45% 40%',[ph((far('d5'),'wp0'))]),
 # he asks, at last
 shot(A('e1',pad=-.75),'fun1',(1,1.03),'50% 42%',[st('disp',far('e1'))]+FU('e1','calm','calm'),fade=True),
 shot(A('r3',pad=-.35),'fun1',(1.05,1.09),'22% 36%',[st('disp',far('r3'))]+FU('r3','sad','calm')),
 shot(A('r3','Sorry',-.30),'fun1',(1,1.03),'50% 42%',[st('disp',far('r3'))]+FU('r3','sad','calm')),
 shot(A('r4',pad=-.60),'fun1',(1,1.05),'50% 55%',[st('disp',far('r4')),RO((far('r4'),'calm'),(A('r4','display',.0),'smile')),SM((far('r4'),'calm'),(A('r4','अच्छा',.0),'smile'))]),
 shot(A('e2',pad=-.75),'fun1',(1.05,1.06),'86% 34%',[st('disp',far('e2'))]+FU('e2','warm','smile')),
 # yours
 shot(A('g1',pad=-.75),'card1',(1,1.05),'50% 45%',[st('ru0',far('g1'),A('g1','rule',-.05)),st('ru1',A('g1','rule',-.05)),pen(A('g1','अपनी',-.2,x=60,y=-40,dur=.7),A('g1',E,.0,x=860,y=460,dur=.8))],fade=True),
 shot(A('g2',pad=-.50),'team1',(1,1.03),'50% 42%',TM('g2')),
 shot(A('g2','कौन',-.25),'team1',(1.12,1.20),'82% 26%',TM('g2',kiran='worry')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card1','ci0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"What Respect Looks Like on the Floor","course":"Core","lessonLabel":"Respect at Work","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Rohit":"Niraj","Simran":"Riya","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
