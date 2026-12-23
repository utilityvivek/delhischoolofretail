#!/usr/bin/env python3
"""Sound for "Read Three Numbers, Do One Thing": a phone call with three questions, three other numbers in a hospital room, and one action on the board.
Music and effects: ElevenLabs. In the hospital there is no music, only the monitor."""
from mixkit import Mix
m = Mix('three-numbers', 2.8, shared=('tempers-rise', 'hard-talk', 'coach-two-minutes', 'fair-roster', 'five-minute-huddle', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, S('b1', -.9), -52); bed('monitor', S('b1', -.8), S('c1', -.8), -38, .5, .6); bed('store', S('c1', -.8), m.total - 3., -52)
hit('ping', .15, -28, .8); [hit('marker', W('m1', w, -.05), -30, .45) for w in ('conversion', 'average', 'items')]; hit('error', S('a2', .1), -31, .5); hit('door', S('b1', -.55), -29, 1.2)
[hit('marker', W('b2', w, -.05), -28, .45) for w in ('Pulse', 'Blood', 'और')]; hit('pegs', W('c1', 'कितनों', -.1), -24, 1.2, fout=.3)
hit('marker', W('c2', 'Action', -.1), -25, .5); hit('steps', W('c2', 'हर', -.1), -30, 1.4, fout=.4); hit('fold', W('c3', 'better', -.1), -25, .6); hit('fold', W('c4', 'matching', -.1), -25, .6)
hit('pen', W('d1', 'नेहा', .3), -26, .8); [hit('marker', W('d1', w, -.05), -26, .45) for w in ('अड़तालीस', 'Conversion', 'पिछले')]; hit('stamp', S('d2', .1), -27, .4); hit('marker', W('n3', 'Trial', -.1), -25, .6); hit('curtain', W('n3', 'कोई', -.1), -28)
[hit('marker', W(l, w, -.05), -26, .45) for l, w in (('e1', 'चार'), ('e1', 'चौंसठ'), ('e2', 'सोलह'))]; hit('paid', W('e2', 'बत्तीस', -.05), -25, 1.0)
hit('marker', W('g1', 'number', -.05), -26, .5); hit('marker', W('g1', 'action', -.05), -25, .6); hit('ping', S('m2', -.7), -27, .8); hit('chime', E('n4', .15), -31, 1.2)
tune('threeq', .15, S('b1', -.5), -26, fin=.3, fout=.9); tune('onething', S('c1', -.7), E('n3', .5), -28, 5.0, fin=.8, fout=1.0)
tune('samecrowd', S('e1', -.6), m.total - .05, -24, 41.0 - (m.total - S('e1')) - .85, fin=1.0, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('hospital', S('b1'), E('n2')), ('three numbers', S('c1'), E('c4')), ('yesterday', S('d1'), E('n3')), ('saturday', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
