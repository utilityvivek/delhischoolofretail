#!/usr/bin/env python3
"""Sound for "Helping Customers Decide: Soft Closing": one ring, two people who are afraid of the same question.
Music and effects: ElevenLabs. The shy melody (unsaid) stops when Rohit asks Sneha the big question; her answer and the ring that goes back have no music at all.
The coffee counter brings a light rhythm: small questions are easy. In the garden the shy melody comes back, stops before his question, and the last piece opens on her answer."""
from mixkit import Mix
m = Mix('soft-closing', 5.4, shared=('customers-who-compare', 'its-too-expensive', 'upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('store', .2, S('a3', -.5), -50); bed('morning', S('a3', -.6), S('a5', -.35), -46, fin=.4, fout=.5); bed('hospital', S('a5', -.4), W('a5', 'उसका', -.3), -46, fin=.3, fout=.4); bed('store', S('b1', -.7), S('d1', -.4), -49); bed('cafe', S('d1', -.5), S('e1', -.5), -40, fin=.35, fout=.5); bed('store', S('e1', -.5), S('i1', -.6), -51); bed('morning', S('i1', -.7), E('s5', 2.6), -45, fin=.6, fout=1.0)
# ---- the ring
hit('ringput', E('j2', .24), -24); hit('ringput', E('s3', 1.72), -24)
# ---- hot or cold
hit('icecup', W('p1', 'cold', .10), -30, 1.1); hit('cupdown', S('p2', -.18), -30); hit('icecup', W('d2', 'फिर', -.25), -27, 1.6)
# ---- the big question and the small ones
hit('thud', W('e1', 'Product', -.12), -22); hit('whoosh', W('e5', 'छोटा', -.18), -31, .5)
[hit('tag', W('e5', w, -.15), -26) for w in ('colour', 'size', 'delivery')]; [hit('tag', t, -27) for t in (W('e2', 'Customer', .0), S('e3', -.05), S('e4', -.05))]
# ---- red or blue
hit('tag', W('r5', 'red', -.05), -26); hit('tag', W('r5', 'blue', -.12), -26); hit('ringput', E('r6', .16), -23)
# ---- the practice
hit('marker', W('h1', 'मत', -.10), -25, .5); hit('tag', W('h1', 'छोटा', -.10), -25)
# ---- the garden
hit('boxopen', E('s4', 1.43), -21)
# ---- music
tune('unsaid', .15, S('b1', -.2), -23.5, 0, fin=.25, fout=.9)
tune('unsaid', S('b1', -.4), E('r2', .1), -27.5, 12.0, fin=.6, fout=.35)
tune('hotorcold', S('d1', -.45), S('e1', -.3), -26.5, 0, fin=.25, fout=.7)
tune('hotorcold', S('e1', -.5), S('g1', -.35), -27, 12.0, fin=.5, fout=1.0)
tune('unsaid', S('g1', -.5), E('r6', .30), -27, 0, fin=.4, fout=.7)
tune('hotorcold', E('r6', .15), S('i1', -.5), -26, 0, fin=.3, fout=1.0)
tune('unsaid', S('i1', -.7), E('j5', .15), -26, 20.0, fin=.6, fout=.45)
end = m.total - .05; d = end - E('s4', .15); tune('hamaraghar', E('s4', .15), end, -21.5, max(0, 45.4 - d), fin=.35, fout=.7)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a2')), ('two fears', S('a4'), E('a5')), ('direct', S('b1'), E('b2')), ('Arjun', S('j1'), E('j2')), ('Sneha', S('s1'), E('s1')), ('her answer', S('s2'), E('s3')), ('ring back', E('s3', .3), E('s3', 2.4)), ('coffee', S('d1'), E('d2')), ('method', S('e1'), E('e6')), ('red or blue', S('r5'), E('j3')), ('he buys it', S('j4'), E('j4')), ('practice', S('h1'), E('h1')), ('garden', S('i1'), E('j5')), ('his question', S('j6'), E('j6')), ('silence', E('j6', .1), S('s4', -.1)), ('last line', S('s5'), E('s5')), ('end', E('s5', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
