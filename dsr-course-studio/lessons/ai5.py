#!/usr/bin/env python3
# AI for Store Managers, lesson 5: Rosters and Checklists
# python3 lessons/ai5.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'roster-draft'
N1,N2,N3,N4,N5=[V('narrator',None,'narrator'+s) for s in ('','2','3','4','5')]
H1,H2=V('harpreet','Harpreet','harpreet'),V('harpreet','Harpreet','harpreet2');S1=V('simran','Simran','simran');U1=V('suraj','Suraj','suraj')
lines=[
 N1('a1','Sunday, सुबह दस बजे। Billing counter पर, कोई नहीं था। Roster में वहाँ, सिर्फ़ एक letter लिखा था। S.','Sunday, subah 10 baje. Billing counter par, koi nahi tha. Roster mein wahan, sirf ek letter likha tha. S.',.9),
 N1('a2','सिमरन को लगा, S मतलब सूरज। और सूरज को लगा, S मतलब सिमरन।','Simran ko laga, S matlab Suraj. Aur Suraj ko laga, S matlab Simran.',.9),
 N1('b1','यह roster, AI ने बनाया था। बीस second में। और हरप्रीत सर ने, एक बात बिल्कुल सही की थी। AI को, staff के नाम नहीं दिए। सिर्फ़ initials.','Yeh roster, AI ne banaya tha. 20 second mein. Aur Harpreet sir ne, ek baat bilkul sahi ki thi. AI ko, staff ke naam nahi diye. Sirf initials.',1.4),
 H1('h1','पर मैं भूल गया, कि हमारे store में, S दो हैं।','Par main bhool gaya, ki hamare store mein, S do hain.',1.0),
 N2('c1','फिर उन्होंने, पूरा roster, ध्यान से देखा। और S, सिर्फ़ पहली गलती थी।','Phir unhone, poora roster, dhyaan se dekha. Aur S, sirf pehli galti thi.',1.4),
 N2('c2','K को, एक भी weekly off नहीं मिला था। R के पास, लगातार पाँच closing shifts थीं। और Saturday शाम, सबसे busy time में, सिर्फ़ दो लोग थे।','K ko, ek bhi weekly off nahi mila tha. R ke paas, lagataar 5 closing shifts thin. Aur Saturday shaam, sabse busy time mein, sirf 2 log the.',.9),
 N3('d1','तो अगली बार, AI को चार बातें बताइए। Shifts. Weekly offs. Busy hours. और ऐसे initials, जो सबके अलग हों। S one. S two.','Toh agli baar, AI ko 4 baatein bataiye. Shifts. Weekly offs. Busy hours. Aur aise initials, jo sabke alag hon. S1. S2.',1.4),
 N3('d2','फिर draft में, तीन चीज़ें, ख़ुद check कीजिए। Hours. Weekly off. और fairness. Hours और off, company के rules से match कीजिए।','Phir draft mein, 3 cheezein, khud check kijiye. Hours. Weekly off. Aur fairness. Hours aur off, company ke rules se match kijiye.',.9),
 N3('d3','और fairness? AI नहीं जानता, कि पिछले तीन Sundays, किसने काम किया। आप जानते हैं।','Aur fairness? AI nahi jaanta, ki pichhle 3 Sundays, kisne kaam kiya. Aap jaante hain.',.9),
 N3('d4','Checklist भी, ऐसे ही बनाइए। AI से, draft लिखवाइए। फिर वो line जोड़िए, जो सिर्फ़ आपका store जानता है।','Checklist bhi, aise hi banaiye. AI se, draft likhwaiye. Phir woh line jodiye, jo sirf aapka store jaanta hai.',1.1),
 H2('h2','जैसे, हमारे trial room की light, दो बार on करनी पड़ती है।','Jaise, hamare trial room ki light, do baar on karni padti hai.',.9),
 N4('e1','अगला Sunday, सुबह दस बजे। Counter पर, सिमरन थी। और सूरज, अपने weekly off पर।','Agla Sunday, subah 10 baje. Counter par, Simran thi. Aur Suraj, apne weekly off par.',1.7),
 S1('s1','Sir, अब मैं, S one हूँ।','Sir, ab main, S1 hoon.',1.0),
 U1('u1','और मैं, S two. पर tea time में, हम दोनों, सिर्फ़ S हैं।','Aur main, S2. Par tea time mein, hum dono, sirf S hain.',.9),
 N4('e2','पहले, roster में दो घंटे लगते थे। अब, पच्चीस minute. पाँच minute AI के। और बीस minute, हरप्रीत के check के।','Pehle, roster mein 2 ghante lagte the. Ab, 25 minute. 5 minute AI ke. Aur 20 minute, Harpreet ke check ke.',1.4),
 N5('g1','अगले हफ़्ते का roster, AI से draft करवाइए। और फिर ढूँढिए, कि उसने क्या गलत किया।','Agle hafte ka roster, AI se draft karwaiye. Aur phir dhoondhiye, ki usne kya galat kiya.',1.8),
 N5('g2','AI, letters को shifts में रखता है। उन letters के पीछे के लोगों को, आप जानते हैं।','AI, letters ko shifts mein rakhta hai. Un letters ke peeche ke logon ko, aap jaante hain.',1.1),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","harpreet":"jY0hmAM0C7rB85PzKWFO","simran":"ZI6I4a3UGgs1DXxqWjBV","suraj":"ejEbxInt9RlLEamjv6DW"}
TAG={'a1':'[calm] ','a2':'[calm] ','b1':'[calm] ','h1':'[calm] ','c1':'[serious] ','c2':'[serious] ','d1':'[confident] ','d2':'[confident] ','d3':'[serious] ','d4':'[confident] ','h2':'[warmly] ','e1':'[calm] ','s1':'[warmly] ','u1':'[warmly] ','e2':'[calm] ','g1':'[confident] ','g2':'[warmly] '}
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
SJ,UR,TR,RM,WF=W('sharmaji','sharma'),W('suraj'),W('tara'),W('ramesh'),W('sharmaain')
C2=lambda l,s,u: [SM((far(l),s)),UR((far(l),u))]
SHOTS=[
 # one letter
 shot({'at':'a1'},'cnt5',(1,1.08),'50% 50%'),
 LP(A('a1','Roster',-.25),(1,1.10),'60% 48%',('ro0',far('a1'),A('a1','S',-.10)),('ro1',A('a1','S',-.10))),
 shot(A('a2',pad=-.50),'cnt5',(1.03,1.07),'28% 40%',[SM((far('a2'),'worry'))]),
 shot(A('a2','और',-.20),'cnt5',(1.03,1.07),'72% 40%',[UR((far('a2'),'worry'))]),
 LP(A('b1',pad=-.70),(1,1.04),'50% 46%',('d_0',far('b1')),fade=True),
 shot(A('b1','और',-.20),'hn2',(1,1.05),'38% 42%',[HA((far('b1'),'calm'))]),
 LP(A('b1','नाम',-.60),(1.03,1.08),'50% 50%',('ro0',far('b1'))),
 shot(A('h1',pad=-.55),'hn2',(1.05,1.08),'28% 38%',[HA((far('h1'),'worry'))]),
 # and then he looked again
 shot(A('c1',pad=-.65),'hn2',(1.02,1.05),'34% 42%',[HA((far('c1'),'calm'))]),
 LP(A('c1','और',-.20),(1.06,1.14),'60% 48%',('ro1',far('c1'))),
 LP(A('c2',pad=-.50),(1.02,1.05),'50% 40%',('ro0',far('c2'),A('c2','K',-.05)),('ro2',A('c2','K',-.05))),
 LP(A('c2','R',-.20),(1.05,1.09),'44% 60%',('ro2',far('c2'),A('c2','R',-.05)),('ro3',A('c2','R',-.05))),
 LP(A('c2','और',-.20),(1.08,1.15),'56% 54%',('ro3',far('c2'),A('c2','Saturday',-.05)),('ro4',A('c2','Saturday',-.05))),
 shot(A('d1',pad=-.60),'hn2',(1.03,1.06),'32% 40%',[HA((far('d1'),'calm'))]),
 shot(A('d1','Shifts',-.40),'card5',(1,1.04),'50% 38%',[st('tl0',far('d1'),A('d1','Shifts',-.05)),st('tl1',A('d1','Shifts',-.05),A('d1','Weekly',-.05)),st('tl2',A('d1','Weekly',-.05),A('d1','Busy',-.05)),st('tl3',A('d1','Busy',-.05))]),
 shot(A('d1','और',-.20),'card5',(1.04,1.09),'50% 88%',[st('tl3',far('d1'),A('d1','initials',-.10)),st('tl4',A('d1','initials',-.10))]),
 LP(A('d2',pad=-.50),(1.02,1.07),'50% 50%',('d_1',far('d2'))),
 shot(A('d2','Hours',-.30),'card5',(1,1.05),'50% 50%',[st('ck0',far('d2'),A('d2','Hours',-.05)),st('ck1',A('d2','Hours',-.05),A('d2','Weekly',-.05)),st('ck2',A('d2','Weekly',-.05),A('d2','fairness',-.05)),st('ck3',A('d2','fairness',-.05))]),
 LP(A('d2','Hours',-.20,n=2),(1.02,1.07),'50% 48%',('ro5',far('d2'))),
 shot(A('d3',pad=-.50),'card5',(1,1.05),'50% 52%',[st('su0',far('d3'),A('d3','पिछले',-.05)),st('su1',A('d3','पिछले',-.05),A('d3','तीन',.1)),st('su2',A('d3','तीन',.1),A('d3','किसने',-.05)),st('su3',A('d3','किसने',-.05))]),
 shot(A('d3','आप',-.25),'hn2',(1.04,1.07),'30% 40%',[HA((far('d3'),'warm'))]),
 shot(A('d4',pad=-.55),'card5',(1,1.03),'50% 44%',[st('cl0',far('d4'))]),
 shot(A('d4','फिर',-.20),'card5',(1.03,1.08),'50% 80%',[st('cl0',far('d4'),A('d4','जोड़िए',-.10)),st('cl1',A('d4','जोड़िए',-.10))]),
 shot(A('h2',pad=-.45),'hn2',(1.03,1.06),'30% 40%',[HA((far('h2'),'warm'))]),
 # the next Sunday
 shot(A('e1',pad=-.80),'cnt5',(1,1.04),'42% 42%',[SM((far('e1'),'smile'))],fade=True),
 LP(A('e1','सूरज',-.45),(1.04,1.12),'60% 48%',('ro6',far('e1'))),
 shot(A('s1',pad=-.55),'cnt5',(1.03,1.06),'30% 40%',C2('s1','smile','calm'),fade=True),
 shot(A('u1',pad=-.50),'cnt5',(1.03,1.06),'70% 40%',C2('u1','smile','calm')),
 shot(A('u1','पर',-.20),'cnt5',(1,1.04),'50% 42%',C2('u1','smile','smile')),
 shot(A('e2',pad=-.65),'card5',(1,1.04),'50% 50%',[st('tm0',far('e2'),A('e2','दो',-.05)),st('tm1',A('e2','दो',-.05),A('e2','पच्चीस',-.05)),st('tm2',A('e2','पच्चीस',-.05))]),
 shot(A('e2','पाँच',-.20),'card5',(1.02,1.07),'50% 60%',[st('tn_0',far('e2'),A('e2','पाँच',-.05)),st('tn_1',A('e2','पाँच',-.05),A('e2','बीस',-.05)),st('tn_2',A('e2','बीस',-.05))]),
 # yours
 LP(A('g1',pad=-.80),(1,1.04),'50% 48%',('ro0',far('g1')),fade=True),
 LP(A('g1','और',-.20),(1.03,1.08),'50% 50%',('ro0',far('g1'),A('g1','ढूँढिए',-.10)),('ro3',A('g1','ढूँढिए',-.10))),
 LP(A('g2',pad=-.55),(1,1.04),'50% 48%',('ro5',far('g2'))),
 shot(A('g2','उन',-.25),'cnt5',(1,1.05),'50% 42%',C2('g2','smile','smile')),
]
def pages(shots,name,first): # the sheet's states become drawn pages on blank paper; `first` lies there until the first one comes
    for q in shots:
        if q['shot']!=name: continue
        it=[dict(i,k='paper') if i['k']=='state' else i for i in q['items']]; pp=[i for i in it if i['k']=='paper']
        if not pp or (pp[0]['on'].get('pad',pp[0]['on'].get('delay'))!=-3): it.insert(0,dict(k='paper',n=first,on={'at':q['at'],'delay':-3},**({'off':pp[0]['on']} if pp else {})))
        q['items']=it
pages(SHOTS,'card5','tl0')
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4','narrator5')}},"lesson":{"title":"Rosters and Checklists","course":"Skill","lessonLabel":"AI for Managers","tail":2.8,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Harpreet":"Jiten","Simran":"Riya","Suraj":"Ketan","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
