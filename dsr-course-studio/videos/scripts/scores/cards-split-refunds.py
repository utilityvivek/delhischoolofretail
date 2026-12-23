#!/usr/bin/env python3
"""Sound for "Cards, Split Payments and Refunds": a PIN said aloud, two days under suspicion, a recording, and the right way to do it.
Music and effects: ElevenLabs. The recording (c1) has no music, only the hum of the monitor."""
from mixkit import Mix
m = Mix('cards-split-refunds', 2.4, shared=('cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def dots(t, step=.34, v=-23): [hit('keybeep', t + step * i, v, .25) for i in range(4)]
bed('store', 2.2, S('a2', -.4), -50); bed('store', S('b1', -.9), S('b3', -.5), -47); bed('queue', S('b2', -.5), W('b2', 'और', -.1), -40, .4, .5); bed('store', S('n1', -.7), S('c1', -.3), -50); bed('store', S('d0', -.9), S('f1', -.8), -48); bed('store', S('g1', -.8), m.total - 3., -48); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- what happened
dots(W('a1', 'PIN', .05)); hit('ping', S('a2', -.2), -23, .7); hit('thud', S('a3', -.35), -28, .8); hit('cardin', S('x1', .1), -25); dots(W('b2', 'PIN', .0, 2)); hit('ping', W('b3', 'रात', .1), -25, .7)
hit('cctv', S('c1', -.40), -23, 1.5); hit('stamp', W('c2', 'एक', -.05), -22, .5)
# ---- the right way
hit('door', S('d0', -.7), -30, 1.4, pan=.4); hit('riffle', W('d1', 'दो', -.1, 2), -26, 1.5); hit('marker', W('d1', 'split', -.1), -28, .4); hit('tap', W('d2', 'दो', -.05), -23); hit('tap', W('d2', 'छह', -.05), -23); hit('cardin', S('d3', -.1), -26); hit('error', W('n3', 'एक', -.05, 2), -23); hit('keybeep', W('d5', 'सही', -.05), -24, .3)
hit('fold', W('d5', 'मशीन', .1), -31, .5); hit('keybeep', W('d6', 'tap', .1), -21, .4); dots(W('d6', 'PIN', .05), .30); hit('approve', W('d7', 'approved', -.05), -20, 2.0); hit('marker', W('d7', 'अमाउंट', -.05), -26, .4); hit('marker', W('d7', 'बिल', -.05), -26, .4)
hit('door', S('e1', -.7), -31, 1.4, pan=.4); hit('stamp', W('n4', 'approval', -.05), -26, .5); hit('fold', W('n4', 'मैं', -.1), -26, .6); hit('tap', W('e2', 'दो', -.05), -23); hit('tap', W('e2', 'छह', -.05), -23); hit('fold', W('e2', 'जिस', -.1), -29, .5)
hit('pen', W('f1', 'match', -.1), -26, .5); hit('pen', W('f1', 'match', -.1, 2), -26, .5); hit('tap', W('g1', 'split', -.1), -25); hit('tap', W('g1', 'enter', .0), -25); bed('queue', S('g2', -.4), E('g2', .1), -43, .4, .5)
# ---- music
tune('accused', .15, E('h1', .9), -25, fin=.3, fout=.8); tune('accused', S('c2', -.4), E('c3', .3), -28, 33., fin=.5, fout=.8)
tune('forgiven', S('h2', -.6), S('d1', -.8), -25, 5.6, fin=.5, fout=.8); tune('method', S('d1', -.7), E('d7', .4), -27, fin=.4, fout=.8); tune('method', S('e1', -.7), E('e2', .5), -28, 36., fin=.5, fout=.9)
tune('calm', S('f1', -.8), m.total - .1, -25, 43. - (m.total - S('f1')) - .8, fin=.5, fout=1.6) # "calm" is from Lesson 3: "forgiven" ends too thinly for the last scene
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('that night', S('a2'), E('a2')), ('recording', S('c1'), E('c1')), ('the man', S('c2'), E('c2')), ('sorry', S('x2'), E('x2')), ('split', S('d1'), E('d2')), ('refund', S('e1'), E('e2')), ('end', E('n5', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
