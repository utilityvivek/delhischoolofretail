#!/usr/bin/env python3
"""Sound for "Helping Customers Who Are Comparing": the boy who was always compared with Sharma ji ka beta.
Music and effects: ElevenLabs. The music stops when Sunita ji says that her daughter works in the store opposite. What comes back is the song of the
demo speaker itself, small, out of the speaker: the reason he had forgotten to mention. In full it closes the lesson."""
from mixkit import Mix
m = Mix('customers-who-compare', 5.4, shared=('its-too-expensive', 'upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
today = S('b1', -.5)
# ---- rooms
bed('night', .2, today, -50); bed('store', today, m.total, -50); bed('mall', E('s3', 1.35), S('s4', -.10), -41, fin=.25, fout=.35); bed('mall', W('d1', 'दूसरे', -.45), E('d1', .45), -44, fin=.25, fout=.35)
# ---- always second
hit('put', W('a3', 'Exam', .50), -28); hit('trophyput', W('a3', 'cricket', .28), -23); hit('tag', W('a3', 'first', -.05), -26)
hit('tag', W('b1', 'कम', -.10), -26)
# ---- she compares, he defends
hit('tap', W('s1', 'पाँच', .0), -27)
# ---- the speaker is switched on
hit('spkon', E('s5', .02), -21); hit('spkon', W('k6', 'sound', .02), -25)
# ---- the method
hit('tag', W('e1', 'price', -.05), -26); hit('marker', W('e2', 'मत', -.10), -24, .5); hit('put', W('e2', 'अगर', -.12), -29); hit('tag', W('e2', 'सच', -.08), -25); hit('tag', W('e3', 'ऐसा', -.05), -26)
hit('pen', W('f1', 'अपने', .25), -31, 1.3); hit('pen', W('f2', 'पहला', .05), -30, .8); hit('pen', W('f3', 'दूसरा', .05), -30, .8); hit('pen', E('x1', 1.55), -28, .9)
hit('bag', W('f3', 'ले', -.12), -27, .9); hit('bag', W('k6', 'ले', -.12), -27, .9)
# ---- a week later
hit('steps', S('g1', -.35), -30, 1.5)
[hit('marker', W('h1', w, d), -27, .4) for w, d in (('तीन', .0), ('true', .10), ('reasons', .20))]; [hit('tag', W('h1', 'सच', -.10 + .13 * i), -28) for i in range(3)]
hit('bag', S('y2', -1.25), -30, .9); hit('trophyput', E('y3', 1.42), -25)
# ---- music
tune('alwayssecond', .15, S('b3', -.2), -22.5, 0, fin=.25, fout=1.0)
tune('alwayssecond', S('b3', -.5), E('k2', .35), -26.5, 18.0, fin=.6, fout=.35)
beat = E('s5', .65); tune('speakersong', beat, S('k4', -.2), -22, 0, fin=.02, fout=.5, small=True); tune('speakersong', S('k4', -.2), E('k4', .15), -28, S('k4', -.2) - beat, fin=.5, fout=.3, small=True); tune('speakersong', E('k4', .0), S('e1', -.25), -21.5, E('k4') - beat, fin=.4, fout=.7, small=True)
tune('truereasons', S('e1', -.35), S('k5', .1), -25.5, 0, fin=.3, fout=1.0)
tune('alwayssecond', S('k5', -.3), S('g1', -.35), -28, 23.0, fin=.9, fout=.8)
tune('truereasons', S('g1', -.45), S('y2', -1.15), -26, 5.0, fin=.4, fout=1.1)
tune('alwayssecond', S('y2', -1.4), S('y3', -.05), -27, 0, fin=.5, fout=.5)
d = m.total - .05 - E('y4', .15); tune('speakersong', E('y4', .15), m.total - .05, -19.5, 43.4 - d, fin=.3, fout=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('today', S('b1'), E('b3')), ('she compares', S('c1'), E('k2')), ('my daughter', S('s3'), E('s4')), ('why here', S('k3'), E('s5')), ('the song', E('s5', .7), E('d1')), ('sorry', S('k4'), E('k4')), ('they listen', E('k4', .4), S('e1', -.6)), ('method', S('e1'), E('e3')), ('three reasons', S('f1'), E('f4')), ('Sharma ji', S('x1'), E('x1')), ('a week later', S('g1'), E('k7')), ('practice', S('h1'), E('h1')), ('who he is', S('y2'), E('y3')), ('last line', S('y4'), E('y4')), ('end', E('y4', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
