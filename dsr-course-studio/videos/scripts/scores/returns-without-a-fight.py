#!/usr/bin/env python3
"""Sound for "Returns Without a Fight": a lamp that is sold twice, a call at night, four steps, and a customer who came ready to argue.
Music and effects: ElevenLabs. No music from "Toh woh lamp, abhi kahan hai?" until Kavita has answered."""
from mixkit import Mix
m = Mix('returns-without-a-fight', 2.4, shared=('mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', 2.2, W('a2', 'दूसरी', -.2), -49); bed('night', W('a2', 'दूसरी', -.3), S('b1', -.8), -42, .5, .6); bed('store', S('b1', -.8), S('c1', -.8), -47); bed('queue', W('b2', 'और', -.3), W('b2', 'पर', -.2), -39, .4, .5); bed('night', S('c1', -.8), S('c3', -.8), -47); bed('store', S('d1', -.8), m.total - 3., -49); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- the lamp
hit('switch', S('a1', -.3), -22); hit('flicker', W('a3', 'एक', -.1), -25, 1.5); hit('door', S('b1', -.7), -30, 1.4, pan=.4); hit('flicker', W('s1', 'बार-बार', -.2), -23, 1.6); hit('flicker', W('s1', 'wire', -.1), -27, 1.4); hit('thud', W('p1', 'No', -.2), -25, .8)
hit('marker', W('b2', 'reason', -.05), -27, .4); hit('error', W('b2', 'reason', .15), -27); hit('put', E('b3', .02), -23); hit('scan', W('b4', 'ख़रीदा', .1), -26)
# ---- that evening
hit('papers', W('c1', 'returns', -.2), -25, 1.0); hit('thud', E('v2', .25), -24, 1.0); hit('ring', S('p3', -1.15), -23, 1.5); [hit('heart', W('c2', 'कोई', -.3 + .92 * i), -25, .8) for i in range(3)]; hit('switch', E('c2', .85), -17)
# ---- the four steps
hit('marker', W('d1', 'दोनों', -.05), -26, .4); [hit('tap', W('d1', 'mobile', .16 * i), -27) for i in range(4)]; hit('chime', W('d1', 'search', .0), -28, 1.0); hit('pen', W('d2', 'reason', -.4), -25, .8); hit('stamp', W('d2', 'approval', -.05), -23, .5)
hit('put', W('d3', 'Sell', -.05), -24); hit('put', W('d3', 'Damaged', -.05), -24); hit('put', W('d3', 'back', -.05), -24); hit('bagdrop', W('d3', 'Defective', .15), -24); hit('tap', W('d4', 'मन', -.1), -26); hit('flicker', W('d4', 'defective', -.1), -29, 1.2)
# ---- a month later
hit('door', S('e1', -.7), -30, 1.4, pan=.4); hit('put', S('e1', 1.3), -28); hit('chuckle', E('s2', .1), -29, 1.0); hit('stamp', W('f1', 'return', -.05), -25, .5); hit('chime', W('f1', 'बदल', -.05), -26, 1.2); hit('tap', W('g1', 'बिल', -.05), -25); [hit('tap', W('g1', 'बिल', -.05 + .16 * i, 2), -27) for i in range(3)]
# ---- music
tune('dread', .15, S('p2', -.2), -26, fin=.3, fout=1.2); m.dip(S('b1', -.3), E('b2'), -3, .6)
tune('relief', S('c3', -.8), S('d1', -.9), -27, 12., fin=.8, fout=.7); tune('steps4', S('d1', -.7), E('d4', .5), -27, 4., fin=.4, fout=.9); tune('relief', S('e1', -.8), E('f1', .6), -24, fin=.6, fout=.8); tune('calm', S('g1', -.6), m.total - .1, -25, 43. - (m.total - S('g1')) - .8, fin=.5, fout=1.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('argument', S('b1'), E('b2')), ('where is it?', S('v2'), E('v2', .8)), ('no answer', S('c2'), E('c2', 1.5)), ('Kavita', S('k1'), E('k1')), ('steps', S('d1'), E('d3')), ('a month later', S('e1'), E('s2')), ('end', E('g2', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
