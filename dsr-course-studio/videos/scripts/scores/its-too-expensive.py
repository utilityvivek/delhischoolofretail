#!/usr/bin/env python3
"""Sound for "It's Too Expensive": a boy with a full money bank says that the flask is expensive, and somebody asks him why.
Music and effects: ElevenLabs. The music stops when he asks "phir yeh, itni expensive kyon?" and stays away until she has shown him the first wall.
His melody belongs to the money bank. It is silent under his last line and closes the lesson in the hospital."""
from mixkit import Mix
m = Mix('its-too-expensive', 5.6, shared=('upselling-without-pushing', 'add-ons-that-help', 'suggest-the-right-product', 'sell-benefits-not-features', 'friend-to-supervisor', 'close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune
home, ward = S('i2', -.6), E('v6', 1.95)
# ---- rooms
bed('store', .2, home, -50); bed('night', home, ward, -50); bed('hospital', ward - .2, m.total, -40)
# ---- a full money bank
hit('coinspour', .05, -24); hit('put', S('b2', -.2), -30); hit('put', W('b2', 'तुरंत', .55), -26)
# ---- the morning
hit('steps', S('c1', -.45), -30, 1.4); hit('put', W('r1', 'bottle', .15), -28); hit('steps', S('c2', -.35), -31, 1.4)
# ---- the evening
hit('gullakput', S('d1', -.75), -19); hit('put', W('d2', 'steel', .35), -25); hit('coinspour', W('v2', 'पैसे', -.15), -24)
# ---- one wall, two walls, hot tea
hit('tag', W('r2', 'एक', -.10), -26); hit('tag', W('r2', 'दो', -.10), -26); hit('chaipour', W('r2', 'चाय', -.10), -29, 1.6)
# ---- three answers
[hit('tag', W(l, w, -.10), -26) for l, w in (('e3', 'budget'), ('e4', 'value'), ('e5', 'comparison'))]
hit('steps', S('g1', -.55), -30, 1.4); hit('tap', W('x2', 'ऐसा', .25), -27); hit('tag', W('r6', 'five', -.10), -26)
[hit('marker', W('h1', w, -.10), -26, .5) for w in ('reason', 'budget', 'value', 'comparison')]
# ---- at home, and at three in the morning
hit('zip', W('i2', 'स्नेहा', -.35), -30, .8); hit('cupdown', ward + .55, -30)
# ---- music
tune('gullak', .15, S('b1', -.55), -22.5, 0, fin=.25, fout=.8)
tune('tooquick', S('b1', -.70), E('c2', .35), -26, 0, fin=.4, fout=1.0)
tune('gullak', S('d1', -.85), S('v3', -.15), -27, 10.4, fin=.5, fout=.5)
tune('gullak', W('r2', 'इसलिए', -.1), S('e1', -.6), -26, 0, fin=.6, fout=.9)
tune('threeanswers', S('e1', -.75), S('g1', -.45), -25.5, 0, fin=.4, fout=.9)
tune('tooquick', S('g1', -.6), S('h1', -.55), -27, 0, fin=.4, fout=.9)
tune('threeanswers', S('h1', -.75), S('i1', -.6), -25.5, S('g1') - S('e1'), fin=.4, fout=1.2)
tune('gullak', S('i1', -.8), S('v6', -.25), -28, 10.4, fin=.6, fout=.6)
d = m.total - .05 - E('v6', .10); tune('gullak', E('v6', .10), m.total - .05, -20, 39.0 - d, fin=.35, fout=.6)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
for n, a, b in (('opening', S('a1'), E('a3')), ('her habit', S('b1'), E('b2')), ('the morning', S('c1'), E('c2')), ('the money bank', S('d1'), E('v2')), ('his question', S('v3'), E('v3', 1.6)), ('two walls', S('r2'), E('r2')), ('his answer', S('v5'), E('v5')), ('three answers', S('e1'), E('e5')), ('next day', S('g1'), E('g2')), ('practice', S('h1'), E('h1')), ('at home', S('i2'), E('s3')), ('last line', S('v6'), E('v6')), ('end', E('v6', .5), m.total - 1)): print(f'{n:16}{m.level(a, b):7}')
