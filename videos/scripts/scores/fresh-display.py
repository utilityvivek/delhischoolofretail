#!/usr/bin/env python3
"""Sound for "Fresh Fruit and Vegetables": who spoils the spinach? A small detective story. No music while the neighbours are shown. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('fresh-display', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip', 'returns-without-a-fight')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -51)
hit('spray', .9, -32, 1.2); hit('error', W('a1', 'ख़राब', .1), -30, .5); hit('switch', W('b2', 'AC', -.1), -28); hit('error', W('b2', 'पालक', .3), -30, .5); hit('crate', W('b3', 'supplier', .1, 2), -27); hit('error', W('b3', 'पालक', .3), -30, .5)
hit('tag', W('c1', 'bananas', -.1), -28); hit('tag', W('c1', 'apples', -.1), -28); hit('crate', W('c3', 'दूर', -.05), -25); hit('spray', S('c4', -.4), -29); hit('chime', E('c4', .05), -31, 1.2)
marks(('d1', 'Sort'), ('d2', 'Trim'), ('d3', 'Rotate'), ('d5', 'नाज़ुक'), ('d4', 'Record'), ('g1', 'Sort'), ('g1', 'trim'), ('g1', 'rotate'), ('g1', 'record')); hit('snipleaf', W('d2', 'सूखे'), -27); hit('crate', W('d3', 'नया'), -29); hit('pen', W('d4', 'क्या'), -31, 1.6, fout=.2); hit('put', W('e1', 'Monday'), -28); hit('ping', W('e2', 'नौ'), -31)
tune('whodunit', .15, E('w1', .3), -27, fin=.4, fout=.9); tune('foursteps', S('c3', -.5), E('d4', .5), -28, fin=1.0, fout=1.2); m.finale('nextmorning', S('e1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('doubts', S('b1'), E('b3')), ('question', S('s1'), E('w1')), ('neighbour', S('c1'), E('c2')), ('steps', S('d1'), E('d4')), ('Monday', S('e1'), E('e2')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
