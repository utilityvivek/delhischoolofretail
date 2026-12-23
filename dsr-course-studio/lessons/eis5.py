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
SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]
scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "EMI Without Surprises", "course": "Electronics", "lessonLabel": "Electronics: Explain It Simply", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", "Ritu": "Shivani", "Kavita": "Kavita", "Sneha": "Kanika", "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
