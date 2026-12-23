#!/usr/bin/env python3
"""Sound for "MRP, Rounding and Discounts": two bills, one question from Meera, a real case in Jaipur, three rules and a 50 paise coin.
Music and effects: ElevenLabs. No music under "Toh discount, sirf friends ke liye hai?" and while the coin changes hands."""
from mixkit import Mix
m = Mix('mrp-rounding-discounts', 2.4, shared=('cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip')); S, E, W, hit, bed, tune = m.S, m.E, m.W, m.hit, m.bed, m.tune
bed('store', 2.2, S('c1', -.7), -47); bed('restaurant', S('c1', -.8), S('c2', -.4), -40, .5, .6); bed('store', S('d1', -.8), S('e1', -.9), -51); bed('store', S('e1', -.9), m.total - 3., -47); hit('whoosh', .1, -27); hit('whoosh', 2.25, -28)
# ---- two bills
hit('put', S('a1', .1), -26); hit('put', W('a1', 'Same', -.1, 2), -26); hit('put', W('a1', 'Same', -.1, 3), -26); hit('fold', S('a2', -.3), -27, .5); hit('marker', W('a3', 'MRP', -.05), -26, .4); hit('error', W('a3', 'दोनों', -.05), -25); hit('error', W('a3', 'दोनों', .30), -26)
hit('scan', W('r1', 'मैं', .0), -26); hit('tap', W('r1', 'एक', -.05), -24); hit('scan', S('b3', .4), -28); hit('tap', W('r2', 'round', -.1), -25); hit('fold', W('b4', 'अर्जुन', -.1), -28, .5)
# ---- Jaipur, and the rules
hit('fold', S('c1', -.1), -28, .5); hit('error', W('c1', 'कस्टमर', -.05), -25); hit('coindrop', W('c2', 'पचास', -.1), -24, 1.4); hit('stamp', W('c2', 'दस', -.05), -20, .5)
[hit('stamp', W(l, 'Rule', .05), -26, .4) for l in ('d1', 'd4', 'd5')]; hit('marker', W('d1', 'MRP', -.05), -27, .4); hit('error', W('d1', 'Rounding', -.05), -25); hit('tap', W('d2', 'अमाउंट', -.15, 2), -25); hit('coindrop', S('d3', -.1), -24, 1.5); hit('error', W('d4', 'price', -.05), -26); [hit('marker', W('d5', w, -.05), -26, .35) for w in ('MRP', 'discount', 'total')]; hit('fold', S('d5', -.5), -28, .5)
# ---- the next day
hit('door', S('e1', -.8), -30, 1.4, pan=.4); hit('coindrop', W('e1', 'coin', -.2), -29, 1.2); hit('coinput', W('r3', 'पैसे', .0), -20); hit('fold', S('r3b', -.3), -26, .6); hit('chime', W('r4', 'offer', -.05), -28, 1.0); hit('marker', W('r4', 'सबके', -.05), -26, .4)
[hit('tap', W('g1', 'तीन', -.1 + .28 * i), -26) for i in range(3)]; [hit('marker', W('g1', 'हर', .45 * i), -28, .35) for i in range(3)]; [hit('put', W('g2', 'Same', -.1, i), -26) for i in (1, 2, 3)]
# ---- music
tune('unfair', .15, S('b4', 1.2), -25, fin=.3, fout=1.0); tune('worry', S('h1', -.6), S('c1', -.7), -27, 24., fin=.5, fout=.6); tune('unfair', S('c1', -.6), S('c2', 7.), -28, 28., fin=.5, fout=1.0)
tune('rules', S('d1', -.7), E('d5', .6), -26, 4., fin=.4, fout=.9); tune('fair', S('e1', -.9), W('r3', 'यह', -.1), -27, fin=.6, fout=.7); tune('fair', S('m3', -.5), m.total - .1, -24, 48. - (m.total - S('m3')) - 3.4, fin=.7, fout=1.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a1')), ('how', S('b1'), E('b3')), ('only friends?', S('m2'), E('m2', .8)), ('Jaipur', S('c1'), E('c2')), ('rules', S('d1'), E('d5')), ('coin', S('r3'), E('r3b')), ('same price', S('m3'), E('m3')), ('end', E('g3', .5), m.total - 1)): print(f'{n:14}{m.level(a, b):7}')
