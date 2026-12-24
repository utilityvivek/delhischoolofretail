#!/usr/bin/env python3
"""Sound for "Expired and Damaged: Off the Shelf": a packet that comes back four times. The music stops at the bad idea. Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('off-the-shelf', 2.8, shared=('date-first', 'cold-stays-cold', 'fresh-display', 'clean-hands', 'weigh-right', 'off-the-shelf', 'fill-fast', 'food-complaint', 'keep-people', 'three-numbers', 'tempers-rise', 'fair-roster', 'run-the-shift', 'friend-to-supervisor', 'close-and-tally', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
def marks(*q, v=-26): [hit('marker', W(a, w, -.05), v, .45) for a, w in q]
bed('store', .3, m.total - 3., -51)
hit('whoosh', W('a1', 'हटाया', -.1), -28); hit('packdrop', W('a1', 'वापस', -.05), -24); hit('whoosh', W('b1', 'stock', -.1), -29); hit('packdrop', S('b2', .2), -26); hit('whoosh', W('b2', 'हटाया', -.1), -28); hit('packdrop', W('b2', 'फिर', -.05, 2), -24)
[hit('tick', W('c1', w, -.05), -27, .35) for w in ('रोहित', 'रितु', 'सिमरन', 'निखिल')]; hit('packdrop', W('c1', 'रख', -.05), -25)
marks(('d1', 'हटाइए'), ('d2', 'अलग'), ('d3', 'Mark'), ('d4', 'Record'), ('d4', 'Product'), ('d4', 'quantity'), ('d4', 'date'), ('d4', 'reason'), ('d5', 'फूला'), ('d5', 'टूटी'), ('d5', 'leak'), ('g1', 'record'), ('g1', 'पूरा')); hit('ping', E('e1', -.2), -30); hit('error', W('e2', 'कभी', -.05), -28, .5); hit('redbox', W('e3', 'red', -.05), -24); hit('chime', E('e3', .1), -32, 1.2); hit('redbox', W('g2', 'बाक़ी', .1), -28)
tune('comesback', .15, S('k1', -.3), -26, fin=.4, fout=1.2); tune('stepsred', S('d1', -.4), E('d5', .5), -27, fin=1.0, fout=1.0); tune('comesback', S('e1', -.4), S('n2', -.3), -29, 24., fin=.5, fout=.25); m.finale('staysaway', S('e2', -.4))
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('again', S('b1'), E('b2')), ('CCTV', S('b3'), E('c1')), ('help', S('k1'), E('c2')), ('steps', S('d1'), E('d5')), ('bad idea', S('r1'), E('n2')), ('red box', S('e2'), E('e3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
