#!/usr/bin/env python3
"""Sound for "Turning Shoppers into Repeat Customers": a customer whose name only the trolley helper knows.
Music and effects: ElevenLabs. The Sunday melody stops on "Good morning, Kavita ma'am"; her question is asked without music.
The flute of the trolley helper answers it, stops when Rohit admits that he never asked, and the last piece opens on his "Thank you, Kavita ma'am"."""
from mixkit import Mix
m = Mix('repeat-customers', 5.4, shared=('loyalty-programme', 'soft-closing', 'customers-who-compare', 'its-too-expensive', 'upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
# ---- rooms
bed('supermarket', .2, S('c3', -.4), -47); bed('parking', S('c3', -.5), W('c3', 'आज', -.2), -42, fin=.3, fout=.3); bed('supermarket', W('c3', 'आज', -.4), W('v2', 'कल', -.2), -47, fin=.3)
bed('parking', W('v2', 'कल', -.3), S('v3', -.3), -40, fin=.3, fout=.3); bed('supermarket', S('v3', -.5), S('k3', -.5), -48); bed('parking', S('k3', -.65), S('v4', -.3), -40, fin=.3, fout=.3); bed('supermarket', S('v4', -.5), W('v5', 'parking', -.2), -48)
bed('parking', W('v5', 'parking', -.35), S('v6', -.3), -40, fin=.3, fout=.4); bed('supermarket', S('v6', -.5), S('h1', -.6), -49); bed('parking', S('h1', -.8), m.total - .8, -41, fin=.5, fout=1.0)
# ---- at the counter
hit('scan', W('b1', 'shopping', -.1), -30); hit('scan', W('b1', 'shopping', .55), -31); hit('ping', W('r1', 'Next', -.25), -34)
# ---- the car park
hit('trolley', W('v2', 'trolley', -.6), -27, 2.6); hit('trolley', S('k3', -.6), -30, 2.0)
hit('tick', W('v6', 'confirm', -.10), -26)
# ---- three small things
hit('tag', W('e1', 'तीन', -.10), -26); hit('marker', W('e2', 'एक', -.10), -26, .5); hit('thud', W('e2', 'private', -.10), -26); hit('tag', W('e3', 'thank', .60), -27); hit('tag', W('e4', 'date', -.10), -27); hit('tick', W('e4', 'confirm', -.10), -26)
# ---- Friday
hit('cookiepack', S('f1', -.45), -25); hit('cookiepack', W('r3', 'पीहू', -.10), -25); hit('tag', W('r3', 'family', -.05), -27)
# ---- the practice
hit('marker', W('g1', 'एक-एक', -.10), -26, .5); hit('marker', W('g1', 'note', .0), -26, .5); hit('tag', W('g1', 'उनका', -.10), -26)
# ---- the car park again
hit('trolley', S('h1', -.5), -27, 2.6)
# ---- music
tune('sundays', .15, S('v1', -.15), -24.5, 0, fin=.25, fout=.5)
tune('trolleyboy', W('v2', 'कल', -.3), S('e1', -.25), -25, 0, fin=.5, fout=1.0)
tune('threethings', S('e1', -.4), S('f1', -.3), -26.5, 0, fin=.3, fout=.9)
tune('sundays', S('f1', -.55), S('r2', -.05), -26, 0, fin=.3, fout=.6)
tune('byname', S('r3', -.25), S('h1', -.35), -25.5, 0, fin=.4, fout=.9)
end = m.total - .05; d = end - S('h1', -.55); tune('byname', S('h1', -.55), end, -22.5, max(0, 47.6 - d), fin=.5, fout=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('Rohit', S('b1'), E('b2')), ('counter', S('k1'), E('r1')), ('new store', S('c1'), E('c3')), ('good morning', S('v1'), E('v1')), ('her question', S('k2'), E('k2')), ('silence', E('k2', .1), S('v2', -.1)), ('trolley', S('v2'), E('v3')), ('thank you Dev', S('k3'), E('k3')), ('Pihu', S('v5'), E('p1')), ('the date', S('v6'), E('k4')), ('method', S('e1'), E('e4')), ('Friday', S('f1'), E('f1')), ('he admits', S('r2'), E('r2')), ('badge', S('k5'), E('k5')), ('done right', S('r3'), E('r3')), ('practice', S('g1'), E('g1')), ('last line', S('u1'), E('u1')), ('end', E('u1', .4), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
