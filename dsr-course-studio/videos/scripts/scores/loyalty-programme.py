#!/usr/bin/env python3
"""Sound for "Enrolling Customers in the Loyalty Programme": a retired postman delivers one last message.
Music and effects: ElevenLabs. The postman's walking melody stops when Meera's phone rings: her reason and her question have no music at all.
Joshi ji's quiet lines begin without music too; his melody comes back, wide and warm, when he is called on his own birthday."""
from mixkit import Mix
m = Mix('loyalty-programme', 4.8, shared=('soft-closing', 'customers-who-compare', 'its-too-expensive', 'upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('morning', .2, W('b2', 'store', -.2), -50); bed('supermarket', W('b2', 'store', -.4), W('m5', 'ship', -.2), -47, fin=.5, fout=.4); bed('shipnight', W('m5', 'ship', -.3), W('m5', 'हमेशा', .1), -36, fin=.3, fout=.6); bed('supermarket', W('m5', 'हमेशा', -.2), S('f1', -.7), -48, fin=.4)
bed('shipnight', S('f1', -.9), S('g1', -.4), -36, fin=.4, fout=.7); bed('morning', S('h1', -.7), m.total - .8, -49, fin=.4)
# ---- the postman
hit('phonebuzz', W('a1', 'birthday', -.25), -25); hit('bikebell', W('b1', 'पैंतीस', .05), -29); hit('letterbag', W('b2', 'deliver', -.25), -25); hit('bikebell', W('j6', 'हमेशा', -.1), -33)
# ---- the screen, last month
hit('tag', W('c2', 'हर', -.05), -28); hit('tag', W('c2', 'customer', .0), -28); hit('tag', W('c2', 'points', -.05), -28)
[hit('tick', W('c3', w, p), -28) for w, p in (('नाम', .15), ('Birthday', .15), ('number', .0))]; hit('thud', W('c3', 'ग़लत', -.05), -24)
# ---- he waits: the clock
[hit('tick', E('j3', .15 + .28 * i), -30) for i in range(4)]
# ---- an unknown number
hit('phonering', S('m3', -1.45), -22, 1.2)
# ---- the method
hit('tag', W('e1', 'benefit', -.10), -26); [hit('tag', t, -27) for t in (W('r4', 'हर', -.05), W('r4', 'bill', .10), W('r4', 'points', -.05))]; hit('thud', W('r4', 'discount', -.10), -25); hit('tag', S('e2', -.15), -27); hit('stamp', W('e2', 'बिना', .10), -27); hit('tag', W('e3', 'messages', -.1), -27); hit('tag', W('e3', 'calls', -.1), -27); hit('tag', W('e3', 'सच', -.15), -26)
hit('tick', W('m8', 'Nine', .10), -25)
# ---- the practice
[hit('marker', W('g1', 'पाँच', .30 * i - .25), -28, .3) for i in range(1, 6)]; hit('tag', W('g1', 'benefit', -.10), -26); hit('tag', W('g1', 'insist', -.10), -26)
# ---- his birthday
hit('phonebuzz', W('h1', 'एक', -.20), -25); hit('phonering', S('h2', -.2), -24, 3.0)
# ---- music
tune('postman', .15, S('r2', -.5), -23.5, 0, fin=.25, fout=.8)
tune('postman', S('r2', -.7), S('d1', -.35), -27, 14.0, fin=.6, fout=.7)
tune('postman', S('d1', -.5), S('m3', -1.42), -26, 0, fin=.4, fout=.25)
tune('askfirst', S('e1', -.5), S('r6', -.3), -26.5, 0, fin=.35, fout=1.2)
tune('postman', W('j8', 'आज', -.4), S('g1', -.35), -28, 25.0, fin=1.2, fout=.8)
tune('askfirst', S('g1', -.5), S('h1', -.5), -26, 0, fin=.3, fout=.7)
end = m.total - .05; d = end - S('h1', -.6); tune('rightname', S('h1', -.6), end, -23.5, max(0, 46.4 - d), fin=.5, fout=.7)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('postman', S('b1'), E('b2')), ('store', S('j1'), E('j2')), ('last month', S('r2'), E('c3')), ('he waits', S('j3'), E('j3')), ('birthday', S('d1'), E('j5')), ('ring', S('m3', -1.4), S('m3', -.1)), ('her reason', S('m4'), E('m7')), ('silence', E('m7', .1), S('j6', -.1)), ('method', S('e1'), E('e3')), ('asked again', S('r5'), E('m8')), ('he keeps it', S('j7'), E('j9')), ('practice', S('g1'), E('g1')), ('his birthday', S('h1'), E('h2')), ('last line', S('m9'), E('m10')), ('end', E('m10', .4), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
