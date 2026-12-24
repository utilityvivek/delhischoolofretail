#!/usr/bin/env python3
"""Sound for "Date First": an old habit, four dates on a packet, and kheer after all. No music while Rohit reads the packet. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('date-first', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -52); bed('fridgehum', .3, S('c1'), -50); bed('fridgehum', S('f1', -.7), S('g1'), -50)
hit('fridgeopen', .9, -30, 1.4, fout=.4); hit('milkset', W('a1', 'आगे', -.1), -30); hit('error', W('a3', 'सबसे', .9, 2), -29, .5); hit('milkset', W('b1', 'नए', .1), -27); hit('milkset', W('b1', 'रख', -.1), -26); hit('tick', S('b2'), -30, 1.8, fout=.3); hit('steps', S('b3', -.3), -31, 1.6, fout=.4); hit('milkset', W('b3', 'वापस', -.1), -27)
marks(('d1', 'Packing'), ('d2', 'Best'), ('d3', 'Use'), ('d4', 'Batch'), ('d5', 'दिन'), ('d5', 'महीना'), ('d5', 'साल'), ('e1', 'First'), ('e2', 'पुराने'), ('e2', 'नए'), ('e3', 'sticker'), ('g1', 'तीन'), ('g1', 'पुराने'), ('g1', 'ढूँढिए'))
hit('tick', W('f1', 'दो'), -31, 2.2, fout=.3); hit('fridgeopen', W('f2', 'और', -.1), -30, 1.4, fout=.4); hit('milkset', W('f3', 'packet', -.1), -27); hit('chime', E('j2', .1), -31, 1.2)
tune('backrow', .15, S('c1', -.4), -27, fin=.4, fout=1.0); tune('fourdates', S('d1', -.5), E('e3', .6), -28, fin=1.0, fout=1.2); m.finale('kheer', S('f1', -.6))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('morning', S('b1'), E('b3')), ('his line', S('j1'), E('j1')), ('packet', S('c1'), E('c1')), ('dates', S('d1'), E('d5')), ('FEFO', S('e1'), E('e3')), ('next day', S('f1'), E('r1')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
