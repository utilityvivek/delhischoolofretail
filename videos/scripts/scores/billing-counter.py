#!/usr/bin/env python3
"""Sound for "At the Billing Counter": a run through the evening, forty minutes at a busy counter, and the same run
again, this time knowing why. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('billing-counter', 1.9); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
have = lambda n: m.find(f'music/{n}.mp3')
def steps(t, dur, v=-31, pan=0., skip=0.): hit('steps', t, v, dur, skip, pan, fout=.15)
def run(t, dur, v=-22, skip=0.): hit('pavement', t, v, dur, skip, fout=.25)
till0, till1, road1, shop2 = S('a4', -.6), E('m7', 1.0), E('m7', .9), S('r4', -.8)
bed('street', 2.0, till0, -37, .8, .15); bed('store', till0, till1, -46, .3, .4); bed('queue', till0, till1, -41, .3, .4); bed('street', road1, shop2, -37, .4, .4); bed('store', shop2, m.total - 3.5, -47); bed('queue', shop2, S('c3', -.3), -45, .5, 1.6)
hit('whoosh', .1, -27); hit('whoosh', 2.25, -27)
# ---- he is running
run(W('a1', 'रोहित', -.1), 2.3); run(S('a2'), 2.6, -23, 1.2); run(S('a3'), 2.2, -23); hit('auto', W('a3', 'ट्रेन', -.2), -27, 3.0, pan=.4, fout=1.2); hit('rewind', S('a4', -1.15), -23)
# ---- the counter
[hit('scan', till0 + .9 + i * 1.7, -30 - i % 2) for i in range(2)]; steps(S('r1', -.2), 1.0, -31, .2)
hit('drop', W('m2', 'भारी', .45), -25); hit('bottle', W('m2', 'भारी', 1.0), -26); hit('put', W('m2', 'नाज़ुक', .3), -29); hit('put', W('m2', 'नाज़ुक', .75), -29); hit('put', W('m2', 'नाज़ुक', 1.2), -30)
[hit('tag', W('m3', 'गिनिए', -.4) + i * .5, -25) for i in range(5)]
[hit('tick', W('a6', 'घड़ी', -.3) + i, -25, .2, exact=False) for i in range(4)]
# ---- five rules
hit('put', W('b1', 'उनचास', -.05), -27); hit('put', W('b1', 'पचास', -.1, 2), -28); hit('marker', W('b1', 'नहीं', .05, 2), -24)
hit('thud', W('b3', 'पेंडिंग', -.05), -24); hit('paid', E('p2', 1.05), -20)
hit('notes', S('m5', -.2), -26, .6); hit('put', W('m5', 'बिल', .1), -28); hit('notes', W('m5', 'यह', .1), -24, 1.1)
hit('printer', S('b5', -.3), -28, 1.7, pan=.2); hit('tag', W('b6', 'बिल', .05), -25); hit('tag', W('b6', 'प्रोडक्ट', .05), -25); steps(W('b6', 'सुपरवाइज़र', .1), 1.4, -33, -.3)
hit('tag', W('b7', 'लॉगिन', -.05), -26); hit('put', W('b7', 'पासवर्ड', .25), -22); hit('thud', W('b7', 'पासवर्ड', .3), -26)
# ---- two bags
hit('bag', S('b8', -.2), -27); hit('bag', S('b8', .35), -28); hit('bag', E('r2', -.15), -24); hit('run', E('r2', .3), -29, 1.0, pan=-.1); steps(E('r2', .9), 1.4, -31, -.3); hit('chime', E('r2', 1.7), -30, pan=-.5)
hit('bag', W('q1', 'यह', -.2), -25); hit('heart', E('q1', .3), -26, 1.9, fout=.5); hit('heart', E('q2', .25), -23, 4.4, fout=1.)
hit('printer', S('m6', -.4), -32, .7); hit('marker', W('m6', 'नंबर', .1), -28); hit('phone', E('m6', .35), -31, 1.1)
hit('bag', W('m7', 'आप', .05), -23); hit('run', E('m7', .1), -23, 1.1, pan=-.2)
# ---- the road again
run(S('r3', -2.5), 2.5, -20); hit('bag', W('r3', 'यह'), -26); hit('bag', E('r3', .5), -24); hit('auto', W('c2', 'उनकी', -.2), -24, 3.8, pan=.3, fout=1.4); hit('horn', E('c2', .1), -31, 3.0, fin=.3, fout=1.2)
# ---- the number, every time
hit('marker', W('r4', 'नंबर', .1), -29); hit('bag', E('r4', .15), -25); hit('bag', E('r4', .7), -27); hit('scan', S('r5', -.5), -30); hit('bag', E('r5', .15), -26)
hit('fold', S('c4', -.7), -33, .7); [hit('marker', W('c4', w), -33) for w in ('आज', 'बिलिंग', 'खड़े', 'डायरी')]
# ---- music
if have('chase'): tune('chase', .15, S('a4', -1.1), -24, fin=.15, fout=.12); tune('chase', E('m7', -.1), E('r3', .4), -22, 1.8, fin=.25, fout=.7)
if have('learning'): tune('learning', S('a4', -.5), S('b1', -.4), -28, 0., fin=.8, fout=.5)
if have('counter'): tune('counter', S('b1', -.35), E('r2', .5), -27, fin=.3, fout=.3)
if have('breath'): a = S('s2', -.5); tune('breath', a, m.total - .1, -25, max(0., 44. - (m.total - .1 - a)), fin=1.3, fout=.8)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('running', S('a2'), E('a2')), ('queue', S('a4'), E('a4')), ('rule 1', S('b1'), E('b1')), ('received', E('p2', 1.), E('p2', 2.)), ('not my bag', E('q1', .2), S('q2')), ('silence', E('q2', .3), S('c1')), ('run again', S('r3', -2.4), S('r3')), ('train', E('c2', .2), S('r4', -.5)), ('end', E('c4', .5), m.total - 1)): print(f'{n:15}{m.level(a, b):7}')
