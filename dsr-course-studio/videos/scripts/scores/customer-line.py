#!/usr/bin/env python3
"""Sound for "When the Person Is a Customer": a blue file that does not exist, four Saturdays, seven seconds. The music stops when the customer leaves.
Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('customer-line', 2.8, shared=('keep-people', 'three-numbers', 'tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, m.total - 3., -50)
hit('ping', .25, -29, .8); hit('steps', S('b1', -.2), -29, 1.8, fout=.4); hit('tick', S('b3', .2), -34, 2.0, fin=.2, fout=.4); hit('door', S('h1', -.55), -29, 1.2)
[hit('marker', W(l, w, -.05), -26, .45) for l, w in (('b4', 'तीसरे'), ('b4', 'चौथे'), ('c1', 'Store'), ('c1', 'लोगों'), ('d1', 'one'), ('d2', 'two'), ('d2', 'Blue'), ('d3', 'three'), ('f2', 'police'), ('f2', 'Store'))]
hit('steps', S('e1', -.2), -28, 1.6, fout=.4); hit('filecall', E('t2', .05), -22, 2.4, fout=.3); hit('doorbell', W('e3', 'चला', .1), -28); [hit('pen', W('f1', w, -.05), -26, .5) for w in ('क्या', 'कब', 'किसने')]; hit('chime', E('m1', .1), -31, 1.2)
tune('bluefile', .15, E('a2', .8), -26, fin=.3, fout=.9); tune('saturday', S('b1', -.5), E('t1', .4), -28, fin=.9, fout=1.0); tune('sevenseconds', S('c1', -.4), E('h3', .6), -28, fin=1.0, fout=1.0) if E('h3') - S('c1') < 48 else (tune('sevenseconds', S('c1', -.4), E('d3', .8), -28, fin=1.0, fout=1.0), tune('sevenseconds', S('t2', -.2), E('h3', .5), -26, 24.0, fin=.6, fout=.8))
tune('yahin', S('m1', -.4), m.total - .05, -25, 45.5 - (m.total - S('m1')) - .85, fin=1.4, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('Saturdays', S('b1'), E('b4')), ('one question', S('h1'), E('h2')), ('steps', S('c1'), E('d3')), ('seven seconds', S('e1'), E('h3')), ('silence', S('e3'), E('e4')), ('Meera', S('m1'), E('m1')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
