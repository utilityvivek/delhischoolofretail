#!/usr/bin/env python3
"""Sound for "Stay Safe, Speak Up": a busy safety day over a question nobody hears, then almost no music while
Priya speaks, and a warm piece once somebody is on her side. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('speak-up', 1.9, shared=('first-customer', 'shelf-ready', 'billing-counter')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def steps(t, dur, v=-31, pan=0., skip=0.): hit('steps', t, v, dur, skip, pan, fout=.15)
ring = S('b3', -1.6); out, back = S('c1', -.55), S('c3', -.5)
bed('store', 2.0, ring, -46, .8, .1); bed('store', ring, out, -48, .1, .2); bed('morning', out, back, -40, .3, .3); bed('store', back, S('r6', -.9), -47, .3, .5); bed('store', S('r6', -.9), S('e1', -.7), -54, .5, .5); bed('store', S('e1', -.7), m.total - 3.5, -46)
hit('whoosh', .1, -27); hit('whoosh', 2.25, -27)
# ---- a light carton
hit('put', S('a1', -.2), -32); hit('creak', W('a2', 'तीसरी', .1), -28, pan=.4)
# ---- Safety Day
steps(S('a3', .2), 1.7, -30, .3); hit('carton', S('h1', -.55), -25); hit('thud', W('a4', 'कमर', -.3), -23)
hit('carton', W('a5', 'वज़न', -.05), -27, 1.0); hit('trolley', W('a5', 'ट्रॉली', -.5), -26, 1.3, pan=.3); hit('tag', W('a6', 'कमर'), -26); hit('carton', W('a6', 'कार्टन', .0, 2), -28, .9)
hit('wobble', S('a7', .3), -26); hit('wobble', W('a7', 'स्टूल', .1), -24); hit('ladder', W('a7', 'स्टेप', -.18), -26); steps(W('a7', 'स्टेप', .2), 1.4, -33, .3); hit('tag', W('a7', 'सँभाले', .05), -26)
hit('splash', S('b1', -.3), -25); steps(W('b1', 'हाउसकीपिंग', .3), 2.0, -33, -.3); hit('put', W('b1', 'तब', -.05), -26); steps(E('b1', -.1), .9, -34, -.4); steps(S('p2', -.4), .8, -31, -.1); hit('creak', W('b2', 'कुछ', .1), -30, pan=.4)
# ---- the alarm, then the drill is over
bed('alarm', ring, S('b3', -.1), -25, .02, .2); bed('alarm', S('b3', -.3), S('b5', -.25), -36, .2, .2); bed('alarm', S('b5', -.4), S('b6', -.2), -47, .2, .3); bed('alarm', S('b6', -.4), E('b6', .3), -39, .2, .15)
[hit('put', W('b5', w, -.02), -24) for w in ('ज़ोर', 'कस्टमर्स', 'लिफ़्ट', 'एक')]; hit('pavement', S('b6', -.3), -31, 2.6, fout=.3)
hit('chuckle', S('c2', -.35), -26)
# ---- somebody at the shelf
hit('crinkle', W('c3', 'शॉपलिफ़्टिंग', .5), -27); steps(W('c3', 'मत', .05), .8, -32); hit('phone', W('c3', 'कोई', .25, 2), -34, .7)
# ---- the third time
steps(S('c4', -.4), 2.7, -30, .1); hit('creak', W('c4', 'रुक', -.2), -26, pan=.4)
hit('carton', W('c5', 'उसके', .1), -33, .9); hit('heart', W('c5', 'उसके', -.1), -26, S('r3', -1.7) - W('c5', 'उसके', -.1), fout=.7); steps(S('r3', -1.9), 1.8, -28, -.1); hit('put', S('r3', .2), -27, pan=.4); hit('carton', E('r3', .7), -30, .7)
# ---- somebody she trusts
hit('bottle_open', S('r6', -.35), -28); steps(S('m1', -2.0), 1.8, -31, .3); hit('pen', W('m2', 'सब', -.1), -33, 1.4); [hit('put', W('d2', w), -31) for w in ('लिखिए', 'बताइए', 'अकेले')]; hit('pen', S('d2', .5), -33, 1.9)
hit('put', W('d3', 'इंटरनल', -.05), -31); hit('put', W('d3', 'तुरंत', .05), -29)
# ---- three people
steps(S('e1', .1), 1.6, -31, -.2); steps(W('e2', 'तीन'), 2.0, -29, .1); hit('creak', W('e2', 'तीन', .4), -31, pan=.3); hit('bottle_open', W('e3', 'पानी', -.3), -28)
hit('fold', S('e4', -.7), -33, .7); [hit('marker', W('e4', w, 0, k), -33) for w, k in (('आज', 1), ('फ़ायर', 1), ('फ़ायर', 2), ('फ़र्स्ट', 1))]
# ---- music
tune('question', .15, S('a3', -.6), -26, 0., fin=.4, fout=.9)
tune('safety', S('a3', -.9), ring, -28, 0., fin=.6, fout=.06)
tune('safety', S('c3', -.6), S('c4', -.4), -29, 53.5, fin=.6, fout=1.0)
tune('question', S('c4', -.5), S('r3', -.8), -27, 8., fin=.8, fout=1.4)
a = S('m1', -2.2); tune('care', a, m.total - .1, -26, max(0., 64. - (m.total - .1 - a)), fin=1.6, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('safety day', S('a4'), E('a5')), ('alarm', ring + .2, S('b3', -.2)), ('alarm+voice', S('b3'), E('b3')), ('fire cards', S('b5'), E('b5')), ('drill', S('c2'), E('c2')), ('shaking', W('c5', 'उसके'), E('c5')), ('p3', S('p3'), E('p3')), ('neha', S('m1'), E('m1')), ('d3', S('d3'), E('d3')), ('end', E('e4', .5), m.total - 1)): print(f'{n:15}{m.level(a, b):7}')
