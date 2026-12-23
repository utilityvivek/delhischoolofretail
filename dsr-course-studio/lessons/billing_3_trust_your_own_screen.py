#!/usr/bin/env python3
# Billing Without Losses, lesson 3: UPI, Trust Your Own Screen
# python3 lessons/billing_3_trust_your_own_screen.py [order]: writes the lesson's dialogue.json; with "order" also the texts for the voices (order.json)
from lessonkit import *
SLUG = 'trust-your-own-screen'
N1,N2,N3,N4=[V('narrator',None,'narrator'+s) for s in ('','2','3','4')]
R=V('ritu','Ritu','ritu');K=V('vikram','Vikram','vikram');S=V('sneha','Sneha','sneha');C=V('stranger','Customer','stranger');B=V('soundbox','Sound box','soundbox')
lines=[
 N1('a1','इस फ़ोन पर लिखा है, पेमेंट सफल हुआ।','Is phone par likha hai, payment safal hua.',.9),
 N1('a2','और यह साउंड बॉक्स, चुप है।','Aur yeh sound box, chup hai.',.7),
 N1('a3','इन दोनों में से एक ग़लत है। और रितु के पास फ़ैसला लेने के लिए, सिर्फ़ दस सेकंड हैं।','In dono mein se ek galat hai. Aur Ritu ke paas faisla lene ke liye, sirf 10 second hain.',.7),
 N1('b1','रितु बहुत विनम्र थी। उसे किसी भी कस्टमर से रुकने के लिए कहना अच्छा नहीं लगता था।','Ritu bahut vinamra thi. Use kisi bhi customer se rukne ke liye kehna achha nahi lagta tha.',1.0),
 C('x1','मैडम, पेमेंट हो गया है, यह देखिए। मेरी ट्रेन छूट जाएगी।','Madam, payment ho gaya hai, yeh dekhiye. Meri train chhoot jaayegi.',.7),
 N1('b2','पीछे पाँच कस्टमर्स इंतज़ार कर रहे थे। रितु ने हेडफ़ोन का बॉक्स उसे सौंप दिया।','Peechhe 5 customers intezaar kar rahe the. Ritu ne headphone ka box use saunp diya.',.6),
 N1('b3','चार हज़ार नौ सौ निन्यानवे रुपये। वो पैसे स्टोर तक कभी नहीं पहुँचे।','4,999 rupaye. Woh paise store tak kabhi nahi pahunche.',.8),
 K('v1','रितु, वो पेमेंट की स्क्रीन नहीं थी। वो सिर्फ़ एक तस्वीर थी।','Ritu, woh payment ki screen nahi thi. Woh sirf ek tasveer thi.',1.0),
 N2('c1','अगले दिन, रितु ने एक और ग़लती की। इस बार, बिल्कुल उलटी।','Agle din, Ritu ne ek aur galti ki. Is baar, bilkul ulti.',1.6),
 S('s1','मेरे अकाउंट से पैसे कट गए हैं। यह देखिए, बैंक का मैसेज भी आया है।','Mere account se paise kat gaye hain. Yeh dekhiye, bank ka message bhi aaya hai.',.7),
 R('r1','कल भी एक कस्टमर ने यही कहा था। मैं आप पर भरोसा नहीं कर सकती।','Kal bhi ek customer ne yahi kaha tha. Main aap par bharosa nahi kar sakti.',.6),
 N2('c2','पूरी क्यू स्नेहा को देखने लगी। और स्नेहा, सच बोल रही थी।','Poori queue Sneha ko dekhne lagi. Aur Sneha, sach bol rahi thi.',1.0),
 N2('c3','उसका पेमेंट पेंडिंग था। पैसे उसके अकाउंट से कट चुके थे, पर स्टोर तक पहुँचे नहीं थे।','Uska payment pending tha. Paise uske account se kat chuke the, par store tak pahunche nahi the.',1.0),
 K('v2','रितु, कस्टमर पर न शक कीजिए, न भरोसा। भरोसा सिर्फ़ अपनी स्क्रीन पर कीजिए।','Ritu, customer par na shak kijiye, na bharosa. Bharosa sirf apni screen par kijiye.',1.4),
 K('v3','पेमेंट का प्रमाण तीन जगह मिलता है। साउंड बॉक्स, स्टोर का ऐप, और POS।','Payment ka pramaan 3 jagah milta hai. Sound box, store ka app, aur POS.',.7),
 K('v4','फिर तीन बातें मिलाइए। राशि, समय, और स्टेटस।','Phir teen baatein milaiye. Raashi, samay, aur status.',.6),
 N2('d1','पेमेंट पेंडिंग हो, तो बिल होल्ड पर रखिए। दो मिनट बाद, स्टेटस दोबारा देखिए।','Payment pending ho, toh bill hold par rakhiye. Do minute baad, status dobara dekhiye.',.9),
 B('y1','एक हज़ार छह सौ पचास रुपये प्राप्त हुए।','1,650 rupaye praapt hue.',1.3,radio=True),
 R('r2','मुझे माफ़ कर दीजिए। आप सच बोल रही थीं।','Mujhe maaf kar dijiye. Aap sach bol rahi thin.',.8),
 N3('d2','पेमेंट फ़ेल हो जाए, तो कस्टमर दूसरे तरीक़े से पेमेंट कर सकते हैं। कटे हुए पैसे, बैंक उनके अकाउंट में लौटा देता है। इसमें कुछ दिन लग सकते हैं।','Payment fail ho jaaye, toh customer doosre tareeke se payment kar sakte hain. Kate hue paise, bank unke account mein lauta deta hai. Isme kuch din lag sakte hain.',2.5),
 N3('d3','राशि ग़लत हो, तो सुपरवाइज़र को बुलाइए। ज़्यादा आए हुए पैसे, स्टोर के ऐप से ही वापस किए जाते हैं।','Raashi galat ho, toh supervisor ko bulaiye. Zyada aaye hue paise, store ke app se hi wapas kiye jaate hain.',.8),
 N3('d4','और एक बात याद रखिए। पैसे पाने के लिए, PIN कभी नहीं लगता। अगर कोई रिक्वेस्ट PIN माँगे, तो पैसे आ नहीं रहे, जा रहे हैं।','Aur ek baat yaad rakhiye. Paise paane ke liye, PIN kabhi nahi lagta. Agar koi request PIN maange, toh paise aa nahi rahe, ja rahe hain.',.8),
 K('v5','और कस्टमर से, बस एक वाक्य कहिए।','Aur customer se, bas ek vaakya kahiye.',1.0),
 R('r3','यह आप पर शक नहीं है। हमारी स्क्रीन पर पेमेंट दिखते ही, मैं आपका बिल पूरा कर दूँगी।','Yeh aap par shak nahi hai. Hamari screen par payment dikhte hi, main aapka bill poora kar doongi.',.8),
 N3('e1','रितु ने यही वाक्य हर कस्टमर से कहा। हर बार, उसी मुस्कान के साथ।','Ritu ne yahi vaakya har customer se kaha. Har baar, usi muskaan ke saath.',.7),
 N4('f1','एक महीने बाद, एक कस्टमर बहुत जल्दी में था।','Ek mahine baad, ek customer bahut jaldi mein tha.',1.6),
 C('x2','मैडम, पेमेंट हो गया है। मेरी ट्रेन छूट जाएगी।','Madam, payment ho gaya hai. Meri train chhoot jaayegi.',.8),
 dict(id='r4',same='r3',gap=1.0),
 N4('f2','वो दो मिनट रुका। फिर बिना कुछ कहे, स्टोर से चला गया।','Woh do minute ruka. Phir bina kuch kahe, store se chala gaya.',1.6),
 N4('f3','रितु ने उसे पहचाना नहीं। उसे पहचानने की ज़रूरत भी नहीं पड़ी।','Ritu ne use pehchana nahi. Use pehchanne ki zaroorat bhi nahi padi.',.9),
 N4('g1','साल दो हज़ार इक्कीस में, दिल्ली पुलिस ने एक व्यक्ति को गिरफ़्तार किया था। पुलिस के अनुसार, उसने एक नक़ली पेमेंट ऐप से, दो सौ से ज़्यादा दुकानदारों को धोखा दिया था।','Saal 2021 mein, Delhi Police ne ek vyakti ko giraftaar kiya tha. Police ke anusaar, usne ek nakli payment app se, 200 se zyada dukaandaaron ko dhokha diya tha.',1.8),
 N4('g2','अपनी अगली शिफ़्ट पर, एक साथी के साथ अभ्यास कीजिए। वो कहे, कि पेमेंट हो गया है। और आपकी स्क्रीन पर, कुछ न आया हो।','Apni agli shift par, ek saathi ke saath abhyaas kijiye. Woh kahe, ki payment ho gaya hai. Aur aapki screen par, kuch na aaya ho.',1.1),
 N4('g3','तब आप क्या कहेंगे?','Tab aap kya kahenge?',.7),
]
VO={"narrator":"FmBhnvP58BK0vz65OOj7","ritu":"u85ZUJcrmMUUrog2JcvZ","vikram":"qDuRKMlYmrm8trt5QyBn","sneha":"xccfcojYYGnqTTxwZEDU","stranger":"WeK8ylKjTV2trMlayizC","soundbox":"ZI6I4a3UGgs1DXxqWjBV"}
TAG={'a1':'[calm] ','a3':'[serious] ','b1':'[calm] ','b3':'[serious] ','c1':'[calm] ','c3':'[serious] ','d1':'[confident] ','d2':'[confident] ','d4':'[serious] ','e1':'[warmly] ','f1':'[calm] ','g1':'[serious] ','g2':'[confident] ','g3':'[calm] ','v1':'[calm] ','v2':'[calm] ','v3':'[confident] ','v5':'[warmly] ','r1':'[serious] ','r2':'[calm] ','r3':'[warmly] ','s1':'[serious] ','x1':'[serious] ','y1':'[confident] '}
record(SLUG, lines, VO, TAG)
LINE=['nikhil','arjun','meera','kavita','anjali']; line=lambda *m: [who_(n,*m) for n in LINE]
ph=lambda at,w=None,pad=0,x0=900,dur=.7,states=(),extra=(): thing('phone',x0,120,[A(at,w,pad,x=0,y=0,dur=dur),*extra],list(states))
num=lambda i,on: dict(k='num',pt=f'p{i}',text=str(i),on=on)
SHOTS=[
 # one of these two is wrong
 shot({'at':'a1'},'claim',(1,1.07),'72% 50%',[ph('a1','इस',-.40)]),
 shot(A('a2',pad=-.30),'sound3',(1,1.09),'50% 52%'),
 shot(A('a3',pad=-.35),'claim',(1.02,1.07),'45% 50%',[thing('phone')]),
 shot(A('a3','और',-.18),'ritu',(1,1.07),'50% 42%',[who_('ritu',(A('a3','और',-1),'worry'))],[chip(A('a3','दस',-.1),'10 second')]),
 shot(A('b1',pad=-.60),'serve',(1,1.06),'50% 38%',[st('w49',A('b1',pad=-3)),who_('ritu',(A('b1',pad=-1),'smile'),(A('b1','रुकने',.0),'calm'))]),
 shot(A('x1',pad=-.45),'claim',(1.02,1.10),'66% 48%',[ph('x1',None,-.40,700,.6)]),
 shot(A('b2',pad=-.35),'line',(1,1.05),'50% 40%',line()),
 shot(A('b2','रितु',-.20),'handover',(1,1.04),'55% 50%',[thing('box',-430,0,[A('b2','बॉक्स',-.2,x=0,y=0,dur=1.0)],still=True,d=.8)]),
 shot(A('b3',pad=-.40),'app',(1,1.08),'50% 48%'),
 shot(A('v1',pad=-.60),'duo3',(1,1.04),'40% 42%',[who_('vikram'),who_('ritu',(A('v1',pad=-1),'sad'))]),
 shot(A('v1','वो',-.22,n=2),'claim',(1.05,1.12),'68% 46%',[thing('phone',states=[(A('v1','सिर्फ़',.05),'pic')])]),
 # the opposite mistake
 shot(A('c1',pad=-.95),'serve',(1.02,1.08),'50% 38%',[who_('ritu',(A('c1',pad=-2),'calm'))],fade=True),
 shot(A('s1',pad=-.45),'sneha',(1,1.05),'50% 42%',[who_('sneha')]),
 shot(A('s1','यह',-.18),'cust',(1,1.05),'50% 50%',[ph('s1','यह',-.18,820,.55)]),
 shot(A('r1',pad=-.45),'ritu',(1.02,1.08),'50% 42%',[who_('ritu',(A('r1',pad=-1),'stern'))]),
 shot(A('c2',pad=-.55),'line',(1.02,1.12),'50% 36%',line((A('c2','स्नेहा',-.1),'ask'))),
 shot(A('c2','और',-.18),'sneha',(1.02,1.10),'50% 44%',[who_('sneha',(A('c2','और',-1),'sad'))]),
 shot(A('c3',pad=-.55),'cust',(1,1.06),'50% 50%',[thing('phone',states=[(A('c3','पेंडिंग',-.1),'pend')])]),
 shot(A('c3','पर',-.18),'app',(1,1.05),'50% 48%'),
 # trust neither: trust your screen
 shot(A('v2',pad=-.95),'duo3',(1,1.07),'50% 42%',[who_('vikram'),who_('ritu',(A('v2',pad=-2),'sad'),(A('v2',E,-.2),'calm'))],fade=True),
 shot(A('v3',pad=-.40),'proof',(1,1.05),'50% 52%',[st('sb',A('v3','साउंड',-.05)),st('app',A('v3','स्टोर',-.05)),st('pos',A('v3','POS',-.05)),num(1,A('v3','साउंड',-.1)),num(2,A('v3','स्टोर',-.1)),num(3,A('v3','POS',-.1))]),
 shot(A('v4',pad=-.35),'app',(1,1.06),'50% 48%',[st('r0',A('v4',pad=-1)),st('r1',A('v4','राशि',-.05)),st('r2',A('v4','समय',-.05)),st('r3',A('v4','स्टेटस',-.05))]),
 shot(A('d1',pad=-.50),'posx',(1,1.06),'50% 48%',[st('hold',A('d1','होल्ड',-.05))],[chip(A('d1','दो',-.1),'2 minute baad',side='left')]),
 shot(A('y1',pad=-.95),'sound3',(1,1.07),'50% 52%',[st('on',A('y1',pad=-.42))]),
 shot(A('r2',pad=-.50),'ritu',(1.03,1.07),'50% 42%',[who_('ritu',(A('r2',pad=-1),'sad'))]),
 shot(A('r2',E,.12),'sneha',(1.02,1.05),'50% 42%',[who_('sneha',(A('r2',E,-1),'worry'),(A('r2',E,.30),'warm'))]),
 shot(A('d2',pad=-.45),'cust',(1,1.06),'50% 50%',[ph('d2',None,-.45,820,.6,[(A('d2',pad=-2),'pend'),(A('d2','फ़ेल',-.05),'fail'),(A('d2','लौटा',-.15),'back')])]),
 shot(A('d3',pad=-.40),'app',(1,1.06),'50% 48%',[st('wrong',A('d3',pad=-1)),st('ref',A('d3','वापस',-.15))]),
 shot(A('d4',pad=-.45),'app',(1.02,1.12),'50% 55%',[st('pin',A('d4','पैसे',-.15)),st('pinx',A('d4','जा',-.10))]),
 # one sentence
 shot(A('v5',pad=-.60),'duo3',(1.02,1.06),'42% 42%',[who_('vikram',(A('v5',pad=-1),'warm')),who_('ritu',(A('v5',pad=-1),'calm'),(A('v5',E,.0),'warm'))]),
 shot(A('r3',pad=-.45),'serve',(1,1.07),'50% 38%',[who_('ritu',(A('r3',pad=-1),'smile'),seqs=[G('g','r3','हमारी',-.15,A('r3',E,.05))])]),
 shot(A('e1',pad=-.40),'line',(1,1.04),'50% 40%',line()),
 shot(A('e1','हर',-.18,n=2),'serve',(1.06,1.10),'50% 34%',[who_('ritu',(A('e1','हर',-1),'smile'))]),
 # a month later
 shot(A('f1',pad=-.95),'serve',(1,1.04),'50% 38%',[st('w49',A('f1',pad=-3)),who_('ritu',(A('f1',pad=-2),'warm'))],fade=True),
 shot(A('x2',pad=-.50),'claim',(1.02,1.09),'66% 48%',[ph('x2',None,-.45,800,.5)]),
 shot(A('r4',pad=-.55),'serve',(1,1.07),'50% 38%',[st('w49',A('r4',pad=-3)),who_('ritu',(A('r4',pad=-1),'smile'),seqs=[G('g','r4','हमारी',-.15,A('r4',E,.05))])]),
 shot(A('f2',pad=-.75),'claim',(1.02,1.12),'16% 55%',[thing('phone',keys=[A('f2','फिर',.15,x=1000,y=160,dur=1.2)])]),
 shot(A('f3',pad=-.50),'ritu',(1,1.09),'50% 42%',[who_('ritu',(A('f3',pad=-1),'calm'),(A('f3',E,.05),'warm'))]),
 # it happened
 shot(A('g1',pad=-1.05),'claim',(1.04,1.12),'66% 46%',[thing('phone',states=[(A('g1',pad=-2),'pic')])],[chip(A('g1','दिल्ली',-.1),'Delhi, 2021')],fade=True),
 shot(A('g1','दो',-.20,n=2),'app',(1,1.05),'50% 48%',over=[chip(A('g1','दो',-.1,n=2),'200+ dukaandaar')]),
 shot(A('g2',pad=-.65),'duo3',(1,1.05),'50% 42%',[who_('vikram',(A('g2',pad=-1),'warm')),who_('ritu',(A('g2',pad=-1),'warm'))],fade=True),
 shot(A('g2','और',-.18),'proof',(1,1.05),'50% 52%'),
 shot(A('g3',pad=-.45),'claim',(1,1.08),'48% 50%',[ph('g3',None,-.45,800,.6)]),
]
scenes=[{"type":"shots","quiet":True,"from":"a1","shots":SHOTS}]
spec={"tempo":{**{k:1.05 for k in ('narrator','narrator2','narrator3','narrator4')}},"lesson":{"title":"UPI: Trust Your Own Screen","course":"Operations","lessonLabel":"Billing Without Losses","tail":2.4,"full":True,"subtitles":False,"mixed":True,"music":f"lessons/{SLUG}/mix.mp3","musicVolume":1},"voices":{"narrator":"Viraj","Ritu":"Shivani","Vikram":"Taksh","Sneha":"Kanika","Customer":"Srikant","Sound box":"Riya","ids":VO,"model":"eleven_v4, one take each"},"lines":lines,"scenes":scenes}
save(SLUG, spec)
