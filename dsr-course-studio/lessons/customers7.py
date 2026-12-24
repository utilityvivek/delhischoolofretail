#!/usr/bin/env python3
# Difficult Customers and Returns, lesson 7: After the Customer Leaves
# python3 lessons/customers7.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'after-customer'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
P1,P2,P3=V('priya','Priya','priya'),V('priya','Priya','priya2'),V('priya','Priya','priya3');V1=V('vikram','Vikram','vikram');A1=V('arjun','Arjun','arjun');M1=V('anjali','Anjali','anjali')
lines=[
 N1('a1','रात के ग्यारह बजे, DSR Shoes को, एक star मिला। और review में, प्रिया का नाम लिखा था।','Raat ke 11 baje, DSR Shoes ko, 1 star mila. Aur review mein, Priya ka naam likha tha.',.9),
 A1('j1','प्रिया ने कहा था, कल आइए, shoes ready होंगे। मैं गया। वहाँ, किसी को कुछ पता ही नहीं था।','Priya ne kaha tha, kal aaiye, shoes ready honge. Main gaya. Wahan, kisi ko kuch pata hi nahi tha.',.9,radio=True),
 N1('b1','प्रिया को, बहुत बुरा लगा। उस दिन, अर्जुन की help करने के लिए, उसने अपना lunch भी skip किया था।','Priya ko, bahut bura laga. Us din, Arjun ki help karne ke liye, usne apna lunch bhi skip kiya tha.',1.0),
 N1('b2','गुस्से में, उसने जवाब लिखा। अर्जुन जी, आप झूठ बोल रहे हैं। आपका bill, और आपका number, दोनों मेरे पास हैं।','Gusse mein, usne jawaab likha. Arjun ji, aap jhooth bol rahe hain. Aapka bill, aur aapka number, dono mere paas hain.',1.0),
 V1('v1','प्रिया, post करने से पहले, एक बात सोचिए। यह जवाब, कौन पढ़ेगा?','Priya, post karne se pehle, ek baat sochiye. Yeh jawaab, kaun padhega?',1.2),
 P1('p1','अर्जुन.','Arjun.',.6),
 V1('v2','और वो सब लोग भी, जो कल, हमारा store search करेंगे।','Aur woh sab log bhi, jo kal, hamara store search karenge.',.7),
 V1('v3','और एक बात। सुबह की team को, shoes के बारे में, किसने बताया था?','Aur ek baat. Subah ki team ko, shoes ke baare mein, kisne bataya tha?',1.4),
 N2('c1','प्रिया, चुप हो गई। उसने, किसी को नहीं बताया था। अर्जुन, सच लिख रहे थे।','Priya, chup ho gayi. Usne, kisi ko nahi bataya tha. Arjun, sach likh rahe the.',1.2),
 N3('d1','Customer के जाने के बाद भी, चार काम बाकी रहते हैं। एक। उसी time, एक note लिखिए। कौन आया। क्या हुआ। क्या promise किया। और कौन, कब तक पूरा करेगा।','Customer ke jaane ke baad bhi, 4 kaam baaki rehte hain. Ek. Usi time, ek note likhiye. Kaun aaya. Kya hua. Kya promise kiya. Aur kaun, kab tak poora karega.',1.2),
 N3('d2','दो। अगली shift को, ख़ुद बताइए। क्योंकि customer, आपके पास नहीं, store के पास वापस आता है।','Do. Agli shift ko, khud bataiye. Kyonki customer, aapke paas nahi, store ke paas wapas aata hai.',.9),
 N3('d3','तीन। Online review का जवाब, चार lines में लिखिए। Thank you. Sorry. अब क्या हो रहा है। और बात किससे करनी है।','Teen. Online review ka jawaab, 4 lines mein likhiye. Thank you. Sorry. Ab kya ho raha hai. Aur baat kisse karni hai.',.9),
 N3('d4','पर customer का number, bill, या कोई private बात, कभी public में मत लिखिए। Customer की private information share करना, law में, unfair trade practice है।','Par customer ka number, bill, ya koi private baat, kabhi public mein mat likhiye. Customer ki private information share karna, law mein, unfair trade practice hai.',.9),
 N4('e1','प्रिया ने, पूरा जवाब delete किया। और फिर से लिखा।','Priya ne, poora jawaab delete kiya. Aur phir se likha.',1.2),
 P2('p2','Feedback के लिए, thank you. आपको दो बार आना पड़ा, इसके लिए sorry. आपके shoes, कल सुबह दस बजे से ready होंगे। Please, store के number पर, मुझसे बात कीजिए। प्रिया।','Feedback ke liye, thank you. Aapko 2 baar aana pada, iske liye sorry. Aapke shoes, kal subah 10 baje se ready honge. Please, store ke number par, mujhse baat kijiye. Priya.',1.0),
 N4('d5','और चौथा काम, आपके अपने लिए है। दो minute. पानी पीजिए। गहरी साँस लीजिए। किसी colleague से बात कीजिए। ताकि, इस customer का गुस्सा, अगले customer तक न पहुँचे।','Aur chautha kaam, aapke apne liye hai. 2 minute. Paani peejiye. Gehri saans leejiye. Kisi colleague se baat kijiye. Taaki, is customer ka gussa, agle customer tak na pahunche.',1.3),
 N4('e2','अर्जुन आए। अपने shoes ले गए। पर वो एक star, नहीं बदला।','Arjun aaye. Apne shoes le gaye. Par woh 1 star, nahi badla.',1.3),
 N4('e3','और अगले Saturday, एक नई customer आईं।','Aur agle Saturday, ek nayi customer aayin.',1.0),
 M1('m1','मैंने, आपका एक star वाला review पढ़ा था। और फिर, उसके नीचे, आपका जवाब। इसीलिए, यहाँ आई हूँ।','Maine, aapka 1 star waala review padha tha. Aur phir, uske neeche, aapka jawaab. Isiliye, yahan aayi hoon.',1.2),
 N5('g1','आज, अपने store का, एक बुरा review चुनिए। और उसका जवाब, चार lines में लिखिए। Post करने से पहले, supervisor को दिखाइए।','Aaj, apne store ka, ek bura review chuniye. Aur uska jawaab, 4 lines mein likhiye. Post karne se pehle, supervisor ko dikhaiye.',1.9),
 N5('g2','और लिखने से पहले, ख़ुद से पूछिए। इसे, और कौन पढ़ेगा?','Aur likhne se pehle, khud se poochiye. Ise, aur kaun padhega?',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","priya":"FFmp1h1BMl0iVHA0JxrI","vikram":"qDuRKMlYmrm8trt5QyBn","arjun":"hC0z6DOwpu8grDLQlXgI","anjali":"f1abxvIEijusskcPWE5x"}
TAG={'a1':'[calm] ','j1':'[serious] ','b1':'[calm] ','b2':'[serious] ','v1':'[calm] ','p1':'[calm] ','v2':'[calm] ','v3':'[calm] ','c1':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[confident] ','d4':'[serious] ','e1':'[calm] ','p2':'[warmly] ','d5':'[warmly] ','e2':'[calm] ','e3':'[calm] ','m1':'[warmly] ','g1':'[confident] ','g2':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO,RT,PR_,SM,KR,VK,SN,MM,MA,HA,SU,ST=[(lambda n: lambda *m,**k: who_(n,*m,**k))(n) for n in ('rohit','ritu','priya','simran','kiran','vikram','sneha','meera','maa','harpreet','sunita','stranger')]
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
MAN=dict(k='thing',n='man',x=0,y=0,r=0,keys=[],states=[],d=1.0)
ph=lambda *s: thing('phone',0,0,[],list(s))
SC=lambda n,on,off=None: dict(k='paper',n=n,on=on,size=[1200,750],**({'off':off} if off else {}))
def LP(cue,z,o,*q,name='lapd',**k): # the screen fills most of the picture; a strong zoom goes to the place that is given
    near=max(z)>1.17; f=1.12 if near else 1.30; return shot(cue,name,(round(z[0]*f,3),round(z[1]*f,3)),o if near else '30% 72%',[SC(*i) for i in q],**k)
W=lambda n,a=None: (lambda *m,**k: who_(n,*m,**({'as':a,**k} if a else k)))
SJ,UR,KV,AJ,AN,MS,C5=W('sharmaji','sharma'),W('suraj'),W('kavita'),W('arjun'),W('anjali'),W('sharmaain','mrssharma'),W('cust5')
PH_=lambda n,on,off=None: dict(k='paper',n=n,on=on,size=[620,1300],**({'off':off} if off else {}))
REC=lambda l,t=12: dict(k='rec',on=far(l),**{'from':t})
def SQ(p,l,*c,k0=0): # pages that fill up line by line: p + number, the next one at every cue
    q=[far(l),*c]; return [st(p+str(k0+i),q[i],q[i+1] if i+1<len(q) else None) for i in range(len(q))]
def two(X,Y): return lambda l,a,b,*x: [*x,*([X((far(l),a))] if a else []),*([Y((far(l),b))] if b else [])]
PV,AP,AR,WP,AQ=two(PR,VK),two(AJ,PR),two(AJ,UR),two(PR,RT),two(AN,PR); up=lambda n,l: st(n,far(l))
SHOTS=[
 # one star
 LP({'at':'a1'},(1,1.05),'50% 46%',('g7_0',far('a1')),name='lapn'),
 LP(A('a1','और',-.20),(1.22,1.30),'34% 50%',('g7_0',far('a1')),name='lapn'),
 shot(A('j1',pad=-.55),'ap7',(1,1.03),'50% 44%',AP('j1','calm','smile')),
 shot(A('j1','मैं',-.25),'ar7',(1,1.03),'50% 44%',AR('j1','worry','calm')),
 shot(A('j1','किसी',-.25),'ar7',(1.07,1.11),'50% 42%',AR('j1','stern','worry')),
 shot(A('b1',pad=-.70),'pv7',(1.10,1.14),'25% 40%',PV('b1','sad','calm'),fade=True),
 shot(A('b1','उस',-.25),'ap7',(1.03,1.06),'62% 44%',AP('b1','smile','warm')),
 shot(A('b2',pad=-.65),'pv7',(1.14,1.17),'25% 39%',PV('b2','stern','calm')),
 LP(A('b2','अर्जुन',-.30),(1,1.04),'50% 54%',('g7_1',far('b2')),name='lapn'),
 LP(A('b2','आपका',-.25),(1.20,1.27),'46% 64%',('g7_1',far('b2')),name='lapn'),
 # who will read this?
 shot(A('v1',pad=-.70),'pv7',(1.03,1.06),'74% 42%',PV('v1','stern','calm')),
 LP(A('v1','यह',-.25),(1.06,1.12),'46% 60%',('g7_1',far('v1'))),
 shot(A('p1',pad=-.40),'pv7',(1.12,1.14),'25% 39%',PV('p1','stern','calm')),
 shot(A('v2',pad=-.35),'pv7',(1,1.03),'50% 44%',PV('v2','worry','calm')),
 shot(A('v3',pad=-.60),'pv7',(1.06,1.09),'75% 41%',PV('v3','worry','calm')),
 shot(A('v3','किसने',-.30),'pv7',(1.22,1.28),'24% 37%',PV('v3','worry','calm')),
 shot(A('c1',pad=-.80),'pv7',(1.33,1.39),'24% 36%',PV('c1','sad','calm')),
 shot(A('c1','उसने',-.25),'ar7',(1.02,1.06),'50% 44%',AR('c1','worry','worry')),
 LP(A('c1','अर्जुन',-.25),(1.20,1.27),'42% 46%',('g7_0',far('c1'))),
 # four things
 shot(A('d1',pad=-.65),'card7',(1,1.04),'50% 34%',SQ('j7t','d1',A('d1','note',-.35))),
 shot(A('d1','कौन',-.25),'card7',(1,1.06),'50% 50%',SQ('j7n','d1',A('d1','कौन',-.05),A('d1','क्या',-.05),A('d1','promise',-.15),A('d1','कब',-.25))),
 shot(A('d2',pad=-.50),'card7',(1.02,1.05),'50% 46%',SQ('j7t','d2',A('d2','अगली',-.05),k0=1)),
 shot(A('d2','क्योंकि',-.25),'ar7',(1,1.04),'50% 44%',AR('d2','calm','worry')),
 shot(A('d3',pad=-.50),'card7',(1.02,1.05),'50% 60%',SQ('j7t','d3',A('d3','Online',-.05),k0=2)),
 shot(A('d3','Thank',-.35),'card7',(1,1.06),'50% 50%',SQ('j7r','d3',A('d3','Thank',-.05),A('d3','Sorry',-.05),A('d3','अब',-.05),A('d3','बात',-.05))),
 shot(A('d4',pad=-.50),'card7',(1,1.05),'50% 50%',SQ('j7p','d4',A('d4','number',-.10),A('d4','bill',-.10),A('d4','private',-.15))),
 LP(A('d4','Customer',-.35),(1.18,1.26),'46% 62%',('g7_1',far('d4'),A('d4','private',.0,n=2)),('g7_2',A('d4','private',.0,n=2))),
 # the second answer
 LP(A('e1',pad=-.80),(1,1.04),'46% 58%',('g7_2',far('e1'),A('e1','delete',.05)),('g7_3',A('e1','delete',.05)),fade=True),
 shot(A('e1','और',-.20),'pv7',(1.05,1.09),'27% 42%',PV('e1','calm','warm')),
 LP(A('p2',pad=-.50),(1,1.04),'50% 54%',('g7_3',far('p2'),A('p2','thank',-.10)),('g7_n1',A('p2','thank',-.10),A('p2','sorry',-.15)),('g7_n2',A('p2','sorry',-.15))),
 LP(A('p2','आपके',-.25),(1.18,1.24),'44% 64%',('g7_n2',far('p2'),A('p2','ready',-.35)),('g7_n3',A('p2','ready',-.35))),
 LP(A('p2','Please',-.25),(1.10,1.15),'46% 62%',('g7_n4',far('p2'))),
 shot(A('p2','मुझसे',-.25),'pv7',(1.10,1.14),'25% 40%',PV('p2','warm','smile')),
 # two minutes
 shot(A('d5',pad=-.65),'card7',(1.02,1.05),'50% 78%',SQ('j7t','d5',A('d5','अपने',-.10),k0=3)),
 shot(A('d5','दो',-.25),'wat7',(1,1.04),'36% 50%',WP('d5','sad','warm')),
 shot(A('d5','गहरी',-.25),'wat7',(1.10,1.14),'26% 40%',WP('d5','calm','warm')),
 shot(A('d5','किसी',-.25),'wat7',(1,1.03),'50% 44%',WP('d5','warm','smile')),
 shot(A('d5','ताकि',-.25),'wat7',(1.06,1.10),'30% 42%',WP('d5','smile','smile')),
 # the star did not change
 shot(A('e2',pad=-.85),'ap7',(1,1.03),'50% 46%',AP('e2','smile','smile',up('bag','e2')),fade=True),
 LP(A('e2','पर',-.20),(1.22,1.32),'42% 34%',('g7_4',far('e2'))),
 shot(A('e3',pad=-.70),'an7',(1,1.03),'50% 44%',AQ('e3','smile','calm'),[chip(A('e3','Saturday',-.15),'Agla Saturday')],fade=True),
 shot(A('m1',pad=-.60),'an7',(1.05,1.08),'26% 42%',AQ('m1','calm','calm')),
 LP(A('m1','नीचे',-.35),(1.04,1.10),'46% 62%',('g7_4',far('m1'),A('m1','जवाब',-.10)),('g7_5',A('m1','जवाब',-.10))),
 shot(A('m1','इसीलिए',-.25),'an7',(1,1.04),'50% 44%',AQ('m1','smile','smile')),
 # yours
 LP(A('g1',pad=-.85),(1,1.04),'50% 46%',('g7_0',far('g1')),fade=True),
 shot(A('g1','चार',-.25),'card7',(1,1.05),'50% 50%',SQ('j7r','g1',k0=4)),
 shot(A('g1','Post',-.25),'pv7',(1,1.03),'50% 44%',PV('g1','smile','smile')),
 shot(A('g2',pad=-.50),'card7',(1,1.05),'50% 52%',[st('j7q',far('g2'))]),
 shot(A('g2','पढ़ेगा',-.05),'an7',(1.02,1.06),'50% 44%',AQ('g2','smile','smile')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card7','j7t0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"After the Customer Leaves","course":"Skill","lessonLabel":"Difficult Customers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Priya":"Tarini","Vikram":"Taksh","Arjun":"Yash","Anjali":"Monika","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
