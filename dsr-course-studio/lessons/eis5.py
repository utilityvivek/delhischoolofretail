#!/usr/bin/env python3
# Electronics: Explain It Simply, lesson 5: "EMI Without Surprises"
# Ritu says "No cost, matlab zero!" out of kindness. 236 rupees of processing fee break what a TV of 24,000 had built.
# Kavita works on the helpline of an EMI company: she had known the fee all the time and only wanted to hear what the store would say. "Poora bata detin, toh bhi main, yahi TV leti."
# RBI Master Direction on credit and debit cards 2022, para 6(b)(iii): principal, interest and upfront discount shown clearly before the conversion; an EMI with interest is never called zero-interest or no-cost.
# python3 lessons/eis5.py [order]
from lessonkit import *
SLUG = 'emi-without-surprises'
narrator_1 = V('narrator', None, 'narrator')
ritu_1 = V('ritu', 'Ritu', 'ritu')
kavita_1 = V('kavita', 'Kavita', 'kavita')
kavita_2 = V('kavita', 'Kavita', 'kavita2')
ritu_2 = V('ritu', 'Ritu', 'ritu2')
narrator_2 = V('narrator', None, 'narrator2')
narrator_3 = V('narrator', None, 'narrator3')
ritu_3 = V('ritu', 'Ritu', 'ritu3')
sneha_1 = V('sneha', 'Sneha', 'sneha')
kavita_3 = V('kavita', 'Kavita', 'kavita3')
lines = [
 narrator_1('a1', 'TV की price थी, twenty-four thousand rupees।', 'TV ki price thi, 24,000 rupees.', 0.9),
 narrator_1('a2', 'पर customer का trust, सिर्फ़, two hundred thirty-six rupees में टूटा।', 'Par customer ka trust, sirf, 236 rupees mein toota.', 0.7),
 narrator_1('b1', 'कविता, घर के लिए, नया TV ले रही थीं। Budget, थोड़ा tight था।', 'Kavita, ghar ke liye, naya TV le rahi thin. Budget, thoda tight tha.', 1.3),
 ritu_1('r1', "Ma'am, इस पर no cost EMI है। Six months, सिर्फ़ four thousand हर month।", "Ma'am, is par no cost EMI hai. 6 months, sirf 4,000 har month.", 0.7),
 kavita_1('k1', 'और कोई charge तो नहीं?', 'Aur koi charge toh nahi?', 0.7),
 ritu_1('r2', "नहीं, ma'am। No cost, मतलब zero!", "Nahi, ma'am. No cost, matlab zero!", 0.6),
 narrator_1('b2', 'ऋतु ने, यह दिल से कहा था। Customer, पैसों की tension में हो, तो उसे अच्छा नहीं लगता।', 'Ritu ne, yeh dil se kaha tha. Customer, paison ki tension mein ho, toh use achha nahi lagta.', 0.9),
 narrator_1('b3', 'एक month बाद, EMI का statement आया। Four thousand, two hundred thirty-six।', '1 month baad, EMI ka statement aaya. 4,236.', 1.2),
 kavita_2('k2', 'ऋतु जी, यह two hundred thirty-six rupees, क्या हैं?', 'Ritu ji, yeh 236 rupees, kya hain?', 1.1),
 ritu_2('r3', "Ma'am, यह, processing fee है। और उस पर GST।", "Ma'am, yeh, processing fee hai. Aur us par GST.", 0.8),
 kavita_2('k3', 'तो zero, zero नहीं था?', 'Toh zero, zero nahi tha?', 1.1),
 ritu_2('r4', "Sorry, ma'am। यह amount, मैं दे देती हूँ।", "Sorry, ma'am. Yeh amount, main de deti hoon.", 1.6),
 kavita_2('k4', 'नहीं, ऋतु जी। बात, two hundred thirty-six rupees की नहीं है।', 'Nahi, Ritu ji. Baat, 236 rupees ki nahi hai.', 0.9),
 kavita_2('k5', 'मैं, एक EMI company की helpline पर काम करती हूँ। रोज़, यही call आती है। Store ने तो, zero बोला था।', 'Main, ek EMI company ki helpline par kaam karti hoon. Roz, yahi call aati hai. Store ne toh, zero bola tha.', 0.8),
 narrator_2('c1', 'मतलब, fee के बारे में, कविता को, पहले से पता था। उस दिन वह, सिर्फ़ देख रही थीं, कि store क्या बताता है।', 'Matlab, fee ke baare mein, Kavita ko, pehle se pata tha. Us din woh, sirf dekh rahi thin, ki store kya batata hai.', 2.2),
 kavita_2('k6', 'आप पूरा बता देतीं, तो भी मैं, यही TV लेती।', 'Aap poora bata detin, toh bhi main, yahi TV leti.', 1.1),
 narrator_3('e1', 'EMI में, five चीज़ें, पहले ही बता दीजिए।', 'EMI mein, 5 cheezein, pehle hi bata dijiye.', 1.8),
 narrator_3('e2', 'Price। कितने months। हर month कितना। Total कितना। और processing fee, GST के साथ।', 'Price. Kitne months. Har month kitna. Total kitna. Aur processing fee, GST ke saath.', 0.6),
 narrator_3('e3', 'No cost का मतलब है, कि interest जितना, discount मिल जाता है। यह मतलब नहीं, कि हर charge zero है।', 'No cost ka matlab hai, ki interest jitna, discount mil jaata hai. Yeh matlab nahi, ki har charge zero hai.', 0.8),
 narrator_3('e4', 'Card EMI पर, RBI का rule है। Principal, interest और discount, clear दिखना चाहिए।', 'Card EMI par, RBI ka rule hai. Principal, interest aur discount, clear dikhna chahiye.', 0.8),
 narrator_3('e5', 'Lender के papers, customer ख़ुद पढ़ें। और OTP भी, customer ख़ुद enter करें।', 'Lender ke papers, customer khud padhein. Aur OTP bhi, customer khud enter karein.', 0.7),
 ritu_3('r5', "Ma'am, price twenty-four thousand। Six months, four thousand हर month। Processing fee, GST के साथ, two hundred thirty-six। Total, twenty-four thousand, two hundred thirty-six।", "Ma'am, price 24,000. 6 months, 4,000 har month. Processing fee, GST ke saath, 236. Total, 24,236.", 1.4),
 sneha_1('s1', 'अच्छा है। अब, कोई surprise नहीं।', 'Achha hai. Ab, koi surprise nahi.', 0.8),
 narrator_3('g1', 'आज, offer sheet से, एक EMI चुनिए। और एक colleague को, total के साथ, समझाइए।', 'Aaj, offer sheet se, ek EMI chuniye. Aur ek colleague ko, total ke saath, samjhaiye.', 1.6),
 narrator_3('h1', 'अगले week, कविता की helpline पर, एक call आई।', 'Agle week, Kavita ki helpline par, ek call aayi.', 1.7),
 kavita_3('k7', 'Hello? जी? Store ने, सब कुछ, पहले ही बता दिया था?', 'Hello? Ji? Store ne, sab kuch, pehle hi bata diya tha?', 1.0),
 kavita_3('k8', 'यह तो, मैंने, पहली बार सुना है।', 'Yeh toh, maine, pehli baar suna hai.', 1.2),
]
VO = {'narrator': 'FmBhnvP58BK0vz65OOj7', 'ritu': 'u85ZUJcrmMUUrog2JcvZ', 'kavita': 'EPxOXSi3HI8SSCmHimu3', 'sneha': 'xccfcojYYGnqTTxwZEDU'}
TAG = {'a1': '[calm] ', 'a2': '[calm] ', 'b1': '[warmly] ', 'r1': '[warmly] ', 'k1': '[calm] ', 'r2': '[warmly] ', 'b2': '[warmly] ', 'b3': '[calm] ', 'k2': '[calm] ', 'r3': '[calm] ', 'k3': '[calm] ', 'r4': '[calm] ', 'k4': '[calm] ', 'k5': '[calm] ', 'c1': '[calm] ', 'k6': '[warmly] ', 'e1': '[confident] ', 'e2': '[confident] ', 'e3': '[confident] ', 'e4': '[serious] ', 'e5': '[confident] ', 'r5': '[warmly] ', 's1': '[warmly] ', 'g1': '[confident] ', 'h1': '[warmly] ', 'k7': '[calm] ', 'k8': '[warmly] '}
record(SLUG, lines, VO, TAG)
RI, KA, SN = [(lambda *m, n=n, **k: who_(n, *m, **k)) for n in ('ritu', 'kavita', 'sneha')]
SHOTS = [
 # 24,000 and 236
 shot({'at': 'a1'}, 'tvp', (1, 1.05), '55% 50%', [st('p', A('a1', 'twenty', -.05))]),
 shot(A('a2', pad=-.35), 'kavc', (1, 1.04), '50% 40%', [KA((far('a2'), 'calm'), (A('a2', 'सिर्फ़', .0), 'sad'))]),
 shot(A('a2', 'two', -.25), 'stm', (1, 1.05), '50% 50%', [st('x', A('a2', 'thirty', .0))]),
 # no cost, matlab zero
 shot(A('b1', pad=-.70), 'saleT', (1, 1.04), '50% 42%', [RI((far('b1'), 'warm')), KA((far('b1'), 'calm'))], fade=True),
 shot(A('b1', 'Budget', -.30), 'kavc', (1, 1.03), '50% 40%', [KA((far('b1'), 'calm'))]),
 shot(A('r1', pad=-.40), 'ritv', (1, 1.03), '50% 40%', [RI((far('r1'), 'smile'))]),
 shot(A('r1', 'Six', -.30), 'off', (1, 1.04), '40% 45%'),
 shot(A('k1', pad=-.40), 'kavc', (1.02, 1.05), '50% 40%', [KA((far('k1'), 'ask'))]),
 shot(A('r2', pad=-.35), 'ritv', (1.02, 1.05), '50% 40%', [RI((far('r2'), 'smile'))]),
 shot(A('b2', pad=-.40), 'ritb', (1, 1.03), '50% 40%', [RI((far('b2'), 'warm'))]),
 shot(A('b2', 'Customer', -.25), 'saleT', (1.03, 1.06), '60% 42%', [RI((far('b2'), 'warm')), KA((far('b2'), 'calm'), (A('b2', 'अच्छा', .0), 'sad'))]),
 # one month later
 shot(A('b3', pad=-.70), 'stm', (1, 1.07), '50% 50%', [st('x', A('b3', 'thirty', .1))], fade=True),
 shot(A('k2', pad=-.45), 'kavc', (1, 1.04), '50% 40%', [KA((far('k2'), 'calm'))]),
 shot(A('r3', pad=-.45), 'ritb', (1, 1.03), '50% 40%', [RI((far('r3'), 'worry'))]),
 shot(A('k3', pad=-.55), 'kavc', (1.04, 1.10), '50% 40%', [KA((far('k3'), 'calm'), (A('k3', E, .1), 'sad'))]),
 shot(A('r4', pad=-.75), 'saleT', (1, 1.04), '45% 42%', [RI((far('r4'), 'sad')), KA((far('r4'), 'calm'))]),
 shot(A('k4', pad=-.35), 'kavc', (1, 1.04), '50% 40%', [KA((far('k4'), 'calm'))]),
 shot(A('k5', 'helpline', -.45), 'kavh', (1, 1.04), '50% 40%', [KA((far('k5'), 'warm'))], tone='flash'),
 shot(A('k5', 'रोज़', -.25), 'hlp', (1, 1.05), '40% 45%', tone='flash'),
 shot(A('k5', 'Store', -.25), 'kavc', (1.03, 1.06), '50% 40%', [KA((far('k5'), 'calm'))]),
 # what she had really asked
 shot(A('c1', pad=-1.50), 'ritb', (1.03, 1.08), '50% 40%', [RI((far('c1'), 'sad'))]),
 shot(A('c1', 'उस', -.30), 'saleT', (1.06, 1.10), '62% 42%', [RI((far('c1'), 'smile')), KA((far('c1'), 'ask'))], tone='flash'),
 shot(A('c1', 'store', -.35), 'off', (1.02, 1.10), '30% 62%', [st('x', A('c1', 'store', .10))], tone='flash'),
 shot(A('k6', pad=-.55), 'kavc', (1, 1.05), '50% 40%', [KA((far('k6'), 'calm'), (A('k6', 'यही', .0), 'warm'))]),
 # five things, before the bill
 shot(A('e1', pad=-.80), 'ritb', (1, 1.03), '50% 40%', [RI((far('e1'), 'warm'))], fade=True),
 shot(A('e2', pad=-.35), 'f5', (1, 1.03), '50% 55%', [st('a', A('e2', 'Price', -.05), A('e2', 'कितने', -.10)), st('b', A('e2', 'कितने', -.10), A('e2', 'हर', -.10)), st('c', A('e2', 'हर', -.10), A('e2', 'Total', -.10)), st('d', A('e2', 'Total', -.10), A('e2', 'processing', -.10)), st('e', A('e2', 'processing', -.10))]),
 shot(A('e3', pad=-.45), 'ncm', (1, 1.04), '50% 60%', [st('a', far('e3'), A('e3', 'हर', -.10)), st('b', A('e3', 'हर', -.10))]),
 shot(A('e4', pad=-.45), 'rbi', (1, 1.03), '50% 50%', [st('a', A('e4', 'Principal', .0), A('e4', 'interest', .0)), st('b', A('e4', 'interest', .0), A('e4', 'discount', .0)), st('c', A('e4', 'discount', .0))]),
 shot(A('e5', pad=-.45), 'otp', (1, 1.04), '50% 45%', [st('o', A('e5', 'OTP', -.35), A('e5', 'enter', .0)), st('d', A('e5', 'enter', .0))]),
 # said completely
 shot(A('r5', pad=-.80), 'saleV', (1, 1.03), '45% 42%', [RI((far('r5'), 'warm')), SN((far('r5'), 'calm'))], fade=True),
 shot(A('r5', 'Six', -.30), 'his', (1, 1.03), '55% 50%', [st('b', A('r5', 'four', .0), A('r5', 'Processing', -.05)), st('c', A('r5', 'Processing', -.05))]),
 shot(A('r5', 'GST', -.25), 'ritv', (1, 1.03), '50% 40%', [RI((far('r5'), 'warm'))]),
 shot(A('r5', 'Total', -.30), 'his', (1.03, 1.08), '66% 62%', [st('c', far('r5'), A('r5', 'Total', .10)), st('d', A('r5', 'Total', .10))]),
 shot(A('s1', pad=-.45), 'saleV', (1.03, 1.06), '58% 42%', [RI((far('s1'), 'smile')), SN((far('s1'), 'warm'), (A('s1', 'कोई', .0), 'smile'))]),
 # the practice
 shot(A('g1', pad=-.70), 'plan', (1, 1.05), '50% 45%', [st('p1', A('g1', 'colleague', .0), A('g1', 'total', .10)), st('p2', A('g1', 'total', .10))], fade=True),
 # and on the helpline
 shot(A('h1', pad=-.80), 'hlp', (1, 1.05), '40% 45%', fade=True),
 shot(A('k7', pad=-.50), 'kavh', (1, 1.05), '50% 40%', [KA((far('k7'), 'calm'), (A('k7', 'Store', .0), 'ask'))]),
 shot(A('k8', pad=-.70), 'kavh', (1.05, 1.09), '50% 40%', [KA((far('k8'), 'ask'), (A('k8', 'पहली', .0), 'warm'), (A('k8', E, .1), 'smile'))]),
 shot(A('k8', E, 1.3), 'saleV', (1, 1.04), '50% 42%', [RI((far('k8'), 'smile')), SN((far('k8'), 'smile'))]),
]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "EMI Without Surprises", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Kavita": "Kavita", "Sneha": "Kanika", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
