#!/usr/bin/env python3
"""Sound for "Cold Stays Cold": three hands and one number, ten minutes, and the line nobody saw. The alarm is short and soft. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('cold-stays-cold', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -53); bed('fridgehum', .3, m.total - 3., -47)
hit('beep3', W('a2', 'ग्यारह', -.5), -27); hit('fillpack', W('b1', 'सजाई', -.3), -30); hit('pen', W('b2', 'log', -.1), -30, 1.4, fout=.2); hit('beep3', E('b2', .1), -31, .9); hit('error', E('c1', -.6), -30, .5)
marks(('d1', 'पाँच'), ('d1', 'minus'), ('d2', 'temperature'), ('d2', 'वही'), ('e2', 'Time'), ('e2', 'Supervisor'), ('e3', 'Fridge'), ('e3', 'Food'), ('e4', 'supervisor'), ('g1', 'log'), ('g1', 'भरिए')); hit('tick', S('e1'), -29, 2.4, fin=.1, fout=.4)
hit('steps', S('f1', -.4), -31, 1.6, fout=.4); hit('tag', W('f1', 'line', -.1), -28); hit('fillpack', S('f4', -.6), -31); hit('airback', S('k2', -1.5), -27, 1.9, fout=.6); hit('chime', E('k2', .05), -31, 1.2); hit('beep3', W('g2', 'Number', -.4), -32, .5)
tune('feelscold', .15, S('c1', -.3), -27, fin=.4, fout=1.2); tune('tenminutes', S('d1', -.5), E('e4', .5), -28, fin=1.0, fout=1.2); m.finale('fourdegrees', S('h1', -.5))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('wall', S('b1'), E('b2')), ('eleven', S('k1'), E('p2')), ('hand', S('c1'), E('c1')), ('numbers', S('d1'), E('d2')), ('steps', S('e1'), E('e4')), ('line', S('f1'), E('f3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
