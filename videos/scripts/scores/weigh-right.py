#!/usr/bin/env python3
"""Sound for "Weigh and Price Right": an empty box for forty-eight rupees. No music while Ritu counts her own customers. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('weigh-right', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, S('b3', -.6), -51); bed('store', S('c3', 2.), S('t3', -.5), -51); bed('store', S('g1', -.5), m.total - 3., -51)
hit('scalebeep', W('a1', 'अड़तालीस', .1), -28); hit('cashew', W('b2', 'काजू', .1), -27); hit('scalebeep', W('b2', 'scale', .2), -27); hit('labelprint', W('b2', 'Label', .1), -26); hit('door', S('b3', -.5), -30, 1.2); hit('cashew', W('b3', 'scale', -.1), -28); hit('error', W('b3', 'चालीस', .1), -30, .5)
marks(('c1', 'चालीस'), ('c1', 'बारह'), ('c2', 'अड़तालीस'), ('d1', 'Zero'), ('d3', 'Verification'), ('d4', 'Label'), ('d4', 'नाम'), ('d4', 'kilo'), ('g1', 'weigh'), ('g1', 'नाम'), ('g1', 'weight'), ('g1', 'price')); hit('put', W('d2', 'ख़ाली', .3), -29); hit('scalebeep', W('d2', 'zero', -.1), -25); hit('cashew', W('d2', 'अब', .1), -27)
hit('put', W('e1', 'notice', -.05), -27); hit('fold', W('e1', 'जिन', -.2), -31, .7); hit('steps', S('e2', .1), -31, 1.6, fout=.4); hit('labelprint', W('e2', 'काजू', -.3), -30); hit('scalebeep', W('g2', 'zero', -.05), -27); hit('chime', E('t3', .1), -32, 1.2)
tune('emptybox', .15, E('c2', .3), -26, fin=.4, fout=1.2); tune('zerofirst', S('h1', -.3), E('d4', .5), -27, fin=1.0, fout=1.2); m.finale('rightscale', S('e1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('counter', S('b1'), E('b2')), ('home', S('b3'), E('t1')), ('the box', S('c1'), E('c2')), ('thirty', S('c3'), E('t2')), ('checks', S('d1'), E('d4')), ('notice', S('e1'), E('t3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
