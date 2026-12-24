#!/usr/bin/env python3
"""Sound for "When a Customer Complains About Food": a number in the dustbin and forty-one homes. No music at "where is that packet". Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('food-complaint', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -53)
hit('binlid', .35, -27); hit('error', W('a1', 'इकतालीस', .1), -30, .5); hit('steps', S('b1', .2), -31, 1.6, fout=.4); hit('milkset', W('b1', 'service', -.1), -28); hit('notes', W('b2', 'refund', -.1), -30, 1.0, fout=.2); hit('binlid', W('b2', 'फेंक', -.05), -23)
hit('heart', S('c1', -.2), -28, 3.0, fout=.6); hit('dial', S('p2', -1.0), -30, .9, fout=.1); hit('binlid', S('c2', .1), -29); marks(('c2', 'चार'), ('c2', 'तेईस'), ('c2', 'इकतालीस'), ('d1', 'ध्यान'), ('d2', 'Product'), ('d3', 'Batch'), ('d4', 'Supervisor'), ('d5', 'उसी'))
hit('phonecalls', W('e1', 'loyalty', -.2), -28, 3.0, fin=.1, fout=.5); hit('ping', W('e1', 'call', .0), -31); hit('chime', E('p3', .1), -32, 1.2); marks(('g2', 'Batch'))
tune('nineatnight', .15, S('w1', -.3), -26, fin=.4, fout=.7); tune('batch417', S('c1', -.3), E('c2', .4), -27, fin=1.0, fout=1.2); tune('stepsred', S('d1', -.4), E('d5', .5), -29, fin=1.0, fout=1.2); m.finale('fortyone', S('e1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('desk', S('b1'), E('b3')), ('where', S('w1'), E('p1')), ('mother', S('c1'), E('p2')), ('batch', S('c2'), E('c2')), ('steps', S('d1'), E('d5')), ('homes', S('e1'), E('p3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
