#!/usr/bin/env python3
"""Sound for "Run the Shift": a ticking clock in an empty shop, one phone call, silence at the door, a plan in four parts, and the bell that finally rings.
Music and effects: ElevenLabs. No music from the moment Meera reads the sign until the narrator explains it."""
from mixkit import Mix
m = Mix('run-the-shift', 2.8, shared=('friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', .3, S('c5', -.4), -53); bed('crowd', S('c5', -.5), E('c5', .5), -36, .4, .6); bed('night', S('d1', -.8), S('d6', -.8), -51); bed('store', S('d6', -.8), S('e3', -.8), -51); bed('crowd', S('e3', -.8), S('m3', -.9), -37, .5, .8); bed('store', S('m3', -.9), m.total - 3., -50)
# ---- ready, and nobody comes
hit('switch', W('a1', 'Lights', -.05), -24); hit('fold', W('a1', 'shelves', .25), -25, .7); hit('signturn', W('a1', 'door', .1), -27); hit('tick', S('a2', -.4), -30, 3.6, fin=.2, fout=.5)
hit('fold', W('b2', 'shelves', .1), -26, .6); hit('scan', W('b2', 'billing', .3), -29); hit('carton', W('b2', 'stock', .0), -25, .8); hit('tick', S('b3', -.4), -29, 5.0, fin=.2, fout=.5)
hit('ring', W('b4', 'मीरा', -.55), -27, 1.9, fout=.3); hit('signturn', E('m4', .15), -24)
# ---- two sides, one long day
hit('signturn', W('c1', 'अंदर', -.1), -25); hit('signturn', W('c1', 'बाहर', -.1), -24); hit('cupdown', W('c5', 'break', .1), -25)
# ---- four parts
hit('pen', S('d1', 1.0), -25, .8); [hit('marker', S(l, .05), -25, .5) for l in ('d2', 'd3', 'd4', 'd5')]; hit('pen', W('d2', 'Door', .0), -24, .6); hit('fold', W('d3', 'refill', .1), -26, .6); hit('cupdown', W('d3', 'breaks', .2), -26); [hit('stamp', W('d4', w, .05), -27, .4) for w in ('Entrance', 'trial', 'billing')]
hit('doorbell', W('d6', 'main', .9), -24); hit('steps', W('d6', 'main', 1.0), -28, 2.0, fout=.4); hit('steps', S('e1', -.6), -28, 2.2, fout=.4); [hit('marker', W('d8', w, .0), -25, .45) for w in ('Entrance', 'Shelves', 'Trial', 'billing')]; hit('signturn', W('c6', 'door', -.1), -25); hit('chairset', S('n3', -.45), -22)
hit('doorbell', S('m3', -.95), -23); hit('chime', E('n4', .1), -30, 1.2)
[hit('pen', W('g1', w, -.05), -26, .5) for w in ('hour', 'plan', 'हर', 'सामने', 'नाम')]; hit('signturn', W('g2', 'एक', .10), -21); hit('doorbell', W('g2', 'ज़रूर', .5), -26)
# ---- music
tune('emptyshop', .15, S('m1', -.4), -25, fin=.3, fout=.6); tune('emptyshop', S('c1', -.5), E('c3', .5), -26, 21., fin=.7, fout=.6); tune('emptyshop', E('c6', -.1), E('c5', .8), -27, 35., fin=.5, fout=1.0)
m.dip(W('b2', 'रोहित', -.3), S('m1', -.2), -5, 1.2)
tune('fourparts', S('d1', -.7), E('d5', .5), -27, fin=.6, fout=.9); tune('signopen', S('d6', -.8), E('n3', .6), -26, fin=.8, fout=1.2); tune('signopen', S('e3', -.7), m.total - .05, -24, 54.6 - (m.total - S('e3')) - .85, fin=.8, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('empty', S('b3'), E('b4')), ('call', S('m1'), E('m4')), ('the door', E('m4', .5), S('c1', -.7)), ('two sides', S('c1'), E('c3')), ('second question', S('c6'), E('c6')), ('plan', S('d2'), E('d5')), ('round', S('d6'), E('d8')), ('Sharma ji', S('e1'), E('n3')), ('finale', S('g1'), m.total - 1)): print(f'{n:14}', m.level(a, b))
