#!/usr/bin/env python3
"""Sound for "Add-ons and Cross-selling That Help": a mother, a small stage, a camera without a memory card.
Music and effects: ElevenLabs. The dance melody plays in the hall, goes thin when the screen says No memory card, ends in applause, and comes back at home.
No music from her question to "Mujhe pata tha"."""
from mixkit import Mix
m = Mix('add-ons-that-help', 3.6, shared=('suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune   # start of a line, end of a line, a word; room sound, effect, music
# ---- rooms
bed('morning', .3, S('b1', -.8), -52); bed('store', S('b1', -.8), S('c1', -1.75), -50); bed('store', S('d1', -.75), S('i1', -.95), -50)
hit('whoosh', .1, -28)
# ---- the day before
hit('steps', S('b1', -.6), -30, 1.4); hit('put', W('b2', 'smile', .3), -28); hit('chime', E('b2', .1), -32, 1.0)
# ---- the stage
hit('recbeep', W('c1', 'button', -.05), -23); hit('nocard', S('c2', -.35), -21); hit('nocard', W('c3', 'check', -.25), -27); hit('applause', E('c4', -1.0), -24)
# ---- her question; the morning
hit('steps', S('d1', -.6), -30, 1.4)
hit('put', W('n3', 'bag', -.05), -25); hit('put', W('n3', 'tripod', -.05), -24); hit('put', W('n3', 'cleaning', -.05), -23); hit('steps', S('e2', -.1), -28, 1.6)
# ---- one add-on
hit('fold', S('f1', -.4), -28, .6); hit('marker', W('f1', 'क्या', -.05), -25, .5); hit('nocard', S('f2', .0), -30); hit('put', W('f2', 'इसलिए', .55), -25); hit('tag', W('f2', 'सही', -.03), -24)
hit('marker', W('f3', 'एक', -.05), -25, .5); hit('marker', W('f3', 'reason', -.05), -25, .5); hit('marker', W('f4', 'एक', -.05), -25, .5)
# ---- the torch, the list
hit('steps', S('g1', -.6), -30, 1.4); hit('torchclick', W('n6', 'batteries', .1), -27)
[hit('pen', W('h1', *q), -28, .5) for q in (('list', -.1), ('product', -.1), ('add', -.1), ('product', -.1, 2), ('बेहतर', -.1))]
hit('recbeep', S('k3', -.05), -26)
# ---- music
tune('firststage', .2, E('b2', -.5), -24, fin=.3, fout=1.4)
tune('stagedance', S('c1', -1.7), S('c2', -.40), -22, fin=.2, fout=.25); tune('stagedance', S('c2', -.40), E('c4', -.9), -30, S('c2', -.40) - S('c1', -1.7), fin=.1, fout=.8)
tune('firststage', S('e1', -.6), E('e4', .2), -30, 8., fin=.8, fout=1.6)
tune('onehelp', S('f1', -.6), E('h1', .8), -26, fin=.3, fout=1.6)
d = m.total - S('i1', -1.0); tune('stagedance', S('i1', -1.0), m.total - .05, -23, max(0, 37.6 - d), fin=.6, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('the sale', S('b1'), E('b2')), ('stage', S('c1', -1.5), E('c1')), ('no card', S('c2'), E('c3')), ('it is over', S('c4'), E('c4')), ('her question', S('k2'), E('n2')), ('morning', S('e1'), E('e4')), ('sorry', S('n5'), E('n5')), ('method', S('f1'), E('f4')), ('last line', S('p1'), E('p1')), ('end', E('p1', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
