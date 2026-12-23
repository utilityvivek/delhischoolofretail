#!/usr/bin/env python3
# First-Time Supervisor, lesson 6: The Talk You Are Avoiding
# python3 lessons/sup6.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'hard-talk'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
E1,E2,E3=[V('neha','Neha','neha'+s) for s in ('','2','3')];R1,R2=V('rohit','Rohit','rohit'),V('rohit','Rohit','rohit2');H=V('harpreet','Harpreet','harpreet')
lines=[
 N1('a1','हर सुबह, नेहा trial room के mirror से, एक बात कहती थी।','Har subah, Neha trial room ke mirror se, ek baat kehti thi.',.9),
 E1('n1','रोहित, मुझे आपसे, कुछ बात करनी है।','Rohit, mujhe aapse, kuch baat karni hai.',.6),
 N1('a2','और फिर पूरे दिन, वो रोहित से, कुछ नहीं कहती थी।','Aur phir poore din, woh Rohit se, kuch nahi kehti thi.',.8),
 N1('a3','यह, दो हफ़्तों से चल रहा था।','Yeh, 2 hafton se chal raha tha.',.7),
 N1('b1','Duty पर, रोहित बार-बार phone देखता था। कल शाम, एक customer ने उसके सामने, चार minute wait किया।','Duty par, Rohit baar-baar phone dekhta tha. Kal shaam, ek customer ne uske saamne, 4 minute wait kiya.',1.3),
 N1('b2','और फिर वो, बिना shopping किए, चली गईं।','Aur phir woh, bina shopping kiye, chali gayin.',.8),
 N1('b3','नेहा ने सब देखा। पर उसे डर था, कि रोहित नाराज़ हो जाएगा।','Neha ne sab dekha. Par use dar tha, ki Rohit naaraaz ho jaayega.',1.8),
 N2('c1','आज mirror के सामने, नेहा का patience ख़त्म हो गया।','Aaj mirror ke saamne, Neha ka patience khatm ho gaya.',1.3),
 E1('n2','आप हमेशा, phone पर रहते हैं! पिछले महीने भी, यही हुआ था!','Aap hamesha, phone par rehte hain! Pichhle mahine bhi, yahi hua tha!',.6),
 N2('c2','और तभी, पीछे से, एक आवाज़ आई।','Aur tabhi, peechhe se, ek awaaz aayi.',.9),
 H('h1','नेहा, mirror को तो सब पता चल गया। अब, रोहित को बताइए।','Neha, mirror ko toh sab pata chal gaya. Ab, Rohit ko bataiye.',1.0),
 H('h2','पर हमेशा मत कहिए। और पुरानी बातें भी मत लाइए। सिर्फ़ चार lines.','Par hamesha mat kahiye. Aur puraani baatein bhi mat laaiye. Sirf 4 lines.',.9),
 N3('d1','Line one. क्या हुआ। Line two. उसका impact क्या था। Line three. आप क्या expect करते हैं। और line four. कब से।','Line one. Kya hua. Line two. Uska impact kya tha. Line three. Aap kya expect karte hain. Aur line four. Kab se.',1.3),
 N3('d2','कोई insult नहीं। कोई पुरानी story नहीं।','Koi insult nahi. Koi puraani story nahi.',.8),
 N3('d3','दस minute बाद, stock room में।','10 minute baad, stock room mein.',1.3),
 E2('n3','रोहित, कल शाम, एक customer आपके सामने थीं, और आप phone देख रहे थे।','Rohit, kal shaam, ek customer aapke saamne thin, aur aap phone dekh rahe the.',.9),
 E2('n4','उन्होंने चार minute wait किया, और बिना shopping किए चली गईं।','Unhone 4 minute wait kiya, aur bina shopping kiye chali gayin.',.6),
 E2('n5','Duty पर, phone locker में रहेगा। आज से।','Duty par, phone locker mein rahega. Aaj se.',.6),
 N4('e1','बात, बीस seconds में पूरी हो गई। और फिर नेहा ने, सबसे मुश्किल काम किया। वो चुप रही।','Baat, 20 seconds mein poori ho gayi. Aur phir Neha ne, sabse mushkil kaam kiya. Woh chup rahi.',1.1),
 R1('r1','मेरे पापा, hospital में हैं। मैं हर घंटे, doctor के message का wait करता हूँ।','Mere Papa, hospital mein hain. Main har ghante, doctor ke message ka wait karta hoon.',2.0),
 N4('e2','दो हफ़्तों से नेहा, जिसे careless समझ रही थी, वो असल में, डरा हुआ था।','2 hafton se Neha, jise careless samajh rahi thi, woh asal mein, dara hua tha.',2.4),
 N4('e3','Rule नहीं बदला। पर रोहित, अब अकेला नहीं था।','Rule nahi badla. Par Rohit, ab akela nahi tha.',1.0),
 E3('n6','Hospital को, store का number दे दीजिए। Call आते ही, मैं ख़ुद आपको बताऊँगी।','Hospital ko, store ka number de dijiye. Call aate hi, main khud aapko bataungi.',.8),
 N5('f1','फिर नेहा ने, तीन चीज़ें लिखीं। Date, क्या बात हुई, और क्या decide हुआ।','Phir Neha ne, 3 cheezein likhin. Date, kya baat hui, aur kya decide hua.',1.2),
 N5('f2','और शाम छह बजे, store का phone बजा।','Aur shaam 6 baje, store ka phone baja.',1.3),
 R2('r2','Report, normal है।','Report, normal hai.',2.4),
 N5('g1','जो बात आप टाल रहे हैं, उसे आज चार lines में लिखिए। और अपने manager के साथ, practice कीजिए।','Jo baat aap taal rahe hain, use aaj 4 lines mein likhiye. Aur apne manager ke saath, practice kijiye.',2.0),
 N5('g2','फिर वो बात, mirror से नहीं, उसी person से कहिए।','Phir woh baat, mirror se nahi, usi person se kahiye.',1.0),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","neha":"Kst5kC1XP2R4S1YqEtCL","rohit":"e7ZLhtmSbbkWc2nP51X6","harpreet":"jY0hmAM0C7rB85PzKWFO"}
TAG={'a1':'[calm] ','a2':'[calm] ','a3':'[calm] ','b1':'[calm] ','b2':'[serious] ','b3':'[calm] ','c1':'[calm] ','c2':'[calm] ','d1':'[confident] ','d2':'[confident] ','d3':'[calm] ','e1':'[calm] ','e2':'[calm] ','e3':'[warmly] ','f1':'[confident] ','f2':'[calm] ','g1':'[confident] ','g2':'[warmly] ','n1':'[calm] ','n2':'[serious] ','n3':'[calm] ','n4':'[calm] ','n5':'[confident] ','n6':'[warmly] ','h1':'[warmly] ','h2':'[calm] ','r1':'[calm] ','r2':'[warmly] '}
record(SLUG, lines, VO, TAG)
term=lambda c,t,sub,off=None,side='left': {**c,'kind':'term','text':t,'sub':sub,'side':side,**({'off':off} if off else {})}
far=lambda at: A(at,pad=-3); NE=lambda *m,**k: who_('nehasup',*m,**{'as':'neha',**k}); NK=lambda *m,**k: who_('nikhilstaff',*m,**{'as':'nikhil',**k}); PR=lambda *m,**k: who_('priya',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k)
RO=lambda *m,**k: who_('rohit',*m,**k); HA=lambda *m,**k: who_('harpreet',*m,**k); KV=lambda *m,**k: who_('kavita',*m,**k)
pen=lambda *k: thing('pen',760,460,list(k),d=.6)
SHOTS=[
 # the mirror knows
 shot({'at':'a1'},'mirr6',(1.07,1.10),'50% 12%',[NE((far('a1'),'calm'))]),
 shot(A('n1',pad=-.35),'mirr6',(1.07,1.09),'52% 12%',[NE((far('n1'),'calm'),(A('n1','बात',.0),'worry'))]),
 shot(A('a2',pad=-.45),'neh6',(1,1.03),'50% 42%',[NE((far('a2'),'worry'))]),
 shot(A('a2','रोहित',-.20),'phon6',(1,1.04),'34% 42%',[RO((far('a2'),'calm'))]),
 shot(A('a3',pad=-.40),'mirr6',(1.07,1.11),'50% 12%',[NE((far('a3'),'sad'))],[chip(A('a3','दो',.0),'2 weeks')]),
 # what he does
 shot(A('b1',pad=-.75),'phon6',(1.08,1.13),'22% 40%',[RO((far('b1'),'calm'))],fade=True),
 shot(A('b1','कल',-.25),'phon6',(1,1.05),'60% 42%',[RO((far('b1'),'calm')),KV((far('b1'),'calm'),(A('b1','चार',.0),'worry'))],[chip(A('b1','चार',.0),'4 minute')]),
 shot(A('b2',pad=-.40),'phon6',(1.03,1.09),'80% 40%',[RO((far('b2'),'calm')),KV((far('b2'),'sad'))]),
 shot(A('b2',E,.10),'phon6',(1.03,1.05),'45% 42%',[RO((far('b2'),'calm'))]),
 shot(A('b3',pad=-.45),'neh6',(1.03,1.06),'50% 40%',[NE((far('b3'),'worry'))]),
 shot(A('b3','पर',-.20),'nehab',(1,1.05),'50% 40%',[NE((far('b3'),'sad'))]),
 # patience runs out
 shot(A('c1',pad=-.75),'mirr6',(1.07,1.10),'50% 12%',[NE((far('c1'),'worry'),(A('c1','patience',-.1),'stern'))],fade=True),
 shot(A('n2',pad=-.35),'mirr6',(1.07,1.10),'54% 12%',[NE((far('n2'),'stern'))]),
 shot(A('c2',pad=-.45),'mirr6',(1.07,1.08),'52% 12%',[NE((far('c2'),'stern'),(A('c2','आवाज़',.0),'worry'))]),
 shot(A('c2',E,.15),'mirr6',(1.14,1.17),'46% 10%',[st('two',far('c2')),HA((far('c2'),'warm')),NE((far('c2'),'worry'))]),
 shot(A('h2',pad=-.40),'mirr6',(1.14,1.17),'36% 10%',[st('two',far('h2')),HA((far('h2'),'calm')),NE((far('h2'),'calm'))]),
 shot(A('h2','चार',-.25),'card6',(1,1.03),'50% 45%'),
 # four lines
 shot(A('d1',pad=-.60),'card6',(1,1.04),'50% 40%',[st('fl1',A('d1','क्या',-.05),A('d1','उसका',-.05)),st('fl2',A('d1','उसका',-.05))]),
 shot(A('d1','आप',-.55),'card6',(1.08,1.12),'50% 78%',[st('fl2',far('d1'),A('d1','आप',-.05)),st('fl3',A('d1','आप',-.05),A('d1','कब',-.05)),st('fl4',A('d1','कब',-.05))]),
 shot(A('d2',pad=-.45),'card6',(1.02,1.06),'50% 48%',[st('nono',far('d2'))]),
 # the talk
 shot(A('d3',pad=-.80),'talk6',(1,1.03),'50% 42%',[NE((far('d3'),'calm')),RO((far('d3'),'calm'))],[chip(A('d3','दस',.0),'10 minute baad')],fade=True),
 shot(A('n3',pad=-.40),'talk6',(1.07,1.11),'20% 38%',[NE((far('n3'),'calm')),RO((far('n3'),'calm'))],[chip(A('n3','कल',-.1),'1. Kya hua')]),
 shot(A('n4',pad=-.35),'talk6',(1.09,1.13),'82% 38%',[NE((far('n4'),'calm')),RO((far('n4'),'calm'),(A('n4','बिना',.0),'sad'))],[chip(A('n4','चार',-.1),'2. Impact')]),
 shot(A('n5',pad=-.35),'lock6',(1,1.05),'50% 48%',[st('ph',A('n5','locker',-.10))],[chip(A('n5','Duty',.0),'3. Expectation',A('n5','आज',-.1)),chip(A('n5','आज',-.05),'4. Aaj se')]),
 shot(A('e1',pad=-.60),'talk6',(1,1.03),'50% 42%',[NE((far('e1'),'calm')),RO((far('e1'),'sad'))],[chip(A('e1','बीस',.0),'20 seconds',A('e1','फिर',-.1))]),
 shot(A('e1','सबसे',-.25),'talk6',(1.08,1.12),'20% 38%',[NE((far('e1'),'calm')),RO((far('e1'),'sad'))]),
 # what he says
 shot(A('r1',pad=-1.10),'talk6',(1.10,1.18),'84% 36%',[NE((far('r1'),'calm')),RO((far('r1'),'sad'),(A('r1','मैं',.0),'worry'))]),
 shot(A('r1',E,.30),'talk6',(1.08,1.12),'20% 38%',[NE((far('r1'),'sad')),RO((far('r1'),'sad'))]),
 shot(A('e2',pad=-.55),'phon6',(1.10,1.16),'22% 38%',[RO((far('e2'),'calm'),(A('e2','असल',-.1),'worry'))],tone='flash'),
 shot(A('e3',pad=-.50),'lock6',(1.04,1.08),'50% 48%',[st('ph',far('e3'))]),
 shot(A('e3','पर',-.20),'talk6',(1,1.03),'50% 42%',[NE((far('e3'),'warm')),RO((far('e3'),'calm'))]),
 shot(A('n6',pad=-.40),'talk6',(1.05,1.09),'24% 38%',[NE((far('n6'),'warm')),RO((far('n6'),'calm'),(A('n6','Call',.0),'warm'))]),
 # write it down
 shot(A('f1',pad=-.60),'card6',(1,1.05),'48% 50%',[st('wr0',far('f1'),A('f1','Date',-.05)),st('wr1',A('f1','Date',-.05),A('f1','बात',-.15)),st('wr2',A('f1','बात',-.15),A('f1','decide',-.15)),st('wr3',A('f1','decide',-.15)),pen(A('f1','नेहा',-.1,x=60,y=-60,dur=.7),A('f1','decide',-.2,x=40,y=90,dur=.5),A('f1',E,.1,x=860,y=460,dur=.8))]),
 shot(A('f2',pad=-.75),'call6',(1,1.03),'50% 45%',[NE((far('f2'),'worry')),RO((far('f2'),'worry'))],[chip(A('f2','छह',.0),'6:00 PM')],fade=True),
 shot(A('f2',E,.25),'call6',(1.05,1.12),'66% 36%',[NE((far('f2'),'worry')),RO((far('f2'),'worry'),(A('r2',pad=-.2),'smile'))]),
 shot(A('r2',E,.20),'call6',(1,1.05),'46% 42%',[NE((far('r2'),'smile')),RO((far('r2'),'smile'))]),
 # yours
 shot(A('g1',pad=-.75),'card6',(1,1.05),'50% 48%',[st('fl0',far('g1'),A('g1','चार',.0)),st('fl4',A('g1','चार',.0)),pen(A('g1','आज',-.2,x=60,y=-40,dur=.7),A('g1','लिखिए',.2,x=860,y=460,dur=.8))],fade=True),
 shot(A('g1','अपने',-.25),'mirr6',(1.14,1.17),'46% 10%',[st('two',far('g1')),HA((far('g1'),'warm')),NE((far('g1'),'calm'))]),
 shot(A('g2',pad=-.50),'mirr6',(1.07,1.10),'52% 12%',[NE((far('g2'),'calm'))]),
 shot(A('g2','उसी',-.25),'talk6',(1,1.05),'50% 42%',[NE((far('g2'),'warm')),RO((far('g2'),'warm'))]),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card6','fl0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"The Talk You Are Avoiding","course":"Management","lessonLabel":"First-Time Supervisor","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Neha":"Pooja","Rohit":"Niraj","Harpreet":"Jiten","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
