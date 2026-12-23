#!/usr/bin/env python3
"""Sound for "When Tempers Rise": a loud argument that a quiet voice ends, four steps, and at nine at night a stand that falls.
Music and effects: ElevenLabs. No music while Priya talks to 112."""
from mixkit import Mix
m = Mix('tempers-rise', 2.8, shared=('hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('crowd', .3, S('d1', -.7), -42, .4, .8); bed('store', S('d1', -.8), S('e2', -.8), -52); bed('night', S('e2', -.9), S('g1', -.8), -48); bed('store', S('g1', -.8), m.total - 3., -52)
hit('steps', W('b1', 'दो', -.1), -28, 1.6, fout=.4); hit('fold', W('b2', 'उसने', .0), -31, .5)
[hit('marker', W(l, w, -.05), -25, .5) for l, w in (('d1', 'Separate'), ('d2', 'Listen'), ('d3', 'Decide'), ('d4', 'Record'))]; hit('door', W('d1', 'दोनों', .0), -29, 1.2); hit('paid', W('c1', 'bill', .2), -31, 1.0); hit('stamp', W('d3', 'rule', -.2), -26, .4); hit('pen', W('d4', 'लिखिए', -.5), -25, .8)
hit('crash', W('e2', 'गिरा', -.05), -17, 2.6, fout=.5); hit('marker', W('e3', 'manager', -.2), -26, .5); hit('stamp', W('e4', 'सौ', -.2), -24, .5)
hit('doorbell', S('f1', -.4), -28); hit('dial', W('f1', 'call', -.35), -24, 1.5, fout=.3); [hit('marker', W('f2', w, -.05), -25, .5) for w in ('कहाँ', 'क्या', 'कितने')]; hit('chime', E('f3', .1), -31, 1.2)
[hit('marker', W('g1', w, -.05), -26, .45) for w in ('Separate', 'listen', 'decide', 'record')]; hit('tap', S('g2', .2), -29)
tune('heated', .15, W('b2', 'उसने', -.1), -25, fin=.2, fout=.8); tune('calmsteps', S('d1', -.7), E('d4', 1.0), -28, fin=.7, fout=1.0); tune('night9', S('e1', -.3), S('p2', -.5), -26, fin=.8, fout=.6)
tune('safe', S('f3', -.5), m.total - .05, -24, 42.2 - (m.total - S('f3')) - .85, fin=1.0, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('quiet voice', W('b2', 'उसने'), E('n1')), ('steps', S('d1'), E('d4')), ('nine', S('e2'), E('x1')), ('who to call', S('e3'), E('e4')), ('112', S('p2'), E('p2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
